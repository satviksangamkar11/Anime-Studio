"""Step S1 tests: reel schema, versioning/staleness, and build_reel parity."""
from __future__ import annotations

import copy
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "director" / "colab_batches" / "narasimha_v1"))
sys.path.insert(0, str(REPO_ROOT / "director" / "colab_batches" / "lost_child_v14"))

from easy_studio import build_reel, reel as reel_mod

LOST_CHILD_REEL = REPO_ROOT / "easy_studio" / "reels" / "lost_child_v29" / "reel.json"


def test_schema_accepts_lost_child_reel():
    data = reel_mod.load(LOST_CHILD_REEL)
    assert data["name"] == "lost_child_v29"
    assert [c["id"] for c in data["clips"]] == ["A", "B", "C"]


def test_schema_rejects_bad_frames():
    data = reel_mod.load(LOST_CHILD_REEL)
    bad = copy.deepcopy(data)
    bad["clips"][0]["render_frames"] = 100  # not 17n+5
    with pytest.raises(reel_mod.ReelValidationError, match="17n\\+5"):
        reel_mod.validate(bad)


def test_schema_rejects_subject_index_out_of_range():
    data = reel_mod.load(LOST_CHILD_REEL)
    bad_high = copy.deepcopy(data)
    bad_high["clips"][0]["subject_pictures"].append(len(bad_high["clips"][0]["pictures"]) + 1)
    with pytest.raises(reel_mod.ReelValidationError, match="out of range"):
        reel_mod.validate(bad_high)

    bad_zero = copy.deepcopy(data)
    bad_zero["clips"][0]["subject_pictures"][0] = 0
    with pytest.raises(reel_mod.ReelValidationError):
        reel_mod.validate(bad_zero)


def test_schema_rejects_crop_fraction_gt_one():
    data = reel_mod.load(LOST_CHILD_REEL)
    bad = copy.deepcopy(data)
    bad["clips"][0]["crop"] = {"w": 1.2, "h": 0.5, "x": 0.0, "y": 0.0, "pan": 0.0}
    with pytest.raises(reel_mod.ReelValidationError):
        reel_mod.validate(bad)


def test_save_atomic_roundtrip(tmp_path: Path):
    data = reel_mod.load(LOST_CHILD_REEL)
    out = tmp_path / "reel.json"
    reel_mod.save(data, out)
    assert reel_mod.load(out) == data


def test_bump_marks_downstream_stale_and_approve_refuses_stale():
    data = reel_mod.load(LOST_CHILD_REEL)

    new_ver = reel_mod.bump(data, "previs_A")
    assert new_ver == 17
    assert data["artefacts"]["previs_A"]["version"] == 17
    assert data["artefacts"]["previs_A"]["stale"] is False
    assert data["artefacts"]["previs_A"]["approved"] is None

    # Direct and transitive downstream of previs_A: prompt_A -> draft_A -> 2k_A
    for aid in ("prompt_A", "draft_A", "2k_A"):
        assert data["artefacts"][aid]["stale"] is True
        assert data["artefacts"][aid]["approved"] is None

    # Unrelated artefacts remain untouched
    assert data["artefacts"]["previs_C"]["stale"] is False
    assert data["artefacts"]["previs_C"]["approved"] == "2026-12-01"

    # Approving a stale artefact must fail
    with pytest.raises(ValueError, match="stale"):
        reel_mod.approve(data, "draft_A")

    # Approving a non-stale artefact succeeds
    approved_date = reel_mod.approve(data, "previs_A", date="2026-12-03")
    assert approved_date == "2026-12-03"
    assert data["artefacts"]["previs_A"]["approved"] == "2026-12-03"


def test_build_reel_rows_match_build_lost_child(monkeypatch: pytest.MonkeyPatch):
    import build_lost_child as blc
    import build_run_a as ra

    monkeypatch.setattr(build_reel, "check_refvideo", lambda path, n: None)
    monkeypatch.setattr(blc, "check_refvideo", lambda path, n: None)

    data = reel_mod.load(LOST_CHILD_REEL)
    ps = blc.prompts()

    draft_rows = build_reel.rows(data, ra.ROOT, stage="draft", clip_ids=["A", "B", "C"])
    expected_draft = [blc.row("A", ps["A"]), blc.row("B", ps["B"]), blc.row("C", ps["C"])]
    assert draft_rows == expected_draft
    assert [r["id"] for r in draft_rows] == [
        "SHOT-01-D20261201",
        "SHOT-02-D20261201",
        "SHOT-03-D20261201",
    ]

    finish_rows = build_reel.rows(data, ra.ROOT, stage="finish", clip_ids=["A", "B", "C"])
    expected_finish = [blc.finish("A", ps["A"]), blc.finish("B", ps["B"]), blc.finish("C", ps["C"])]
    assert finish_rows == expected_finish
    assert [r["id"] for r in finish_rows] == ["SHOT-01", "SHOT-02", "SHOT-03"]


def test_build_reel_cli_usage_smoke():
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "easy_studio" / "build_reel.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 2
    assert "Usage:" in proc.stderr
