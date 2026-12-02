import json
import re
import sys
from pathlib import Path

DIR = Path("D:/aai work/anime_studio_merge/director")
sys.path.insert(0, str(DIR))
import build_reel3_pilot as bp  # noqa: E402
import runner_safety as rs  # noqa: E402
import run_colab_batch as rc  # noqa: E402

rs._default_head = lambda url: 200   # STUB: no network
REQ = "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt"
RESULTS = "D:/aai work/anime_studio_merge/reel3_pack/results_all_in"

mode_ret = rc.main(["reel3_all_in", "--results", RESULTS, "--gpu", "A100", "--no-qa", "--owner-waives-canary",
                    "--min-free-gb", "1", "--requirements", REQ])
print("DRYRUN_RC", mode_ret)

m = json.loads((DIR / "colab_batches" / "reel3_all_in" / "render_manifest.json").read_text(encoding="utf-8"))
shots = {s["id"]: s for s in m["shots"]}
fixed_prompts = bp.FIXED / "prompts"
rows = []
for r_ in bp.ALL_IN:
    sh = shots[r_["row"]]
    text = (fixed_prompts / r_["prompt"]).read_text(encoding="utf-8")
    soundscape = re.search(r"overall_soundscape: (.*?)(?: non_diegetic|$)", text)
    ss = soundscape.group(1) if soundscape else "-"
    beats = ""
    if r_["unit"] == "013":
        beats = "; ".join(re.findall(r"(\d\.\d\d to \d\.\d\d) seconds", text)[:2])
    rows.append({"id": r_["row"], "unit": r_["unit"], "mode": r_["mode"], "route": r_["route"], "seed": r_["seed"],
                 "frames": sh["frames"], "plen": len(text), "ss": ss[:60], "beats": beats})

with open(RESULTS + "/ROW_MAP.md", "w", encoding="utf-8") as fh:
    fh.write("# reel3_all_in row map (10 rows, run order)\n\n")
    fh.write("| # | row id | unit | mode | route | seed | frames | prompt file | prompt chars |\n")
    fh.write("|---|---|---|---|---|---|---|---|---|\n")
    for i, (r_, row) in enumerate(zip(bp.ALL_IN, rows), 1):
        fh.write(f"| {i} | {row['id']} | {row['unit']} | {row['mode']} | {row['route']} | {row['seed']} | {row['frames']} | {r_['prompt']} | {row['plen']} |\n")
print("ROW_MAP written", RESULTS + "/ROW_MAP.md")
print("TABLE")
for i, row in enumerate(rows, 1):
    print(f"{i}|{row['id']}|{row['unit']}|{row['mode']}|{row['route']}|{row['seed']}|{row['frames']}|{row['plen']}|{row['ss']}|{row['beats']}")
print("TOTAL_FRAMES", sum(r['frames'] for r in rows), "EST_S", round(rc.FRAME_SECONDS_ESTIMATE * sum(r['frames'] for r in rows), 1))
mx = max(r['frames'] for r in rows)
print("DEADMAN_S", rs.deadman_seconds(rc.FRAME_SECONDS_ESTIMATE * mx, len(rows)), "MAX_BATCH", rc.MAX_BATCH_SECONDS)
