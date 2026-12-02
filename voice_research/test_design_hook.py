"""Mocked tests for design_hook.py. No real network: urllib.request.urlopen is replaced."""
from __future__ import annotations

import base64
import io
import json
import re
import urllib.error
import urllib.request
from pathlib import Path

import pytest

import design_hook as dh

MD = dh.HERE / "VOICE_ELEVENLABS_GENERATION_LIST_EN_HI_2026-11-15.md"
FAKE_KEY = "test-key-0123456789abcdef"


def md_prompts() -> dict:
    md = MD.read_text(encoding="utf-8")
    sec = md[md.index("## 3. NARRATOR"):md.index("## Which variant when")]
    out = {"hi": {}, "en": {}}
    for lang, var, body in re.findall(r"^(Hindi|English) ([ABC])\b[^\n]*\n```\n(.*?)\n```", sec, re.S | re.M):
        out["hi" if lang == "Hindi" else "en"][var] = body
    return out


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
    monkeypatch.setattr(dh, "OUT", tmp_path / "hook_tests")
    monkeypatch.setattr(dh, "VOICE_TESTS", tmp_path / "voice_tests")
    monkeypatch.setattr(dh, "VOICE_TESTS_PACE2", tmp_path / "voice_tests_pace2")
    monkeypatch.setenv("ELEVENLABS_API_KEY", FAKE_KEY)
    monkeypatch.setattr(dh.time, "sleep", lambda s: None)
    state = {"count": 1000, "limit": 100000, "posts": [], "sub_calls": 0}
    return state


def install(monkeypatch, state, post_script):
    """post_script: list of 'busy' or a previews dict, consumed in order for each POST."""
    def fake_urlopen(req, timeout=None):
        assert timeout == 180
        if req.get_method() == "POST":
            state["posts"].append(json.loads(req.data.decode("utf-8")))
            item = post_script.pop(0)
            if item == "busy":
                raise urllib.error.HTTPError(req.full_url, 409, "Conflict", {}, io.BytesIO(b'{"detail":"busy"}'))
            return FakeResp(json.dumps(item).encode("utf-8"))
        state["sub_calls"] += 1
        if state["sub_calls"] > 1:
            state["count"] += 500  # credits consumed by the call
        return FakeResp(json.dumps({"character_count": state["count"], "character_limit": state["limit"]}).encode())
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)


def previews_ok() -> dict:
    return {"previews": [
        {"generated_voice_id": f"gv{i}", "audio_base_64": base64.b64encode(b"ID3fake" + bytes([i])).decode(),
         "media_type": "audio/mpeg", "duration_secs": 10.0 + i} for i in range(3)], "text": "x"}


def test_dry_run_has_no_key(monkeypatch, capsys):
    monkeypatch.setenv("ELEVENLABS_API_KEY", FAKE_KEY)
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: pytest.fail("network in dry run"))
    assert dh.main(["--lang", "hi", "--variant", "A"]) == 0
    out = capsys.readouterr().out
    assert FAKE_KEY not in out
    assert "DRY RUN" in out and "eleven_ttv_v3" in out and "guidance: 30" in out


def test_prompts_json_equals_md_blocks():
    saved = json.loads(dh.PROMPTS.read_text(encoding="utf-8"))
    parsed = md_prompts()
    assert saved == parsed
    for lang in ("hi", "en"):
        for var in "ABC":
            assert 20 <= len(saved[lang][var]) <= 1000


def test_short_text_is_padded():
    short = "Brahma softened Kamadeva's curse, and his bride Rati was reunited with him at last."
    assert len(short) < 100
    text, appended = dh.hook_text("en", short)
    assert appended == dh.PAD["en"]
    assert text == short + dh.PAD["en"]
    assert len(text) >= 100
    # the real hook texts are already long enough, so nothing is appended
    assert dh.hook_text("en") == (dh.HOOK["en"], "")
    assert dh.hook_text("hi") == (dh.HOOK["hi"], "")


def test_mocked_200_writes_three_mp3_and_three_jsonl(env, monkeypatch, tmp_path):
    install(monkeypatch, env, [previews_ok()])
    assert dh.main(["--lang", "en", "--variant", "B", "--go"]) == 0
    files = sorted(dh.OUT.glob("en_B_g30_*.mp3"))
    assert [f.name for f in files] == ["en_B_g30_1.mp3", "en_B_g30_2.mp3", "en_B_g30_3.mp3"]
    assert files[0].read_bytes() == b"ID3fake\x00"
    rows = [json.loads(l) for l in (dh.OUT / "previews.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 3
    assert rows[0]["lang"] == "en" and rows[0]["variant"] == "B" and rows[0]["guidance"] == 30
    assert rows[2]["n"] == 3 and rows[2]["generated_voice_id"] == "gv2" and rows[2]["duration_secs"] == 12.0
    assert env["posts"][0]["auto_generate_text"] is False and env["posts"][0]["model_id"] == "eleven_ttv_v3"
    assert FAKE_KEY not in (dh.OUT / "credits.log").read_text(encoding="utf-8")
    assert "delta=500" in (dh.OUT / "credits.log").read_text(encoding="utf-8")


def test_existing_mp3_is_never_overwritten(env, monkeypatch):
    dh.OUT.mkdir(parents=True)
    (dh.OUT / "en_B_g30_1.mp3").write_bytes(b"keep")
    install(monkeypatch, env, [previews_ok()])
    dh.main(["--lang", "en", "--variant", "B", "--go"])
    assert (dh.OUT / "en_B_g30_1.mp3").read_bytes() == b"keep"
    assert (dh.OUT / "en_B_g30_1_2.mp3").exists()


def test_credit_guard_aborts_below_5000(env, monkeypatch):
    env["count"] = 98000  # 2000 left
    install(monkeypatch, env, [])
    with pytest.raises(SystemExit) as e:
        dh.main(["--lang", "en", "--variant", "A", "--go"])
    assert "ABORT" in str(e.value)
    assert env["posts"] == []


def test_mocked_409_then_200_retries(env, monkeypatch):
    sleeps = []
    monkeypatch.setattr(dh.time, "sleep", lambda s: sleeps.append(s))
    install(monkeypatch, env, ["busy", previews_ok()])
    assert dh.main(["--lang", "hi", "--variant", "C", "--go"]) == 0
    assert len(env["posts"]) == 2
    assert sleeps == [5]
    assert len(list(dh.OUT.glob("hi_C_g30_*.mp3"))) == 3


def md_voice_sections() -> dict:
    md = MD.read_text(encoding="utf-8")
    cut = {"brahma": ("## 1. BRAHMA", "## 2. YOGANIDRA"), "yoganidra": ("## 2. YOGANIDRA", "## 3. NARRATOR")}
    out = {}
    for voice, (a, b) in cut.items():
        sec = md[md.index(a):md.index(b)]
        prompts = {"hi": {}, "en": {}}
        for lang, var, body in re.findall(r"^(Hindi|English) ([ABC])\b[^\n]*\n```\n(.*?)\n```", sec, re.S | re.M):
            prompts["hi" if lang == "Hindi" else "en"][var] = body
        previews = {}
        for lang, body in re.findall(r"Shared preview, (Hindi|English):\n`([^`]*)`", sec):
            previews["hi" if lang == "Hindi" else "en"] = body
        out[voice] = (prompts, previews)
    return out


def test_voice_parsing_matches_md():
    saved = json.loads(dh.VOICE_PROMPTS.read_text(encoding="utf-8"))
    previews = json.loads(dh.VOICE_PREVIEWS.read_text(encoding="utf-8"))
    md = md_voice_sections()
    assert set(saved) == {"narrator", "brahma", "yoganidra"}
    assert saved["narrator"] == md_prompts()
    for voice in ("brahma", "yoganidra"):
        prompts, prev = md[voice]
        assert saved[voice] == prompts
        assert previews[voice] == prev
        assert len(prev) == 2 and all(len(prev[l]) >= 100 for l in prev)
        assert all(len(prev[l]) <= 1000 for l in prev)
    assert sum(len(v) for v in saved["brahma"].values()) == 6 and len(saved["yoganidra"]["en"]) == 3


@pytest.mark.parametrize("voice,lang,guidance", [("narrator", "hi", 30), ("brahma", "hi", 33),
                                                 ("yoganidra", "en", 35), ("brahma", "en", 33)])
def test_dry_run_each_voice(voice, lang, guidance, capsys):
    assert dh.main(["--voice", voice, "--lang", lang, "--variant", "B"]) == 0
    out = capsys.readouterr().out
    assert FAKE_KEY not in out
    assert f"voice: {voice}" in out and f"guidance: {guidance}" in out
    expected = dh.preview_text(voice, lang)[0]
    assert expected in out
    assert "DRY RUN" in out


def test_dry_run_default_guidance_and_override(capsys):
    dh.main(["--voice", "yoganidra", "--lang", "hi", "--variant", "A", "--guidance", "28"])
    assert "guidance: 28" in capsys.readouterr().out


def test_brahma_go_writes_three_mp3_in_voice_tests(env, monkeypatch):
    install(monkeypatch, env, [previews_ok()])
    assert dh.main(["--voice", "brahma", "--lang", "hi", "--variant", "A", "--go"]) == 0
    d = dh.VOICE_TESTS / "brahma"
    names = sorted(f.name for f in d.glob("*.mp3"))
    assert names == ["hi_A_g33_1.mp3", "hi_A_g33_2.mp3", "hi_A_g33_3.mp3"]
    assert not (dh.OUT / "hi_A_g33_1.mp3").exists()
    assert env["posts"][0]["guidance_scale"] == 33
    assert env["posts"][0]["text"] == json.loads(dh.VOICE_PREVIEWS.read_text(encoding="utf-8"))["brahma"]["hi"]
    rows = (d / "previews.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(rows) == 3 and '"voice"' not in rows[0]
    assert (d / "credits.log").exists()


def pace2_prompts():
    return json.loads(dh.PACE2["prompts"].read_text(encoding="utf-8"))


def pace2_previews():
    return json.loads(dh.PACE2["previews"].read_text(encoding="utf-8"))


def test_pace2_files_are_well_formed():
    p, v = pace2_prompts(), pace2_previews()
    for voice in ("narrator", "brahma"):
        for lang in ("hi", "en"):
            assert set(p[voice][lang]) == {"P", "Q"}
            assert 20 <= len(p[voice][lang]["P"]) <= 1000 and 20 <= len(p[voice][lang]["Q"]) <= 1000
            assert 100 <= len(v[voice][lang]) <= 1000


def test_dry_run_pace2_narrator_hi_P(capsys):
    assert dh.main(["--set", "pace2", "--voice", "narrator", "--lang", "hi", "--variant", "P"]) == 0
    out = capsys.readouterr().out
    assert FAKE_KEY not in out
    assert "set: pace2" in out and "guidance: 30" in out and "DRY RUN" in out
    assert pace2_previews()["narrator"]["hi"] in out
    assert pace2_prompts()["narrator"]["hi"]["P"] in out
    assert "appended: ''" in out  # pace2 never pads


@pytest.mark.parametrize("args", [
    ["--set", "pace2", "--voice", "nobody", "--lang", "hi", "--variant", "P"],
    ["--set", "pace2", "--voice", "brahma", "--lang", "hi", "--variant", "Z"],
    ["--voice", "narrator", "--lang", "hi", "--variant", "P"],
])
def test_pace2_rejects_wrong_combos(args):
    with pytest.raises(SystemExit):
        dh.main(args)


def test_brahma_pace2_go_writes_three_mp3_in_voice_tests_pace2(env, monkeypatch):
    install(monkeypatch, env, [previews_ok()])
    assert dh.main(["--set", "pace2", "--voice", "brahma", "--lang", "hi", "--variant", "P", "--go"]) == 0
    d = dh.VOICE_TESTS_PACE2 / "brahma"
    assert sorted(f.name for f in d.glob("*.mp3")) == ["hi_P_g33_1.mp3", "hi_P_g33_2.mp3", "hi_P_g33_3.mp3"]
    assert not (dh.VOICE_TESTS / "brahma").exists()
    assert env["posts"][0]["text"] == pace2_previews()["brahma"]["hi"]
    assert env["posts"][0]["voice_description"] == pace2_prompts()["brahma"]["hi"]["P"]
    assert len((d / "previews.jsonl").read_text(encoding="utf-8").splitlines()) == 3
    assert (d / "credits.log").exists()


def test_dry_run_pace2_yoganidra_en_R(capsys):
    assert dh.main(["--set", "pace2", "--voice", "yoganidra", "--lang", "en", "--variant", "R"]) == 0
    out = capsys.readouterr().out
    assert FAKE_KEY not in out
    assert "guidance: 35" in out and "set: pace2" in out and "DRY RUN" in out
    assert pace2_previews()["yoganidra"]["en"] in out
    assert pace2_prompts()["yoganidra"]["en"]["R"] in out


def test_yoganidra_pace2_go_writes_three_mp3(env, monkeypatch):
    install(monkeypatch, env, [previews_ok()])
    assert dh.main(["--set", "pace2", "--voice", "yoganidra", "--lang", "hi", "--variant", "R", "--go"]) == 0
    d = dh.VOICE_TESTS_PACE2 / "yoganidra"
    assert sorted(f.name for f in d.glob("*.mp3")) == ["hi_R_g35_1.mp3", "hi_R_g35_2.mp3", "hi_R_g35_3.mp3"]
    assert env["posts"][0]["guidance_scale"] == 35
    assert env["posts"][0]["text"] == pace2_previews()["yoganidra"]["hi"]
    assert env["posts"][0]["voice_description"] == pace2_prompts()["yoganidra"]["hi"]["R"]
