"""Redraw batch (11-27): S3, S6, S8A, S8B drafts (ic8draft) with v3 prompts; S8A/S8B slot 1 = owner's new first frames (watermark removed)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_narasimha as bn
H = Path(__file__).resolve().parent
P = bn.PACK
NEW = {"SHOT-08A": "S8A/Picture1_s8a_lap_claws_raised_v2_9x16.jpg", "SHOT-08B": "S8B/Picture1_s8b_4arm_body_on_lap_v2_9x16.jpg"}
rows = []
for s in json.loads((H / "drafts" / "draft_batch.json").read_text(encoding="utf-8")):
    k = s["id"].split("-D")[0]
    if k not in ("SHOT-03", "SHOT-06", "SHOT-08A", "SHOT-08B"):
        continue
    n = k.replace("SHOT-0", "S")
    s = dict(s, prompt_override=(P / n / f"{n}_prompt_v3.txt").read_text(encoding="utf-8"))
    if k in NEW:
        s["refs"] = [NEW[k]] + list(s["refs"][1:])
    rows.append(s)
assert len(rows) == 4
# owner 11-27: the 2K finals of the last two shots in the same session, same seed as their drafts (queue order: 4 drafts, then 8A, 8B finals)
seeds = {r["id"].split("-D")[0]: r["seed"] for r in rows}
for s in json.loads((H / "shots_finish.json").read_text(encoding="utf-8")):
    if s["id"] in ("SHOT-08A", "SHOT-08B"):
        n = s["id"].replace("SHOT-0", "S")
        rows.append(dict(s, seed=seeds[s["id"]], prompt_override=(P / n / f"{n}_prompt_v3.txt").read_text(encoding="utf-8"),
                         refs=[NEW[s["id"]]] + list(s["refs"][1:])))
assert len(rows) == 6
bn.build(rows, "narasimha_v2_redraw4")
