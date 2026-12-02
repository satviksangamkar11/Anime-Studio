"""Remove the Flow corner sparkle from the Narasimha refs (main, 2026-11-27), with the frozen image system:
flow/scripts/lama_inpaint (stamps_of + sparkle_mask at remove_sparkle.THR, LaMa window, feathered blend).
Input:  .../unpacked/shots/<S>/<file>.jpg (never changed)
Output: .../unpacked/shots_clean/<S>/<file>.png (lossless) + clean_report.json. Files with no stamp are copied as-is (.jpg)."""
import json
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, "D:/aai work/anime_studio/flow/scripts")
import lama_inpaint as lama  # noqa: E402
import remove_sparkle as rs  # noqa: E402

SRC = Path("D:/aai work/anime_studio/research/narasimha_reel_render_ready_2026-11-27/unpacked/shots")
DST = SRC.parent / "shots_clean"
report, model = {}, None
for p in sorted(SRC.glob("*/*.jpg")):
    rel = p.relative_to(SRC).as_posix()
    rgb = np.array(Image.open(p).convert("RGB"))
    stamps = lama.stamps_of(rgb, rs.THR)
    out = DST / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    if not stamps:
        shutil.copy2(p, out)
        report[rel] = {"stamps": 0, "out": rel}
        continue
    model = model or lama.load_model()
    mask = lama.sparkle_mask(rgb, rs.THR)
    clean = lama.lama_blend(rgb, mask, model)
    clean = np.asarray(clean)
    out = out.with_suffix(".png")
    Image.fromarray(clean.astype(np.uint8)).save(out)
    left = lama.stamps_of(clean.astype(np.uint8), rs.THR)
    report[rel] = {"stamps": len(stamps), "mask_px": int((mask > 0).sum()), "stamps_after": len(left), "out": out.relative_to(DST).as_posix()}
(DST / "clean_report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
for k, v in report.items():
    print(k, v)
