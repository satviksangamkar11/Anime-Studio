#!/usr/bin/env python3
"""Save the Reel 3 voice previews as saved voices (paid voice-slot calls).

Dry run by default: lists the voices to save, no network, no key read.
--go: GET /v1/user/subscription (slots check), then one POST per voice; the voice_id from the
response is written into voices/voice_registry.json (status 'saved', saved_on date), atomically.
Targets: registry entries with status 'frozen-owner-pick-not-saved', a generated_voice_id and no voice_id.
"""
from __future__ import annotations

import argparse
import json
import os
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGISTRY = HERE / "voices" / "voice_registry.json"
SECRETS = Path("D:/aai work/secrets/elevenlabs")
SUBSCRIPTION = "https://api.elevenlabs.io/v1/user/subscription"
SAVE_ENDPOINT = "https://api.elevenlabs.io/v1/text-to-voice"  # as briefed; not verified against the live API
PENDING = "frozen-owner-pick-not-saved"
TIMEOUT = 180


def api_key() -> str:
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not k and SECRETS.is_dir():
        for p in sorted(SECRETS.iterdir()):
            if p.is_file():
                k = p.read_text(encoding="utf-8", errors="ignore").strip()
                break
    if len(k) < 16:
        raise SystemExit("NOT_RUN: no ElevenLabs key (set ELEVENLABS_API_KEY or put one file in the secrets folder)")
    return k


def targets(reg: dict) -> list[tuple[str, str, dict]]:
    out = []
    for voice, langs in reg["voices"].items():
        for lang, e in langs.items():
            if e.get("status") == PENDING and e.get("generated_voice_id") and not e.get("voice_id"):
                out.append((voice, lang, e))
    return out


def voice_name(voice: str, lang: str) -> str:
    return f"Reel3_{voice.capitalize()}_{lang.upper()}"


def get_json(url: str, key: str) -> dict:
    req = urllib.request.Request(url, headers={"xi-api-key": key})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read())


def post_voice(key: str, body: dict) -> dict:
    data = json.dumps(body).encode("utf-8")
    for attempt in range(4):
        req = urllib.request.Request(SAVE_ENDPOINT, data=data, method="POST",
                                     headers={"xi-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            if e.code == 409 and attempt < 3:
                print("HTTP 409: busy, waiting 5 s and retrying")
                time.sleep(5)
                continue
            raise SystemExit(f"HTTP {e.code} (stopped): {detail}")
    raise SystemExit("HTTP 409 after 3 retries (stopped)")


def write_registry(reg: dict) -> None:
    tmp = REGISTRY.with_name(REGISTRY.name + ".tmp")
    tmp.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, REGISTRY)


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--go", action="store_true", help="make the paid save calls (default: dry run)")
    a = ap.parse_args(argv)
    reg = json.loads(REGISTRY.read_text(encoding="utf-8"))
    todo = targets(reg)
    if not a.go:
        print(f"DRY RUN: {len(todo)} voice(s) to save, no network call")
        for voice, lang, e in todo:
            prompt = e["prompt"]
            assert 20 <= len(prompt) <= 1000, f"{voice} {lang} prompt length {len(prompt)}"
            print(f"- {voice_name(voice, lang)}  generated_voice_id={e['generated_voice_id']}  "
                  f"description={len(prompt)} chars  endpoint={SAVE_ENDPOINT}")
        print("Add --go to save (needs free voice slots).")
        return 0
    if not todo:
        print("nothing to save: every pending voice already has a voice_id")
        return 0
    key = api_key()
    slots = get_json(SUBSCRIPTION, key)
    used, limit = int(slots["voice_slots_used"]), int(slots["voice_limit"])
    print(f"voice slots: used {used} of {limit}; to save {len(todo)}")
    if limit - used < len(todo):
        raise SystemExit(f"ABORT: {limit - used} slot(s) left, need {len(todo)}")
    for voice, lang, e in todo:
        name = voice_name(voice, lang)
        resp = post_voice(key, {"voice_name": name, "voice_description": e["prompt"],
                                "generated_voice_id": e["generated_voice_id"]})
        vid = resp["voice_id"]
        e.update(voice_id=vid, status="saved", saved_on=date.today().isoformat())
        write_registry(reg)
        print(f"saved {name}: voice_id {vid}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
