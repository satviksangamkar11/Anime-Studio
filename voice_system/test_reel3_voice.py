"""Tests for run_reel3_voice.py and build_voice_track.py. urllib is mocked; audio is synthetic (numpy, soundfile,
ffmpeg). No network, no real key."""
from __future__ import annotations

import csv
import io
import json
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np
import pytest
import soundfile as sf

import audio_utils as au
import build_voice_track as bv
import run_reel3_voice as rr

FAKE_KEY = "test-key-0123456789abcdef"


class FakeResp:
    def __init__(self, data: bytes):
        self._d = data

    def read(self):
        return self._d

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def make_mp3(path: Path, segs: list[tuple[float, str]]) -> Path:
    """segs: (seconds, 'tone' | 'sil'). Writes a real mp3 with ffmpeg."""
    parts = []
    for dur, kind in segs:
        n = int(round(dur * au.SR))
        if kind == "tone":
            t = np.arange(n) / au.SR
            parts.append((0.5 * np.sin(2 * np.pi * 440 * t)).astype(np.float32))
        else:
            parts.append(np.zeros(n, dtype=np.float32))
    wav = path.with_suffix(".wav")
    sf.write(wav, np.concatenate(parts), au.SR, subtype="PCM_16")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-c:a", "libmp3lame", "-b:a", "192k",
                    str(path)], check=True)
    wav.unlink()
    return path


def mp3_bytes(tmp: Path, segs) -> bytes:
    return make_mp3(tmp / "_src.mp3", segs).read_bytes()


def tts_block(override: list[str]) -> dict:
    return {"model_id": "eleven_multilingual_v2", "speed": 1.0, "stability": 0.5, "similarity_boost": 0.75,
            "style": 0, "use_speaker_boost": True, "speed_override_1_15_units": override}


def reg_dict() -> dict:
    return {"voices": {
        "narrator": {"en": {"voice_id": "VN_EN"}, "hi": {"voice_id": "VN_HI"}},
        "brahma": {"en": {"voice_id": "VB_EN", "tts": tts_block(["011", "013B"])},
                   "hi": {"voice_id": "VB_HI", "tts": tts_block(["013B"])}},
        "yoganidra": {"en": {"voice_id": "VY_EN", "tts": tts_block([])},
                      "hi": {"voice_id": "VY_HI", "tts": tts_block([])}}}}


@pytest.fixture
def reg_file(tmp_path, monkeypatch):
    p = tmp_path / "voice_registry.json"
    p.write_text(json.dumps(reg_dict(), ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(rr, "REG", p)
    return p


@pytest.fixture
def run_env(tmp_path, reg_file, monkeypatch):
    monkeypatch.setattr(rr, "HERE", tmp_path)
    monkeypatch.setattr(rr, "OUT", tmp_path / "reel3_voice")
    monkeypatch.setenv("ELEVENLABS_API_KEY", FAKE_KEY)
    monkeypatch.setattr(rr.time, "sleep", lambda s: None)
    return tmp_path


def install(monkeypatch, subs, posts):
    """subs: subscription dicts (last repeats). posts: bytes (mp3, 200), ('err', code, body) for an HTTP error."""
    rec = {"posts": [], "subs": 0}

    def fake(req, timeout=None):
        if req.get_method() == "GET":
            s = subs[min(rec["subs"], len(subs) - 1)]
            rec["subs"] += 1
            return FakeResp(json.dumps(s).encode())
        rec["posts"].append((req.full_url, json.loads(req.data.decode("utf-8"))))
        item = posts.pop(0)
        if isinstance(item, tuple):
            raise urllib.error.HTTPError(req.full_url, item[1], "err", {}, io.BytesIO(item[2]))
        return FakeResp(item)

    monkeypatch.setattr(urllib.request, "urlopen", fake)
    return rec


def item_by_id(items, item_id):
    return next(i for i in items if i["item"] == item_id)


# ---------- generator: plan, settings, bodies ----------

def test_plan_counts_and_characters():
    en = rr.build_items("en")
    hi = rr.build_items("hi")
    assert len(en) == 21 and len(hi) == 21  # 22 csv lines, 015A + 015B are one item
    combo = item_by_id(en, "015AB")
    assert combo["units"] == ["015A", "015B"]
    assert combo["text"] == ("Shiva, alone, wants no wife. Enchant him so he chooses marriage for the world's welfare.")
    hi_combo = item_by_id(hi, "015AB")
    assert "।" not in hi_combo["text"] and hi_combo["text"].endswith("लोकहित में विवाह करें.")
    planned = sum(len(i["text"]) for i in en + hi) * rr.TAKES
    assert 0 < planned <= rr.PLAN_MAX


def test_narrator_body_is_v4_with_language_code_and_no_speed():
    item = item_by_id(rr.build_items("en"), "001")
    st = rr.request_settings(item, reg_dict())
    body = rr.make_body(st, item["text"])
    assert body["model_id"] == "eleven_v4" and body["language_code"] == "en"
    assert "speed" not in body["voice_settings"]
    assert body["voice_settings"] == {"stability": 0.5, "similarity_boost": 0.75, "style": 0, "use_speaker_boost": True}


@pytest.mark.parametrize("lang,item_id,speed", [
    ("en", "011", 1.15), ("en", "006B", 1.0), ("en", "013B", 1.15),
    ("hi", "013B", 1.15), ("hi", "011", 1.0), ("en", "014", 1.0),
])
def test_gods_use_multilingual_v2_and_speed_only_for_override_units(lang, item_id, speed):
    item = item_by_id(rr.build_items(lang), item_id)
    st = rr.request_settings(item, reg_dict())
    body = rr.make_body(st, item["text"])
    assert body["model_id"] == "eleven_multilingual_v2"
    assert "language_code" not in body
    assert body["voice_settings"]["speed"] == speed


def test_dry_run_prints_counts_and_sends_nothing(run_env, monkeypatch, capsys):
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: pytest.fail("network in dry run"))
    assert rr.main(["--lang", "en", "--units", "015AB,001"]) == 0
    out = capsys.readouterr().out
    assert "== EN: items 2, API calls 4" in out and "DRY RUN" in out and FAKE_KEY not in out


# ---------- generator: split, takes, guards ----------

def test_split_combined_on_synthetic_silence(tmp_path):
    raw = make_mp3(tmp_path / "raw.mp3", [(1.0, "tone"), (0.5, "sil"), (1.0, "tone")])
    out = tmp_path / "out"
    out.mkdir()
    sp = rr.split_combined(raw, 1, 1, out, 1)
    assert sp["split_s"] == pytest.approx(1.25, abs=0.05)
    assert sp["pause_s"] == pytest.approx(0.5, abs=0.05)
    assert sp["warning"] == ""
    assert au.duration(sp["a"]) == pytest.approx(1.05, abs=0.06)
    assert au.duration(sp["b"]) == pytest.approx(1.05, abs=0.06)


def test_takes_written_split_and_report(run_env, monkeypatch):
    clip = mp3_bytes(run_env, [(1.0, "tone"), (0.5, "sil"), (1.0, "tone")])
    rec = install(monkeypatch, [{"character_count": 20000, "character_limit": 100000},
                                {"character_count": 20100, "character_limit": 100000}], [clip] * 4)
    assert rr.main(["--lang", "en", "--units", "001,015AB", "--go"]) == 0
    d = run_env / "reel3_voice" / "en"
    for name in ["001_t1", "001_t2", "015AB_t1", "015AB_t2", "015A_t1", "015B_t1", "015A_t2", "015B_t2"]:
        assert (d / f"{name}.mp3").exists(), name
    assert len(rec["posts"]) == 4
    narrator_body = rec["posts"][0][1]
    assert narrator_body["model_id"] == "eleven_v4" and narrator_body["language_code"] == "en"
    rows = list(csv.DictReader(open(run_env / "reel3_voice" / "en_report.csv", encoding="utf-8")))
    assert len(rows) == 8
    assert {r["unit"] for r in rows} == {"001", "015AB", "015A", "015B"}
    assert all(r["speed_supported"] in ("n/a", "True") for r in rows)
    assert "delta=100" in (run_env / "reel3_voice" / "credits.log").read_text(encoding="utf-8")


def test_speed_rejection_retries_once_without_speed(run_env, monkeypatch):
    clip = mp3_bytes(run_env, [(1.0, "tone")])
    err = ("err", 400, b'{"detail":{"message":"voice_settings.speed is not supported"}}')
    rec = install(monkeypatch, [{"character_count": 0, "character_limit": 100000}], [err, clip, clip])
    assert rr.main(["--lang", "en", "--units", "011", "--go"]) == 0
    assert len(rec["posts"]) == 3
    assert rec["posts"][0][1]["voice_settings"]["speed"] == 1.15
    assert "speed" not in rec["posts"][1][1]["voice_settings"]
    assert rec["posts"][2][1]["voice_settings"]["speed"] == 1.15
    rows = list(csv.DictReader(open(run_env / "reel3_voice" / "en_report.csv", encoding="utf-8")))
    assert [r["speed_supported"] for r in rows] == ["False", "True"]


def test_credit_guard_aborts_before_any_call(run_env, monkeypatch):
    rec = install(monkeypatch, [{"character_count": 95500, "character_limit": 100000}], [])
    with pytest.raises(SystemExit) as e:
        rr.main(["--lang", "en", "--units", "001", "--go"])
    assert "ABORT" in str(e.value) and rec["posts"] == []


def test_422_stops_and_prints_body(run_env, monkeypatch):
    install(monkeypatch, [{"character_count": 0, "character_limit": 100000}],
            [("err", 422, b'{"detail":"bad language_code"}')])
    with pytest.raises(SystemExit) as e:
        rr.main(["--lang", "en", "--units", "001", "--go"])
    assert "422" in str(e.value) and "bad language_code" in str(e.value)


# ---------- builder ----------

def test_unit_window_013_halves():
    pack = {"013": (64.2, 69.0)}
    rows = {"013N": {"window_s": "2.0"}}
    assert bv.unit_window("013N", rows, pack) == (64.2, pytest.approx(66.2))
    s, e = bv.unit_window("013B", rows, pack)
    assert s == pytest.approx(66.2) and e == 69.0


def make_voice_dir(tmp: Path, unit_takes: dict) -> Path:
    d = tmp / "reel3_voice" / "en"
    d.mkdir(parents=True)
    for name, segs in unit_takes.items():
        make_mp3(d / f"{name}.mp3", segs)
    return tmp / "reel3_voice"


def report_row(unit, take, trimmed, window):
    return {"unit": unit, "take": str(take), "trimmed_s": str(trimmed), "window_s": str(window),
            "over_s": str(round(trimmed - window, 3))}


def test_builder_places_clip_at_pack_start_and_makes_90s_track(tmp_path, monkeypatch):
    monkeypatch.setattr(bv, "HERE", tmp_path)
    vd = make_voice_dir(tmp_path, {"A_t1": [(0.3, "sil"), (1.0, "tone"), (0.2, "sil")]})
    rows = [{"unit": "A", "speaker": "Narrator", "window_s": "1.5"}]
    pack = {"A": (2.0, 3.5)}
    res = bv.build_track("en", rows, pack, [report_row("A", 1, 1.0, 1.5)], vd, tmp_path / "out")
    assert res["mp3_duration_s"] == pytest.approx(90.0, abs=0.05)
    line = res["lines"][0]
    assert line["start_s"] == 2.0 and line["take"] == 1 and line["over_s"] < 0
    x = au.decode(tmp_path / res["mp3"], 0.0, 90.0)
    onset = int(np.argmax(np.abs(x) > 0.1)) / au.SR
    assert onset == pytest.approx(2.04, abs=0.06)  # speech starts 0.04 s after the window start
    assert res["warnings"] == []


def test_builder_chooses_smallest_over_and_tie_takes_t1(tmp_path, monkeypatch):
    monkeypatch.setattr(bv, "HERE", tmp_path)
    vd = make_voice_dir(tmp_path, {"A_t1": [(1.0, "tone")], "A_t2": [(1.0, "tone")]})
    rows = [{"unit": "A", "speaker": "Narrator", "window_s": "1.5"}]
    reports = [report_row("A", 1, 1.6, 1.5), report_row("A", 2, 1.3, 1.5)]
    res = bv.build_track("en", rows, {"A": (2.0, 3.5)}, reports, vd, tmp_path / "out")
    assert res["lines"][0]["take"] == 2
    tie = [report_row("A", 1, 1.0, 1.5), report_row("A", 2, 1.0, 1.5)]
    res2 = bv.build_track("en", rows, {"A": (2.0, 3.5)}, tie, vd, tmp_path / "out2")
    assert res2["lines"][0]["take"] == 1


def test_builder_warns_on_overlap_and_past_90(tmp_path, monkeypatch):
    monkeypatch.setattr(bv, "HERE", tmp_path)
    vd = make_voice_dir(tmp_path, {"A_t1": [(1.5, "tone")], "B_t1": [(1.0, "tone")], "C_t1": [(1.0, "tone")]})
    rows = [{"unit": "A", "speaker": "Narrator", "window_s": "1.5"},
            {"unit": "B", "speaker": "Brahma", "window_s": "1.0"},
            {"unit": "C", "speaker": "Narrator", "window_s": "1.0"}]
    pack = {"A": (2.0, 3.5), "B": (3.0, 4.0), "C": (89.5, 90.5)}
    reports = [report_row("A", 1, 1.0, 1.5), report_row("B", 1, 1.0, 1.0), report_row("C", 1, 1.0, 1.0)]
    res = bv.build_track("en", rows, pack, reports, vd, tmp_path / "out")
    text = " | ".join(res["warnings"])
    assert "overlap with A" in text and "runs past 90.0 s" in text
    assert res["mp3_duration_s"] == pytest.approx(90.0, abs=0.05)


def test_015ab_is_one_clip_at_015a_start_with_5_6_s_window(tmp_path, monkeypatch):
    monkeypatch.setattr(bv, "HERE", tmp_path)
    vd = make_voice_dir(tmp_path, {"015AB_t1": [(1.0, "tone")]})
    rows = [{"unit": "015A", "speaker": "Brahma", "window_s": "3.0"},
            {"unit": "015B", "speaker": "Brahma", "window_s": "2.6"}]
    pack = {"015A": (75.2, 78.2), "015B": (78.7, 81.3)}
    cands = [{"unit": "015AB", "speaker": "Brahma", "take": "1", "trimmed_s": "1.0", "window_s": "5.6",
              "over_s": "-4.6"}]
    res = bv.build_track("en", rows, pack, cands, vd, tmp_path / "out")
    assert [ln["unit"] for ln in res["lines"]] == ["015AB"]
    ln = res["lines"][0]
    assert ln["start_s"] == 75.2 and ln["window_s"] == 5.6 and ln["window_end_s"] == pytest.approx(80.8)
    assert ln["over_s"] == pytest.approx(ln["start_s"] + ln["length_s"] - 80.8, abs=0.01) and ln["over_s"] < 0
    assert res["overrun_totals_s"] == {"Brahma": 0.0}
    x = au.decode(tmp_path / res["mp3"], 0.0, 90.0)
    onset = int(np.argmax(np.abs(x) > 0.1)) / au.SR
    assert onset == pytest.approx(75.24, abs=0.06)
    assert (tmp_path / "out" / "Reel3_EN_voice_track_narrator_v4_timeline.md").exists()


def test_narrator_v2_source_uses_speed_1_0_rows_and_v2_files(tmp_path, monkeypatch):
    monkeypatch.setattr(bv, "HERE", tmp_path)
    monkeypatch.setattr(bv, "VOICE_DIR", tmp_path / "reel3_voice")
    monkeypatch.setattr(bv, "V2_DIR", tmp_path / "audio_tests_eleven_multilingual_v2")
    (tmp_path / "reel3_voice").mkdir()
    with open(tmp_path / "reel3_voice" / "en_report.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["unit", "speaker", "take", "trimmed_s", "window_s", "over_s"])
        w.writerow(["001", "Narrator", "1", "5.0", "4.0", "1.0"])
        w.writerow(["011", "Brahma", "1", "3.0", "3.3", "-0.3"])
    v2 = tmp_path / "audio_tests_eleven_multilingual_v2"
    (v2 / "narrator" / "en").mkdir(parents=True)
    with open(v2 / "narrator_en_eleven_multilingual_v2_report.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["unit", "speed", "take", "trimmed_s", "window_s", "over_s", "file"])
        w.writerow(["001", "1.0", "1", "3.5", "4.0", "-0.5", "x"])
        w.writerow(["001", "1.0", "2", "4.5", "4.0", "0.5", "x"])
        w.writerow(["001", "1.15", "1", "3.0", "4.0", "-1.0", "x"])
    make_mp3(v2 / "narrator" / "en" / "001_s1.0_t1.mp3", [(1.0, "tone")])
    make_mp3(v2 / "narrator" / "en" / "001_s1.0_t2.mp3", [(1.0, "tone")])
    cands = bv.load_candidates("en", "v2")
    narr = [c for c in cands if c["speaker"] == "Narrator"]
    assert {c["take"] for c in narr} == {"1", "2"} and all("s1.0_t" in c["path"] for c in narr)
    assert not any(c["speaker"] == "Narrator" and c["unit"] == "001" and c["path"].endswith("reel3_voice") for c in cands)
    assert any(c["unit"] == "011" and "reel3_voice" in c["path"] for c in cands)
    rows = [{"unit": "001", "speaker": "Narrator", "window_s": "4.0"},
            {"unit": "011", "speaker": "Brahma", "window_s": "3.3"}]
    (tmp_path / "reel3_voice" / "en").mkdir(parents=True, exist_ok=True)
    make_mp3(tmp_path / "reel3_voice" / "en" / "011_t1.mp3", [(1.0, "tone")])
    res = bv.build_track("en", rows, {"001": (0.4, 4.4), "011": (51.7, 55.0)}, cands,
                         tmp_path / "reel3_voice", tmp_path / "out", narrator_tag="v2")
    assert res["narrator_from"] == "v2" and res["mp3"].endswith("Reel3_EN_voice_track_narrator_v2.mp3")
    assert (tmp_path / "out" / "Reel3_EN_voice_track_narrator_v2_timeline.json").exists()
    assert "Narrator" in res["overrun_totals_s"] and res["overrun_totals_s"]["Narrator"] >= 0
    assert [ln["take"] for ln in res["lines"] if ln["speaker"] == "Narrator"] == [1]


def relock_fixture(tmp_path, monkeypatch):
    monkeypatch.setattr(bv, "HERE", tmp_path)
    vd = make_voice_dir(tmp_path, {"A_t1": [(0.3, "sil"), (6.0, "tone"), (0.2, "sil")],
                                   "B_t1": [(0.2, "sil"), (1.0, "tone"), (0.2, "sil")]})
    rows = [{"unit": "A", "speaker": "Narrator", "window_s": "6.5"},
            {"unit": "B", "speaker": "Narrator", "window_s": "2.0"}]
    pack = {"A": {"start": 0.0, "end": 5.0, "lead_local": 0.3}, "B": {"start": 5.0, "end": 9.0, "lead_local": 0.2}}
    cands = [report_row("A", 1, 6.0, 6.5), report_row("B", 1, 1.0, 2.0)]
    return vd, rows, pack, cands


def test_relock_total_length_and_no_overlap(tmp_path, monkeypatch):
    vd, rows, pack, cands = relock_fixture(tmp_path, monkeypatch)
    res = bv.build_relock("en", rows, pack, {"A": 124, "B": 107}, cands, vd, tmp_path / "out", narrator_tag="v2")
    assert res["new_reel_length_s"] == pytest.approx(10.6, abs=0.01)  # A: 0.3 + 6.0 + 0.3 = 6.6; B: 4.0
    assert res["mp3_duration_s"] == pytest.approx(10.6, abs=0.05)
    assert res["total_extension_s"] == pytest.approx(1.6, abs=0.01)
    assert res["relock_overlaps"] == []
    a, b = res["relock"]
    assert a["new_start"] == 0.0 and b["new_start"] == pytest.approx(6.6, abs=0.01)
    assert a["new_frames"] == 159 and a["render_frames"] == 175 and a["needs_longer_render"] is True
    assert b["needs_longer_render"] is False and res["longer_units"] == ["A"]
    assert (tmp_path / "out" / "Reel3_EN_voice_track_RELOCK_narrator_v2.mp3").exists()
    assert (tmp_path / "out" / "Reel3_EN_voice_track_RELOCK_narrator_v2_timeline.md").exists()


def test_conservative_caps_extension_and_lists_overlap(tmp_path, monkeypatch):
    vd, rows, pack, cands = relock_fixture(tmp_path, monkeypatch)
    res = bv.build_relock("en", rows, pack, {"A": 124, "B": 107}, cands, vd, tmp_path / "out", narrator_tag="v2")
    assert res["conservative"][0]["extension_s"] == pytest.approx(0.8, abs=0.01)
    assert res["conservative_length_s"] == pytest.approx(9.8, abs=0.01)
    assert [o["unit"] for o in res["conservative_overlaps"]] == ["A"]
    assert res["conservative_overlaps"][0]["overlap_s"] > 0.3


def test_013_block_keeps_0_3_gap_and_015ab_block_length(tmp_path, monkeypatch):
    monkeypatch.setattr(bv, "HERE", tmp_path)
    vd = make_voice_dir(tmp_path, {"013N_t1": [(1.0, "tone")], "013B_t1": [(0.8, "tone")],
                                   "015AB_t1": [(2.0, "tone")]})
    rows = [{"unit": "013N", "speaker": "Narrator", "window_s": "2.0"},
            {"unit": "013B", "speaker": "Brahma", "window_s": "2.8"},
            {"unit": "015A", "speaker": "Brahma", "window_s": "3.0"},
            {"unit": "015B", "speaker": "Brahma", "window_s": "2.6"}]
    pack = {"013": {"start": 0.0, "end": 5.5, "lead_local": 0.2},
            "015A": {"start": 5.5, "end": 9.0, "lead_local": 0.2},
            "015B": {"start": 9.0, "end": 11.5, "lead_local": 0.2}}
    cands = [report_row("013N", 1, 1.0, 2.0), report_row("013B", 1, 0.8, 2.8), report_row("015AB", 1, 2.0, 5.6)]
    res = bv.build_relock("en", rows, pack, {}, cands, vd, tmp_path / "out")
    assert [b["label"] for b in res["relock"]] == ["013", "015AB"]
    assert res["relock"][0]["pack_length"] == 5.5 and res["relock"][1]["pack_length"] == 6.0
    assert res["relock"][1]["new_start"] == 5.5
    p13 = res["relock"][0]["placed"]
    assert [p["unit"] for p in p13] == ["013N", "013B"]
    assert p13[1]["speech_start"] - p13[0]["speech_end"] == pytest.approx(0.3, abs=0.01)
    assert [p["unit"] for p in res["relock"][1]["placed"]] == ["015AB"]
    assert res["relock_overlaps"] == []
