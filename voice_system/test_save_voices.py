"""Mocked tests for save_voices.py. urllib.request.urlopen is replaced; no network, no real key."""
from __future__ import annotations

import io
import json
import shutil
import urllib.error
import urllib.request

import pytest

import save_voices as sv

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
def reg_copy(tmp_path, monkeypatch):
    # temp copy with the four Reel 3 previews reset to pending, independent of the live registry state
    p = tmp_path / "voice_registry.json"
    reg = json.loads(sv.REGISTRY.read_text(encoding="utf-8"))
    for voice in ("brahma", "yoganidra"):
        for lang in ("en", "hi"):
            e = reg["voices"][voice][lang]
            e.update(status=sv.PENDING, voice_id=None)
            e.pop("saved_on", None)
    p.write_text(json.dumps(reg, ensure_ascii=False, indent=2), encoding="utf-8")
    monkeypatch.setattr(sv, "REGISTRY", p)
    monkeypatch.setenv("ELEVENLABS_API_KEY", FAKE_KEY)
    monkeypatch.setattr(sv.time, "sleep", lambda s: None)
    return p


def install(monkeypatch, subs, posts):
    """subs: subscription dicts returned in order (last one repeats). posts: dict (200), bytes-free
    ("err", code, body) tuples, or the string 'busy' (409), consumed in order for each POST."""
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
        return FakeResp(json.dumps(item).encode())

    monkeypatch.setattr(urllib.request, "urlopen", fake)
    return rec


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def test_dry_run_lists_four_voices_and_no_key(reg_copy, monkeypatch, capsys):
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: pytest.fail("network in dry run"))
    before = reg_copy.read_bytes()
    assert sv.main([]) == 0
    out = capsys.readouterr().out
    assert FAKE_KEY not in out
    names = [line.split()[1] for line in out.splitlines() if line.startswith("- Reel3_")]
    assert names == ["Reel3_Brahma_EN", "Reel3_Brahma_HI", "Reel3_Yoganidra_EN", "Reel3_Yoganidra_HI"]
    assert reg_copy.read_bytes() == before


def test_go_saves_each_voice_and_updates_registry(reg_copy, monkeypatch, capsys):
    rec = install(monkeypatch, [{"voice_slots_used": 3, "voice_limit": 10}],
                  [{"voice_id": f"V{i}"} for i in range(4)])
    assert sv.main(["--go"]) == 0
    out = capsys.readouterr().out
    assert FAKE_KEY not in out
    names = [json.loads(json.dumps(b))["voice_name"] for _, b in rec["posts"]]
    assert names == ["Reel3_Brahma_EN", "Reel3_Brahma_HI", "Reel3_Yoganidra_EN", "Reel3_Yoganidra_HI"]
    assert all(url == sv.SAVE_ENDPOINT for url, _ in rec["posts"])
    assert rec["posts"][0][1]["generated_voice_id"] == "TJsu61TYSbb2hrtPp7TL"
    reg = load(reg_copy)
    for voice, lang in [("brahma", "en"), ("brahma", "hi"), ("yoganidra", "en"), ("yoganidra", "hi")]:
        e = reg["voices"][voice][lang]
        assert e["status"] == "saved" and e["voice_id"].startswith("V") and e["saved_on"]
    assert reg["voices"]["narrator"]["en"]["status"] == "frozen"
    assert not reg_copy.with_name(reg_copy.name + ".tmp").exists()


def test_second_go_saves_nothing(reg_copy, monkeypatch, capsys):
    install(monkeypatch, [{"voice_slots_used": 3, "voice_limit": 10}], [{"voice_id": f"V{i}"} for i in range(4)])
    sv.main(["--go"])
    rec = install(monkeypatch, [{"voice_slots_used": 7, "voice_limit": 10}], [])
    assert sv.main(["--go"]) == 0
    assert rec["posts"] == [] and rec["subs"] == 0
    assert "nothing to save" in capsys.readouterr().out


def test_slot_guard_aborts_before_any_save(reg_copy, monkeypatch):
    rec = install(monkeypatch, [{"voice_slots_used": 9, "voice_limit": 10}], [])
    with pytest.raises(SystemExit) as e:
        sv.main(["--go"])
    assert "ABORT" in str(e.value) and rec["posts"] == []
    assert all(not load(reg_copy)["voices"][v][l].get("voice_id") for v, l in
               [("brahma", "en"), ("brahma", "hi"), ("yoganidra", "en"), ("yoganidra", "hi")])


def test_409_is_retried_then_saved(reg_copy, monkeypatch):
    sleeps = []
    monkeypatch.setattr(sv.time, "sleep", lambda s: sleeps.append(s))
    rec = install(monkeypatch, [{"voice_slots_used": 0, "voice_limit": 10}],
                  ["busy", {"voice_id": "A1"}, {"voice_id": "A2"}, {"voice_id": "A3"}, {"voice_id": "A4"}])
    assert sv.main(["--go"]) == 0
    assert sleeps == [5] and len(rec["posts"]) == 5
    assert load(reg_copy)["voices"]["brahma"]["en"]["voice_id"] == "A1"


def test_422_stops_and_registry_is_untouched(reg_copy, monkeypatch):
    install(monkeypatch, [{"voice_slots_used": 0, "voice_limit": 10}],
            [("err", 422, b'{"detail":"bad description"}')])
    with pytest.raises(SystemExit) as e:
        sv.main(["--go"])
    assert "422" in str(e.value) and "bad description" in str(e.value)
    assert load(reg_copy)["voices"]["brahma"]["en"]["voice_id"] is None
