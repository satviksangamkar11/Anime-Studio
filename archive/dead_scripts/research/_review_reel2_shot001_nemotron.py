"""One advisory review pass of the reel 2 SHOT-001 render package by Nemotron 3.5 Super VL (free, NVIDIA 14-key scheduler).
Two slices of about 10 KB (CLAUDE.md: bigger inputs burn every token thinking). Writes the raw answers to
research/_review_reel2_shot001_nemotron_raw.json; the triage is written by hand into REEL2_SHOT001_RENDER_REVIEW_2026-11-12.md.
Run from anime_studio_merge: python research/_review_reel2_shot001_nemotron.py"""
import base64
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from h3 import h3_author  # noqa: E402

MODEL = "nvidia/nemotron-3.5-super-vl-120b-a12b"
PACK = REPO / "stories/kalika_puran_bhag1/pack_reel2_v24"
BATCH = REPO / "director/colab_batches/reel2_shot001"

ASK = ("You review a video render package before GPU money is spent. Report ONLY real defects that would waste the render, "
       "break a rule below, or give a wrong clip. For each: severity (high/medium/low), where (file and line or quoted words), "
       "evidence (quote), and the exact fix. At most 8 findings, numbered. If something is fine, do not list it. No preamble.\n")
PICTURE = ("START PICTURE (described by the author, 768x1344 crop): golden concentric lotus-petal steps in the clouds; far back a raised "
           "lotus throne on a round dais, three black carved pillars; Brahma small and far, standing left of the throne, four heads with "
           "crowns, four arms (rosary, book, water pot, lotus), white dhoti, mouth closed; Kamadeva near, screen right, kneeling on both "
           "knees, palms pressed together at the chest, crown, flower garland, black dhoti, looking up-left toward Brahma, a tear on his "
           "cheek, mouth closed; a green flower-wrapped bow lies across his knees with one pink petal on it. No text. Gold, white and "
           "charcoal palette.")
RULES1 = ("RULES: one picture only (start-only route S); every person's lips stay closed (the voice is added later from a separate file "
          "starting at 0.6 s); exactly the cast of the blocking sheet; no extra figures, creatures or objects; sound notes are noun phrases "
          "of sounds whose source is visible, never a creature doing something; no time ranges; no blank line; exactly one camera sentence; "
          "no duplicate sentence; Kamadeva kneels the whole shot.")


def slice1():
    row = next(r for r in json.loads((PACK / "shots.json").read_text(encoding="utf-8")) if r["id"] == "SHOT-001")
    keep = {k: row[k] for k in ("id", "action", "per_second_directives", "continuity_handoff", "camera", "hook_type")}
    return (ASK + RULES1 + "\n\n" + PICTURE + "\n\nBLOCKING SHEET (single source per shot):\n"
            + (PACK / "blocking/SHOT-001.json").read_text(encoding="utf-8")
            + "\n\nSHOT ROW (writer output):\n" + json.dumps(keep, ensure_ascii=False)
            + "\n\nCOMPILED PROMPT (sent to the model as is):\n" + (BATCH / "prompt_SHOT-001.txt").read_text(encoding="utf-8"))


def slice2():
    run = (BATCH / "run.py").read_text(encoding="utf-8")
    m = re.search(r'b64decode\("([A-Za-z0-9+/=]+)"\)\)\.items', run)
    settings = json.loads(base64.b64decode(m.group(1)))
    settings["SHOT-001"]["prompt"] = "<the compiled prompt, reviewed separately>"
    run = run.replace(m.group(1), "<SETTINGS_BASE64: decoded below>")
    readme = (BATCH / "README_RUN.md").read_text(encoding="utf-8")
    cmds = readme[readme.index("## Commands"):readme.index("## C. Checks")]
    return (ASK + "RULES: the runner must start within 3 minutes (colab ls /content shows out/), save the clip to the PC the minute it "
            "exists, stop the session after, never leave a billable session; Wan2GP reads a blank line in a prompt as a second request; "
            "a colab exec payload above 7 MB hangs (parts of 3 MB); GPU G4 only; never --logtostderr; the start-only route sends no end picture.\n\n"
            "run.py (on the VM):\n" + run + "\n\nDECODED SETTINGS:\n" + json.dumps(settings, indent=1)
            + "\n\nrender_manifest.json:\n" + (BATCH / "render_manifest.json").read_text(encoding="utf-8")
            + "\n\nREADME command section:\n" + cmds)


def main():
    ask = h3_author.scheduler_caller(MODEL)
    slices = {"S1_prompt": slice1(), "S2_runner": slice2()}
    for k, v in slices.items():
        print(k, len(v.encode("utf-8")), "bytes")
    with ThreadPoolExecutor(2) as ex:
        futs = {k: ex.submit(ask, v) for k, v in slices.items()}
        out = {}
        for k, f in futs.items():
            try:
                out[k] = f.result()
            except Exception as exc:   # an advisory pass: a failed slice is recorded, not hidden
                out[k] = f"FAILED: {exc!r}"
    (REPO / "research/_review_reel2_shot001_nemotron_raw.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    for k, v in out.items():
        print("=====", k)
        print(v)


if __name__ == "__main__":
    main()
