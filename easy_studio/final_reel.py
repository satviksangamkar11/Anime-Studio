"""Final reel assembly (E4): trim, crop/pan, luma calibration, audio mix, phone copy, sheet."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
_BUILDER_DIR = str(REPO_ROOT / "director" / "colab_batches" / "narasimha_v1")
if _BUILDER_DIR not in sys.path:
    sys.path.insert(0, _BUILDER_DIR)

from easy_studio import ledger as ledger_mod, reel as reel_mod

W, H, FPS = 1080, 1920, 24
SAMPLE_RATE = 48000
SAMPLES_PER_FRAME = SAMPLE_RATE // FPS
SCALE = f"scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p,fps={FPS}"
DEFAULT_MUSIC_CATALOG = Path(__file__).resolve().parent / "music" / "music.json"
DEFAULT_LIGHT_AIM = 94.0


def clamp_light_aim(val: float) -> float:
    return round(max(88.0, min(110.0, float(val))), 2)


def _ff(args: list[str], cwd: Path | None = None) -> None:
    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args],
        check=True,
        cwd=str(cwd) if cwd is not None else None,
    )


def count_frames(path: str | Path) -> int:
    r = subprocess.run(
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
    return int(r.stdout.strip())


def measure(clip: Path, a: int, b: int, g: float, tmp_dir: Path) -> float:
    """Mean YAVG of frames a..b (end exclusive) after scale + eq gamma g."""
    yavg = tmp_dir / "yavg.txt"
    if yavg.exists():
        yavg.unlink()
    vf = (
        f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,{SCALE},"
        f"eq=gamma={g:.2f},signalstats,"
        "metadata=mode=print:key=lavfi.signalstats.YAVG:file=yavg.txt"
    )
    _ff(["-i", str(clip), "-vf", vf, "-an", "-f", "null", "-"], cwd=tmp_dir)
    vals = [
        float(x)
        for x in re.findall(r"lavfi\.signalstats\.YAVG=([\d.]+)", yavg.read_text(encoding="utf-8"))
    ]
    if not vals:
        raise RuntimeError(f"No YAVG values measured for {clip.name} [{a}:{b}]")
    return sum(vals) / len(vals)


def calibrate(
    clip: Path, a: int, b: int, tmp_dir: Path, aim: float = DEFAULT_LIGHT_AIM
) -> tuple[float, float, float]:
    """Find G in [1.0, 1.6] so mean YAVG lands near aim (clamped 88..110). Returns (G, before, after)."""
    target = clamp_light_aim(aim)
    low_band = min(88.0, target - 6.0)
    high_band = max(100.0, target + 6.0)
    before = measure(clip, a, b, 1.0, tmp_dir)
    if (low_band <= before <= high_band and abs(before - target) <= 6.0) or before > high_band:
        return 1.0, before, before
    lo, hi = 1.0, 1.6
    if measure(clip, a, b, hi, tmp_dir) < target - 6.0:
        g = hi
    else:
        for _ in range(7):
            mid = (lo + hi) / 2.0
            if measure(clip, a, b, mid, tmp_dir) < target:
                lo = mid
            else:
                hi = mid
        g = round((lo + hi) / 2.0, 2)
    return g, before, measure(clip, a, b, g, tmp_dir)


def load_music_mood(
    mood_key: str | None,
    catalog_path: str | Path = DEFAULT_MUSIC_CATALOG,
) -> dict[str, Any] | None:
    if not mood_key:
        return None
    cat_path = Path(catalog_path)
    if not cat_path.is_file():
        return None
    data = json.loads(cat_path.read_text(encoding="utf-8"))
    for entry in data.get("moods", []):
        if entry.get("key") == mood_key:
            return entry
    return None


def _trim_expr(a: int, b: int) -> str:
    if a == 0:
        return f"trim=end_frame={b}"
    return f"trim=start_frame={a}:end_frame={b}"


def _atrim_expr(start_sample: int, end_sample: int) -> str:
    if start_sample == 0:
        return f"atrim=end_sample={end_sample}"
    return f"atrim=start_sample={start_sample}:end_sample={end_sample}"


def _crop_filter(crop: dict[str, Any]) -> str:
    w = float(crop["w"])
    h = float(crop["h"])
    y = float(crop["y"])
    x = float(crop["x"])
    x2 = crop.get("x2")
    pan_a = crop.get("pan_a")
    pan_b = crop.get("pan_b")

    if x2 is not None and pan_a is not None and pan_b is not None and pan_b > pan_a:
        dx = x - float(x2)
        span = int(pan_b) - int(pan_a)
        if dx >= 0:
            crop_x = (
                f"if(lt(n,{pan_a}),iw*{x:.3f},"
                f"if(lt(n,{pan_b}),iw*{x:.3f}-(n-{pan_a})*(iw*{dx:.3f}/{span}),iw*{float(x2):.3f}))"
            )
        else:
            crop_x = (
                f"if(lt(n,{pan_a}),iw*{x:.3f},"
                f"if(lt(n,{pan_b}),iw*{x:.3f}+(n-{pan_a})*(iw*{-dx:.3f}/{span}),iw*{float(x2):.3f}))"
            )
        x_expr = f"trunc(({crop_x})/2)*2"
    else:
        x_expr = f"trunc(iw*{x:.3f}/2)*2"

    return (
        f"crop=w='trunc(iw*{w:.3f}/2)*2':h='trunc(ih*{h:.3f}/2)*2':"
        f"x='{x_expr}':y='trunc(ih*{y:.3f}/2)*2'"
    )


def _normalize_gammas(
    reel: dict[str, Any], gammas: dict[str, list[float]] | Iterable[float]
) -> dict[str, list[float]]:
    if isinstance(gammas, dict):
        return {k: [float(v) for v in vals] for k, vals in gammas.items()}
    it = iter(float(v) for v in gammas)
    out: dict[str, list[float]] = {}
    for clip in reel["clips"]:
        shots = clip.get("light_shots") or []
        if shots:
            vals = []
            for _ in shots:
                try:
                    vals.append(next(it))
                except StopIteration:
                    break
            if vals:
                out[clip["id"]] = vals
    return out


def _gamma_from_light_aim(light_aim: float) -> float:
    aim = clamp_light_aim(light_aim)
    if aim <= DEFAULT_LIGHT_AIM:
        return 1.0
    return round(min(1.6, 1.0 + (aim - DEFAULT_LIGHT_AIM) / 30.0), 2)


def build_graph(
    reel: dict[str, Any],
    gammas: dict[str, list[float]] | Iterable[float] = (),
    *,
    music_volume: float | None = None,
    has_music: bool = True,
    music_catalog_path: str | Path = DEFAULT_MUSIC_CATALOG,
) -> str:
    """Pure filtergraph builder reproducing make_final.build_graph generically."""
    gamma_map = _normalize_gammas(reel, gammas)
    if music_volume is None:
        mood = load_music_mood(reel.get("music_mood"), music_catalog_path)
        music_volume = float(mood["volume"]) if mood is not None else 0.85

    f: list[str] = []
    v_labels: list[str] = []
    a_labels: list[str] = []
    total_frames = 0

    for idx, clip in enumerate(reel["clips"]):
        cid = clip["id"]
        c_low = cid.lower()
        keep = clip.get("keep") or [0, clip["render_frames"]]
        k_start, k_end = int(keep[0]), int(keep[1])
        total_frames += k_end - k_start

        crop = clip.get("crop")
        shots = clip.get("light_shots") or []
        shot_gammas = gamma_map.get(cid, [])
        clip_light_aim = clip.get("light_aim")
        fallback_gamma = (
            _gamma_from_light_aim(clip_light_aim)
            if clip_light_aim is not None and not shot_gammas
            else None
        )

        pts = {k_start, k_end}
        if crop is not None:
            ca = max(k_start, min(k_end, int(crop["a"])))
            cb = max(k_start, min(k_end, int(crop["b"])))
            if ca < cb:
                pts.add(ca)
                pts.add(cb)
        for sa, sb in shots:
            ca = max(k_start, min(k_end, int(sa)))
            cb = max(k_start, min(k_end, int(sb)))
            if ca < cb:
                pts.add(ca)
                pts.add(cb)

        sorted_pts = sorted(pts)
        segments: list[tuple[int, int, bool, float | None]] = []
        for s0, s1 in zip(sorted_pts, sorted_pts[1:]):
            is_cropped = crop is not None and int(crop["a"]) <= s0 and s1 <= int(crop["b"])
            seg_gamma: float | None = None
            for s_idx, (sa, sb) in enumerate(shots):
                if int(sa) <= s0 and s1 <= int(sb) and s_idx < len(shot_gammas):
                    seg_gamma = float(shot_gammas[s_idx])
                    break
            if seg_gamma is None and fallback_gamma is not None and fallback_gamma > 1.0:
                seg_gamma = fallback_gamma
            segments.append((s0, s1, is_cropped, seg_gamma))

        if len(segments) == 1:
            s0, s1, is_cropped, seg_gamma = segments[0]
            chain = [_trim_expr(s0, s1), "setpts=PTS-STARTPTS"]
            if is_cropped and crop is not None:
                chain.append(_crop_filter(crop))
            chain.append(SCALE)
            if seg_gamma is not None:
                chain.append(f"eq=gamma={seg_gamma:.2f}")
            out_lbl = f"[v{c_low}]"
            f.append(f"[{idx}:v]" + ",".join(chain) + out_lbl)
            v_labels.append(out_lbl)
        else:
            split_labels = [f"[{c_low}{j}]" for j in range(len(segments))]
            f.append(f"[{idx}:v]split={len(segments)}" + "".join(split_labels))
            for j, (s0, s1, is_cropped, seg_gamma) in enumerate(segments):
                chain = [_trim_expr(s0, s1), "setpts=PTS-STARTPTS"]
                if is_cropped and crop is not None:
                    chain.append(_crop_filter(crop))
                chain.append(SCALE)
                if seg_gamma is not None:
                    chain.append(f"eq=gamma={seg_gamma:.2f}")
                out_lbl = f"[v{c_low}{j}]"
                f.append(split_labels[j] + ",".join(chain) + out_lbl)
                v_labels.append(out_lbl)

        a_start = k_start * SAMPLES_PER_FRAME
        a_end = k_end * SAMPLES_PER_FRAME
        a_lbl = f"[a{c_low}]"
        f.append(
            f"[{idx}:a]aresample={SAMPLE_RATE},aformat=channel_layouts=stereo,"
            f"{_atrim_expr(a_start, a_end)},asetpts=PTS-STARTPTS{a_lbl}"
        )
        a_labels.append(a_lbl)

    if len(v_labels) == 1:
        f.append(f"{v_labels[0]}null[vout]")
    else:
        f.append("".join(v_labels) + f"concat=n={len(v_labels)}:v=1:a=0[vout]")

    if len(a_labels) == 1:
        f.append(f"{a_labels[0]}anull[h3]")
    else:
        f.append("".join(a_labels) + f"concat=n={len(a_labels)}:v=0:a=1[h3]")

    total_samples = total_frames * SAMPLES_PER_FRAME
    if has_music:
        music_idx = len(reel["clips"])
        f.append(
            f"[{music_idx}:a]aresample={SAMPLE_RATE},aformat=channel_layouts=stereo,"
            f"atrim=end_sample={total_samples},asetpts=PTS-STARTPTS,"
            f"volume={music_volume:.2f}[mus]"
        )
        f.append("[h3][mus]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=0[aout]")
    else:
        f.append("[h3]alimiter=limit=0.95:level=0[aout]")

    return ";".join(f)


def final_phone_path(outputs_dir: str | Path, reel_name: str) -> Path:
    return Path(outputs_dir) / reel_name / "final" / f"{reel_name}_phone.mp4"


def make_final(
    reel_or_path: dict[str, Any] | str | Path,
    *,
    outputs_dir: str | Path | None = None,
    root: str | Path | None = None,
    music_catalog_path: str | Path = DEFAULT_MUSIC_CATALOG,
) -> dict[str, Any]:
    """Assemble approved 2K clips into master, phone copy, and contact sheet."""
    reel = (
        reel_mod.load(reel_or_path)
        if isinstance(reel_or_path, (str, Path))
        else reel_mod.validate(reel_or_path)
    )

    cfg = ledger_mod.load_config()
    out_root = Path(outputs_dir) if outputs_dir is not None else Path(cfg["outputs_dir"])
    if root is not None:
        root_path = Path(root)
    else:
        import build_run_a as ra

        root_path = Path(ra.ROOT)

    clip_paths: list[Path] = []
    expected_frames = 0
    for clip in reel["clips"]:
        cid = clip["id"]
        aid = f"2k_{cid}"
        art = reel["artefacts"].get(aid)
        if not art or art.get("approved") is None or art.get("stale", False):
            raise ValueError(f"Clip {cid}: artefact {aid} is not approved")
        raw_path = art.get("path")
        if not raw_path:
            raise FileNotFoundError(f"Clip {cid}: artefact {aid} has no file path")
        p = Path(raw_path)
        if not p.is_absolute():
            p = root_path / p
        if not p.is_file():
            raise FileNotFoundError(f"Clip {cid}: missing 2K file {p}")
        clip_paths.append(p.resolve())
        keep = clip.get("keep") or [0, clip["render_frames"]]
        expected_frames += int(keep[1]) - int(keep[0])

    mood = load_music_mood(reel.get("music_mood"), music_catalog_path)
    music_path: Path | None = None
    music_volume = 0.85
    if mood is not None:
        music_volume = float(mood.get("volume", 0.85))
        mp = Path(mood["file"])
        music_path = mp if mp.is_absolute() else (root_path / mp)
        if not music_path.is_file():
            raise FileNotFoundError(f"Music file not found: {music_path}")

    out_dir = out_root / reel["name"] / "final"
    tmp_dir = out_dir / "tmp"
    tmp_dir.mkdir(parents=True, exist_ok=True)

    master = out_dir / f"{reel['name']}_1080x1920.mp4"
    phone = final_phone_path(out_root, reel["name"])
    sheet = out_dir / f"{reel['name']}_sheet.jpg"

    gammas_by_clip: dict[str, list[float]] = {}
    all_gammas: list[float] = []
    for clip, cpath in zip(reel["clips"], clip_paths):
        shots = clip.get("light_shots") or []
        aim = float(clip.get("light_aim") or DEFAULT_LIGHT_AIM)
        if shots:
            gs: list[float] = []
            for sa, sb in shots:
                g, _, _ = calibrate(cpath, int(sa), int(sb), tmp_dir, aim=aim)
                gs.append(g)
                all_gammas.append(g)
            gammas_by_clip[clip["id"]] = gs
        elif clip.get("light_aim") is not None:
            keep = clip.get("keep") or [0, clip["render_frames"]]
            g, _, _ = calibrate(cpath, int(keep[0]), int(keep[1]), tmp_dir, aim=aim)
            clip_copy_shots = [keep]
            clip["light_shots"] = clip_copy_shots
            gammas_by_clip[clip["id"]] = [g]
            all_gammas.append(g)

    graph = build_graph(
        reel,
        gammas_by_clip,
        music_volume=music_volume,
        has_music=music_path is not None,
        music_catalog_path=music_catalog_path,
    )

    inputs: list[str] = []
    for cpath in clip_paths:
        inputs.extend(["-i", str(cpath)])
    if music_path is not None:
        inputs.extend(["-i", str(music_path)])

    _ff(
        [
            *inputs,
            "-filter_complex",
            graph,
            "-map",
            "[vout]",
            "-map",
            "[aout]",
            "-c:v",
            "libx264",
            "-crf",
            "18",
            "-preset",
            "medium",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            str(SAMPLE_RATE),
            "-movflags",
            "+faststart",
            str(master),
        ]
    )

    nf = count_frames(master)
    if nf != expected_frames:
        raise RuntimeError(f"Frame count mismatch: got {nf}, expected {expected_frames}")

    step = max(1, min(30, expected_frames // 20)) if expected_frames >= 20 else max(1, expected_frames // 4)
    _ff(
        [
            "-i",
            str(master),
            "-vf",
            f"select='not(mod(n,{step}))',scale=180:-2,tile=5x4",
            "-frames:v",
            "1",
            "-q:v",
            "3",
            str(sheet),
        ]
    )

    _ff(
        [
            "-i",
            str(master),
            "-c:v",
            "libx264",
            "-crf",
            "26",
            "-preset",
            "medium",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            str(phone),
        ]
    )

    for artifact in (master, phone, sheet):
        if not artifact.is_file() or artifact.stat().st_size == 0:
            raise RuntimeError(f"Expected output missing or empty: {artifact}")

    shutil.rmtree(tmp_dir, ignore_errors=True)

    return {
        "master": str(master),
        "phone": str(phone),
        "sheet": str(sheet),
        "frames": nf,
        "gammas": all_gammas,
    }
