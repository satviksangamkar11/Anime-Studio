"""Change loop (plan section 4): chips, proposals, redo caps, owner PIN, and crop loop."""
from __future__ import annotations

import datetime
import hashlib
import hmac
import json
import os
import subprocess
import sys
import tempfile
import time
import uuid
from pathlib import Path
from typing import Any, Callable, Protocol

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from easy_studio import checks, final_reel, ledger as ledger_mod, locks, reel as reel_mod, render_reel

DEFAULT_STATE_DIR = Path(__file__).resolve().parent / "state"
PIN_MAX_WRONG = 5
PIN_WINDOW_S = 600.0
PIN_LOCK_S = 600.0

CHIPS: dict[str, dict[str, str]] = {
    "face_wrong": {"label_hi": "चेहरा अलग है", "stage": "pictures"},
    "missing": {"label_hi": "कोई ग़ायब है", "stage": "prompt"},
    "too_dark": {"label_hi": "बहुत अंधेरा", "stage": "final"},
    "wrong_place": {"label_hi": "ग़लत जगह", "stage": "prompt"},
    "other": {"label_hi": "कुछ और", "stage": "prompt"},
}


class ChangeRunner(Protocol):
    def run_job(self, kind: str, reel_dir: Path, inputs: dict[str, Any]) -> dict[str, Any]: ...


class NotReadyRunner:
    """Fallback runner when CLI is unavailable."""

    def run_job(self, kind: str, reel_dir: Path, inputs: dict[str, Any]) -> dict[str, Any]:
        return {"needs_owner": True, "reason_hi": "यह सतविक से पूछना होगा"}


class FakeRunner:
    """Injectable fake runner for deterministic tests without Claude CLI."""

    def __init__(self, response: dict[str, Any] | Callable[[str, Path, dict[str, Any]], dict[str, Any]]) -> None:
        self._response = response
        self.calls: list[tuple[str, Path, dict[str, Any]]] = []

    def run_job(self, kind: str, reel_dir: Path, inputs: dict[str, Any]) -> dict[str, Any]:
        self.calls.append((kind, Path(reel_dir), dict(inputs)))
        if callable(self._response):
            return self._response(kind, Path(reel_dir), inputs)
        return dict(self._response)


def _atomic_write_json(data: Any, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    fd, tmp_name = tempfile.mkstemp(
        dir=str(path.parent), prefix=f".{path.name}.", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def _load_proposals(proposals_path: Path) -> list[dict[str, Any]]:
    if not proposals_path.is_file():
        return []
    try:
        return json.loads(proposals_path.read_text(encoding="utf-8"))
    except Exception:
        return []


def _save_proposals(proposals: list[dict[str, Any]], proposals_path: Path) -> None:
    _atomic_write_json(proposals, proposals_path)


def validate_result(result: Any) -> dict[str, Any]:
    """Strictly validate proposal result.json schema."""
    if not isinstance(result, dict):
        raise ValueError("result must be an object")
    required = {"sentence_hi", "stage", "cost", "changes"}
    if set(result.keys()) != required:
        raise ValueError(f"result keys must be exactly {sorted(required)}")

    sentence_hi = result["sentence_hi"]
    stage = result["stage"]
    cost = result["cost"]
    changes = result["changes"]

    if not isinstance(sentence_hi, str) or not sentence_hi.strip():
        raise ValueError("sentence_hi must be a non-empty string")
    if stage not in ("pictures", "prompt", "final"):
        raise ValueError(f"invalid stage: {stage!r}")
    if cost not in ("free", "draft"):
        raise ValueError(f"invalid cost: {cost!r}")
    if not isinstance(changes, dict) or len(changes) != 1:
        raise ValueError("changes must be an object with exactly one key")

    key = next(iter(changes.keys()))
    val = changes[key]
    if key == "prompt_text":
        if not isinstance(val, str) or not checks.check_prompt(val):
            raise ValueError("prompt_text must be non-empty with no blank lines")
    elif key == "light_aim":
        if not isinstance(val, (int, float)) or isinstance(val, bool):
            raise ValueError("light_aim must be a number")
    elif key == "picture_keys":
        if not isinstance(val, list) or not val or not all(isinstance(x, str) and x.strip() for x in val):
            raise ValueError("picture_keys must be a non-empty list of strings")
    else:
        raise ValueError(f"unsupported changes key: {key!r}")

    return result


def validate_crop_box(crop: Any) -> dict[str, Any]:
    """Strictly validate an S4 crop box dict."""
    if not isinstance(crop, dict):
        raise ValueError("crop must be an object")
    required = {"a", "b", "w", "h", "y", "x", "x2", "pan_a", "pan_b"}
    if set(crop.keys()) != required:
        raise ValueError("crop keys mismatch")
    a, b = crop["a"], crop["b"]
    if not isinstance(a, int) or isinstance(a, bool) or not isinstance(b, int) or isinstance(b, bool):
        raise ValueError("crop a/b must be ints")
    if a < 0 or b <= a:
        raise ValueError("crop requires 0 <= a < b")
    for field in ("w", "h", "y", "x"):
        v = crop[field]
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not (0.0 <= float(v) <= 1.0):
            raise ValueError(f"crop.{field} must be in [0, 1]")
    if crop["x2"] is not None:
        v = crop["x2"]
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not (0.0 <= float(v) <= 1.0):
            raise ValueError("crop.x2 must be in [0, 1] or null")
    pan_a, pan_b = crop["pan_a"], crop["pan_b"]
    if (pan_a is None) != (pan_b is None):
        raise ValueError("pan_a and pan_b must both be set or both null")
    if pan_a is not None and pan_b is not None:
        if not isinstance(pan_a, int) or not isinstance(pan_b, int) or pan_a < 0 or pan_a >= pan_b:
            raise ValueError("pan_a < pan_b required")
    return crop


def _clip_from_artefact(reel: dict[str, Any], artefact_id: str) -> tuple[dict[str, Any], str]:
    if "_" not in artefact_id:
        raise KeyError(f"Artefact {artefact_id!r} is not tied to a clip")
    prefix, cid = artefact_id.split("_", 1)
    clip = next((c for c in reel["clips"] if c["id"] == cid), None)
    if clip is None:
        raise KeyError(f"Clip {cid!r} not found")
    redo_stage = "finish" if prefix == "2k" else "draft"
    return clip, redo_stage


def _redo_allowed(clip: dict[str, Any], redo_stage: str) -> bool:
    redos = clip.get("redos") or {}
    overrides = clip.get("owner_override") or {}
    used = int(redos.get(redo_stage, 0))
    extra = int(overrides.get(redo_stage, 0))
    base_limit = 2 if redo_stage == "draft" else 0
    return used < (base_limit + extra)


def format_cost_hi(cost: str, cfg: dict[str, Any]) -> str:
    if cost == "free":
        return "यह मुफ़्त है"
    est = render_reel.estimate(cfg, 1, "draft")
    rupees = int(round(est["rupees"]))
    return f"इसमें 1 छोटा वीडियो लगेगा (₹{rupees})"


def propose(
    reel_path: str | Path,
    artefact_id: str,
    chip: str,
    words: str,
    runner: ChangeRunner,
    *,
    state_dir: str | Path = DEFAULT_STATE_DIR,
    config_path: str | Path = ledger_mod.CONFIG_PATH,
) -> dict[str, Any]:
    """Create and persist a change proposal for an artefact."""
    if chip not in CHIPS:
        raise ValueError(f"Unknown chip: {chip!r}")

    rpath = Path(reel_path)
    sdir = Path(state_dir)
    proposals_path = sdir / "proposals.json"
    cfg = ledger_mod.load_config(config_path)

    with locks.STATE_LOCK:
        reel = reel_mod.load(rpath)
        if artefact_id not in reel["artefacts"]:
            raise KeyError(f"Unknown artefact: {artefact_id!r}")
        clip, redo_stage = _clip_from_artefact(reel, artefact_id)
        is_free_chip = chip == "too_dark"
        redo_ok = True if is_free_chip else _redo_allowed(clip, redo_stage)

    proposal_id = f"prop_{uuid.uuid4().hex[:8]}"
    base_entry: dict[str, Any] = {
        "id": proposal_id,
        "kind": "change",
        "reel": reel["name"],
        "artefact": artefact_id,
        "clip": clip["id"],
        "redo_stage": redo_stage,
        "chip": chip,
        "words": str(words or ""),
        "result": None,
        "cost_hi": "",
        "state": "needs_owner",
        "created": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }

    if not redo_ok:
        base_entry["reason_hi"] = "यह सतविक से पूछना होगा"
        with locks.STATE_LOCK:
            props = _load_proposals(proposals_path)
            props.append(base_entry)
            _save_proposals(props, proposals_path)
        return base_entry

    job_kind = "fix_pictures" if CHIPS[chip]["stage"] == "pictures" else "fix_prompt"
    inputs = {
        "reel": reel["name"],
        "artefact": artefact_id,
        "clip": clip["id"],
        "chip": chip,
        "stage_hint": CHIPS[chip]["stage"],
        "words": str(words or ""),
    }

    try:
        raw_res = runner.run_job(job_kind, rpath.parent, inputs)
        valid = validate_result(raw_res)
        # Picture/library changes are owner-supervised in v1: go to needs_owner, count no redo
        if "picture_keys" in valid["changes"]:
            base_entry["result"] = valid
            base_entry["state"] = "needs_owner"
            base_entry["message_hi"] = "तस्वीर बदलने के लिए सतविक की ज़रूरत है"
            base_entry["reason_hi"] = "तस्वीर बदलने के लिए सतविक की ज़रूरत है"
        else:
            base_entry["result"] = valid
            base_entry["cost_hi"] = format_cost_hi(valid["cost"], cfg)
            base_entry["state"] = "proposed"
    except Exception:
        base_entry["result"] = None
        base_entry["state"] = "needs_owner"
        base_entry["reason_hi"] = "यह सतविक से पूछना होगा"

    with locks.STATE_LOCK:
        props = _load_proposals(proposals_path)
        props.append(base_entry)
        _save_proposals(props, proposals_path)
    return base_entry


def accept(
    proposal_id: str,
    *,
    reels_dir: str | Path,
    state_dir: str | Path = DEFAULT_STATE_DIR,
) -> dict[str, Any]:
    """Accept a proposed change: apply prompt bump or light_aim without queuing any job."""
    sdir = Path(state_dir)
    proposals_path = sdir / "proposals.json"

    with locks.STATE_LOCK:
        props = _load_proposals(proposals_path)
        prop = next((p for p in props if p.get("id") == proposal_id), None)
        if prop is None:
            raise KeyError(f"Unknown proposal: {proposal_id!r}")
        if prop.get("state") != "proposed":
            raise ValueError(f"Proposal {proposal_id!r} is not in 'proposed' state")

        reel_path = Path(reels_dir) / prop["reel"] / "reel.json"
        reel = reel_mod.load(reel_path)
        cid = prop["clip"]
        clip = next(c for c in reel["clips"] if c["id"] == cid)

        if prop.get("kind") == "crop":
            clip["crop"] = prop["crop"]
            clip["needs_crop"] = False
            reel_mod.save(reel, reel_path)
            prop["state"] = "accepted"
            _save_proposals(props, proposals_path)
            return dict(prop)

        res = prop["result"]
        changes = res["changes"]

        if "picture_keys" in changes:
            prop["state"] = "needs_owner"
            prop["message_hi"] = "तस्वीर बदलने के लिए सतविक की ज़रूरत है"
            prop["reason_hi"] = "तस्वीर बदलने के लिए सतविक की ज़रूरत है"
            _save_proposals(props, proposals_path)
            return dict(prop)

        if "prompt_text" in changes:
            prompt_aid = f"prompt_{cid}"
            new_ver = reel_mod.bump(reel, prompt_aid)
            new_prompt_file = (reel_path.parent / f"prompt_{cid}_v{new_ver}.md").resolve()
            new_prompt_file.write_text(
                f"```\n{changes['prompt_text'].strip()}\n```\n",
                encoding="utf-8",
            )
            reel["artefacts"][prompt_aid]["path"] = str(new_prompt_file)
            clip["prompt_file"] = str(new_prompt_file)
            clip["prompt_block"] = 0
            clip["versions"]["prompt"] = new_ver
            redo_stage = prop.get("redo_stage", "draft")
            redos = clip.setdefault("redos", {"draft": 0, "finish": 0})
            redos[redo_stage] = int(redos.get(redo_stage, 0)) + 1
            reel_mod.save(reel, reel_path)

        elif "light_aim" in changes:
            clip["light_aim"] = final_reel.clamp_light_aim(changes["light_aim"])
            reel_mod.save(reel, reel_path)

        prop["state"] = "accepted"
        _save_proposals(props, proposals_path)
        return dict(prop)


def reject(
    proposal_id: str,
    *,
    reels_dir: str | Path,
    state_dir: str | Path = DEFAULT_STATE_DIR,
) -> dict[str, Any]:
    """Reject a proposal. For crop proposals, 2 rejections escalate to needs_owner."""
    sdir = Path(state_dir)
    proposals_path = sdir / "proposals.json"

    with locks.STATE_LOCK:
        props = _load_proposals(proposals_path)
        prop = next((p for p in props if p.get("id") == proposal_id), None)
        if prop is None:
            raise KeyError(f"Unknown proposal: {proposal_id!r}")

        if prop.get("kind") == "crop":
            reel_path = Path(reels_dir) / prop["reel"] / "reel.json"
            reel = reel_mod.load(reel_path)
            clip = next(c for c in reel["clips"] if c["id"] == prop["clip"])
            rejs = int(clip.get("crop_rejections", 0)) + 1
            clip["crop_rejections"] = rejs
            reel_mod.save(reel, reel_path)
            if rejs >= 2:
                prop["state"] = "needs_owner"
                prop["reason_hi"] = "यह सतविक से पूछना होगा"
            else:
                prop["state"] = "rejected"
        else:
            prop["state"] = "rejected"

        _save_proposals(props, proposals_path)
        return dict(prop)


def crop_preview_dir(outputs_dir: str | Path, reel_name: str, clip_id: str) -> Path:
    return Path(outputs_dir) / reel_name / "crop_previews" / clip_id


def make_crop_previews(
    video_path: Path,
    crop: dict[str, Any],
    out_dir: Path,
) -> list[str]:
    """Render 3 preview JPEGs (frames a, middle, b-1; cropped + scaled 360x640)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    a = int(crop["a"])
    b = int(crop["b"])
    mid = (a + b) // 2
    last = max(a, b - 1)
    frames = [a, mid, last]
    crop_f = final_reel._crop_filter(crop)
    created: list[str] = []

    for i, fnum in enumerate(frames):
        jpg = out_dir / f"preview_{i}.jpg"
        vf = (
            f"select='eq(n\\,{fnum})',{crop_f},"
            "scale=360:640:flags=lanczos,setsar=1"
        )
        subprocess.run(
            [
                "ffmpeg",
                "-hide_banner",
                "-loglevel",
                "error",
                "-y",
                "-i",
                str(video_path),
                "-vf",
                vf,
                "-frames:v",
                "1",
                "-q:v",
                "3",
                str(jpg),
            ],
            check=True,
        )
        created.append(str(jpg))
    return created


def propose_crop(
    reel_path: str | Path,
    clip_id: str,
    runner: ChangeRunner,
    *,
    outputs_dir: str | Path,
    state_dir: str | Path = DEFAULT_STATE_DIR,
) -> dict[str, Any]:
    """Run crop_propose via runner and generate 3 cropped preview JPEGs."""
    rpath = Path(reel_path)
    sdir = Path(state_dir)
    proposals_path = sdir / "proposals.json"

    with locks.STATE_LOCK:
        reel = reel_mod.load(rpath)
        clip = next((c for c in reel["clips"] if c["id"] == clip_id), None)
        if clip is None:
            raise KeyError(f"Unknown clip: {clip_id!r}")
        rejs = int(clip.get("crop_rejections", 0))
        art_draft = reel["artefacts"].get(f"draft_{clip_id}", {})
        art_2k = reel["artefacts"].get(f"2k_{clip_id}", {})
        video_raw = art_draft.get("path") or art_2k.get("path")

    proposal_id = f"crop_{uuid.uuid4().hex[:8]}"
    entry: dict[str, Any] = {
        "id": proposal_id,
        "kind": "crop",
        "reel": reel["name"],
        "artefact": f"draft_{clip_id}",
        "clip": clip_id,
        "crop": None,
        "previews": [],
        "state": "needs_owner",
        "created": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }

    if rejs >= 2:
        entry["reason_hi"] = "यह सतविक से पूछना होगा"
        with locks.STATE_LOCK:
            props = _load_proposals(proposals_path)
            props.append(entry)
            _save_proposals(props, proposals_path)
        return entry

    try:
        raw_crop = runner.run_job(
            "crop_propose",
            rpath.parent,
            {"reel": reel["name"], "clip": clip_id},
        )
        crop_box = validate_crop_box(raw_crop)
        previews: list[str] = []
        if video_raw and Path(video_raw).is_file():
            pdir = crop_preview_dir(outputs_dir, reel["name"], clip_id)
            previews = make_crop_previews(Path(video_raw), crop_box, pdir)
        entry["crop"] = crop_box
        entry["previews"] = previews
        entry["state"] = "proposed"
    except Exception:
        entry["state"] = "needs_owner"
        entry["reason_hi"] = "यह सतविक से पूछना होगा"

    with locks.STATE_LOCK:
        props = _load_proposals(proposals_path)
        props.append(entry)
        _save_proposals(props, proposals_path)
    return entry


def verify_owner_pin_and_grant(
    reel_path: str | Path,
    clip_id: str,
    stage: str,
    pin: str,
    *,
    state_dir: str | Path = DEFAULT_STATE_DIR,
    config_path: str | Path = ledger_mod.CONFIG_PATH,
    now_fn: Callable[[], float] = time.time,
) -> tuple[int, dict[str, Any]]:
    """Verify owner PIN with 5-wrong/10-min lockout and grant exactly one extra redo."""
    if stage not in ("draft", "finish"):
        return 400, {"ok": False, "reason_hi": "जानकारी सही नहीं है।"}

    cfg = ledger_mod.load_config(config_path)
    expected_sha = str(cfg.get("owner_pin_sha256") or "").strip().lower()
    if not expected_sha:
        return 403, {"ok": False, "reason_hi": "यह सतविक से पूछना होगा"}

    lock_path = Path(state_dir) / "pin_lock.json"
    now = now_fn()

    with locks.STATE_LOCK:
        if lock_path.is_file():
            try:
                pin_state = json.loads(lock_path.read_text(encoding="utf-8"))
            except Exception:
                pin_state = {"fails": [], "locked_until": 0.0}
        else:
            pin_state = {"fails": [], "locked_until": 0.0}

        locked_until = float(pin_state.get("locked_until", 0.0))
        if now < locked_until:
            return 429, {
                "ok": False,
                "locked": True,
                "reason_hi": "बहुत बार गलत PIN डाला गया। कृपया 10 मिनट बाद कोशिश करें।",
            }

        got_sha = hashlib.sha256(str(pin).encode("utf-8")).hexdigest().lower()
        if not hmac.compare_digest(got_sha, expected_sha):
            fails = [t for t in pin_state.get("fails", []) if now - float(t) < PIN_WINDOW_S]
            fails.append(now)
            pin_state["fails"] = fails
            if len(fails) >= PIN_MAX_WRONG:
                pin_state["locked_until"] = now + PIN_LOCK_S
                _atomic_write_json(pin_state, lock_path)
                return 429, {
                    "ok": False,
                    "locked": True,
                    "reason_hi": "बहुत बार गलत PIN डाला गया। 10 मिनट के लिए बंद।",
                }
            _atomic_write_json(pin_state, lock_path)
            return 403, {"ok": False, "locked": False, "reason_hi": "PIN गलत है।"}

        pin_state["fails"] = []
        pin_state["locked_until"] = 0.0
        _atomic_write_json(pin_state, lock_path)

        rpath = Path(reel_path)
        reel = reel_mod.load(rpath)
        clip = next((c for c in reel["clips"] if c["id"] == clip_id), None)
        if clip is None:
            return 404, {"ok": False, "reason_hi": "हिस्सा नहीं मिला।"}

        overrides = clip.setdefault("owner_override", {"draft": 0, "finish": 0})
        overrides[stage] = int(overrides.get(stage, 0)) + 1
        reel_mod.save(reel, rpath)
        return 200, {"ok": True, "granted": overrides[stage]}
