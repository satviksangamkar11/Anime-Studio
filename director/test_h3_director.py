import json

import pytest

from pathlib import Path

from h3_director import (HYPERFLOW_LORA, IC8_LORAS, base_id, check_combo, check_shot_id, compile_direction, draft_id, draft_route_for,
                         frames_for, main, phase1_resolution, phase1_size, settings_for)
from test_shot_schema import RICH

FL = {"id": "SHOT-04", "mode": "fl2va", "seconds": 5, "start": "a.png", "end": "b.png", "style": "Flat 2D cel anime.",
      "world": "Riverbank at dawn.", "action": "0-2s he steps forward; 2-5s he looks up.", "camera": "slow crane down"}


def test_frames_follow_the_h3_grid():
    assert frames_for(4) == 107 and frames_for(5) == 124 and frames_for(15) == 362
    assert frames_for(4.5) == 107 and frames_for(5.2) == 124 and frames_for(5.9) == 141 and frames_for(6.6) == 158
    assert frames_for(15.1) == 362
    with pytest.raises(ValueError):
        frames_for(16)


def test_fl2va_shot_matches_the_proven_preset():
    s = settings_for(FL)
    assert s["model_type"] == "minimax_h3_fl2va_pruned" and s["num_inference_steps"] == 6 and s["sample_solver"] == "pika_renoise"
    assert s["image_prompt_type"] == "SE" and s["image_start"] == "a.png" and s["image_end"] == "b.png"
    assert s["resolution"] == "480x832" and s["video_length"] == 124
    assert "integrated_multimodal_description: [Shot 1] A 5.17-second" in s["prompt"]


def test_resolution_is_per_shot_and_checked():
    assert settings_for(dict(FL, resolution="768x1344"))["resolution"] == "768x1344"
    assert settings_for(dict(FL, aspect="16:9", resolution="960x544"))["resolution"] == "960x544"
    for bad in ("1344x768", "500x900"):   # wrong orientation, unknown size
        with pytest.raises(ValueError, match="resolution"):
            settings_for(dict(FL, resolution=bad))


def test_ref2va_needs_refs_and_names_subjects():
    shot = dict(FL, mode="ref2va", end=None, refs=["krishna_sheet.png"], subjects=["<Subject 1> is Bala Krishna in <Picture 1>."])
    s = settings_for(shot)
    assert s["image_refs"] == ["krishna_sheet.png"] and s["video_prompt_type"] == "I" and "image_end" not in s
    assert "subject_definitions:\n<Subject 1> is Bala Krishna" in s["prompt"]
    with pytest.raises(ValueError):
        settings_for(dict(shot, refs=[]))
    with pytest.raises(ValueError):
        settings_for(dict(shot, subjects=[]))


def test_fl2va_needs_a_start_frame():
    with pytest.raises(ValueError):
        settings_for(dict(FL, start=None, end=None))


def test_rich_shot_compiles_beats_camera_and_light_into_the_prompt():
    s = settings_for(RICH)
    p = s["prompt"]
    assert "integrated_multimodal_description: [Shot 1] A 5.17-second single take. Modern Japanese anime" in p
    for code in ("0-0.8s: ", "0.8-1.6s: ", "1.6-3.4s: ", "3.4-5.2s: "):
        assert code in p
    assert p.index("0-0.8s") < p.index("0.8-1.6s") < p.index("3.4-5.2s")
    assert "0.8-1.6s: lowers centre of gravity, knees bend, shoulders tilt forward; sash still settling" in p
    assert "Camera: track down with the fall, 24mm lens, full body->water surface framing." in p
    assert "Light: low morning sun from screen left; warm gold on Krishna; earthy Braj daylight." in p
    assert "no style change; no on-screen text.\noverall_soundscape: branch creak" in p


def test_rich_shot_keyframes_map_to_the_start_and_end_frames():
    s = settings_for(RICH)
    assert s["image_start"] == "keyframes/SHOT-07-FRAME-A.png" and s["image_end"] == "keyframes/SHOT-07-FRAME-B.png"
    assert s["image_prompt_type"] == "SE" and s["video_length"] == 124 and s["resolution"] == "480x832"


Q30 = dict(FL, mode="ref2va", end=None, route="q30ic", refs=["krishna_sheet.png"], subjects=["<Subject 1> is Bala Krishna in <Picture 1>."])
Q30_LORAS = ["https://huggingface.co/DeepBeepMeep/MiniMax-H3/resolve/main/loras/open_h3_regenerate_2k_ic_lora_bf16.safetensors",
             "https://huggingface.co/DeepBeepMeep/MiniMax-H3/resolve/main/loras/minimax_h3_lms_v1.0_r64.safetensors"]


def test_q30ic_settings_dict_is_exact():
    s = settings_for(Q30)
    assert s["model_type"] == "minimax_h3_ref2va" and s["activated_loras"] == Q30_LORAS
    assert s["loras_multipliers"] == "0;1 0;1|" and s["guidance_phases"] == 2 and s["num_inference_steps"] == 30
    assert s["num_inference_steps2"] == 3 and s["switch_threshold"] == 0.834942
    assert s["custom_sigmas"] == "; 0.834942, 0.696852, 0.468753" and s["sample_solver"] == "euler"
    assert s["guidance_scale"] == 1 and s["flow_shift"] == 12 and s["skip_steps_cache_type"] == ""
    assert s["resolution"] == "1440x2560" and s["seed"] == 42 and s["video_prompt_type"] == "I"
    assert "sampler" not in s and s["video_length"] == 124   # FL is 5 s: 124 frames
    assert settings_for(dict(Q30, seed=7))["seed"] == 7


def test_q30ic_prompt_has_no_blank_lines():
    for shot in (Q30, dict(Q30, resolution="768x1344"), dict(Q30, refs=["a.png", "b.png"], subjects=[
            "<Subject 1> is Bala Krishna in <Picture 1>.", "<Subject 2> is Vasuki in <Picture 2>."])):
        prompt = settings_for(shot)["prompt"]
        assert "\n\n" not in prompt
        assert all(line.strip() for line in prompt.split("\n"))


def test_q30ic_resolution_1440x2560_only_on_q30ic():
    assert settings_for(dict(Q30, resolution="768x1344"))["resolution"] == "768x1344"
    assert settings_for(dict(Q30, resolution="1440x2560"))["resolution"] == "1440x2560"
    for route in ("pika6", "sing4", "sing8"):
        base = dict(Q30, route=route)
        if route != "pika6":
            base.pop("route")
            base["route"] = route
        with pytest.raises(ValueError, match="resolution"):
            settings_for(dict(base, resolution="1440x2560"))
    with pytest.raises(ValueError, match="resolution"):
        settings_for(dict(FL, resolution="1440x2560"))


def test_q30ic_16x9_2560x1440_only_on_q30ic():
    wide = dict(Q30, aspect="16:9", resolution="2560x1440")
    assert settings_for(wide)["resolution"] == "2560x1440"
    with pytest.raises(ValueError, match="resolution"):
        settings_for(dict(wide, aspect="9:16"))
    with pytest.raises(ValueError, match="resolution"):
        settings_for(dict(wide, route="pika6"))


def test_q30ic_refuses_speed_loras_and_cache():
    from h3_director import check_combo
    hyperflow = "https://huggingface.co/DeepBeepMeep/MiniMax-H3/resolve/main/loras/minimax_h3_hyperflow_8step_lora_bf16.safetensors"
    turbo = "https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA/resolve/main/pika_h3_flex_turbo_4step_ref2va.safetensors"
    pika = "https://huggingface.co/DeepBeepMeep/MiniMax-H3/resolve/main/loras/pika_h3_flex_ref2va_6step_v1_bf16.safetensors"
    good = settings_for(Q30)
    check_combo(good)   # the route's own settings pass
    for extra in (hyperflow, turbo, pika):
        with pytest.raises(ValueError, match="q30ic|LoRA"):
            check_combo(dict(good, activated_loras=Q30_LORAS + [extra]))
        with pytest.raises(ValueError, match="q30ic|LoRA"):
            check_combo(dict(good, activated_loras=[extra] + Q30_LORAS[1:]))
    with pytest.raises(ValueError, match="q30ic"):
        check_combo(dict(good, skip_steps_cache_type="first_block_cache"))
    with pytest.raises(ValueError, match="q30ic"):
        check_combo(dict(good, num_inference_steps=8))


def test_compile_direction_keeps_the_rich_spec(tmp_path):
    assert compile_direction(RICH) == RICH
    shots = tmp_path / "shots.json"
    shots.write_text(json.dumps([RICH]), encoding="utf-8")
    main(str(shots), str(tmp_path / "out"), "kaliya_mardan")
    out = tmp_path / "out"
    assert json.loads((out / "settings_SHOT-07.json").read_text(encoding="utf-8"))["video_length"] == 124
    assert json.loads((out / "SHOT-07.direction.json").read_text(encoding="utf-8")) == RICH


def test_q30_route_single_phase_no_lora():
    import h3_director as d
    shot = {"id": "SHOT-912", "mode": "ref2va", "route": "q30", "aspect": "9:16", "resolution": "704x1280", "render_frames": 192,
            "refs": ["refs/a.jpg"], "subjects": ["<Subject 1> is reference 1 in <Picture 1>"], "prompt_override": "x", "seed": 1}
    s = d.settings_for(shot)
    assert s["activated_loras"] == [] and s["guidance_phases"] == 1 and s["num_inference_steps"] == 30
    assert s["sample_solver"] == "euler" and s["resolution"] == "704x1280" and s["video_length"] == 192
    d.check_combo(s)


BUILD_REFS = Path("D:/aai work/anime_studio/research/h3_system_v2_2026-11-27/build_refs")
IC8 = dict(Q30, route="ic8")
DRAFT = dict(IC8, stage="draft")


def _official(name):
    p = BUILD_REFS / name
    if not p.exists():
        pytest.skip(f"official WanGP file {name} not present")
    return json.loads(p.read_text(encoding="utf-8"))


def test_ic8_settings_equal_the_official_preset():
    preset = _official("preset_IC_HyperFlow_2_Phases.json")
    s = settings_for(IC8)
    assert s["activated_loras"] == preset["activated_loras"] == list(IC8_LORAS)
    skipped = [key for key in preset if key not in s]
    assert skipped == ["merge_loras"]   # WanGP pops it on load; the settings carry the final LoRA list instead
    for key, value in preset.items():
        if key == "loras_multipliers":
            assert s[key] == value + "|", key   # our one deviation: the bar stops WanGP adding its own turbo LoRA in phase 2
        elif key not in ("activated_loras", "merge_loras"):
            assert s[key] == value, key
    assert s["model_type"] == "minimax_h3_ref2va" and s["resolution"] == "1440x2560" and s["video_prompt_type"] == "I"
    check_combo(s)


def test_ic8draft_settings_equal_the_official_profile_at_phase_one_size():
    profile = _official("profile_HyperFlow_Ref2VA_8_Steps.json")
    s = settings_for(DRAFT)
    assert s["activated_loras"] == profile["activated_loras"] == [HYPERFLOW_LORA]
    for key, value in profile.items():
        if key != "activated_loras":
            assert s[key] == value, key
    assert s["guidance_phases"] == 1 and s["model_type"] == "minimax_h3_ref2va"
    assert s["resolution"] == phase1_resolution("1440x2560") == "704x1280"
    check_combo(s)


def test_phase1_size_matches_wangp_rounding():
    # pipeline_f4cfc12.py:1025-1026: round(side / 2.0 / 32) * 32; 1440 / 64 = 22.5 rounds to 22 (Python round), 2560 / 64 = 40
    assert phase1_size(1440, 2560) == (704, 1280)
    assert phase1_size(2560, 1440) == (1280, 704)
    assert phase1_size(32, 32) == (32, 32)   # 32 / 64 rounds to 0, so the 32 floor applies


def test_q30draft_is_phase_one_of_q30ic():
    fin = settings_for(Q30)
    dr = settings_for(dict(Q30, stage="draft"))
    assert dr["model_type"] == fin["model_type"] == "minimax_h3_ref2va" and dr["activated_loras"] == []
    assert dr["num_inference_steps"] == 30 and dr["guidance_phases"] == 1 and dr["sample_solver"] == "euler"
    assert dr["guidance_scale"] == 1 and dr["flow_shift"] == 12 and dr["custom_sigmas"] == "" and dr["skip_steps_cache_type"] == ""
    assert dr["resolution"] == phase1_resolution(fin["resolution"]) == "704x1280"
    check_combo(dr)


def test_draft_and_finish_share_seed_prompt_and_refs():
    for finish, draft in (("ic8", "ic8draft"), ("q30ic", "q30draft")):
        base = dict(Q30, route=finish, seed=99)
        fin, dr = settings_for(base), settings_for(dict(base, stage="draft"))
        assert draft_route_for(finish) == draft
        assert dr["seed"] == fin["seed"] == 99
        assert dr["prompt"] == fin["prompt"] and dr["image_refs"] == fin["image_refs"] and dr["image_refs"]
        assert dr["video_length"] == fin["video_length"] and dr["video_prompt_type"] == fin["video_prompt_type"]
        assert dr["model_type"] == fin["model_type"] and dr["num_inference_steps"] == fin["num_inference_steps"]
        assert dr["sample_solver"] == fin["sample_solver"] and dr["flow_shift"] == fin["flow_shift"] and dr["guidance_scale"] == fin["guidance_scale"]
        assert fin["resolution"] == "1440x2560" and dr["resolution"] == "704x1280"
    assert settings_for(DRAFT)["activated_loras"] == [HYPERFLOW_LORA]


def test_stage_is_checked_and_only_finish_routes_have_drafts():
    assert draft_route_for("ic8") == "ic8draft" and draft_route_for("q30ic") == "q30draft"
    with pytest.raises(ValueError, match="no draft route"):
        settings_for(dict(Q30, route="pika6", stage="draft"))
    with pytest.raises(ValueError, match="no draft route"):
        draft_route_for("sing4")
    with pytest.raises(ValueError, match="stage must be"):
        settings_for(dict(Q30, stage="preview"))


def test_ic8_and_ic8draft_validators_refuse_deviation():
    good = settings_for(IC8)
    for bad in ({"num_inference_steps": 30}, {"skip_steps_cache_type": "first_block_cache"}, {"loras_multipliers": "1;1 0;1 1;1"}):
        with pytest.raises(ValueError, match="ic8"):
            check_combo(dict(good, **bad))
    with pytest.raises(ValueError, match="ic8|LoRA"):
        check_combo(dict(good, activated_loras=list(IC8_LORAS)[:2]))
    draft = settings_for(DRAFT)
    with pytest.raises(ValueError, match="ic8draft"):
        check_combo(dict(draft, custom_sigmas="; 0.5"))
    with pytest.raises(ValueError, match="ic8draft"):
        check_combo(dict(draft, resolution="1440x2560"))


def test_ic8_family_refuses_fewer_than_124_frames():
    for finish, stage in (("ic8", "finish"), ("ic8", "draft"), ("q30ic", "draft")):   # ic8draft, q30draft come from stage draft
        base = dict(Q30, route=finish, stage=stage)
        with pytest.raises(ValueError, match="124 frames"):
            settings_for(dict(base, render_frames=107))
        assert settings_for(dict(base, render_frames=124))["video_length"] == 124
        assert settings_for(dict(base, render_frames=141))["video_length"] == 141
    with pytest.raises(ValueError, match="124 frames"):
        settings_for(dict(IC8, seconds=4.5))   # 4.5 s = 108 frames, nearest legal 107


def test_draft_ids_are_checked_and_only_valid_on_stage_draft():
    assert draft_id("SHOT-912", 9121) == "SHOT-912-D9121" and base_id("SHOT-912-D9121") == "SHOT-912"
    assert base_id("SHOT-12A") == "SHOT-12A" and base_id("SHOT-T0-FL-S3") == "SHOT-T0-FL-S3"
    assert check_shot_id("SHOT-912-D9121") == "SHOT-912-D9121" and check_shot_id("SHOT-12A-D42") == "SHOT-12A-D42"
    for bad in ("SHOT-912-D", "SHOT-912D9121", "SHOT-9-D42", "SHOT-T0-FL-S3-D42", "SHOT-912-D42-D42", "912-D42", "SHOT-912-Dx"):
        with pytest.raises(ValueError):
            check_shot_id(bad)
    with pytest.raises(ValueError):
        draft_id("SHOT-912-D42", 42)   # a draft id is not a base id
    with pytest.raises(ValueError):
        draft_id("SHOT-912", -1)
    draft = dict(IC8, id="SHOT-912-D42", seed=42, stage="draft")
    assert settings_for(draft)["seed"] == 42 and settings_for(draft)["resolution"] == "704x1280"
    with pytest.raises(ValueError, match="only valid with stage draft"):
        settings_for(dict(draft, stage="finish"))
    with pytest.raises(ValueError, match="-D digits"):
        settings_for(dict(draft, seed=7))
    assert settings_for(dict(IC8, id="SHOT-912", stage="draft"))["resolution"] == "704x1280"   # a plain id still works with draft
