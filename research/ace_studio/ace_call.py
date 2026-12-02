"""Call the ACE-Step API the same way scripts/acestep.sh does (native mode).

Endpoints (skills/acestep/api-reference.md): GET /health, POST /release_task,
POST /query_result {"task_id_list": [id]}, GET /v1/audio?path=...
Auth: header "Authorization: Bearer <api_key>" from scripts/config.json (acestep.sh load_api_key).
The key is read from config.json only and is never printed or logged.

Usage:
  python ace_call.py health
  python ace_call.py gen <request_name> <out_stem>   (request_name = key in ACE_REEL3_REQUESTS.json)
"""
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

SKILL_CFG = Path("C:/Users/Satvik/.claude/skills/acestep/scripts/config.json")
REQ_FILE = Path("D:/aai work/anime_studio_merge/research/ace_studio/ACE_REEL3_REQUESTS.json")
OUT_DIR = Path("D:/aai work/anime_studio_merge/research/ace_studio/reel3_variants")
LOG = Path("D:/aai work/anime_studio/PROJECT_LOG.md")
PAY_WORDS = ("payment", "charge", "credit", "billing", "invoice", "subscribe", "upgrade")


def load_cfg():
    cfg = json.loads(SKILL_CFG.read_text(encoding="utf-8"))
    return cfg["api_url"].rstrip("/"), cfg.get("api_key", ""), cfg.get("generation", {})


def call(method, url, key, body=None, raw=False):
    headers = {"Content-Type": "application/json; charset=utf-8"}
    if key:
        headers["Authorization"] = "Bearer " + key
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            payload = r.read()
            return payload if raw else json.loads(payload.decode("utf-8") or "null")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} from {url.split('?')[0]}")


def log(kind, files, result):
    line = time.strftime("%m-%d %H:%M") + f" | ace-gen | {kind} | {files} | {result}\n"
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line)


def health():
    url, key, _ = load_cfg()
    res = call("GET", url + "/health", key)
    print("health:", json.dumps(res)[:300])
    log("TEST", "health", "ok")


def gen(name, stem):
    url, key, gcfg = load_cfg()
    spec = json.loads(REQ_FILE.read_text(encoding="utf-8"))[name]
    body = {
        "prompt": spec["caption"],
        "lyrics": "[inst]",
        "thinking": gcfg.get("thinking", True),
        "use_format": False,
        "use_cot_caption": gcfg.get("use_cot_caption", True),
        "use_cot_language": False,
        "vocal_language": "en",
        "audio_format": "mp3",
        "use_random_seed": True,
        "audio_duration": spec["duration"],
        "bpm": spec["bpm"],
        "key_scale": spec["key_scale"],
        "time_signature": spec["time_sig"],
        "batch_size": 1,
    }
    created = call("POST", url + "/release_task", key, body)
    text = json.dumps(created).lower()
    if any(w in text for w in PAY_WORDS):
        log("FAIL", name, "payment/credit words in release_task response: STOP")
        raise SystemExit("STOP: response mentions payment or credits; not continuing")
    task_id = (created.get("data") or {}).get("task_id") or created.get("task_id")
    if not task_id:
        raise SystemExit("no task_id in release_task response")
    result_json = None
    for _ in range(120):
        q = call("POST", url + "/query_result", key, {"task_id_list": [task_id]})
        item = (q.get("data") or [{}])[0]
        if item.get("status") == 1:
            result_json = json.loads(item["result"])
            break
        if item.get("status") == 2:
            log("FAIL", name, "task failed")
            raise SystemExit("task failed")
        time.sleep(5)
    if not result_json:
        raise SystemExit("timed out waiting for task")
    path = result_json[0]["file"]  # e.g. /v1/audio?path=...
    audio = call("GET", url + path, key, raw=True)
    ext = "mp3"
    out = OUT_DIR / f"{stem}.{ext}"
    out.write_bytes(audio)
    print("saved", out, "bytes", len(audio))
    log("TEST", f"{stem}.{ext}", f"{name} generated, {len(audio)} bytes")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "health":
        health()
    elif len(sys.argv) == 4 and sys.argv[1] == "gen":
        gen(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)
