"""Kaal Bhairava part C (owner 12-01): one 15 s Ref2VA draft (q30ic route, stage draft = q30draft, 704x1280, 362 f) with the
owner's 3 refs + the 14.7 s choreography video as <Video 1>. Same proven path as the Ganesha 362 f draft (build_run_a.py). Builds only.
  python colab_batches/kaal_bhairava_c/build_kaal_c.py"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "narasimha_v1"))
import build_narasimha as bn
bh, h3_preflight, run_kaggle, D = bn.bh, bn.h3_preflight, bn.run_kaggle, bn.D
ROOT = (D / "../../anime_studio").resolve()
PK = "research/kala_bhairav/kaal_bhairava_reel/h3_pack_v2/mahakaal_bhairava_minimax_h3_pack_v2/"
BATCH = "kaal_bhairava_c"
SEED = 20261201
HERE = Path(__file__).resolve().parent


def rows():
    prompt = (HERE / "PROMPT_PART_C_v5.txt").read_text(encoding="utf-8")
    return [{"id": f"SHOT-01K-D{SEED}", "mode": "ref2va", "route": "q30ic", "stage": "draft", "aspect": "9:16", "render_frames": 362,
             "seed": SEED, "prompt_override": prompt,
             "refs": [PK + "01_references/Picture_1_Front_Hero_Cosmic_Ocean.jpg", PK + "01_references/Picture_2_CloseUp_Portrait.jpg",
                      PK + "01_references/Picture_3_ThreeQuarter_FullBody.jpg"],
             "refvideo": PK + "02_video_and_audio/Video_1_Ref_00m06.8s_to_00m21.5s_14.7s.mp4",
             "subjects": ["<Subject 1> is Mahakaal Bhairava (face <Picture 2>, three-quarter <Picture 3>) in <Picture 1>",
                          "<Subject 2> is the cosmic ocean setting (also <Picture 3>) in <Picture 1>"]}]


def build(rs):
    bn.PACK = ROOT
    rs = [dict(r) for r in rs]
    for r in rs:
        r["prompt_override"] = re.sub(r"\n[ \t]*\n+", "\n", r["prompt_override"]).strip()
    probs = h3_preflight.check_batch(rs, base_dir=str(ROOT))
    assert not probs, "preflight failed: %s" % probs
    run_kaggle.embedder = bh.jpg_embedder
    manifest = {}
    script, _ = run_kaggle.build(rs, str(ROOT), BATCH, None, None, False, "colab", 5, manifest, drive_cache=True, mode="batch")
    bh.add_settings_sha(manifest, script, rows=rs, pack=str(ROOT))
    folder = HERE
    script = bh.split_blobs(bh.harden(script, cmd_limit=9000, mode="batch"), folder)   # owner 12-01: must not time out (A100 est ~3300 s, G4 unmeasured)
    (folder / "run.py").write_text(script, encoding="utf-8", newline="\n")
    bh.write_wheel_upload(folder)
    (folder / "render_manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    print("built", folder, "|", len(rs), "shot |", manifest.get("embed_mb_total"), "MB embedded")


if __name__ == "__main__":
    build(rows())
