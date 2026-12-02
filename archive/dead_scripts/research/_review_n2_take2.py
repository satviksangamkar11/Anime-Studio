"""Advisory review of the SSV v4 N2 take 2 prompt before any render (owner 2026-11-18: cross-check with all reviewers).
Two reviewers, one slice each (prompt + rules + mistake guards, about 8 KB):
  - Nemotron 3.5 Super VL (free, NVIDIA 14-key scheduler) via h3_author.scheduler_caller
  - Dots (free, OpenRouter) via flow/scripts/dots_review.review
Writes the raw answers to research/_review_n2_take2_raw.json. Nothing is rendered or spent on Colab.
Run from anime_studio_merge: python research/_review_n2_take2.py"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "flow" / "scripts"))
from h3 import h3_author  # noqa: E402
import dots_review  # noqa: E402

PROMPT = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/render_inputs_v4/N2_RISE.txt")
NEMOTRON = "nvidia/nemotron-3.5-super-vl-120b-a12b"

ASK = ("You review an H3 Ref2VA video prompt before GPU money is spent. Report ONLY real defects that would waste the render, "
       "break a rule below, or give a wrong clip. For each: severity (high/medium/low), where (quoted words), evidence, and the exact "
       "fix in positive wording. At most 8 findings, numbered. If something is fine, do not list it. No preamble.\n")

RULES = """RULES AND PAST MISTAKES (do not repeat any of them):
1. Prompt layout: single line breaks only, no blank line, no trailing newline (Wan2GP reads a blank line as a second request).
2. Official MiniMax H3 Ref2VA format: six sections, [reference generation] tag, one retention line per subject, two style sentences before [Shot 1], detailed_description 350-500 words, [Shot N] At MM:SS.mmm cuts only for new information.
3. Write what IS shown, in positive wording (project rule). Avoid "no X" phrasing where a positive description works.
4. Every shot must state the state of each object at its end (for example the hood stays folded to the end of shot 1). Two shots must not disagree about a state.
5. Action load: Shot 1 of take 1 packed about 5 actions into 2.3 s and the hood opened early (research note, not an official limit).
6. A moving limb needs one clear timed state (for example lowers to chest height within the first second, then holds still). An undefined 'early' or 'slowly' caused an arm that never settled.
7. A reference picture that shows a pose invites that pose: say which parts of a reference are used (scales, colour) and which are not (pose).
8. Hidden parts of a subject (the body under water) must be described, or the model fills them with a coil lying on the water.
9. Screen sides: list the camera side and the screen side of each subject once; the crescent is on Shiva's own LEFT (viewer's right in front views, viewer's left in rear views). Two-shots keep the same side of the axis (no crossing the 180 degree line).
10. Era: Vedic-Puranic stone architecture only; no domes, Mughal or modern things in Puranic scenes.
11. No speakers, no tags, roar and hiss are sounds not speech.
12. Each subject appears in the retention lines it is in; the head, hood and neck count is one each.
13. Cut times must be whole frames at 24 fps; a requested cut time is not a guarantee, so the edit conforms the cut.
14. Official guide (ref-en 5.2): one or two English style sentences before [Shot 1]; detailed_description 350-500 words; distribute detail by information load.
15. Official guide (ref-en 5.3, 2.2): a Picture is only cited inside a Subject line unless it is a frame anchor; here none is a frame anchor.
16. SKILL output rule: each shot describes composition, subjects, environment, actions, camera and sound.
17. PICTURE FACTS (checked by eye, use them): P1 crescent on the viewer's right (front face). P2 front: trishula in Shiva's own left hand on the viewer's right, Shiva stands in water at the step edge. P3 rear: trishula and crescent on the viewer's left, Shiva stands on rocks at the lake shore, his right arm extended to the viewer's right. P4: hood fully spread, frontal. P5: side head in profile facing screen-right. P6: S-curve body in the air (a pose to NOT copy; only scales and belly). P7: stone temple with lamps on the screen-left shore, snowy peaks behind the lake.
18. ERA: Puranic scenes have no domes, Mughal or modern things (a water mound is not a dome).
"""


def build_prompt() -> str:
    return ASK + "\n" + RULES + "\n\nPROMPT (sent to the model as is):\n" + PROMPT.read_text(encoding="utf-8")


def nemotron(text: str) -> str:
    # the free Super model sometimes answers with only thinking (empty after strip): retry up to 3 times, never hide it
    ask = h3_author.scheduler_caller(NEMOTRON)
    last = ""
    for _ in range(3):
        last = ask(text)
        if last.strip():
            return last
    raise RuntimeError("nemotron returned an empty answer 3 times")


def dots(text: str) -> str:
    out = dots_review.review(text, [], key=None)
    return out["text"]


def main() -> None:
    text = build_prompt()
    print("review bytes", len(text.encode("utf-8")))
    calls = {"nemotron_super_vl": nemotron, "dots": dots}
    out = {}
    with ThreadPoolExecutor(2) as ex:
        futs = {k: ex.submit(f, text) for k, f in calls.items()}
        for k, fut in futs.items():
            try:
                out[k] = fut.result()
            except Exception as exc:  # advisory: a failed reviewer is recorded, not hidden
                out[k] = f"FAILED: {exc!r}"
    (REPO / "research" / "_review_n2_take2_raw.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    for k, v in out.items():
        print("=====", k)
        print(v)


if __name__ == "__main__":
    main()
