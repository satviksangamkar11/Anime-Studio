"""ONE Opus cross-check of the SSV v4 N2 take 2 prompt (owner 2026-11-18: 'cross check with Opus, once').
Makes exactly one Claude call (opus, medium effort) through h3_author.claude_caller. Writes the answer to
research/_opus_n2_take2_once.md. Nothing is rendered or spent on Colab. Run once only.
Run from anime_studio_merge: python research/_opus_n2_take2_once.py"""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from h3 import h3_author  # noqa: E402

PROMPT = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/render_inputs_v4/N2_RISE.txt")
TAKE1 = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/clips_v4/N2_TAKE1_RESEARCH.md")
OUT = REPO / "research" / "_opus_n2_take2_once.md"

ASK = """You are the single cross-check before a paid GPU render of a 7.6 second H3 Ref2VA shot (N2, Shiva and Vasuki).
Question from the owner: IS EVERY GAP COVERED?

Check the take 2 prompt below against the four failures of take 1 and against the official-style rules. For each item answer
COVERED / PARTLY / NOT COVERED with one line of evidence (quote the prompt words). Then list any NEW gap you see (cut timing,
frame counts, retention lines, camera sides, picture use, era, word count 350-500, no blank lines, positive wording), with severity
and the exact fix. Be strict and short. No preamble. Mark anything you cannot verify from the text as UNVERIFIED.

Known open items the owner must know: (a) Dots reviewer returned HTTP 401 (key rejected), so only Nemotron Super VL reviewed;
(b) the cut timing failure (cut 2 at frame 105 instead of 109 in take 1) is NOT fixed by wording, the edit must conform it;
(c) the body under water is described only as hidden; whether that is enough to stop a coil is not known until a render.
"""


def main() -> None:
    body = (ASK
            + "\n\nTAKE 1 FAILURES (research report, confirmed on the render):\n" + TAKE1.read_text(encoding="utf-8")
            + "\n\nTAKE 2 PROMPT (N2_RISE.txt, sent as is):\n" + PROMPT.read_text(encoding="utf-8"))
    print("bytes", len(body.encode("utf-8")))
    ask = h3_author.claude_caller("opus", effort="medium")
    answer = ask(body)
    OUT.write_text(answer, encoding="utf-8")
    print(answer)


if __name__ == "__main__":
    main()
