"""Advisory review of the SSV v4 N1 and N3 prompts (owner 2026-11-19: Nemotron Super, thinking off, maximum output budget).
One call per clip (prompt + rules + N2 facts, about 10 KB each), NVIDIA 14-key pool, keys never printed.
Writes research/_review_n1n3_nemotron.json. Nothing is rendered or spent on Colab.
Run: python research/_review_n1n3_nemotron.py"""
import json
import random
import sys
import time
from pathlib import Path

import requests

REPO = Path(__file__).resolve().parents[1]
SCHED = Path("D:/aai work/animation_research_tool")
sys.path.insert(0, str(SCHED))
from nvidia_scheduler import URL, load_env_keys  # noqa: E402

MODEL = "nvidia/nemotron-3.5-super-vl-120b-a12b"
MAX_TOKENS = 32768   # owner: maximum output budget
INPUTS = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/render_inputs_v4")
RULES = (REPO / "research" / "_review_n1n3_rules.txt").read_text(encoding="utf-8")
CLIPS = {"N1": ("N1_SUMMON.txt", "260 frames at 24 fps = 10.833 s; 7 pictures: P1 face, P2 front, P3 back, P4 hood, P5 side head, P6 body S-curve, P7 lake plate"),
         "N3": ("N3_BOW.txt", "226 frames = 9.417 s; 6 pictures: P1 face, P2 front, P3 back, P4 hood, P5 side head, Picture 6 = lake plate")}


def ask(keys, text):
    payload = {"model": MODEL, "temperature": 0.2, "max_tokens": MAX_TOKENS, "stream": False,
               "chat_template_kwargs": {"enable_thinking": False},
               "messages": [{"role": "system", "content": "/no_think"}, {"role": "user", "content": text}]}
    order = random.sample(range(len(keys)), len(keys))
    last = ""
    for n, i in enumerate(order[:6]):
        r = requests.post(URL, headers={"Authorization": f"Bearer {keys[i]}"}, json=payload, timeout=(15, 900))
        if r.status_code == 429:
            time.sleep(60)
            continue
        if r.status_code != 200:
            last = f"HTTP {r.status_code}"
            continue
        msg = r.json()["choices"][0]["message"]
        out = (msg.get("content") or "").strip()
        if out:
            return out
        last = "empty answer"
    raise RuntimeError(f"no answer after retries: {last}")


def main():
    only = sys.argv[1:]   # e.g. N1
    keys = load_env_keys(SCHED / ".env")
    res = {}
    for clip, (name, facts) in CLIPS.items():
        if only and clip not in only:
            continue
        prompt = (INPUTS / name).read_text(encoding="utf-8")
        text = RULES + f"\n\nCLIP {clip}: {facts}\n\nPROMPT (sent to the video model as is):\n" + prompt
        print(clip, "bytes", len(text.encode("utf-8")), flush=True)
        try:
            res[clip] = ask(keys, text)
        except Exception as exc:   # advisory: a failure is recorded, never hidden
            res[clip] = f"FAILED: {exc!r}"
    (REPO / "research" / f"_review_n1n3_nemotron{'_'+'_'.join(only) if only else ''}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    for k, v in res.items():
        print(k, len(v), "chars", "FAILED" if v.startswith("FAILED") else "ok")


if __name__ == "__main__":
    main()
