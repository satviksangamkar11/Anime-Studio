"""Mocked tests for remix_voice.py. urllib is replaced; no network, no real key."""
from __future__ import annotations

import base64
import io
import json
import shutil
import urllib.error
import urllib.request

import pytest

import remix_voice as rv
import tts_lines as tl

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


@pytest.fixture
def env(tmp_path, monkeypatch):
    reg = tmp_path / "voice_registry.json"
    shutil.copy(rv.REGISTRY, reg)
    data = json.loads(reg.read_text(encoding="utf-8"))
    data["voices"]["brahma"]["hi"]["voice_id"] = "VIDREMIX"
    data["voices"]["brahma"]["en"]["voice_id"] = None
    reg.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(rv, "REGISTRY", reg)
    monkeypatch.setattr(rv, "OUT", tmp_path / "remix_tests" / "brahma")
    monkeypatch.setenv("ELEVENLABS_API_KEY", FAKE_KEY)
    monkeypatch.setattr(rv.time, "sleep", lambda s: None)
    monkeypatch.setattr(rv, "measure", lambda p: {"duration_s": 14.0, "trimmed_s": 12.5,
                                                  "pause_s": 1.5, "peak_db": -3.0})
    return tmp_path


def install(monkeypatch, subs, posts):
    """subs: subscription dicts (last repeats). posts: bytes-of-json (200), 'busy' (409),
    or ('err', code, body) tuples; consumed in order for each POST."""
    rec = {"posts": [], "subs": 0}

    def fake(req, timeout=None):
        if req.get_method() == "GET":
            s = subs[min(rec["subs"], len(subs) - 1)]
            rec["subs"] += 1
            return FakeResp(json.dumps(s).encode())
        rec["posts"].append((req.full_url, json.loads(req.data.decode("utf-8"))))
        item = posts.pop(0)
        if item == "busy":
            raise urllib.error.HTTPError(req.full_url, 409, "busy", {}, io.BytesIO(b'{"detail":"busy"}'))
        if isinstance(item, tuple):
            raise urllib.error.HTTPError(req.full_url, item[1], "err", {}, io.BytesIO(item[2]))
        return FakeResp(item)

    monkeypatch.setattr(urllib.request, "urlopen", fake)
    return rec


def previews_ok() -> bytes:
    return json.dumps({"previews": [
        {"generated_voice_id": f"gv{i}", "audio_base_64": base64.b64encode(b"ID3r" + bytes([i])).decode(),
         "duration_secs": 14.0 + i} for i in range(3)]}).encode("utf-8")


def test_brahma_text_hindi_and_english():
    hi = rv.brahma_text("hi")
    assert "।" not in hi and hi.startswith("दक्ष, उनकी आराधना करो.") and hi.endswith("लोकहित में विवाह करें.")
    assert 100 <= len(hi) <= 1000
    en = rv.brahma_text("en")
    assert en.startswith("Daksha, worship her. Mother of worlds") and 100 <= len(en) <= 1000


def test_dry_run_shows_voice_id_prompt_text_and_length(env, monkeypatch, capsys):
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: pytest.fail("network in dry run"))
    assert rv.main(["--lang", "hi", "--variant", "R1"]) == 0
    out = capsys.readouterr().out
    t = rv.brahma_text("hi")
    assert FAKE_KEY not in out
    assert "voice_id: VIDREMIX" in out
    assert rv.prompt_for("hi", "R1") in out
    assert t in out
    assert f"text length: {len(t)} chars" in out
    assert "guidance 2" in out


def test_go_writes_three_mp3_and_three_jsonl_rows(env, monkeypatch, capsys):
    rec = install(monkeypatch, [{"character_count": 1000, "character_limit": 100000},
                                {"character_count": 1100, "character_limit": 100000}], [previews_ok()])
    assert rv.main(["--lang", "hi", "--variant", "R1", "--go"]) == 0
    d = env / "remix_tests" / "brahma"
    assert sorted(f.name for f in d.glob("*.mp3")) == ["hi_R1_1.mp3", "hi_R1_2.mp3", "hi_R1_3.mp3"]
    rows = [json.loads(l) for l in (d / "previews.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 3
    assert set(rows[0]) == {"time", "lang", "variant", "n", "generated_voice_id", "duration_secs", "file"}
    assert rows[2]["n"] == 3 and rows[2]["generated_voice_id"] == "gv2" and rows[0]["variant"] == "R1"
    url, body = rec["posts"][0]
    assert url.endswith("/v1/text-to-voice/VIDREMIX/remix?output_format=mp3_44100_128")
    assert body == {"voice_description": rv.prompt_for("hi", "R1"), "text": rv.brahma_text("hi"),
                    "guidance_scale": 2}
    assert FAKE_KEY not in capsys.readouterr().out
    assert "delta=100" in (d / "credits.log").read_text(encoding="utf-8")


def test_guard_aborts_below_5000_before_any_post(env, monkeypatch):
    rec = install(monkeypatch, [{"character_count": 97000, "character_limit": 100000}], [])
    with pytest.raises(SystemExit) as e:
        rv.main(["--lang", "hi", "--variant", "R2", "--go"])
    assert "ABORT" in str(e.value) and rec["posts"] == []


def test_409_is_retried_then_written(env, monkeypatch):
    sleeps = []
    monkeypatch.setattr(rv.time, "sleep", lambda s: sleeps.append(s))
    rec = install(monkeypatch, [{"character_count": 0, "character_limit": 100000}], ["busy", previews_ok()])
    assert rv.main(["--lang", "hi", "--variant", "R1", "--go"]) == 0
    assert sleeps == [5] and len(rec["posts"]) == 2
    assert len(list((env / "remix_tests" / "brahma").glob("hi_R1_*.mp3"))) == 3


def test_422_stops_and_prints_body(env, monkeypatch):
    install(monkeypatch, [{"character_count": 0, "character_limit": 100000}],
            [("err", 422, b'{"detail":"bad prompt"}')])
    with pytest.raises(SystemExit) as e:
        rv.main(["--lang", "hi", "--variant", "R1", "--go"])
    assert "422" in str(e.value) and "bad prompt" in str(e.value)
    assert not (env / "remix_tests" / "brahma" / "hi_R1_1.mp3").exists()


def test_silence_intervals_total_pause():
    log = ("silence_start: 0\nsilence_end: 0.5 | silence_duration: 0.5\n"
           "silence_start: 1.0\nsilence_end: 1.4 | silence_duration: 0.4\n"
           "silence_start: 2.5\n")
    intervals = rv.silence_intervals(3.0, log)
    assert intervals == [(0.0, 0.5), (1.0, 1.4), (2.5, 3.0)]
    assert sum(e - s for s, e in intervals) == pytest.approx(1.4)
    assert tl.trimmed_seconds(3.0, log) == pytest.approx(2.0)
