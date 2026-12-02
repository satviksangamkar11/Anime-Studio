"""ONE Opus review before the N2 q30ic Colab run (owner 2026-11-18: 'ask Opus review ... no fault when we start the run').
Exactly one Claude call (opus, medium) through h3_author.claude_caller. Writes research/_opus_ssv_run_gate_once.md.
Nothing is started, rendered or spent. Run once only.
Run from anime_studio_merge: python research/_opus_ssv_run_gate_once.py"""
import base64
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from h3 import h3_author  # noqa: E402

BATCH = REPO / "director" / "colab_batches" / "ssv_v4_n2q30ic"
PROMPT = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/render_inputs_v4/N2_RISE.txt")
OUT = REPO / "research" / "_opus_ssv_run_gate_once.md"

ASK = """You are the single gate review before a PAID GPU render (Colab, Wan2GP H3 Ref2VA). Owner: 'no fault when we start the run'.
Decide GO or NO-GO for the batch below. List every fault that could waste units, produce a wrong clip, or break the run, with
severity, evidence (quote the file, the setting or the line) and the exact fix. Check especially:
1. Route and settings vs the owner's quality standard (route q30ic: non-pruned Ref2VA, 30 + 3 Regenerate 2K IC, CFG 1, shift 12, no speed LoRA, no cache, 1440x2560).
2. Prompt vs the official H3 Ref2VA guide: six sections, 350-500 words, one or two style sentences before [Shot 1], [Shot N] At MM:SS.mmm, each shot states sound, retention markers, no blank line.
3. Prompt vs the pictures (P1 crescent viewer-right front; P2 trishula left hand; P3 rear: rocks at the shore, trishula viewer-left; P4 hood spread; P6 S-curve body = pose risk; P7 temple screen-left).
4. Runner guards from our incident log: start proof within 3 minutes, copy clips to the PC as they land, stop the session after, no --logtostderr, prompt with no blank line, run.py small enough for 3 MB parts.
5. Launcher: G4 first; an automatic A100 fallback after 180 s is a paid choice the owner must accept. Say whether that is acceptable or must be changed.
6. Drive is not mounted in run.py; the model downloads (about 60 GB) are expected. Say whether that blocks the run.
Be strict and short. No preamble. Mark anything you cannot verify from the text as UNVERIFIED.
"""


def decoded_settings() -> dict:
    run = (BATCH / "run.py").read_text(encoding="utf-8")
    m = re.search(r'b64decode\("([A-Za-z0-9+/=]+)"\)\)\.items', run)
    return json.loads(base64.b64decode(m.group(1)))


def main() -> None:
    settings = decoded_settings()
    s = settings["SHOT-912"]
    s_view = {k: v for k, v in s.items() if k != "prompt"}
    body = (ASK
            + "\n\nDECODED SETTINGS (SHOT-912, prompt removed):\n" + json.dumps(s_view, indent=1, ensure_ascii=False)
            + "\n\nPROMPT (N2_RISE.txt, sent as is):\n" + PROMPT.read_text(encoding="utf-8")
            + "\n\nBATCH FILES: " + ", ".join(p.name for p in sorted(BATCH.iterdir()))
            + "\n\nrender_manifest.json:\n" + (BATCH / "render_manifest.json").read_text(encoding="utf-8")
            + "\n\nLAUNCHER: G4 window 180 s, then A100 automatically; results to flow_outputs/shiva_summons_vasuki/clips_v4.")
    print("bytes", len(body.encode("utf-8")))
    ask = h3_author.claude_caller("opus", effort="medium")
    answer = ask(body)
    OUT.write_text(answer, encoding="utf-8")
    print("written", OUT)


if __name__ == "__main__":
    main()
