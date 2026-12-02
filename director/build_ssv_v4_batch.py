"""Shiva Summons Vasuki v4: Colab batches for the three new multi-shot clips (N1 SUMMON, N2 RISE, N3 BOW).
Route q30ic (owner standard 2026-11-18, playbook s.11): non-pruned Ref2VA, 30 vanilla steps + 3-step Regenerate 2K IC refiner (phase 2 only, with the LMS LoRA), 1440x2560, no speed LoRA, no cache. Same 7 reference pictures in every clip, no keyframes.
Spec: flow_outputs/shiva_summons_vasuki/render_inputs_v2/FINAL_GENERATION_SPEC_v4.md.
  python build_ssv_v4_batch.py          builds ssv_v4_n2test (N2 only, the owner-approved first test take)
  python build_ssv_v4_batch.py all      builds ssv_v4_all (N1, N2, N3)
Nothing is run or spent."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import build_h3_batch as bh  # noqa: E402
import build_ssv_batch as v1  # noqa: E402  (prompt checks, LF + checksum helpers)
import run_kaggle  # noqa: E402

INPUTS = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/render_inputs_v4")
ROUTE = "q30ic"          # owner quality standard: the director's best-quality route (checks in h3_director.check_q30ic)
RESOLUTION = "1440x2560"  # route q30ic size (9:16); master = lanczos to 1080x1920. Refs are embedded at this height too (phase 2 reads them)
REFS = ["refs/P1_S1_SHIVA_FACE_2K.jpg", "refs/P2_S2_SHIVA_FRONT_2K.jpg", "refs/P3_S3_SHIVA_BACK_2K.jpg",
        "refs/P4_V1_VASUKI_HOOD_FRONT_2K.jpg", "refs/P5_V2_VASUKI_SIDE_2K.jpg", "refs/P6_V3_VASUKI_BODY_2K.jpg",
        "refs/P7_ENV_PLATE_2K.jpg"]   # <Picture 1..7> in the prompts, same order in every clip (N1, N3)
# N2 (take 2 gate, 2026-11-18) and N3 (2026-11-19): P6 (S-curve body, the take-1 coil risk) is dropped; the environment becomes <Picture 6>
REFS_N2 = [r for r in REFS if not r.startswith("refs/P6_")]
# frames: the next legal count (107 + 17k) above the clip length at 24 fps; the edit trims the tail
SPECS = {"N1": {"id": "SHOT-911", "label": "SSV4-N1", "prompt": "N1_SUMMON.txt", "frames": 260, "seed": 9111},   # 10.644 s = 256 f
         "N2": {"id": "SHOT-912", "label": "SSV4-N2", "prompt": "N2_RISE.txt", "frames": 192, "seed": 9121},     # 7.603 s = 183 f
         "N3": {"id": "SHOT-913", "label": "SSV4-N3", "prompt": "N3_BOW.txt", "frames": 226, "seed": 9131}}      # 9.124 s = 219 f


def build_rows(root=INPUTS, keys=("N2",)):
    rows = []
    for k in keys:
        sp = SPECS[k]
        prompt = (Path(root) / sp["prompt"]).read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        if any(not line.strip() for line in prompt.split("\n")):
            raise ValueError(f"{sp['id']}: prompt has a blank line (or a trailing newline)")
        refs = REFS_N2 if k in ("N2", "N3") else REFS   # N3 shows no body: P6 dropped like N2 (2026-11-19)
        for n in range(1, len(refs) + 1):
            if f"<Picture {n}>" not in prompt:
                raise ValueError(f"{sp['id']}: <Picture {n}> missing from the prompt")
        if f"<Picture {len(refs) + 1}>" in prompt:
            raise ValueError(f"{sp['id']}: the prompt cites <Picture {len(refs) + 1}> but only {len(refs)} references are sent")
        rows.append({"id": sp["id"], "mode": "ref2va", "route": ROUTE, "aspect": "9:16", "resolution": RESOLUTION,
                     "render_frames": sp["frames"], "refs": list(refs),
                     "subjects": [f"<Subject {n}> is reference {n} in <Picture {n}>" for n in range(1, len(refs) + 1)],
                     "prompt_override": prompt, "seed": sp["seed"]})
    return rows


def build(keys=("N2",), batch="ssv_v4_n2test", root=INPUTS, folder=None, cmd_limit=5400, preflight=True):
    folder = Path(folder) if folder else HERE / "colab_batches" / batch
    rows = build_rows(root, keys)
    bh.preflight(rows, root, enabled=preflight)   # H3 preflight F1-F4, F8: refused before anything is written
    manifest = {}
    w, h = (int(v) for v in RESOLUTION.split("x"))
    run_kaggle.png_b64 = lambda path: bh.jpeg_b64(path, (w, h))
    run_kaggle.embedder = bh.jpg_embedder
    script, _ = run_kaggle.build(rows, root, batch, None, None, False, "colab", 3, manifest)
    bh.add_settings_sha(manifest, script, rows=rows, pack=root)
    folder.mkdir(parents=True, exist_ok=True)
    # harden first (its pip anchor is the plain line), then the Drive-cache patch (wheels first, model copy, clips to Drive); route q30 is in the manifest
    script = bh.split_blobs(run_kaggle.drive_patch(bh.harden(script, cmd_limit), batch, {r["route"] for r in rows}), folder)
    (folder / "run.py").write_text(script, encoding="utf-8")
    bh.write_wheel_upload(folder)
    import json
    (folder / "render_manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    (folder / "shot_specs.json").write_text(json.dumps([SPECS[k] for k in keys], indent=1), encoding="utf-8")
    v1.to_lf(folder)
    v1.write_sums(folder)
    return folder


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["n1n3"]:   # owner 2026-11-19: one run, N3 first (shorter, lands first), 9000 s per clip (N1 260 f on A100 40 GB spills VRAM to RAM)
        print("built", build(("N3", "N1"), "ssv_v4_n1n3", cmd_limit=9000))
    elif argv[:1] == ["n1"]:   # owner 2026-11-19: N1 alone after the VM loss, fresh session, RAM logged
        print("built", build(("N1",), "ssv_v4_n1", cmd_limit=9000))
    elif argv[:1] == ["all"]:
        print("built", build(("N1", "N2", "N3"), "ssv_v4_all"))
    else:
        print("built", build())
    return 0


if __name__ == "__main__":
    sys.exit(main())
