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
                    "--min-free-gb", "1", "--deadline-seconds", "21600", "--max-batch-seconds", "21600", "--requirements", REQ])
print("DRYRUN_RC", mode_ret)

m = json.loads((DIR / "colab_batches" / "reel3_all_in" / "render_manifest.json").read_text(encoding="utf-8"))
shots = {s["id"]: s for s in m["shots"]}
rows = []
for spec in bp.ALL_IN:
    _, u = None, None
    unit_images = next(x for x in json.loads(bp.MANIFEST.read_text(encoding="utf-8"))["units"] if x["unit_id"] == spec["unit"])["images"]
    images = spec.get("images") or unit_images
    raw = (bp.FIXED / "prompts" / spec["prompt"]).read_text(encoding="utf-8")
    built = bp.flat(bp.prompt_for_images(raw, images))
    sc = re.search(r"overall_soundscape: (.*?)(?: non_diegetic|$)", raw)
    ss = sc.group(1).strip() if sc else "-"
    beats = "; ".join(re.findall(r"(\d\.\d\d to \d\.\d\d) seconds", raw)[:2]) if spec["unit"] == "013" else ""
    sh = shots[spec["row"]]
    rows.append({"id": spec["row"], "unit": spec["unit"], "mode": spec["mode"], "route": spec["route"], "seed": spec["seed"],
                 "frames": sh["frames"], "images": images, "prompt": spec["prompt"], "plen": len(built), "ss": ss[:60], "beats": beats})

with open(RESULTS + "/ROW_MAP.md", "w", encoding="utf-8") as fh:
    fh.write("# reel3_all_in row map (12 rows, run order)\n\n")
    fh.write("| # | row id | unit | mode | route | seed | frames | images (Picture 1..n) | prompt file | prompt chars |\n")
    fh.write("|---|---|---|---|---|---|---|---|---|---|\n")
    for i, row in enumerate(rows, 1):
        fh.write(f"| {i} | {row['id']} | {row['unit']} | {row['mode']} | {row['route']} | {row['seed']} | {row['frames']} | "
                 f"{', '.join(row['images'])} | {row['prompt']} | {row['plen']} |\n")
with open(RESULTS + "/ROW_MAP.md", "a", encoding="utf-8") as fh:
    fh.write("\nNotes\n\n")
    fh.write("- Row 12 (SHOT-T0-D-S1001) = 001 pika6 vs row 10 (SHOT-T0-A-S1001, sing8): same refs, refvideo, prompt and seed; only the route differs.\n")
    fh.write("- Row 11 (SHOT-T0-REF-S1051) tests sheet clutter vs single pose, not resolution (crops come from the 1376 px sheets).\n")
print("ROW_MAP written", RESULTS + "/ROW_MAP.md")
print("TABLE")
for i, row in enumerate(rows, 1):
    print(f"{i}|{row['id']}|{row['unit']}|{row['mode']}|{row['route']}|{row['seed']}|{row['frames']}|{row['plen']}|{row['prompt']}|{row['ss']}|{row['beats']}")
tot = sum(r["frames"] for r in rows)
print("TOTAL_FRAMES", tot, "EST_S", round(rc.FRAME_SECONDS_ESTIMATE * tot, 1), "LIMIT_S", rc.batch_limit({r["id"]: r["frames"] for r in rows}, 21600, 21600))
