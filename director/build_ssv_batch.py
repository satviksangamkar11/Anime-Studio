"""Shiva Summons Vasuki, route q30ic, ONE Colab batch (director/colab_batches/ssv_q30ic_v1). Three Ref2VA shots with start/end
frames and references, rendered in the order SHOT-902 (clip 2), SHOT-901 (clip 1), SHOT-903 (clip 3).
  python build_ssv_batch.py    builds the batch and writes run.py; nothing is run or spent.
Settings come from h3_director.settings_for (route q30ic), images and the wheel from build_h3_batch helpers, run.py from run_kaggle.build."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import build_h3_batch as bh  # noqa: E402
import h3_director  # noqa: E402
import run_kaggle  # noqa: E402

INPUTS = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/render_inputs_v1")
BATCH = "ssv_q30ic_v1"
RESOLUTION = h3_director.Q30IC_RES          # 1440x2560
S = ["refs/S1_SHIVA_FACE.png", "refs/S2_SHIVA_FRONT.png", "refs/S3_SHIVA_BACK.png"]   # refs/ form: builder keeps their aspect (no crop)
V = ["refs/V1_VASUKI_HOOD_F3.png", "refs/V2_VASUKI_HEAD_SIDE.png", "refs/V3_VASUKI_BODY_SIDE.png"]

# ids: check_shot_id takes SHOT-NN / SHOT-NNN only, so the owner's SSV-C1/C2/C3 labels are SHOT-901/902/903
SPECS = [
    {"id": "SHOT-902", "label": "SSV-C2", "prompt": "CLIP2_PROMPT.txt", "frames": 124, "seed": 4242,
     "start": "F2_START.png", "end": "F3_END_START.png", "refs": S + V},
    {"id": "SHOT-901", "label": "SSV-C1", "prompt": "CLIP1_PROMPT.txt", "frames": 107, "seed": 4141,
     "start": "F1_START.png", "end": None, "refs": list(S)},
    {"id": "SHOT-903", "label": "SSV-C3", "prompt": "CLIP3_PROMPT.txt", "frames": 124, "seed": 4343,
     "start": "F3_END_START.png", "end": "F4_END.png", "refs": S + V},
]


def build_rows(root=INPUTS, specs=SPECS):
    """One q30ic row per spec. Subjects are validation only here: the prompt is the flattened CLIP file (prompt_override).
    Refused: a blank line or CR in a prompt (Wan2GP reads a blank line as a second request)."""
    rows = []
    for sp in specs:
        raw = (Path(root) / sp["prompt"]).read_bytes()
        prompt = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")   # the files are CRLF; the VM gets LF (as legacy_rows does)
        if any(not line.strip() for line in prompt.split("\n")):
            raise ValueError(f"{sp['id']}: prompt has a blank line (or a trailing newline)")
        row = {"id": sp["id"], "mode": "ref2va", "route": "q30ic", "aspect": "9:16", "resolution": RESOLUTION,
               "render_frames": sp["frames"], "refs": list(sp["refs"]),
               "subjects": [f"<Subject {k}> is reference {k} in <Picture {k}>" for k in range(1, len(sp["refs"]) + 1)],
               "prompt_override": prompt, "seed": sp["seed"]}
        if sp["start"]:
            row["start"] = sp["start"]
        if sp["end"]:
            row["end"] = sp["end"]
        rows.append(row)
    return rows


def to_lf(folder):
    """LF line endings for every batch file (write_text on Windows writes CRLF; the VM and run.py checksum expect LF)."""
    for p in Path(folder).iterdir():
        if p.is_file() and b"\r\n" in (data := p.read_bytes()):
            p.write_bytes(data.replace(b"\r\n", b"\n"))


def write_sums(folder):
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}"
             for p in sorted(Path(folder).iterdir()) if p.is_file() and p.name != "SHA256SUMS"]
    (Path(folder) / "SHA256SUMS").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def build(root=INPUTS, folder=None, batch=BATCH, specs=SPECS, preflight=True):
    folder = Path(folder) if folder else HERE / "colab_batches" / batch
    rows = build_rows(root, specs)
    bh.preflight(rows, root, enabled=preflight)   # H3 preflight F1-F4, F8: refused before anything is written
    manifest = {}
    w, h = (int(v) for v in RESOLUTION.split("x"))
    run_kaggle.png_b64 = lambda path: bh.jpeg_b64(path, (w, h))
    run_kaggle.embedder = bh.jpg_embedder
    script, _ = run_kaggle.build(rows, root, batch, None, None, False, "colab", 3, manifest)  # profile 3: phase 2 ran 325 s/step on profile 5
    bh.add_settings_sha(manifest, script, rows=rows, pack=root)
    folder.mkdir(parents=True, exist_ok=True)
    script = bh.split_blobs(bh.harden(script), folder)
    (folder / "run.py").write_text(script, encoding="utf-8")
    bh.write_wheel_upload(folder)
    (folder / "render_manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    (folder / "shot_specs.json").write_text(json.dumps(specs, indent=1), encoding="utf-8")
    to_lf(folder)
    write_sums(folder)
    return folder


def main(argv=None):
    folder = build()
    print("built", folder)
    return 0


if __name__ == "__main__":
    sys.exit(main())
