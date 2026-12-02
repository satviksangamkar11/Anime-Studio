"""Lost Child (Batuk Bhairav, Bhairava reel 2): Ref2VA clips from H3_PROMPTS_v29, stage DRAFT (ic8 -> ic8draft), previs clips as <Video 1>.
Builds only; runs nothing.  python colab_batches/lost_child_v14/build_lost_child.py [A C ...]
12-02 STRICT RULE: draft first, verify, then 2K refine. Clip B is BLOCKED until the v17 non-crossing previs exists."""
import re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "narasimha_v1"))
import build_run_a as ra

LC = "research/kala_bhairav/lost_child/"
BATCH = "lost_child_v29"
PICS = {"girl": "sheets/girl_real_clean.png", "batuk": "sheets/batuk_v2/batuk_FINAL_v4_owner.png", "puppy": "sheets/puppy_sheet.png",
        "wolves": "sheets/world_v2/W2_three_wolves.png", "forest": "sheets/world_v2/W1_forest_plate.png",
        "trishul": "sheets/trishul_sheet_clean.png", "dust": "sheets/world_v2/W4n_dust_night.png",
        "mother": "sheets/mother_real_clean.png", "village": "sheets/world_v2/W3_village_edge.png",
        "contA": "sheets/continuity/A_draft_f244.png"}
AB = ["girl", "batuk", "puppy", "wolves", "forest", "trishul", "dust"]
CLIPS = {  # id: (render_frames, picture order = <Picture N>, previs clip, picture of each <Subject k>)
    "A": (311, AB, "LC_ref_clipA_v16p.mp4", [1, 2, 3, 4, 5, 7]),
    "B": (175, AB + ["village", "contA"], "LC_ref_clipB_v17p.mp4", [1, 2, 3, 4, 5, 7, 8]),
    "C": (141, ["girl", "batuk", "puppy", "mother", "village", "trishul", "forest"], "LC_ref_clipC_v16p.mp4", [1, 2, 3, 4, 5, 7])}
SEED = 20261201


def prompts():
    s = (ra.ROOT / LC / "H3_PROMPTS_v29.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```\n(.*?)```", s, re.S)
    assert len(blocks) == 3
    return dict(zip("ABC", blocks))


def check_refvideo(path, render_frames):
    """H3 needs 17n+5 reference frames (WanGP pipeline.py:730); we require exactly the render length."""
    n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_frames", "-show_entries",
                            "stream=nb_read_frames", "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True).stdout.strip())
    assert n == render_frames and (n - 5) % 17 == 0, f"{path.name}: {n} frames, need {render_frames} on the 17n+5 grid"


def row(k, b):
    n, order, clip, subj = CLIPS[k]
    for p in order:
        assert (ra.ROOT / LC / PICS[p]).is_file(), f"clip {k}: missing picture {PICS[p]}"
    for i, pic in enumerate(subj, 1):   # the prompt itself must tie each subject to the same picture
        assert re.search(rf"<Subject {i}> is [^\n]*<Picture {pic}>", b), f"clip {k}: Subject {i} is not tied to Picture {pic} in v29"
    check_refvideo(ra.ROOT / LC / "blender/neon/ref_videos" / clip, n)
    return {"id": f"SHOT-0{1 + 'ABC'.index(k)}-D{SEED}", "mode": "ref2va", "route": "ic8", "stage": "draft", "aspect": "9:16",
            "render_frames": n, "seed": SEED, "refs": [LC + PICS[p] for p in order],
            "refvideo": LC + "blender/neon/ref_videos/" + clip, "prompt_override": b,
            "subjects": [f"<Subject {i}> is clip {k} subject {i} in <Picture {pic}>" for i, pic in enumerate(subj, 1)]}


# one batch per clip, so each clip is rendered and checked alone. 12-02 (owner): no time limit on any run.
def finish(k, b):
    """The 2K ic8 finish of clip k: same prompt, pictures, previs and seed as its draft, id without -D."""
    r = row(k, b)
    return dict(r, id=f"SHOT-0{1 + 'ABC'.index(k)}", stage="finish")


if __name__ == "__main__":
    ps = prompts()
    if sys.argv[1:] == ["full"]:   # owner 12-02 18:42: ONE notebook = B and C drafts, then the 2K finish of clip A only (B/C 2K after their drafts pass)
        ra.BATCH = f"{BATCH}_full"
        ra.build([row("B", ps["B"]), row("C", ps["C"]), finish("A", ps["A"])])
        print(f"{ra.BATCH}: built | B,C drafts then A 2K finish | NO TIME LIMIT")
        sys.exit(0)
    if sys.argv[1:] == ["rest2k"]:   # owner 12-02 22:30: 2K of C and B (B's extra girl fixed later by a zoom-in crop)
        ra.BATCH = f"{BATCH}_rest2k"
        ra.build([finish("C", ps["C"]), finish("B", ps["B"])])
        print(f"{ra.BATCH}: built | C,B 2K finishes | NO TIME LIMIT")
        sys.exit(0)
    for k in sys.argv[1:] or "AC":
        ra.BATCH = f"{BATCH}_{k}_draft"
        ra.build([row(k, ps[k])])
        print(f"{ra.BATCH}: built | DRAFT (ic8draft) | NO TIME LIMIT")
