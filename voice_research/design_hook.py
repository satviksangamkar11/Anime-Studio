"""Reel 3 voice design: ElevenLabs Voice Design previews of a preview line.

Dry run by default (no network, no key read). --go makes the paid call (credits).
  python design_hook.py --voice narrator|brahma|yoganidra --lang en|hi --variant A|B|C [--guidance N] [--go]
Prompts: voice_prompts.json (parsed from the generation list). Previews: voice_previews.json for
brahma/yoganidra; narrator uses the hook line (HOOK, padded to 100 characters if short).
Defaults: guidance narrator 30, brahma 33, yoganidra 35.
Output: narrator -> hook_tests/; others -> voice_tests/<voice>/. Each folder gets
<lang>_<variant>_g<guidance>_<n>.mp3, previews.jsonl and credits.log. Existing mp3 files are never overwritten.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROMPTS = HERE / "narrator_prompts.json"
VOICE_PROMPTS = HERE / "voice_prompts.json"
VOICE_PREVIEWS = HERE / "voice_previews.json"
OUT = HERE / "hook_tests"
VOICE_TESTS = HERE / "voice_tests"
VOICE_TESTS_PACE2 = HERE / "voice_tests_pace2"
PACE2 = {"prompts": HERE / "voice_prompts_pace2.json", "previews": HERE / "voice_previews_pace2.json"}
SECRETS = Path("D:/aai work/secrets/elevenlabs")
ENDPOINT = "https://api.elevenlabs.io/v1/text-to-voice/design?output_format=mp3_44100_128"
SUBSCRIPTION = "https://api.elevenlabs.io/v1/user/subscription"
MODEL = "eleven_ttv_v3"
TIMEOUT = 180
CREDIT_MIN = 5000
MIN_CHARS, MAX_CHARS = 100, 1000
VOICES = ("narrator", "brahma", "yoganidra")
DEFAULT_GUIDANCE = {"narrator": 30, "brahma": 33, "yoganidra": 35}
HOOK = {
    "en": "Last time, Brahma softened Kamadeva's curse. Kamadeva, the god of love, was reunited with his bride, Rati.",
    "hi": "पिछली बार, ब्रह्मा जी ने कामदेव का शाप हल्का किया था। प्रेम के देवता कामदेव अपनी वधू रति से फिर मिल गए थे।",
}
PAD = {"en": " But Shiva wanted no wife.", "hi": " लेकिन शिव जी विवाह नहीं करना चाहते थे।"}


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


def hook_text(lang: str, text: str | None = None) -> tuple[str, str]:
    """Return (text to send, appended part). Pads short narrator text to the API minimum of 100 characters."""
    t = HOOK[lang] if text is None else text
    appended = ""
    if len(t) < MIN_CHARS:
        appended = PAD[lang]
        t += appended
    if not MIN_CHARS <= len(t) <= MAX_CHARS:
        raise SystemExit(f"text length {len(t)} outside {MIN_CHARS}-{MAX_CHARS}")
    return t, appended


def preview_text(voice: str, lang: str, set_name: str | None = None) -> tuple[str, str]:
    if set_name is None and voice == "narrator":
        return hook_text(lang)
    src = PACE2["previews"] if set_name else VOICE_PREVIEWS  # pace2 set: no padding
    t = json.loads(src.read_text(encoding="utf-8"))[voice][lang]
    if not MIN_CHARS <= len(t) <= MAX_CHARS:
        raise SystemExit(f"{voice} {lang} preview length {len(t)} outside {MIN_CHARS}-{MAX_CHARS}")
    return t, ""


def out_dir(voice: str, set_name: str | None = None) -> Path:
    if set_name:
        return VOICE_TESTS_PACE2 / voice
    return OUT if voice == "narrator" else VOICE_TESTS / voice


def build_body(prompts: dict, voice: str, lang: str, variant: str, guidance: int,
               set_name: str | None = None) -> tuple[dict, str, str]:
    text, appended = preview_text(voice, lang, set_name)
    body = {
        "voice_description": prompts[lang][variant],
        "text": text,
        "model_id": MODEL,
        "guidance_scale": guidance,
        "auto_generate_text": False,
    }
    return body, text, appended


def get_json(url: str, key: str) -> dict:
    req = urllib.request.Request(url, headers={"xi-api-key": key})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read())


def credits(key: str) -> tuple[int, int]:
    d = get_json(SUBSCRIPTION, key)
    return int(d["character_count"]), int(d["character_limit"])


def post_design(key: str, body: dict) -> dict:
    data = json.dumps(body).encode("utf-8")
    for attempt in range(4):
        req = urllib.request.Request(ENDPOINT, data=data, method="POST",
                                     headers={"xi-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            if e.code == 409 and attempt < 3:
                print("HTTP 409: generation in progress, waiting 5 s and retrying")
                time.sleep(5)
                continue
            if e.code == 422:
                raise SystemExit(f"HTTP 422 validation error: {detail}")
            raise SystemExit(f"HTTP {e.code}: {detail}")
    raise SystemExit("HTTP 409 after 3 retries")


def free_name(d: Path, stem: str) -> Path:
    p = d / f"{stem}.mp3"
    k = 2
    while p.exists():
        p = d / f"{stem}_{k}.mp3"
        k += 1
    return p


def go(voice: str, lang: str, variant: str, guidance: int, body: dict, set_name: str | None = None) -> None:
    key = api_key()
    before, limit = credits(key)
    if limit - before < CREDIT_MIN:
        raise SystemExit(f"ABORT: only {limit - before} credits left (need {CREDIT_MIN})")
    resp = post_design(key, body)
    after, _ = credits(key)
    d = out_dir(voice, set_name)
    d.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().isoformat(timespec="seconds")
    for n, prev in enumerate(resp["previews"], 1):
        path = free_name(d, f"{lang}_{variant}_g{guidance}_{n}")
        path.write_bytes(base64.b64decode(prev["audio_base_64"]))
        row = {"time": stamp, "lang": lang, "variant": variant, "guidance": guidance, "n": n,
               "generated_voice_id": prev["generated_voice_id"], "duration_secs": prev["duration_secs"],
               "file": str(path)}
        with (d / "previews.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        print(f"{path} duration {prev['duration_secs']} s")
    line = f"{stamp} voice={voice} lang={lang} variant={variant} before={before} after={after} delta={after - before}"
    with (d / "credits.log").open("a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"credits: before {before}, after {after}, delta {after - before}")


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--voice", default="narrator", choices=VOICES)
    ap.add_argument("--lang", required=True, choices=["en", "hi"])
    ap.add_argument("--variant", required=True, help="A, B or C; P or Q with --set pace2")
    ap.add_argument("--set", dest="set_name", choices=["pace2"], default=None)
    ap.add_argument("--guidance", type=int, default=None, help="default: narrator 30, brahma 33, yoganidra 35")
    ap.add_argument("--go", action="store_true", help="make the paid call (default: dry run)")
    a = ap.parse_args(argv)
    if a.set_name:
        pj = json.loads(PACE2["prompts"].read_text(encoding="utf-8"))
        pv = json.loads(PACE2["previews"].read_text(encoding="utf-8"))
        if a.variant not in pj.get(a.voice, {}).get(a.lang, {}) or a.lang not in pv.get(a.voice, {}):
            ap.error(f"--set pace2 has no {a.voice} / {a.lang} / {a.variant} (see voice_prompts_pace2.json)")
    elif a.variant not in ("A", "B", "C"):
        ap.error("variant must be A, B or C (P or Q needs --set pace2)")
    guidance = DEFAULT_GUIDANCE[a.voice] if a.guidance is None else a.guidance
    src = PACE2["prompts"] if a.set_name else VOICE_PROMPTS
    prompts = json.loads(src.read_text(encoding="utf-8"))[a.voice]
    body, text, appended = build_body(prompts, a.voice, a.lang, a.variant, guidance, a.set_name)
    if not a.go:
        if a.set_name:
            print(f"set: {a.set_name}")
        print(f"voice: {a.voice}\nlang: {a.lang}\nvariant: {a.variant}\ndescription length: {len(body['voice_description'])}")
        print(f"text: {text}\nappended: {appended!r}\nguidance: {guidance}")
        print(f"endpoint: {ENDPOINT}\nbody:\n{json.dumps(body, ensure_ascii=False, indent=2)}")
        print("DRY RUN: nothing sent. Add --go to make the call.")
        return 0
    go(a.voice, a.lang, a.variant, guidance, body, a.set_name)
    return 0


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")  # Hindi text: the Windows console is cp1252 otherwise
    raise SystemExit(main())
