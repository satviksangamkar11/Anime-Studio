"""Build Colab batch rows from a reel.json, reproducing build_lost_child.py exactly.

Usage:
    python easy_studio/build_reel.py <reel.json> draft|finish [clip ids...]
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "director" / "colab_batches" / "narasimha_v1"))

from easy_studio import reel as reel_mod


def check_refvideo(path: Path, render_frames: int) -> None:
    """H3 needs 17n+5 reference frames (WanGP pipeline.py:730); require exact render length."""
    n = int(
        subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v",
                "-count_frames",
                "-show_entries",
                "stream=nb_read_frames",
                "-of",
                "csv=p=0",
                str(path),
            ],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    )
    assert n == render_frames and (n - 5) % 17 == 0, (
        f"{path.name}: {n} frames, need {render_frames} on the 17n+5 grid"
    )


def _read_prompt_block(prompt_path: Path, block_index: int) -> str:
    text = prompt_path.read_text(encoding="utf-8")
    blocks = re.findall(r"```\n(.*?)```", text, re.S)
    assert 0 <= block_index < len(blocks), (
        f"{prompt_path}: prompt_block {block_index} out of range (found {len(blocks)} blocks)"
    )
    return blocks[block_index]


def rows(
    reel: dict[str, Any],
    root: str | Path,
    stage: str = "draft",
    clip_ids: Iterable[str] | None = None,
) -> list[dict[str, Any]]:
    """Build the exact row dicts expected by build_run_a.build()."""
    if stage not in ("draft", "finish"):
        raise ValueError(f"Invalid stage {stage!r}; expected 'draft' or 'finish'")

    reel_mod.validate(reel)
    root_path = Path(root)
    char_pics = {c["key"]: c["picture"] for c in reel["characters"]}
    clips_by_id = {c["id"]: c for c in reel["clips"]}
    clip_order = [c["id"] for c in reel["clips"]]

    selected_ids = list(clip_ids) if clip_ids is not None else clip_order
    seed = reel["seed"]

    prompt_cache: dict[Path, list[str]] = {}
    result: list[dict[str, Any]] = []

    for cid in selected_ids:
        if cid not in clips_by_id:
            raise KeyError(f"Clip {cid!r} not found in reel {reel['name']!r}")
        clip = clips_by_id[cid]
        n = clip["render_frames"]
        order = clip["pictures"]
        subj = clip["subject_pictures"]
        previs_rel = clip["previs"]

        pf = Path(clip["prompt_file"])
        prompt_path = pf if pf.is_absolute() else (root_path / pf)

        if prompt_path not in prompt_cache:
            text = prompt_path.read_text(encoding="utf-8")
            prompt_cache[prompt_path] = re.findall(r"```\n(.*?)```", text, re.S)
        blocks = prompt_cache[prompt_path]
        block_idx = clip["prompt_block"]
        assert 0 <= block_idx < len(blocks), (
            f"clip {cid}: prompt_block {block_idx} out of range in {clip['prompt_file']}"
        )
        prompt_text = blocks[block_idx]

        for p in order:
            rel_pic = char_pics[p]
            assert (root_path / rel_pic).is_file(), f"clip {cid}: missing picture {rel_pic}"

        for i, pic in enumerate(subj, 1):
            assert re.search(rf"<Subject {i}> is [^\n]*<Picture {pic}>", prompt_text), (
                f"clip {cid}: Subject {i} is not tied to Picture {pic} in {clip['prompt_file']}"
            )

        check_refvideo(root_path / previs_rel, n)

        shot_num = 1 + clip_order.index(cid)
        shot_id = f"SHOT-{shot_num:02d}-D{seed}" if stage == "draft" else f"SHOT-{shot_num:02d}"

        result.append(
            {
                "id": shot_id,
                "mode": "ref2va",
                "route": "ic8",
                "stage": stage,
                "aspect": "9:16",
                "render_frames": n,
                "seed": seed,
                "refs": [char_pics[p] for p in order],
                "refvideo": previs_rel,
                "prompt_override": prompt_text,
                "subjects": [
                    f"<Subject {i}> is clip {cid} subject {i} in <Picture {pic}>"
                    for i, pic in enumerate(subj, 1)
                ],
            }
        )

    return result


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) < 2 or args[1] not in ("draft", "finish"):
        print(
            "Usage: python easy_studio/build_reel.py <reel.json> draft|finish [clip ids...]",
            file=sys.stderr,
        )
        return 2

    import build_run_a as ra

    reel_path = Path(args[0])
    stage = args[1]
    clip_ids = args[2:] or None

    reel = reel_mod.load(reel_path)
    built_rows = rows(reel, ra.ROOT, stage=stage, clip_ids=clip_ids)

    suffix = "_".join(clip_ids) if clip_ids else "all"
    ra.BATCH = f"{reel['name']}_{suffix}_{stage}"
    ra.build(built_rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
