import json

import pytest

import h3_director as hd
import plan_d2 as pd
from h3_preflight import assert_batch

REFS = ["refs/a.png", "refs/b.png"]
SUBJ = ["<Subject 1> is Ana in <Picture 1>.", "<Subject 2> is Ravi in <Picture 2>."]


def shot(sid="SHOT-01", **kw):
    base = {"id": sid, "mode": "ref2va", "route": "ic8", "render_frames": 158, "refs": list(REFS), "subjects": list(SUBJ),
            "prompt_override": "Ana and Ravi walk into a temple courtyard.", "seed": 7, "aspect": "9:16"}
    base.update(kw)
    return base


# draft_batch: ids, seeds, unchanged fields
def test_draft_entries_ids_seeds_and_unchanged_fields():
    s = shot("SHOT-01")
    drafts = pd.draft_batch([s], seeds_per_shot=3)
    assert len(drafts) == 3
    for d in drafts:
        assert d["stage"] == "draft"
        assert d["id"] == hd.draft_id("SHOT-01", d["seed"]) == f"SHOT-01-D{d['seed']}"
        assert d["route"] == "ic8"
        for k in s:
            if k not in ("id", "stage", "seed"):
                assert d[k] == s[k]
    assert len({d["seed"] for d in drafts}) == 3


def test_derived_seeds_are_deterministic():
    a = pd.draft_batch([shot("SHOT-01")])
    b = pd.draft_batch([shot("SHOT-01")])
    assert [d["seed"] for d in a] == [d["seed"] for d in b]


def test_seed_list_is_used_and_checked():
    drafts = pd.draft_batch([shot("SHOT-01")], seed_list=[11, 22])
    assert [d["seed"] for d in drafts] == [11, 22]
    with pytest.raises(ValueError):
        pd.draft_batch([shot("SHOT-01")], seed_list=[11, 11])


def test_only_ic8_and_fallback_q30ic_get_drafts():
    drafts = pd.draft_batch([shot("SHOT-01"), shot("SHOT-02", route="q30ic"), shot("SHOT-03", route="q30ic", fallback=True)],
                            seeds_per_shot=1)
    assert {hd.base_id(d["id"]) for d in drafts} == {"SHOT-01", "SHOT-03"}
    assert [d["route"] for d in drafts if d["id"].startswith("SHOT-03")] == ["q30ic"]


def test_no_candidates_is_an_error():
    with pytest.raises(ValueError):
        pd.draft_batch([shot("SHOT-02", route="q30ic")])


# picks template
def test_picks_template_shape():
    drafts = pd.draft_batch([shot("SHOT-01"), shot("SHOT-02")], seed_list=[5, 6])
    picks = pd.picks_template(drafts)
    assert picks == {"SHOT-01": {"seeds": [5, 6], "pick": None, "fallback": False},
                     "SHOT-02": {"seeds": [5, 6], "pick": None, "fallback": False}}
    json.dumps(picks)


# finish_batch
def test_finish_uses_picked_seed_and_keeps_prompt_and_refs():
    s = shot("SHOT-01")
    drafts = pd.draft_batch([s], seed_list=[5, 6])
    picks = pd.picks_template(drafts)
    picks["SHOT-01"]["pick"] = 6
    (out,) = pd.finish_batch([s], picks)
    assert out["id"] == "SHOT-01" and out["seed"] == 6 and "stage" not in out
    assert out["prompt_override"] == s["prompt_override"] and out["refs"] == REFS and out["route"] == "ic8"
    assert_batch([out])


def test_missing_pick_is_an_error():
    s = shot("SHOT-01")
    picks = pd.picks_template(pd.draft_batch([s], seed_list=[5]))
    with pytest.raises(ValueError, match="no pick"):
        pd.finish_batch([s], picks)


def test_pick_outside_drafted_seeds_is_an_error():
    s = shot("SHOT-01")
    picks = pd.picks_template(pd.draft_batch([s], seed_list=[5]))
    picks["SHOT-01"]["pick"] = 99
    with pytest.raises(ValueError, match="not one of"):
        pd.finish_batch([s], picks)


def test_fallback_switches_route_to_q30ic():
    s = shot("SHOT-01")
    picks = pd.picks_template(pd.draft_batch([s], seed_list=[5]))
    picks["SHOT-01"].update({"fallback": True, "pick": 5})
    (out,) = pd.finish_batch([s], picks)
    assert out["route"] == "q30ic" and out["fallback"] is True and out["seed"] == 5
    assert out["prompt_override"] == s["prompt_override"]


def test_fallback_without_pick_uses_shot_seed():
    s = shot("SHOT-01")
    picks = {"SHOT-01": {"seeds": [], "pick": None, "fallback": True}}
    (out,) = pd.finish_batch([s], picks)
    assert out["route"] == "q30ic" and out["seed"] == 7


def test_fallback_draft_route_is_q30draft():
    s = pd.finish_batch([shot("SHOT-01")], {"SHOT-01": {"seeds": [], "pick": None, "fallback": True}})
    drafts = pd.draft_batch(s, seed_list=[3])
    assert hd.draft_route_for("q30ic") == "q30draft"
    assert drafts[0]["route"] == "q30ic" and drafts[0]["stage"] == "draft"


def test_continuity_group_spreads_fallback():
    a = shot("SHOT-01", continuity_group="g1")
    b = shot("SHOT-02", continuity_group="g1")
    c = shot("SHOT-03", continuity_group="g2")
    picks = {"SHOT-01": {"seeds": [], "pick": None, "fallback": True},
             "SHOT-02": {"seeds": [5], "pick": 5, "fallback": False},
             "SHOT-03": {"seeds": [6], "pick": 6, "fallback": False}}
    assert pd.continuity_switches([a, b, c], picks) == ["SHOT-02"]
    out = {o["id"]: o for o in pd.finish_batch([a, b, c], picks)}
    assert out["SHOT-01"]["route"] == out["SHOT-02"]["route"] == "q30ic"
    assert out["SHOT-02"]["fallback"] is True
    assert out["SHOT-03"]["route"] == "ic8" and "fallback" not in out["SHOT-03"]


# estimate: 158 frames, A100 constants; setup paid once per batch
SETUP, P1_8, P2, DEC_F, DEC_D = 193 + 322, 8 * 27.53, 1159, 311, 80


def test_estimate_158_ic8_draft_and_finish_without_setup_per_shot():
    draft = pd.estimate_units([shot("SHOT-01", stage="draft")])
    finish = pd.estimate_units([shot("SHOT-01")])
    assert draft["label"] == "ESTIMATE"
    assert draft["shots"][0]["seconds"] == pytest.approx(P1_8 + DEC_D, abs=0.1)
    assert finish["shots"][0]["seconds"] == pytest.approx(P1_8 + P2 + DEC_F, abs=0.1)
    # one setup line on the batch total
    assert finish["batch_setup_line_s"] == SETUP
    assert finish["total_seconds"] == pytest.approx(P1_8 + P2 + DEC_F + SETUP, abs=0.1)
    assert finish["total_units"] == pytest.approx((P1_8 + P2 + DEC_F + SETUP) / 3600 * 6.73, abs=0.001)


def test_batch_of_n_is_n_per_shot_plus_one_setup():
    shots = [shot("SHOT-01"), shot("SHOT-02"), shot("SHOT-03")]
    est = pd.estimate_units(shots)
    per = P1_8 + P2 + DEC_F
    assert est["total_seconds"] == pytest.approx(3 * per + SETUP, abs=0.2)
    assert all(r["seconds"] == pytest.approx(per, abs=0.1) for r in est["shots"])


def test_per_shot_mode_adds_setup_to_every_row():
    shots = [shot("SHOT-01"), shot("SHOT-02")]
    est = pd.estimate_units(shots, per_shot_mode=True)
    per = P1_8 + P2 + DEC_F
    assert est["batch_setup_line_s"] == 0
    assert all(r["seconds"] == pytest.approx(per + SETUP, abs=0.1) for r in est["shots"])
    assert est["total_seconds"] == pytest.approx(2 * (per + SETUP), abs=0.2)


def test_estimate_scales_with_frames():
    one = pd.estimate_units([shot("SHOT-01", render_frames=311)])["shots"][0]["parts_s"]
    base = pd.estimate_units([shot("SHOT-01")])["shots"][0]["parts_s"]
    assert one["phase2"] == pytest.approx(base["phase2"] * 311 / 158, rel=1e-3)


def test_estimate_rejects_unknown_gpu_and_route():
    with pytest.raises(ValueError):
        pd.estimate_units([shot("SHOT-01")], gpu="T4")
    with pytest.raises(ValueError):
        pd.estimate_units([shot("SHOT-01", route="sing8")])


# preflight refusal
def test_preflight_refuses_mixed_sing8_and_ic8():
    bad = [shot("SHOT-01"), shot("SHOT-02", route="sing8")]
    with pytest.raises(ValueError, match="mixed route families"):
        assert_batch(bad)


def test_draft_batch_passes_director_id_rules():
    drafts = pd.draft_batch([shot("SHOT-01"), shot("SHOT-02")], seed_list=[5, 6])
    hd.check_unique_ids(drafts)
    for d in drafts:
        assert hd.check_shot_id(d["id"]) == d["id"]
    assert sorted({hd.base_id(d["id"]) for d in drafts}) == ["SHOT-01", "SHOT-02"]


def test_draft_batch_with_same_seed_on_two_shots_is_ok_ids_differ():
    drafts = pd.draft_batch([shot("SHOT-01"), shot("SHOT-02")], seed_list=[5])
    hd.check_unique_ids(drafts)   # different base ids, so the draft ids differ


def test_settings_for_accepts_a_draft_entry():
    s = pd.draft_batch([shot("SHOT-01")], seed_list=[5])[0]
    st = hd.settings_for(s)
    assert st["num_inference_steps"] == 8 and st["guidance_phases"] == 1 and st["seed"] == 5
