"""Advisory image + text review of the SSV v4 N1 and N3 prompts with NVIDIA Nemotron 3 Nano Omni (owner 2026-11-19:
Omni with the images, thinking off, maximum output budget). One call per clip: rules + prompt + the clip's reference
pictures in the order the batch sends them + the rendered N2 frame it joins. Keys never printed.
Writes research/_review_n1n3_omni.json. Nothing is rendered or spent on Colab. Run: python research/_review_n1n3_omni.py"""
import base64
import io
import json
import random
import sys
import time
from pathlib import Path

import requests
from PIL import Image

REPO = Path(__file__).resolve().parents[1]
SCHED = Path("D:/aai work/animation_research_tool")
sys.path.insert(0, str(SCHED))
from nvidia_scheduler import URL, load_env_keys  # noqa: E402

MODEL = "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning"
MAX_TOKENS = 32768   # owner: maximum output budget
INPUTS = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/render_inputs_v4")
CLIPS4 = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/clips_v4")
RULES = (REPO / "research" / "_review_n1n3_rules.txt").read_text(encoding="utf-8")
REFS = ["P1_S1_SHIVA_FACE_2K.jpg", "P2_S2_SHIVA_FRONT_2K.jpg", "P3_S3_SHIVA_BACK_2K.jpg", "P4_V1_VASUKI_HOOD_FRONT_2K.jpg",
        "P5_V2_VASUKI_SIDE_2K.jpg", "P6_V3_VASUKI_BODY_2K.jpg", "P7_ENV_PLATE_2K.jpg"]
CLIPS = {"N1": ("N1_SUMMON.txt", REFS, "n2_frame0.jpg", "the FIRST frame of the rendered N2 clip, which comes right AFTER N1"),
         "N3": ("N3_BOW.txt", [r for r in REFS if not r.startswith("P6_")], "n2_last.jpg", "the LAST frame of the rendered N2 clip, which comes right BEFORE N3")}
EXTRA = ("\nIMAGES: the first images are the reference pictures in order (image 1 = <Picture 1>, image 2 = <Picture 2>, ...). "
         "The final image is {last}. Also check with your eyes: (a) every prompt sentence about a reference agrees with what that picture shows "
         "(sides, hand, crescent, hood, pose); (b) the reference pictures of each subject show ONE consistent design (hood, head, markings, costume), "
         "since mixed designs made a clip morph before; (c) the prompt's first or last state matches the final image as F1-F3 say. "
         "Report image-based findings the same way as text findings.\n")


def img_part(path, side=1024):
    im = Image.open(path).convert("RGB")
    im.thumbnail((side, side))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=85)
    return {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")}}


def ask(keys, parts):
    payload = {"model": MODEL, "temperature": 0.2, "max_tokens": MAX_TOKENS, "stream": False,
               "chat_template_kwargs": {"enable_thinking": False},
               "messages": [{"role": "system", "content": "/no_think"}, {"role": "user", "content": parts}]}
    last = ""
    for i in random.sample(range(len(keys)), 6):
        r = requests.post(URL, headers={"Authorization": f"Bearer {keys[i]}"}, json=payload, timeout=(15, 900))
        if r.status_code == 429:
            time.sleep(60)
            continue
        if r.status_code != 200:
            last = f"HTTP {r.status_code}: {r.text[:200]}"
            continue
        out = (r.json()["choices"][0]["message"].get("content") or "").strip()
        if out:
            return out
        last = "empty answer"
    raise RuntimeError(f"no answer after retries: {last}")


def main():
    only = sys.argv[1:]   # e.g. N1
    keys = load_env_keys(SCHED / ".env")
    res = {}
    for clip, (name, refs, frame, what) in CLIPS.items():
        if only and clip not in only:
            continue
        prompt = (INPUTS / name).read_text(encoding="utf-8")
        text = RULES + EXTRA.format(last=what) + f"\nCLIP {clip}, {len(refs)} reference pictures.\n\nPROMPT (sent to the video model as is):\n" + prompt
        parts = [{"type": "text", "text": text}] + [img_part(INPUTS / "refs" / r) for r in refs] + [img_part(CLIPS4 / frame)]
        print(clip, "images", len(parts) - 1, flush=True)
        try:
            res[clip] = ask(keys, parts)
        except Exception as exc:   # advisory: recorded, never hidden
            res[clip] = f"FAILED: {exc!r}"
    (REPO / "research" / f"_review_n1n3_omni{'_'+'_'.join(only) if only else ''}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    for k, v in res.items():
        print(k, len(v), "chars", "FAILED" if v.startswith("FAILED") else "ok")


if __name__ == "__main__":
    main()
