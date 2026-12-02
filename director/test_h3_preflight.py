import pytest
from PIL import Image

from h3_preflight import assert_batch, check_batch, check_batch_warnings

REFS = ["krishna.png", "rama.png"]
PACK = {"krishna": REFS}


def shot(sid="SHOT-01", **kw):
    base = {"id": sid, "mode": "ref2va", "seconds": 5, "route": "sing8", "refs": list(REFS), "ref_pack": "krishna"}
    base.update(kw)
    return base


@pytest.fixture
def files(tmp_path):
    for name in REFS:
        Image.new("RGB", (8, 8)).save(tmp_path / name)
    Image.new("RGB", (480, 832)).save(tmp_path / "start.png")   # the sing8 default render size
    Image.new("RGB", (100, 100)).save(tmp_path / "bad.png")
    return tmp_path


def test_good_batch_passes(files):
    shots = [shot("SHOT-01", start="start.png"), shot("SHOT-02")]
    assert check_batch(shots, files, PACK) == []
    assert_batch(shots, files, PACK)


# F1 one route family, one resolution per finish and per draft
def test_ic8_family_with_draft_passes():
    shots = [shot("SHOT-01", route="ic8", ref_pack=None), shot("SHOT-02", route="ic8draft", resolution="704x1280", ref_pack=None)]
    assert check_batch(shots) == []


def test_ic8_with_q30_fallback_passes():
    shots = [shot("SHOT-01", route="ic8", ref_pack=None),
             shot("SHOT-02", route="q30draft", resolution="704x1280", fallback=True, ref_pack=None)]
    assert check_batch(shots) == []


def test_ic8_with_q30_not_marked_fallback_refused():
    shots = [shot("SHOT-01", route="ic8", ref_pack=None), shot("SHOT-02", route="q30ic", ref_pack=None)]
    errors = check_batch(shots)
    assert any("fallback" in e and "SHOT-02" in e for e in errors)


def test_sing8_with_q30ic_refused():
    shots = [shot("SHOT-01", route="sing8", ref_pack=None), shot("SHOT-02", route="q30ic", ref_pack=None)]
    assert any("mixed route families" in e for e in check_batch(shots))


def test_pika6_with_ic8_refused():
    shots = [shot("SHOT-01", route="pika6", ref_pack=None), shot("SHOT-02", route="ic8", ref_pack=None)]
    assert any("mixed route families" in e for e in check_batch(shots))


def test_two_finish_resolutions_refused():
    shots = [shot("SHOT-01"), shot("SHOT-02", resolution="544x960")]
    assert any("FINISH shots need one resolution" in e for e in check_batch(shots))


def test_two_draft_resolutions_refused():
    shots = [shot("SHOT-01", route="ic8", ref_pack=None),
             shot("SHOT-02", route="ic8draft", resolution="704x1280", ref_pack=None),
             shot("SHOT-03", route="ic8draft", resolution="768x1344", ref_pack=None)]
    assert any("DRAFT shots need one resolution" in e for e in check_batch(shots))


# F2 frozen reference pack
def test_same_pack_different_refs_refused():
    shots = [shot("SHOT-01"), shot("SHOT-02", refs=["rama.png", "krishna.png"])]
    assert any("differ" in e and "SHOT-02" in e for e in check_batch(shots))


def test_refs_not_equal_to_pack_manifest_refused():
    errors = check_batch([shot("SHOT-01")], packs={"krishna": ["rama.png"]})
    assert any("!= pack" in e for e in errors)


def test_shot_without_pack_not_checked_against_manifest():
    assert check_batch([shot("SHOT-01", ref_pack=None)], packs=PACK) == []


def test_missing_ref_file_refused(files):
    errors = check_batch([shot("SHOT-01", refs=["ghost.png"], ref_pack=None)], files)
    assert any("ghost.png not found" in e for e in errors)


# F3 start and end frame size
def test_wrong_start_frame_size_refused(files):
    errors = check_batch([shot("SHOT-01", start="bad.png")], files)
    assert any("bad.png is 100x100" in e and "480x832" in e for e in errors)


def test_frame_size_not_opened_without_base_dir():
    assert check_batch([shot("SHOT-01", start="bad.png")]) == []


def test_stretched_frame_is_error(files):
    Image.new("RGB", (480, 640)).save(files / "wide.png")   # aspect 0.75 vs 0.577: WanGP would stretch it
    errors = check_batch([shot("SHOT-01", start="wide.png")], files)
    assert any("stretched" in e and "wide.png" in e for e in errors)


def test_same_aspect_other_size_is_warning_not_error(files):
    Image.new("RGB", (941, 1671)).save(files / "ssv1.png")   # SSV v1 frame: aspect within 0.2% of 1440x2560
    s = shot("SHOT-01", route="q30ic", start="ssv1.png", ref_pack=None)
    assert check_batch([s], files) == []
    warnings = check_batch_warnings([s], files)
    assert len(warnings) == 1 and "ssv1.png" in warnings[0] and "1440x2560" in warnings[0]


def test_1536x2730_is_warning_for_1440x2560(files):
    Image.new("RGB", (1536, 2730)).save(files / "ssv2.png")
    s = shot("SHOT-01", route="q30ic", end="ssv2.png", ref_pack=None)
    assert check_batch([s], files) == []
    assert len(check_batch_warnings([s], files)) == 1


def test_warnings_do_not_raise_in_assert_batch(files, capsys):
    Image.new("RGB", (941, 1671)).save(files / "ssv1.png")
    assert_batch([shot("SHOT-01", route="q30ic", start="ssv1.png", ref_pack=None)], files)
    assert "H3 preflight WARN" in capsys.readouterr().out


def test_fl2va_override_with_start_frame_passes(files):
    # FL2VA: <Picture 1> is the start frame by design, no references shift: F4 does not apply
    s = shot("SHOT-01", mode="fl2va", refs=[], ref_pack=None, start="start.png", prompt_override="[Shot 1] text")
    assert check_batch([s], files) == []


# F4 picture-number guard
def test_override_with_start_frame_refused(files):
    errors = check_batch([shot("SHOT-01", start="start.png", prompt_override="[Shot 1] text")], files)
    assert any("override_numbering_shifted" in e for e in errors)


def test_override_marked_shifted_passes(files):
    s = shot("SHOT-01", start="start.png", prompt_override="[Shot 1] text", override_numbering_shifted=True)
    assert check_batch([s], files) == []


def test_override_without_frames_passes():
    assert check_batch([shot("SHOT-01", prompt_override="[Shot 1] text")]) == []


# F8 one story shot per render
def test_render_longer_than_one_window_refused():
    assert any("H3 window" in e for e in check_batch([shot("SHOT-01", seconds=16)]))


def test_max_render_passes():
    assert check_batch([shot("SHOT-01", render_frames=362)]) == []


def test_more_than_three_beats_refused():
    assert any("beats" in e for e in check_batch([shot("SHOT-01", beats=[{}, {}, {}, {}])]))


def test_three_beats_pass():
    assert check_batch([shot("SHOT-01", beats=3)]) == []


def test_story_shots_must_be_one():
    assert any("story_shots" in e for e in check_batch([shot("SHOT-01", story_shots=["S03C", "S04"])]))


def test_story_range_in_prompt_file_refused():
    assert any("range of story shots" in e for e in check_batch([shot("SHOT-01", prompt_file="R02_S03C-S05.txt")]))


def test_story_range_with_one_named_story_shot_passes():
    s = shot("SHOT-01", prompt_file="R02_S03C-S05.txt", story_shots=["S03C"])
    assert check_batch([s]) == []


def test_unknown_route_refused():
    assert any("unknown" in e for e in check_batch([shot("SHOT-01", route="ic8x", ref_pack=None)]))


def test_stage_draft_uses_the_draft_route():
    # stage draft on ic8 runs ic8draft (phase-1 size of the finish), so draft and finish compare separately
    shots = [shot("SHOT-01", route="ic8", ref_pack=None), shot("SHOT-02", route="ic8", stage="draft", ref_pack=None)]
    assert check_batch(shots) == []


def test_continuity_group_mixed_families_refused():
    shots = [shot("SHOT-01", route="ic8", ref_pack=None, continuity_group="G1"),
             shot("SHOT-02", route="q30ic", fallback=True, ref_pack=None, continuity_group="G1")]
    assert any("continuity_group 'G1'" in e and "families" in e for e in check_batch(shots))


def test_continuity_group_one_fallback_makes_all_fallback():
    shots = [shot("SHOT-01", route="ic8", ref_pack=None, continuity_group="G1"),
             shot("SHOT-02", route="ic8", fallback=True, ref_pack=None, continuity_group="G1")]
    assert any("every shot of the group must be" in e for e in check_batch(shots))


def test_continuity_group_all_fallback_passes():
    shots = [shot("SHOT-01", route="q30draft", fallback=True, ref_pack=None, continuity_group="G1"),
             shot("SHOT-02", route="q30ic", fallback=True, ref_pack=None, continuity_group="G1")]
    assert check_batch(shots) == []


def test_hyperflow_route_needs_124_frames():
    assert any("at least 124" in e for e in check_batch([shot("SHOT-01", route="ic8", seconds=4, ref_pack=None)]))
    assert check_batch([shot("SHOT-01", route="sing8", seconds=4, ref_pack=None)]) == []


def test_assert_batch_lists_every_error():
    with pytest.raises(ValueError) as e:
        assert_batch([shot("SHOT-01", beats=4), shot("SHOT-02", route="pika6")])
    assert "mixed route families" in str(e.value) and "beats" in str(e.value)


def test_ic8_multipliers_need_the_pipe_marker(files):
    errs = check_batch([shot(route="ic8", loras_multipliers="1;1 0;1 0;1")], base_dir=files)
    assert any("no \"|\"" in e for e in errs)
    assert not any("no \"|\"" in e for e in check_batch([shot(route="ic8")], base_dir=files))


def test_refvideo_frames_must_equal_render_and_sit_on_the_grid(files, monkeypatch):
    import h3_preflight
    (files / "rv.mp4").write_bytes(b"x")
    s = shot(route="sing8", refvideo="rv.mp4", render_frames=311)
    monkeypatch.setattr(h3_preflight, "_refvideo_frames", lambda p: 300)
    assert any("reference video rv.mp4 has 300 frames" in e for e in check_batch([s], base_dir=files))
    monkeypatch.setattr(h3_preflight, "_refvideo_frames", lambda p: 311)
    assert not any("reference video" in e for e in check_batch([s], base_dir=files))


def test_refvideo_missing_file_is_a_clear_error(files):
    errs = check_batch([shot(route="sing8", refvideo="nope.mp4", render_frames=311)], base_dir=files)
    assert any("reference video nope.mp4 not found" in e for e in errs)


GOOD_IC8_PROMPT = ("subject_definitions:\n<Subject 1> is a girl\nsummary:\nA walk\nretention_analysis:\n"
                   "fully_preserved face\nfully_copy voice\ndetailed_description:\nA forest\n"
                   "overall_soundscape:\nWind\nnon_diegetic_music:\nSoft strings")


def test_ic8_prompt_sections_tags_and_blank_lines(files):
    assert not any("prompt" in e for e in check_batch([shot(route="ic8", prompt_override=GOOD_IC8_PROMPT)], base_dir=files))
    bad = GOOD_IC8_PROMPT.replace("fully_preserved face", "keeps face")
    assert any("no preservation tag" in e for e in check_batch([shot(route="ic8", prompt_override=bad)], base_dir=files))
    blank = GOOD_IC8_PROMPT.replace("A forest", "A forest\n\n")
    assert any("blank line" in e for e in check_batch([shot(route="ic8", prompt_override=blank)], base_dir=files))


def test_sol3_attention_is_refused_for_ref2va(files):
    assert any("selects sol3" in e for e in check_batch([shot(attention_mode="sol3")], base_dir=files))
    assert not any("sol3" in e for e in check_batch([shot(attention_mode="sdpa")], base_dir=files))
