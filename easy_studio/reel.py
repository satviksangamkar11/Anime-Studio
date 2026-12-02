"""Reel schema validation, atomic persistence, versioning, staleness, and approvals."""
from __future__ import annotations

import datetime
import json
import os
import tempfile
from pathlib import Path
from typing import Any

import jsonschema

SCHEMA_PATH = Path(__file__).resolve().parent / "reel_schema.json"
_SCHEMA_CACHE: dict[str, Any] | None = None


class ReelValidationError(ValueError):
    """Raised when a reel dict fails schema or semantic validation."""


def _get_schema() -> dict[str, Any]:
    global _SCHEMA_CACHE
    if _SCHEMA_CACHE is None:
        _SCHEMA_CACHE = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    return _SCHEMA_CACHE


def validate(reel: dict[str, Any]) -> dict[str, Any]:
    """Validate a reel dict against reel_schema.json and semantic invariants."""
    schema = _get_schema()
    try:
        jsonschema.validate(instance=reel, schema=schema)
    except jsonschema.ValidationError as exc:
        raise ReelValidationError(str(exc)) from exc

    char_keys = {c["key"] for c in reel["characters"]}
    if len(char_keys) != len(reel["characters"]):
        raise ReelValidationError("Duplicate character key in reel['characters']")

    seen_clips: set[str] = set()
    for clip in reel["clips"]:
        cid = clip["id"]
        if cid in seen_clips:
            raise ReelValidationError(f"Duplicate clip id: {cid}")
        seen_clips.add(cid)

        n = clip["render_frames"]
        if n < 5 or (n - 5) % 17 != 0:
            raise ReelValidationError(
                f"Clip {cid}: render_frames={n} is not on the 17n+5 grid"
            )

        pics = clip["pictures"]
        for key in pics:
            if key not in char_keys:
                raise ReelValidationError(
                    f"Clip {cid}: picture key {key!r} not found in characters"
                )

        max_pic = len(pics)
        for idx in clip["subject_pictures"]:
            if idx < 1 or idx > max_pic:
                raise ReelValidationError(
                    f"Clip {cid}: subject_pictures index {idx} out of range 1..{max_pic}"
                )

        crop = clip["crop"]
        if crop is not None:
            for field in ("w", "h", "x", "y", "pan"):
                val = crop[field]
                if not (0.0 <= val <= 1.0):
                    raise ReelValidationError(
                        f"Clip {cid}: crop.{field}={val} must be in [0, 1]"
                    )

    artefacts = reel["artefacts"]
    for aid, art in artefacts.items():
        for dep in art["made_from"]:
            if dep not in artefacts:
                raise ReelValidationError(
                    f"Artefact {aid!r} references unknown made_from artefact {dep!r}"
                )

    return reel


def load(path: str | Path) -> dict[str, Any]:
    """Load a reel.json file from disk and validate it."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return validate(data)


def save(reel: dict[str, Any], path: str | Path) -> Path:
    """Validate and atomically write reel.json (temp file + os.replace)."""
    validate(reel)
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(reel, indent=2, ensure_ascii=False) + "\n"

    fd, tmp_name = tempfile.mkstemp(
        dir=str(target.parent), prefix=f".{target.name}.", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_name, target)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise
    return target


def bump(reel: dict[str, Any], artefact_id: str) -> int:
    """Increment artefact version and mark all transitive downstream artefacts stale."""
    artefacts = reel["artefacts"]
    if artefact_id not in artefacts:
        raise KeyError(f"Unknown artefact: {artefact_id!r}")

    art = artefacts[artefact_id]
    art["version"] += 1
    art["approved"] = None
    art["stale"] = False

    # Build reverse dependency graph: parent -> direct children
    children: dict[str, list[str]] = {aid: [] for aid in artefacts}
    for aid, entry in artefacts.items():
        for parent in entry["made_from"]:
            if parent in children:
                children[parent].append(aid)

    # BFS for all transitive downstream artefacts
    stack = list(children[artefact_id])
    visited: set[str] = set()
    while stack:
        curr = stack.pop()
        if curr in visited or curr == artefact_id:
            continue
        visited.add(curr)
        artefacts[curr]["stale"] = True
        artefacts[curr]["approved"] = None
        stack.extend(children[curr])

    return art["version"]


def approve(reel: dict[str, Any], artefact_id: str, date: str | None = None) -> str:
    """Approve an artefact. Refuses if the artefact is stale."""
    artefacts = reel["artefacts"]
    if artefact_id not in artefacts:
        raise KeyError(f"Unknown artefact: {artefact_id!r}")

    art = artefacts[artefact_id]
    if art["stale"]:
        raise ValueError(f"Cannot approve stale artefact {artefact_id!r}")

    approved_date = date or datetime.date.today().isoformat()
    art["approved"] = approved_date
    return approved_date
