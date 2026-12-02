"""Clip, prompt, previs, and advisory NVIDIA vision checks (E6)."""
from __future__ import annotations

import base64
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from easy_studio import ledger as ledger_mod

NVIDIA_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
NVIDIA_MODEL = "nvidia/nemotron-3.5-super-vl-120b-a12b"
VISION_TIMEOUT_S = 60
VISION_QUESTION = (
    "Look at these 6 frames from a short video clip. "
    "Count the people and animals visible, and name anything broken: "
    "a person shown twice, extra limbs, text or watermark, or sudden face change. "
    "Reply briefly in plain text."
)
DEFAULT_LOG_PATH = Path("D:/aai work/anime_studio/PROJECT_LOG.md")
DEFAULT_POOL_STATE = Path(__file__).resolve().parent / "state" / "nvidia_key_pool.json"


def check_previs_frames(n: int) -> bool:
    """Wan2GP H3 requires reference video frames on the 17n+5 grid."""
    return isinstance(n, int) and not isinstance(n, bool) and n >= 5 and (n % 17 == 5)


def check_prompt(text: str) -> bool:
    """Prompt must be non-empty and contain no blank line (Wan2GP splits on blank lines)."""
    if not isinstance(text, str):
        return False
    stripped = text.strip()
    if not stripped:
        return False
    if re.search(r"\r?\n[ \t]*\r?\n", stripped):
        return False
    return True


def _redact(text: str, secrets: list[str]) -> str:
    out = str(text)
    for sec in secrets:
        if sec and len(sec) >= 4:
            out = out.replace(sec, "[REDACTED]")
    return out


def _log_line(log_path: Path, msg: str, secrets: list[str] | None = None) -> None:
    safe_msg = _redact(msg, secrets or [])
    stamp = datetime.datetime.now().strftime("%m-%d %H:%M")
    line = f"{stamp} | easy-studio | CHECKS | {safe_msg}\n"
    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with log_path.open("a", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass


def _count_frames(path: Path) -> int:
    proc = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-count_frames",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=nb_read_frames",
            "-of",
            "csv=p=0",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return int(proc.stdout.strip())


def _measure_signalstats_mean(path: Path, vf_prefix: str, tmp_dir: Path, filename: str) -> float | None:
    out_file = tmp_dir / filename
    if out_file.exists():
        out_file.unlink()
    vf = (
        f"{vf_prefix}signalstats,"
        f"metadata=mode=print:key=lavfi.signalstats.YAVG:file={filename}"
    )
    subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(path),
            "-vf",
            vf,
            "-an",
            "-f",
            "null",
            "-",
        ],
        check=True,
        cwd=str(tmp_dir),
    )
    if not out_file.is_file():
        return None
    vals = [
        float(x)
        for x in re.findall(r"lavfi\.signalstats\.YAVG=([\d.]+)", out_file.read_text(encoding="utf-8"))
    ]
    if not vals:
        return None
    return sum(vals) / len(vals)


def _measure_audio_peak_db(path: Path) -> float | None:
    proc = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "info",
            "-i",
            str(path),
            "-af",
            "volumedetect",
            "-vn",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    m = re.search(r"max_volume:\s*(-?[\d.]+)\s*dB", proc.stderr)
    if not m:
        return None
    return float(m.group(1))


def _extract_six_frames_b64(path: Path, n_frames: int, tmp_dir: Path) -> list[str]:
    if n_frames <= 0:
        return []
    count = min(6, n_frames)
    if count == 1:
        indices = [0]
    else:
        indices = sorted({round(i * (n_frames - 1) / (count - 1)) for i in range(count)})
    select_expr = "+".join(f"eq(n\\,{idx})" for idx in indices)
    out_pattern = tmp_dir / "frame_%02d.jpg"
    subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(path),
            "-vf",
            f"select='{select_expr}',scale=512:-2",
            "-vsync",
            "0",
            "-q:v",
            "4",
            str(out_pattern),
        ],
        check=True,
    )
    frames: list[str] = []
    for jpg in sorted(tmp_dir.glob("frame_*.jpg")):
        frames.append(base64.b64encode(jpg.read_bytes()).decode("ascii"))
    return frames


def _collect_nvidia_keys(env: dict[str, str] | None = None) -> list[tuple[int, str]]:
    source = env if env is not None else os.environ
    keys: list[tuple[int, str]] = []
    for idx in range(1, 15):
        val = (source.get(f"NVIDIA_API_KEY_{idx:02d}") or "").strip()
        if val:
            keys.append((idx, val))
    return keys


def _default_post(url: str, headers: dict[str, str], payload: dict[str, Any], timeout: float) -> tuple[int, dict[str, Any]]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        try:
            body = json.loads(err.read().decode("utf-8"))
        except Exception:
            body = {}
        return err.code, body


def _acquire_key_from_pool(
    keys: list[tuple[int, str]],
    pool_state_path: Path,
) -> tuple[Any, int, str]:
    try:
        from tools.key_pool import KeyPool  # type: ignore

        pool = KeyPool(pool_state_path)
        idx = pool.acquire()
        key_map = dict(keys)
        if idx in key_map:
            return pool, idx, key_map[idx]
        return pool, keys[0][0], keys[0][1]
    except Exception:
        return None, keys[0][0], keys[0][1]


def _run_vision_check(
    path: Path,
    n_frames: int,
    tmp_dir: Path,
    *,
    ask: Callable[..., Any] | bool | None = None,
    post_fn: Callable[[str, dict[str, str], dict[str, Any], float], tuple[int, dict[str, Any]]] | None = None,
    log_path: Path = DEFAULT_LOG_PATH,
    pool_state_path: Path = DEFAULT_POOL_STATE,
    env: dict[str, str] | None = None,
) -> dict[str, Any]:
    if ask is False:
        return {"status": "skipped"}

    keys = _collect_nvidia_keys(env)
    secret_values = [k for _, k in keys]

    try:
        frames_b64 = _extract_six_frames_b64(path, n_frames, tmp_dir)
        if not frames_b64:
            _log_line(log_path, "vision skipped: no frames extracted", secret_values)
            return {"status": "skipped"}

        if callable(ask):
            reply = ask(frames_b64, VISION_QUESTION)
            return {"status": "ok", "summary": str(reply)}

        if not keys:
            _log_line(log_path, "vision skipped: no NVIDIA_API_KEY configured", secret_values)
            return {"status": "skipped"}

        pool, key_idx, api_key = _acquire_key_from_pool(keys, pool_state_path)
        content: list[dict[str, Any]] = [{"type": "text", "text": VISION_QUESTION}]
        for b64 in frames_b64:
            content.append(
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/jpeg;base64,{b64}"},
                }
            )
        payload = {
            "model": NVIDIA_MODEL,
            "messages": [{"role": "user", "content": content}],
            "max_tokens": 300,
            "temperature": 0.1,
        }
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }
        poster = post_fn or _default_post
        status, body = poster(NVIDIA_URL, headers, payload, VISION_TIMEOUT_S)
        if status == 429:
            if pool is not None:
                try:
                    pool.cooldown(key_idx, 60)
                except Exception:
                    pass
            _log_line(log_path, f"vision skipped: rate limited (429) on key #{key_idx}", secret_values)
            return {"status": "skipped"}
        if status != 200:
            _log_line(log_path, f"vision skipped: HTTP {status}", secret_values)
            return {"status": "skipped"}

        choices = body.get("choices") or []
        msg = (choices[0].get("message") or {}).get("content", "") if choices else ""
        return {"status": "ok", "summary": _redact(str(msg).strip(), secret_values)}
    except Exception as exc:
        _log_line(
            log_path,
            f"vision skipped: {type(exc).__name__}: {exc}",
            secret_values,
        )
        return {"status": "skipped"}


def check_clip(
    path: str | Path,
    clip: dict[str, Any],
    ask: Callable[..., Any] | bool | None = None,
    *,
    config: dict[str, Any] | None = None,
    post_fn: Callable[[str, dict[str, str], dict[str, Any], float], tuple[int, dict[str, Any]]] | None = None,
    log_path: str | Path = DEFAULT_LOG_PATH,
    pool_state_path: str | Path = DEFAULT_POOL_STATE,
    env: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Run deterministic ffmpeg/ffprobe checks + advisory NVIDIA vision check."""
    clip_path = Path(path)
    log_p = Path(log_path)
    if not clip_path.is_file():
        return {
            "status": "skipped",
            "items": [{"code": "missing_file", "msg_hi": "वीडियो फ़ाइल नहीं मिली", "detail": str(clip_path)}],
            "vision": {"status": "skipped"},
        }

    cfg = config if config is not None else ledger_mod.load_config()
    frozen_min = float(cfg.get("frozen_diff_min", 0.6))
    expected_frames = int(clip["render_frames"])
    items: list[dict[str, str]] = []

    with tempfile.TemporaryDirectory(prefix="easy_checks_") as tmp_str:
        tmp_dir = Path(tmp_str)

        # (a) Frame count
        n_frames = _count_frames(clip_path)
        if n_frames != expected_frames:
            items.append(
                {
                    "code": "frame_count",
                    "msg_hi": "वीडियो की लंबाई सही नहीं है",
                    "detail": f"got {n_frames} frames, expected {expected_frames}",
                }
            )

        # (b) Mean luma in 88..120
        mean_y = _measure_signalstats_mean(clip_path, "", tmp_dir, "yavg.txt")
        if mean_y is not None:
            if mean_y < 88.0:
                items.append(
                    {
                        "code": "too_dark",
                        "msg_hi": "बहुत अंधेरा",
                        "detail": f"mean YAVG {mean_y:.1f} < 88",
                    }
                )
            elif mean_y > 120.0:
                items.append(
                    {
                        "code": "too_bright",
                        "msg_hi": "बहुत तेज़ रोशनी",
                        "detail": f"mean YAVG {mean_y:.1f} > 120",
                    }
                )

        # (c) Audio peak <= -0.5 dB
        peak_db = _measure_audio_peak_db(clip_path)
        if peak_db is not None and peak_db > -0.5:
            items.append(
                {
                    "code": "audio_peak",
                    "msg_hi": "आवाज़ बहुत तेज़ है",
                    "detail": f"max_volume {peak_db:.2f} dB > -0.5 dB",
                }
            )

        # (d) Frozen motion over whole clip
        mean_diff = _measure_signalstats_mean(
            clip_path, "tblend=all_mode=difference,", tmp_dir, "diff.txt"
        )
        if mean_diff is not None and mean_diff < frozen_min:
            items.append(
                {
                    "code": "frozen",
                    "msg_hi": "वीडियो रुका हुआ लगता है",
                    "detail": f"mean frame diff {mean_diff:.3f} < {frozen_min}",
                }
            )

        # Advisory vision check (never raises)
        vision = _run_vision_check(
            clip_path,
            n_frames,
            tmp_dir,
            ask=ask,
            post_fn=post_fn,
            log_path=log_p,
            pool_state_path=Path(pool_state_path),
            env=env,
        )

    status = "warn" if items else "ok"
    return {
        "status": status,
        "items": items,
        "vision": vision,
    }
