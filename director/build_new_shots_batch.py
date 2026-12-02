"""Reel 2 new shots, ONE Colab batch (director/colab_batches/reel2_new2): SHOT-01N (opening, 277 frames, Ref2VA with one reference
video) and SHOT-02N (closing, 175 frames, Ref2VA). (Labels N01/N02 in the pack; ids in digits-first form, see SPECS.) Both pika6, 768x1344, no start or end picture, prompts = the pack's prompt files byte for byte.
  python build_new_shots_batch.py            builds the batch and checks run.py against the pack files; nothing is run or spent.
Reuses build_h3_batch (jpeg_b64, jpg_embedder, harden, split_blobs, shot_seed, check_refvideo, add_settings_sha, write_wheel_upload)
and run_kaggle.build. Run it on the GPU with run_colab_batch.py."""
import base64
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import build_h3_batch as bh  # noqa: E402
import run_kaggle  # noqa: E402

PACK = Path("D:/aai work/anime_studio_merge/stories/kalika_puran_bhag1/pack_reel2_new_shots")
BATCH = "reel2_new2"
RESOLUTION = "768x1344"
PREFIX = "/content/Wan2GP/inputs/"

SPECS = [
    # ids: check_shot_id only takes SHOT-NN[A] style (digits first), so SHOT-N01 is written SHOT-01N
    {"id": "SHOT-01N", "prompt": "prompt_OPENING_vref.txt", "frames": 277,
     "refs": ["refs/CHAR-BRAHMA-REF-v2_2K.png", "refs/CHAR-KAMADEVA-REF-v2_2K.png", "refs/ENV-COURT-STORM_2K.png"],
     "subjects": ["<Subject 1> is Brahma in <Picture 1>", "<Subject 2> is Kamadeva in <Picture 2>",
                  "<Subject 3> is the celestial court in <Picture 3>"],
     "refvideo": "refvideo/motion_only.mp4", "video_prompt_type": "IV-U"},
    {"id": "SHOT-02N", "prompt": "prompt_CLOSING.txt", "frames": 175,
     "refs": ["refs/CHAR-SHIVA-HERO_2K.png", "refs/CHAR-KAMADEVA-REF-v2_2K.png", "refs/CHAR-RATI-LOOK-from-SHOT004_crop.png",
              "refs/ENV-SNOW-PEAK_2K.png"],
     "subjects": ["<Subject 1> is Shiva in <Picture 1>", "<Subject 2> is Kamadeva in <Picture 2>",
                  "<Subject 3> is Rati in <Picture 3>", "<Subject 4> is the Himalayan summit in <Picture 4>"],
     "refvideo": None, "video_prompt_type": "I"},
]


def build_rows(pack, specs=SPECS):
    """One Ref2VA row per spec. The prompt is the file text as it is; a blank line (or a trailing newline) is refused, since Wan2GP
    reads a blank line as a second request (blot rule, 2026-11-09)."""
    rows = []
    for sp in specs:
        raw = (Path(pack) / sp["prompt"]).read_bytes()
        prompt = raw.decode("utf-8")
        if b"\r" in raw:
            raise ValueError(f"{sp['id']}: prompt file has CR characters")
        if any(not line.strip() for line in prompt.split("\n")):
            raise ValueError(f"{sp['id']}: prompt has a blank line (or a trailing newline)")
        row = {"id": sp["id"], "mode": "ref2va", "route": "pika6", "aspect": "9:16", "resolution": RESOLUTION,
               "render_frames": sp["frames"], "refs": list(sp["refs"]), "subjects": list(sp["subjects"]),
               "prompt_override": prompt, "seed": bh.shot_seed(sp["id"])}
        if sp["refvideo"]:
            row["refvideo"] = bh.check_refvideo(pack, sp["refvideo"])
        rows.append(row)
    return rows


def settings_of(run_py):
    """The per-shot settings dict inside run.py (inline; the image blob is the one that gets split)."""
    m = bh.SETTINGS_RE.search(Path(run_py).read_text(encoding="utf-8"))
    if not m:
        raise ValueError("settings blob not found in run.py")
    return json.loads(base64.b64decode(m.group(1)))


def verify(run_py, pack, specs=SPECS):
    """Asserts run.py holds exactly the pack's prompts and the listed refs, video, frames and picture mode. Returns the table lines."""
    settings = settings_of(run_py)
    lines = [f"{'shot':<10}{'frames':>7}{'refs':>6}{'video':>7}  prompt"]
    for sp in specs:
        s = settings[sp["id"]]
        want_prompt = (Path(pack) / sp["prompt"]).read_bytes().decode("utf-8")
        checks = {
            "prompt": s["prompt"] == want_prompt,
            "video_length": s["video_length"] == sp["frames"],
            "image_refs": len(s.get("image_refs", [])) == len(sp["refs"])
                          and all(r.endswith(Path(p).with_suffix(".jpg").as_posix().replace("/", "__"))
                                  for r, p in zip(s["image_refs"], sp["refs"])),
            "image_prompt_type": s["image_prompt_type"] == "",
            "no start or end": "image_start" not in s and "image_end" not in s,
            "resolution": s["resolution"] == RESOLUTION,
            "video_prompt_type": s["video_prompt_type"] == sp["video_prompt_type"],
            "video_guide": ("video_guide" in s) == bool(sp["refvideo"]),
        }
        if sp["refvideo"]:
            checks["video_guide"] = checks["video_guide"] and s["video_guide"] == PREFIX + "refvideo__motion_only.mp4"
        bad = [k for k, ok in checks.items() if not ok]
        if bad:
            raise AssertionError(f"{sp['id']}: settings differ from the spec: {bad}")
        lines.append(f"{sp['id']:<10}{sp['frames']:>7}{len(sp['refs']):>6}{'yes' if sp['refvideo'] else 'no':>7}  "
                     f"matches {sp['prompt']} ({len(want_prompt)} chars)")
    return lines


def to_lf(folder):
    """Every batch file gets LF line endings: write_text on Windows writes CRLF, which the run.py checksum and the VM do not expect."""
    for p in Path(folder).iterdir():
        if p.is_file():
            data = p.read_bytes()
            if b"\r\n" in data:
                p.write_bytes(data.replace(b"\r\n", b"\n"))


def write_sums(folder):
    """SHA256SUMS in sha256sum format for the batch files (run.py, upload parts, the wheel upload, the manifest)."""
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}"
             for p in sorted(Path(folder).iterdir()) if p.is_file() and p.name != "SHA256SUMS"]
    (Path(folder) / "SHA256SUMS").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def build(pack=PACK, folder=None, batch=BATCH, specs=SPECS, mode=run_kaggle.DEFAULT_MODE):
    """Writes run.py, upload_NN.py, upload_wheel.py, render_manifest.json and SHA256SUMS. Returns the batch folder. mode: batch, sequential or per-shot."""
    folder = Path(folder) if folder else HERE / "colab_batches" / batch
    rows = build_rows(pack, specs)
    manifest = {}
    w, h = (int(v) for v in RESOLUTION.split("x"))
    saved = run_kaggle.png_b64, run_kaggle.embedder   # restored below: other callers of run_kaggle must see the originals
    run_kaggle.png_b64 = lambda path: bh.jpeg_b64(path, (w, h))
    run_kaggle.embedder = bh.jpg_embedder
    try:
        script, _ = run_kaggle.build(rows, pack, batch, None, None, False, "colab", 5, manifest, mode=mode)
    finally:
        run_kaggle.png_b64, run_kaggle.embedder = saved
    bh.add_settings_sha(manifest, script, rows=rows, pack=pack)
    folder.mkdir(parents=True, exist_ok=True)
    script = bh.split_blobs(bh.harden(script, mode=mode), folder)
    (folder / "run.py").write_text(script, encoding="utf-8")
    bh.write_wheel_upload(folder)
    (folder / "render_manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    to_lf(folder)
    write_sums(folder)
    return folder


def main(argv=None):
    folder = build()
    for line in verify(folder / "run.py", PACK):
        print(line)
    print("built", folder)
    return 0


if __name__ == "__main__":
    sys.exit(main())
