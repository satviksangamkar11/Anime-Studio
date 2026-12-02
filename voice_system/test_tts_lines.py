"""Mocked tests for tts_lines.py. urllib is replaced; the ffmpeg test runs real ffmpeg on a generated wav."""
from __future__ import annotations

import csv
import io
import json
import shutil
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np
import pytest
import soundfile as sf

import tts_lines as tl

FAKE_KEY = "test-key-0123456789abcdef"
LINES = tl.LINES_CSV
EXTRA = tl.EXTRA_CSV
MP3 = b"ID3fakeaudio"


class FakeResp:
    def __init__(self, data: bytes):
        self._d = data

    def read(self):
        return self._d

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


@pytest.fixture
def env(tmp_path, monkeypatch):
    reg = tmp_path / "voice_registry.json"
    shutil.copy(tl.REGISTRY, reg)
    data = json.loads(reg.read_text(encoding="utf-8"))
    data["voices"]["brahma"]["hi"]["voice_id"] = "VIDBRAHMAHI"
    reg.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(tl, "REGISTRY", reg)
    monkeypatch.setattr(tl, "OUT", tmp_path / "audio_tests")
    monkeypatch.setattr(tl, "HERE", tmp_path)  # relative_to in output paths
    monkeypatch.setenv("ELEVENLABS_API_KEY", FAKE_KEY)
    monkeypatch.setattr(tl, "measure_clip", lambda p: {"duration_s": 2.0, "trimmed_s": 1.9, "peak_db": -3.0})
    return tmp_path


def install(monkeypatch, subs, posts):
    """subs: subscription dicts (last repeats). posts: bytes (200), ('err', code, body) for an HTTP error."""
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


def test_prep_text_hindi_only():
    assert tl.prep_text("hi", "शिव को मोहित करो।") == "शिव को मोहित करो."
    assert tl.prep_text("hi", "a। b। c।") == "a. b. c."
    assert tl.prep_text("hi", "x।  ") == "x.  "
    assert tl.prep_text("en", "Enchant him. Now!") == "Enchant him. Now!"


def test_trimmed_seconds_keeps_interior_pause():
    log = ("[silencedetect] silence_start: 0\n[silencedetect] silence_end: 0.5 | silence_duration: 0.5\n"
           "[silencedetect] silence_start: 1.0\n[silencedetect] silence_end: 1.4 | silence_duration: 0.4\n"
           "[silencedetect] silence_start: 2.5\n")
    assert tl.trimmed_seconds(3.0, log) == pytest.approx(2.0)


def test_real_ffmpeg_measures_speech_between_silences(tmp_path):
    if shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None:
        pytest.skip("ffmpeg not on PATH")
    sr = 16000
    t = np.arange(int(sr * 1.0)) / sr
    tone = 0.5 * np.sin(2 * np.pi * 440 * t)
    audio = np.concatenate([np.zeros(sr // 2), tone, np.zeros(sr // 2)])
    p = tmp_path / "clip.wav"
    sf.write(p, audio, sr)
    m = tl.measure_clip(p)
    assert m["duration_s"] == pytest.approx(2.0, abs=0.05)
    assert m["trimmed_s"] == pytest.approx(1.0, abs=0.1)


def test_dry_run_hindi_prepared_text_and_planned_chars(env, monkeypatch, capsys):
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: pytest.fail("network in dry run"))
    units = ["015A", "015A_fix", "015B", "015B_fix"]
    clips = tl.plan("brahma", "hi", units, ["1.0", "1.15"], LINES, EXTRA)
    planned = sum(len(c[2]) for c in clips)
    assert tl.main(["--voice", "brahma", "--lang", "hi", "--units", ",".join(units), "--speeds", "1.0,1.15"],
                   lines_csv=LINES, extra_csv=EXTRA) == 0
    out = capsys.readouterr().out
    assert FAKE_KEY not in out
    assert "after:  शिव को मोहित करो." in out and "before: शिव को मोहित करो।" in out
    assert f"planned characters: {planned} " in out
    assert "DRY RUN" in out


def test_go_writes_mp3s_and_report(env, monkeypatch, capsys):
    rec = install(monkeypatch, [{"character_count": 1000, "character_limit": 100000},
                                {"character_count": 1100, "character_limit": 100000}],
                  [MP3, MP3])
    assert tl.main(["--voice", "brahma", "--lang", "hi", "--units", "015A,015B", "--speeds", "1.0", "--go"],
                   lines_csv=LINES, extra_csv=EXTRA) == 0
    d = env / "audio_tests" / "brahma" / "hi"
    assert (d / "015A_s1.0.mp3").read_bytes() == MP3 and (d / "015B_s1.0.mp3").exists()
    url, body = rec["posts"][0]
    assert "/v1/text-to-speech/VIDBRAHMAHI?output_format=mp3_44100_128" in url
    assert body["model_id"] == "eleven_v3" and body["voice_settings"]["speed"] == 1.0
    assert body["text"] == "शिव को मोहित करो."
    rows = list(csv.DictReader(open(env / "audio_tests" / "brahma_hi_report.csv", encoding="utf-8")))
    assert [r["unit"] for r in rows] == ["015A", "015B"]
    assert rows[0]["fit"] == "True" and rows[0]["speed_supported"] == "True" and rows[0]["words"] == "4"
    assert (env / "audio_tests" / "brahma_hi_report.md").exists()
    assert "delta=100" in (env / "audio_tests" / "credits.log").read_text(encoding="utf-8")


def test_speed_400_retries_once_without_speed(env, monkeypatch):
    err = b'{"detail":{"message":"voice_settings.speed is not supported for this model"}}'
    rec = install(monkeypatch, [{"character_count": 1000, "character_limit": 100000}],
                  [("err", 400, err), MP3])
    assert tl.main(["--voice", "brahma", "--lang", "hi", "--units", "015A", "--speeds", "1.15", "--go"],
                   lines_csv=LINES, extra_csv=EXTRA) == 0
    assert len(rec["posts"]) == 2
    assert rec["posts"][0][1]["voice_settings"]["speed"] == 1.15
    assert "speed" not in rec["posts"][1][1]["voice_settings"]
    row = next(csv.DictReader(open(env / "audio_tests" / "brahma_hi_report.csv", encoding="utf-8")))
    assert row["speed_supported"] == "False" and row["speed"] == "1.15"
    assert (env / "audio_tests" / "brahma" / "hi" / "015A_s1.15.mp3").exists()


def test_credit_guard_aborts_before_any_call(env, monkeypatch):
    rec = install(monkeypatch, [{"character_count": 98000, "character_limit": 100000}], [])
    with pytest.raises(SystemExit) as e:
        tl.main(["--voice", "brahma", "--lang", "hi", "--units", "015A", "--speeds", "1.0", "--go"],
                lines_csv=LINES, extra_csv=EXTRA)
    assert "ABORT" in str(e.value) and rec["posts"] == []


def test_plan_guard_aborts_before_any_call(env, monkeypatch):
    monkeypatch.setattr(tl, "PLAN_MAX", 10)
    rec = install(monkeypatch, [{"character_count": 0, "character_limit": 100000}], [])
    with pytest.raises(SystemExit) as e:
        tl.main(["--voice", "brahma", "--lang", "hi", "--units", "015A", "--speeds", "1.0", "--go"],
                lines_csv=LINES, extra_csv=EXTRA)
    assert "ABORT: planned" in str(e.value) and rec["subs"] == 0 and rec["posts"] == []


def test_unit_lookup_uses_fix_file_for_fix_ids(env):
    row = tl.find_line("015A_fix", "brahma", "hi", LINES, EXTRA)
    assert row["line"] == "शिव को मोहित कीजिए।"
    with pytest.raises(SystemExit):
        tl.find_line("999", "brahma", "hi", LINES, EXTRA)


def test_model_id_is_sent_and_other_model_gets_own_folder(env, monkeypatch):
    rec = install(monkeypatch, [{"character_count": 0, "character_limit": 100000},
                                {"character_count": 17, "character_limit": 100000}], [MP3])
    assert tl.main(["--voice", "brahma", "--lang", "hi", "--units", "015A", "--speeds", "1.0",
                    "--model", "eleven_multilingual_v2", "--go"], lines_csv=LINES, extra_csv=EXTRA) == 0
    body = rec["posts"][0][1]
    assert body["model_id"] == "eleven_multilingual_v2" and body["voice_settings"]["speed"] == 1.0
    assert (env / "audio_tests_eleven_multilingual_v2" / "brahma" / "hi" / "015A_s1.0.mp3").exists()
    assert not (env / "audio_tests" / "brahma" / "hi" / "015A_s1.0.mp3").exists()
    rows = list(csv.DictReader(open(env / "audio_tests_eleven_multilingual_v2" /
                                    "brahma_hi_eleven_multilingual_v2_report.csv", encoding="utf-8")))
    assert rows[0]["model"] == "eleven_multilingual_v2" and rows[0]["take"] == "1"


def test_takes_are_separate_calls_with_t1_t2_files(env, monkeypatch):
    rec = install(monkeypatch, [{"character_count": 0, "character_limit": 100000},
                                {"character_count": 34, "character_limit": 100000}], [MP3, MP3])
    assert tl.main(["--voice", "brahma", "--lang", "hi", "--units", "015A", "--speeds", "1.0",
                    "--takes", "2", "--go"], lines_csv=LINES, extra_csv=EXTRA) == 0
    d = env / "audio_tests" / "brahma" / "hi"
    assert sorted(f.name for f in d.glob("015A*.mp3")) == ["015A_s1.0_t1.mp3", "015A_s1.0_t2.mp3"]
    assert len(rec["posts"]) == 2
    rows = list(csv.DictReader(open(env / "audio_tests" / "brahma_hi_report.csv", encoding="utf-8")))
    assert [r["take"] for r in rows] == ["1", "2"]


def test_dry_run_planned_chars_include_takes_and_model(env, monkeypatch, capsys):
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: pytest.fail("network in dry run"))
    units = ["006B", "011"]
    clips = tl.plan("brahma", "hi", units, ["1.0", "1.15"], LINES, EXTRA, "eleven_multilingual_v2")
    planned = sum(len(c[2]) for c in clips) * 2
    assert tl.main(["--voice", "brahma", "--lang", "hi", "--units", ",".join(units), "--speeds", "1.0,1.15",
                    "--takes", "2", "--model", "eleven_multilingual_v2"], lines_csv=LINES, extra_csv=EXTRA) == 0
    out = capsys.readouterr().out
    assert f"planned characters: {planned} " in out and "model eleven_multilingual_v2" in out
    assert "006B_s1.0_t1.mp3 .. 006B_s1.0_t2.mp3" in out


def test_speed_ratio_uses_mean_of_takes_and_units():
    rows = [{"unit": "015A", "speed": "1.0", "trimmed_s": "2.0"}, {"unit": "015A", "speed": "1.0", "trimmed_s": "2.2"},
            {"unit": "015A", "speed": "1.15", "trimmed_s": "1.9"}, {"unit": "015A", "speed": "1.15", "trimmed_s": "2.1"},
            {"unit": "015B", "speed": "1.0", "trimmed_s": "1.0"}, {"unit": "015B", "speed": "1.15", "trimmed_s": "0.9"}]
    per_unit, per_speed = tl.summarize(rows)
    d = {(p["unit"], p["speed"]): p for p in per_unit}
    assert d[("015A", "1.0")]["mean_trimmed_s"] == pytest.approx(2.1) and d[("015A", "1.0")]["takes"] == 2
    assert d[("015A", "1.15")]["mean_trimmed_s"] == pytest.approx(2.0)
    assert d[("015A", "1.15")]["ratio_vs_base"] == pytest.approx(2.0 / 2.1, abs=1e-3)
    ratio, n = per_speed["1.15"]
    assert n == 2 and ratio == pytest.approx((2.0 / 2.1 + 0.9) / 2, abs=1e-3)
    assert "1.0" not in per_speed
