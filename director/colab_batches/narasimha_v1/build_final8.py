"""Owner 11-27: one session = drafts of the 2 regenerated shots (S3, S6, v3, no upgrade) + 2K finals (ic8, same seed as the draft the owner saw)
of S1, S2, S4, S5, S7A, S7B (v2 prompts = their drafts) and S8A, S8B (v3 prompts + owner's new first frames)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_narasimha as bn
H = Path(__file__).resolve().parent
P = bn.PACK
NEW = {"SHOT-08A": "S8A/Picture1_s8a_lap_claws_raised_v2_9x16.jpg", "SHOT-08B": "S8B/Picture1_s8b_4arm_body_on_lap_v2_9x16.jpg"}
V3 = ("SHOT-03", "SHOT-06", "SHOT-08A", "SHOT-08B")
def prompt(k):
    n = k.replace("SHOT-0", "S")
    return (P / n / f"{n}_prompt_{'v3' if k in V3 else 'v2'}.txt").read_text(encoding="utf-8")
drafts = {r["id"].split("-D")[0]: r for r in json.loads((H / "drafts" / "draft_batch.json").read_text(encoding="utf-8"))}
rows = [dict(drafts[k], prompt_override=prompt(k)) for k in ("SHOT-03", "SHOT-06")]
for s in json.loads((H / "shots_finish.json").read_text(encoding="utf-8")):
    k = s["id"]
    if k in ("SHOT-03", "SHOT-06"):
        continue
    d = drafts[k]
    refs = [NEW[k]] + list(d["refs"][1:]) if k in NEW else list(d["refs"])
    rows.append(dict(s, seed=d["seed"], refs=refs, subjects=d["subjects"], prompt_override=prompt(k)))
assert len(rows) == 10
bn.build(rows, "narasimha_v2_final8")
