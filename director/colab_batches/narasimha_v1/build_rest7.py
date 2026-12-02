"""Owner 11-27: the 2K finals not covered by the Satvik run (S3/S6 drafts and S1 are done there).
Queue: S8A, S8B first, then S4, S5, S7A, S7B, S2 (S2 may also finish on Satvik; kept so it is sure). Same seeds and prompts as build_final8."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_narasimha as bn
H = Path(__file__).resolve().parent
P = bn.PACK
NEW = {"SHOT-08A": "S8A/Picture1_s8a_lap_claws_raised_v2_9x16.jpg", "SHOT-08B": "S8B/Picture1_s8b_4arm_body_on_lap_v2_9x16.jpg"}
V3 = ("SHOT-08A", "SHOT-08B")
ORDER = ["SHOT-08A", "SHOT-08B", "SHOT-07B"]   # 11-27: S1 S2 S4 S5 S7A finished on the Satvik run


def prompt(k):
    n = k.replace("SHOT-0", "S")
    return (P / n / f"{n}_prompt_{'v3' if k in V3 else 'v2'}.txt").read_text(encoding="utf-8")


drafts = {r["id"].split("-D")[0]: r for r in json.loads((H / "drafts" / "draft_batch.json").read_text(encoding="utf-8"))}
rows = []
for s in json.loads((H / "shots_finish.json").read_text(encoding="utf-8")):
    k = s["id"]
    if k not in ORDER:
        continue
    d = drafts[k]
    refs = [NEW[k]] + list(d["refs"][1:]) if k in NEW else list(d["refs"])
    rows.append(dict(s, seed=d["seed"], refs=refs, subjects=d["subjects"], prompt_override=prompt(k)))
rows.sort(key=lambda r: ORDER.index(r["id"]))
assert [r["id"] for r in rows] == ORDER
bn.build(rows, "narasimha_v2_rest7")
