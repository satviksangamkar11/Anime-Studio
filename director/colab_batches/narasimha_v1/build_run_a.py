"""Run A (owner 11-28): Ganesha 15 s draft (q30draft) + Narasimha S3, S6 2K finals (ic8, seeds of their approved drafts). Builds only; runs nothing.
  python colab_batches/narasimha_v1/build_run_a.py
One common pack root (anime_studio) so both stories' refs resolve with relative paths. PNG refs are embedded as full-size JPEG q95
(run_kaggle.png_b64 would shrink them to 1376 and raw PNG bytes would sit under a .jpg name); .jpg refs keep their own bytes."""
import base64, io, json, re, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_narasimha as bn
bh, h3_preflight, run_kaggle, D, HERE = bn.bh, bn.h3_preflight, bn.run_kaggle, bn.D, bn.HERE
ROOT = (D / "../../anime_studio").resolve()
NAR = "research/narasimha_reel_render_ready_2026-11-27/unpacked/shots/"
GAN = "stories/ganesha_story/"
BATCH = "run_a_ganesha_s3s6"
SEED_G = 20261128   # "fallback": True on the Ganesha row only satisfies preflight F1 (q30 family beside ic8); nothing else reads it
GREFS = ["04_bal_ganesha_handsfree_sheet.png", "05_ganesha_riding_mushak_sheet_v2.png", "11_shiva_crop_offering_mango.png",
         "10_parvati_sheet_studio.png", "09_kailash_plate_v3_highangle.png"]
SEEDS = {"SHOT-03": 1945594034, "SHOT-06": 1492694115}


def embed_bytes(path):
    p = Path(path)
    if p.suffix.lower() != ".png":
        return base64.b64encode(p.read_bytes()).decode("ascii")
    buf = io.BytesIO()
    Image.open(p).convert("RGB").save(buf, "JPEG", quality=95, subsampling=0)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def ganesha_prompt():
    lines = (ROOT / GAN / "H3_PROMPT_v4_5_2026-11-28.md").read_text(encoding="utf-8").splitlines()
    a = lines.index("subject_definitions:")
    b = max(i for i, l in enumerate(lines) if l == "non_diegetic_music:") + 2   # + the N/A line
    assert lines[b - 1] == "N/A"
    return "\n".join(lines[a:b]) + "\n"


def rows():
    g = {"id": f"SHOT-01G-D{SEED_G}", "mode": "ref2va", "route": "q30ic", "stage": "draft", "fallback": True, "aspect": "9:16", "render_frames": 362,
         "seed": SEED_G, "refs": [GAN + "refs_owner_v2_2026-11-27/" + f for f in GREFS], "prompt_override": ganesha_prompt(),
         "subjects": ["<Subject 1> is Bal Ganesha in <Picture 1>", "<Subject 2> is Mushak in <Picture 2>",
                      "<Subject 3> is Shiva in <Picture 3>", "<Subject 4> is Parvati in <Picture 4>",
                      "<Subject 5> is one natural ripe yellow mango, as held in Shiva's right hand in <Picture 3>",
                      "<Subject 6> is the raised round stone platform on Mount Kailash in <Picture 5>"]}
    out = []   # owner 11-28: Narasimha S3, S6 first (proven 124 f), Ganesha 362 f last so an OOM cannot block them
    fin = {r["id"]: r for r in json.loads((HERE / "shots_finish.json").read_text(encoding="utf-8"))}
    for k in ("SHOT-03", "SHOT-06"):
        n = k.replace("SHOT-0", "S")
        r = dict(fin[k], seed=SEEDS[k], refs=[NAR + x for x in fin[k]["refs"]],
                 prompt_override=(ROOT / NAR / n / f"{n}_prompt_v3.txt").read_text(encoding="utf-8"))
        out.append(r)
    out.append(g)
    return out


def build(rs):
    bn.PACK = ROOT
    rs = bn.dedupe([dict(r) for r in rs])
    for r in rs:
        r["prompt_override"] = re.sub(r"\n[ \t]*\n+", "\n", r["prompt_override"]).strip()
    assert not h3_preflight.check_batch(rs, base_dir=str(ROOT)), "preflight failed"
    run_kaggle.png_b64 = embed_bytes
    run_kaggle.embedder = bh.jpg_embedder
    manifest = {}
    script, _ = run_kaggle.build(rs, str(ROOT), BATCH, None, None, False, "colab", 5, manifest, drive_cache=True, mode="batch")
    bh.add_settings_sha(manifest, script, rows=rs, pack=str(ROOT))
    folder = D / "colab_batches" / BATCH
    folder.mkdir(parents=True, exist_ok=True)
    script = bh.split_blobs(bh.harden(script, mode="batch"), folder)
    (folder / "run.py").write_text(script, encoding="utf-8", newline="\n")
    bh.write_wheel_upload(folder)
    (folder / "render_manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    print("built", folder, "|", len(rs), "shots |", manifest.get("embed_mb_total"), "MB embedded")


if __name__ == "__main__":
    build(rows())
