"""Build the Narasimha D2 Colab batches (main, 2026-11-27). Nothing is run or spent.
  python colab_batches/narasimha_v1/build_narasimha.py
Batches: narasimha_v1_canary (draft SHOT-01, one shot: CLAUDE.md "ONE SHOT FIRST"), narasimha_v1_drafts (the other 9 drafts).
Same steps as build_h3_batch.main, but rows come from our JSON, refs keep their own bytes (no resize/crop: the sheets are
landscape 1376x768, jpeg_b64 would only keep aspect for a folder named refs), and drive_cache=True (Drive wan2gp_cache)."""
import base64
import json
import sys
from pathlib import Path

D = Path(__file__).resolve().parents[2]          # director/
sys.path.insert(0, str(D))
import build_h3_batch as bh  # noqa: E402
import h3_preflight  # noqa: E402
import run_kaggle  # noqa: E402

PACK = (D / "../../anime_studio/research/narasimha_reel_render_ready_2026-11-27/unpacked/shots").resolve()
HERE = Path(__file__).resolve().parent


def dedupe(rows):
    """The same sheet sits in every shot folder (S1/Picture2_02_..., S6/Picture3_02_...): point every copy with the same bytes at
    its first path, so it is embedded once (run_kaggle MAX_EMBED_MB). Slot order and picture numbers stay as they are."""
    import hashlib
    first = {}
    for r in rows:
        out = []
        for ref in r["refs"]:
            h = hashlib.sha256((PACK / ref).read_bytes()).hexdigest()
            out.append(first.setdefault(h, ref))
        r["refs"] = out
    return rows


def build(rows, batch):
    rows = dedupe([dict(r) for r in rows])
    import re
    for r in rows:   # CLAUDE.md BIG MISTAKES: Wan2GP reads a blank line as a second request; the director's own format has none (h3_director.py:289)
        r["prompt_override"] = re.sub(r"\n[ \t]*\n+", "\n", r["prompt_override"]).strip()
    assert not h3_preflight.check_batch(rows, base_dir=str(PACK)), "preflight failed"
    run_kaggle.png_b64 = lambda path: base64.b64encode(Path(path).read_bytes()).decode("ascii")
    run_kaggle.embedder = bh.jpg_embedder
    manifest = {}
    script, _ = run_kaggle.build(rows, str(PACK), batch, None, None, False, "colab", 5, manifest, drive_cache=True, mode="batch")
    bh.add_settings_sha(manifest, script, rows=rows, pack=str(PACK))
    folder = D / "colab_batches" / batch
    folder.mkdir(parents=True, exist_ok=True)
    script = bh.split_blobs(bh.harden(script, mode="batch"), folder)
    (folder / "run.py").write_text(script, encoding="utf-8", newline="\n")
    bh.write_wheel_upload(folder)
    (folder / "render_manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    print("built", folder, "|", len(rows), "shots |", manifest.get("embed_mb_total"), "MB embedded")


if __name__ == "__main__":
    drafts = json.loads((HERE / "drafts" / "draft_batch.json").read_text(encoding="utf-8"))
    # canary done 11-27 (A100, 1.36 units). v2 prompts for S1/S3/S8A (owner notes): S1 is redrawn, so the batch holds all 10
    build(drafts, "narasimha_v1_drafts")
