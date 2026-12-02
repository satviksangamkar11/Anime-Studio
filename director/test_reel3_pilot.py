"""Tests for build_reel3_pilot (row from the FIXED manifest) and reel3_preflight (checks). Offline: ffprobe and local files only."""
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_reel3_pilot as bp  # noqa: E402
import reel3_preflight as pf  # noqa: E402


@pytest.fixture
def unit016a():
    return json.loads(bp.MANIFEST.read_text(encoding="utf-8"))["units"][[u["unit_id"] for u in json.loads(
        bp.MANIFEST.read_text(encoding="utf-8"))["units"]].index("016A")]


def test_row_is_sing8_ref2va_from_manifest(tmp_path, unit016a):
    row = bp.build_row("016A", unit016a, tmp_path)
    assert row["id"] == "SHOT-016A" and row["mode"] == "ref2va" and row["route"] == "sing8"
    assert row["aspect"] == "9:16" and row["resolution"] == "768x1344"
    assert row["render_frames"] == 124 and row["seed"] == 1191
    assert row["refvideo"] == "refvideo/016A.mp4" and (tmp_path / row["refvideo"]).is_file()
    assert row["refs"] == [f"refs/{n}" for n in unit016a["images"]]          # manifest order
    assert all((tmp_path / r).is_file() for r in row["refs"])
    assert re.fullmatch(r"<Subject 1> is .+? in <Picture 1>\.?", row["subjects"][0])
    assert "\n" not in row["prompt_override"] and "\r" not in row["prompt_override"]


def test_unit_id_is_a_parameter(tmp_path, unit016a):
    row = bp.build_row("016A", unit016a, tmp_path, seed=7)
    assert row["seed"] == 7


def test_prompt_check_flags_newline_and_passes_closed_prompt():
    closed = bp.FIXED / "prompts" / "016A.txt"
    assert pf.check_prompt(closed) == []
    bad = Path(bp.FIXED / "prompts" / "016A.txt")
    tmp = HERE / "_tmp_prompt_test.txt"
    try:
        tmp.write_bytes(b"Video 1 Picture 1 Sound effects only: x\n")
        assert any("CR or LF" in f for f in pf.check_prompt(tmp))
    finally:
        tmp.unlink(missing_ok=True)
    assert bad.is_file()


def test_settings_check_flags_audio_shift(unit016a):
    m = json.loads(bp.MANIFEST.read_text(encoding="utf-8"))
    m["settings"]["audio_shift"] = 5   # injected: the FIXED manifest no longer carries it
    assert any("audio_shift" in f for f in pf.check_settings(m, unit016a))
    m["settings"].pop("audio_shift")
    assert pf.check_settings(m, unit016a) == []


def test_missing_look_plate_is_a_hard_error(tmp_path):
    u = {"unit_id": "003", "look_plate": "look_plates/LOOK_PLATE_003__final.png", "images": [], "reference_video": "nope.mp4"}
    assert any("look_plate" in f and "missing" in f for f in pf.check_files(u, tmp_path))


def test_frames_check_rejects_off_grid_and_mismatch(unit016a):
    v2 = {"render_frames": unit016a["render_frames"], "kept_frames": unit016a["kept_frames"]}
    clip_ok = {"frames": 124, "wh": (768, 1344), "fps": "24/1"}
    assert pf.check_frames(unit016a, v2, clip_ok) == []
    assert any("ffprobe" in f for f in pf.check_frames(unit016a, v2, dict(clip_ok, frames=120)))
    off = dict(unit016a, render_frames=120)
    assert any("grid" in f for f in pf.check_frames(off, dict(v2, render_frames=120), dict(clip_ok, frames=120)))


def _unit(uid):
    m = json.loads(bp.MANIFEST.read_text(encoding="utf-8"))
    return next(u for u in m["units"] if u["unit_id"] == uid)


def test_shift_pictures_moves_every_number():
    assert bp.shift_pictures("<Picture 1> and <Picture 12>") == "<Picture 2> and <Picture 13>"


def test_plate_row_is_start_frame_with_shifted_pictures(tmp_path):
    u = _unit("006A")
    row = bp.build_row("006A", u, tmp_path)
    assert row["image_prompt_type"] == "S" and row["start"] == "refs/LOOK_PLATE_006A__final.png"
    assert (tmp_path / row["start"]).is_file() and len(row["refs"]) == len(u["images"]) == 3
    text = row["prompt_override"]
    assert text.startswith(bp.START_LINE)
    assert "<Picture 0>" not in text
    assert max(int(n) for n in re.findall(r"<Picture (\d+)>", text)) == len(row["refs"]) + 1   # start + refs
    assert "from <Picture 2>" in text and "from <Picture 4>" in text                             # Brahma and Daksha moved +1
    assert row["subjects"][0].endswith("in <Picture 1>")                                        # subjects keep refs numbering


def test_016c_start_end_pictures_not_shifted(tmp_path):
    u = _unit("016C")
    row = bp.build_row("016C", u, tmp_path, seed=1231)
    assert row["image_prompt_type"] == "SE" and "start" in row and "end" in row
    assert len(row["refs"]) == 2                                                  # master + sheet
    text = row["prompt_override"]
    assert not text.startswith(bp.START_LINE)
    assert max(int(n) for n in re.findall(r"<Picture (\d+)>", text)) == len(row["refs"]) + 2


def test_missing_plate_is_a_hard_error(tmp_path):
    u = dict(_unit("006A"), look_plate="look_plates/NOPE_006A.png")
    with pytest.raises(ValueError, match="look_plate"):
        bp.build_row("006A", u, tmp_path)


def test_full_plan_order_count_and_seeds(tmp_path):
    rows, meta = bp.full_plan(tmp_path)
    ids = [r["id"] for r in rows]
    assert len(rows) == len(meta) == 22                       # one take (first seed) per manifest unit
    assert len(set(ids)) == len(ids)
    assert ids[:3] == ["SHOT-013", "SHOT-006A", "SHOT-016C"]
    assert [r["seed"] for r in rows][:3] == [1151, 1051, 1231]
    assert {m["unit"] for m in meta} == {u["unit_id"] for u in json.loads(bp.MANIFEST.read_text(encoding="utf-8"))["units"]}
    assert all(m["mode"] == ("AS" if m["unit"] in ("011", "013", "014", "015A", "016A") else "none") for m in meta)


def test_full_c_plan_order_seeds_and_ids_unique(tmp_path):
    """Batch reel3_full_c: SHOT-013B (013 take 2, seed 1152, AS) first, then the eight units; no id clashes with batch a."""
    m = json.loads(bp.MANIFEST.read_text(encoding="utf-8"))
    by = {u["unit_id"]: u for u in m["units"]}
    rows = [bp.plan_unit("013", by["013"], tmp_path, seed=1152, take="B", mode="AS", row_id="SHOT-013B")[1]]
    rows += [bp.plan_unit(u, by[u], tmp_path)[1] for u in bp.FULL_C_UNITS]
    ids = [r["id"] for r in rows]
    assert ids == ["SHOT-013B", "SHOT-002", "SHOT-003", "SHOT-004", "SHOT-005", "SHOT-006B", "SHOT-007", "SHOT-008A", "SHOT-008B"]
    assert len(set(ids)) == len(ids)
    assert not set(ids) & {"SHOT-013", "SHOT-006A", "SHOT-016C", "SHOT-001"}
    assert [r["seed"] for r in rows][:1] == [1152]
    assert rows[0]["mode"] == "AS" and "Only <Subject 1>'s central face moves its lips" in rows[0]["raw"]


def _embedded_size(path):
    """(w, h) of the picture as the builder embeds it (jpeg_b64 scales a refs/ picture to the render height)."""
    import base64
    import io
    from PIL import Image
    import build_h3_batch as bh
    return Image.open(io.BytesIO(base64.b64decode(bh.jpeg_b64(path)))).size


def test_crop_render_box_is_exact_centre_crop():
    assert bp.crop_render_box(1536, 2752) == (0, 32, 1536, 2720)   # 1536 x 2688 (trim 32 px top and bottom)
    assert bp.crop_render_box(768, 1376) == (0, 16, 768, 1360)     # 768 x 1344


def test_start_end_frames_in_built_rows_are_render_aspect(tmp_path):
    """Plate start frame (006A) and 016C start/end: the pack copy is within 0.1% of 768:1344 and the embedded picture is 768x1344."""
    rows = [bp.build_row("006A", _unit("006A"), tmp_path), bp.build_row("016C", _unit("016C"), tmp_path, seed=1231)]
    for row in rows:
        for key in ("start", "end"):
            if key not in row:
                continue
            path = tmp_path / row[key]
            assert bp.is_render_aspect(path, tol=0.001), f"{row['id']} {key} {path.name} not 768:1344"
            assert _embedded_size(path) == (768, 1344), f"{row['id']} {key} embedded {_embedded_size(path)}"


def test_every_full_row_frame_is_render_aspect(tmp_path):
    """Gate for the rebuilds: every start/end picture of every reel3_full row (all 22 units) is 768:1344, pack copy and embedded."""
    rows, _ = bp.full_plan(tmp_path)
    checked = 0
    for row in rows:
        for key in ("start", "end"):
            if key in row:
                path = tmp_path / row[key]
                assert bp.is_render_aspect(path, tol=0.001), f"{row['id']} {key} not 768:1344"
                assert _embedded_size(path) == (768, 1344), f"{row['id']} {key} embedded {_embedded_size(path)}"
                checked += 1
    assert checked == 14                                           # 12 look plates + 016C start and end


def test_silence_line_goes_once_before_non_diegetic_music():
    raw = (bp.FIXED / "prompts" / "006A.txt").read_text(encoding="utf-8")
    text = bp.silence_line(raw)
    assert text.count(bp.SILENT_LINE) == 1 and "\n" not in text
    assert text.index(bp.SILENT_LINE) < text.index(" non_diegetic_music:")
    assert bp.silence_line(text) == text                         # idempotent
    assert len(text) <= bp.MAX_CHARS
    assert pf.check_prompt_text(text, need_sfx=True) == []       # C4 still passes


def test_final_plan_is_21_rows_silent_only_on_mode_none(tmp_path):
    rows, meta = bp.final_plan(tmp_path)
    ids = [r["id"] for r in rows]
    assert len(rows) == 21 and len(set(ids)) == 21
    assert ids[:3] == ["SHOT-013B", "SHOT-006R", "SHOT-016R"]
    assert rows[0]["seed"] == 1152 and rows[0]["audio_mode"] == "AS" and "audio_guide" in rows[0]
    assert rows[1]["seed"] == 1052 and rows[2]["seed"] == 1231
    for r, m in zip(rows, meta):
        has = bp.SILENT_LINE in r["prompt_override"]
        assert has == (r["audio_mode"] == "none") == m["silent"]
    assert "SHOT-001" not in ids and not any(i.startswith("SHOT-013A") for i in ids)
    assert "016C" in [m["unit"] for m in meta] and "SHOT-016C" not in ids


def test_redo_rows_carry_era_line_once_before_soundscape(tmp_path):
    """2026-11-16 repair: every REDO row (silent and AS alike) has the era sentence exactly once, before overall_soundscape, one line, <= 7000 chars."""
    rows, meta = bp.redo_plan(tmp_path)
    assert len(rows) == 12
    for r, m in zip(rows, meta):
        text = r["prompt_override"]
        assert text.count(bp.ERA_LINE) == 1, r["id"]
        assert text.index(bp.ERA_LINE) < text.index(" overall_soundscape:"), r["id"]
        assert "\n" not in text and len(text) <= bp.MAX_CHARS, r["id"]
        assert bp.ERA_LINE in m["raw"] and m["raw"].count(bp.ERA_LINE) == 1, r["id"]
        assert bp.era_line(text) == text                          # idempotent
        if r["audio_mode"] == "AS":
            assert bp.check_audio_prompt(text) == [], r["id"]     # the soundscape rule still passes


def test_redo_plan_is_12_rows_in_owner_order(tmp_path):
    """Batch reel3_redo_run (2026-11-16 owner order, 016C dropped): ids, seeds, AS rows, silent line on mode-none rows only."""
    rows, meta = bp.redo_plan(tmp_path)
    ids = [r["id"] for r in rows]
    assert ids == ["SHOT-015A", "SHOT-011", "SHOT-010", "SHOT-002S", "SHOT-006S", "SHOT-005S", "SHOT-012A", "SHOT-012B",
                   "SHOT-014", "SHOT-015B", "SHOT-016A", "SHOT-016B"]
    assert len(set(ids)) == 12
    assert [r["seed"] for r in rows] == [1171, 1121, 1111, 1012, 1062, 1043, 1131, 1141, 1161, 1181, 1191, 1201]
    assert [r["audio_mode"] for r in rows] == ["AS", "AS", "none", "none", "none", "none", "none", "none", "AS", "none", "AS", "none"]
    assert not any(i in ids for i in ("SHOT-016S", "SHOT-016C"))
    for r, m in zip(rows, meta):
        assert (bp.SILENT_LINE in r["prompt_override"]) == (r["audio_mode"] == "none") == m["silent"]
        if r["audio_mode"] == "AS":
            assert "audio_guide" in r
    # plate rows: 006B, 005, 010, 011, 015A, 012A are START-frame plates (Picture shift), 002 has no plate
    starts = {r["id"]: r.get("start") for r in rows}
    assert starts["SHOT-006S"] == "refs/LOOK_PLATE_006B__final.png"
    assert starts["SHOT-011"] == "refs/LOOK_PLATE_011__final.png" and starts["SHOT-015A"] == "refs/LOOK_PLATE_015A__final.png"
    assert "start" not in next(r for r in rows if r["id"] == "SHOT-002S")
    # the new Shiva sheets are the ones in the pack (002 and 016B use them)
    for sid in ("SHOT-002S", "SHOT-016B"):
        names = [Path(p).name for p in next(r for r in rows if r["id"] == sid)["refs"]]
        assert any("SHIVA" in n for n in names)
