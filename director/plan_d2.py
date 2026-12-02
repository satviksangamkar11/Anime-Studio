"""Render planner for H3 system D2 (build brief D2): draft -> owner picks -> finish, plus an ESTIMATE of GPU units.
Writes JSON batch files and prints the estimate. Never runs WanGP or Colab, and never spends anything.

  python plan_d2.py drafts <shots.json> <out_dir> [--seeds N]    -> out_dir/draft_batch.json, out_dir/picks.json
  python plan_d2.py finish <shots.json> <picks.json> <out_dir>   -> out_dir/finish_batch.json
  python plan_d2.py estimate <batch.json>

Shot list: the finish shots (JSON list, same fields as h3_director). Only route ic8, or route q30ic with fallback: true,
gets drafts; other shots are skipped by drafts and by finish.
Draft seeds: unless seed_list is given, draft k (1..N) of shot ID gets int(sha256("<ID>:draft<k>")[:8], 16) % 2**31,
the same scheme as build_h3_batch.shot_seed, so reruns give the same seeds.
Every batch written is checked with h3_preflight.assert_batch before it is returned.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import h3_director as hd
from h3_preflight import assert_batch

FINISH_ROUTES = ("ic8", "q30ic")

# ESTIMATE constants: measured on one A100 run of 158 frames (KLD R04). Compute scales linearly with frames / 158;
# the session setup does not. The draft decode time is a guess.
MEASURED_FRAMES = 158
RATE_UNITS_PER_HOUR = {"A100": 6.73}
SETUP_S = 193 + 322              # session setup 193 s + model load 322 s, once per batch
STEP_S = 27.53                   # phase 1 seconds per step (measured)
PHASE1_STEPS = {"ic8draft": 8, "q30draft": 30, "ic8": 8, "q30ic": 30}   # HyperFlow 8 steps, vanilla 30 steps
PHASE2_S = 1159                  # phase 2: 2K IC, 3 steps at 1440x2560
FINISH_DECODE_S = 311            # finish decode and other
DRAFT_DECODE_S = 80              # draft decode at phase-1 size: GUESS, not measured


def _seed_for(shot_id, k):
    return int(hashlib.sha256(f"{shot_id}:draft{k}".encode("utf-8")).hexdigest()[:8], 16) % 2**31


def _is_draft_candidate(shot):
    return shot.get("route") == "ic8" or (shot.get("route") == "q30ic" and shot.get("fallback") is True)


def draft_batch(shots, seeds_per_shot=2, seed_list=None):
    """Draft entries for every finish shot that has drafts (route ic8, or q30ic with fallback: true). Each draft copies the
    shot with id <id>__draft_s<seed>, stage "draft" and its own seed; prompt, refs, frames and resolution stay unchanged."""
    seeds = list(seed_list) if seed_list is not None else None
    if seeds is not None and (not seeds or len(set(seeds)) != len(seeds)):
        raise ValueError("seed_list must hold distinct seeds")
    out = []
    for s in shots:
        if not _is_draft_candidate(s):
            continue
        if s.get("stage", "finish") == "draft":
            raise ValueError(f"{s.get('id')}: already a draft entry; draft the finish shot instead")
        sid = s["id"]
        these = seeds if seeds is not None else [_seed_for(sid, k) for k in range(1, seeds_per_shot + 1)]
        if len(set(these)) != len(these):
            raise ValueError(f"{sid}: derived draft seeds collide; pass seed_list")
        for seed in these:
            d = dict(s)
            d.update({"id": hd.draft_id(sid, seed), "stage": "draft", "seed": seed})
            out.append(d)
    if not out:
        raise ValueError("no draft candidates: need route ic8, or route q30ic with fallback: true")
    assert_batch(out)
    return out


def picks_template(draft_shots):
    """picks.json for the owner: {shot_id: {"seeds": [...], "pick": null, "fallback": false}}."""
    picks = {}
    for d in draft_shots:
        entry = picks.setdefault(hd.base_id(d["id"]), {"seeds": [], "pick": None, "fallback": False})
        entry["seeds"].append(d["seed"])
    return picks


def _candidates(shots):
    return [s for s in shots if s.get("route") in FINISH_ROUTES]


def fallback_ids(shots, picks):
    """Shot ids on the fallback path: picks say fallback true, or the shot already has fallback: true; then every shot
    of its continuity_group falls back too."""
    cands = _candidates(shots)
    fb = {s["id"] for s in cands if s.get("fallback") is True or (picks.get(s["id"]) or {}).get("fallback") is True}
    groups = {}
    for s in cands:
        if s.get("continuity_group") is not None:
            groups.setdefault(s["continuity_group"], []).append(s["id"])
    for members in groups.values():
        if any(m in fb for m in members):
            fb.update(members)
    return fb


def continuity_switches(shots, picks):
    """Shots that go to the fallback path only because of their continuity group (not by their own pick)."""
    own = {s["id"] for s in _candidates(shots) if s.get("fallback") is True or (picks.get(s["id"]) or {}).get("fallback") is True}
    return sorted(fallback_ids(shots, picks) - own)


def finish_batch(shots, picks):
    """Finish entries from the owner's picks. A picked shot keeps its prompt, refs and frames and gets the picked seed. A fallback
    shot becomes route q30ic with fallback: true; its seed is its pick if one is given, else its own seed field. A continuity
    group is all fallback or all not: continuity_switches lists the shots switched by their group."""
    cands = _candidates(shots)
    ids = [s["id"] for s in cands]
    missing = [i for i in ids if i not in picks]
    if missing:
        raise ValueError(f"no pick entry for {missing}: fill picks.json (a seed, or fallback: true)")
    unknown = sorted(set(picks) - set(ids))
    if unknown:
        raise ValueError(f"picks for shots not in this list: {unknown}")
    fb = fallback_ids(shots, picks)
    out = []
    for s in cands:
        sid, pk = s["id"], picks[s["id"]]
        d = dict(s)
        d.pop("stage", None)
        if sid in fb:
            seed = pk.get("pick")
            if seed is None:
                seed = s.get("seed")
            if seed is None:
                raise ValueError(f"{sid}: fallback shot needs a pick or a seed field")
            d.update({"route": "q30ic", "fallback": True, "seed": seed})
        else:
            seed = pk.get("pick")
            if seed is None:
                raise ValueError(f"{sid}: no pick: set the picked seed in picks.json (or fallback: true)")
            if pk.get("seeds") and seed not in pk["seeds"]:
                raise ValueError(f"{sid}: pick {seed} is not one of its drafted seeds {pk['seeds']}")
            d["seed"] = seed
        out.append(d)
    assert_batch(out)
    return out


def _eff_route(shot):
    route = shot.get("route", "pika6")
    if shot.get("stage", "finish") == "draft":
        route = hd.draft_route_for(route)
    return route


def _shot_compute(shot):
    eff = _eff_route(shot)
    if eff not in PHASE1_STEPS:
        raise ValueError(f"{shot.get('id')}: no estimate for route {eff} (estimates cover ic8, q30ic and their drafts)")
    frames = hd.frames_for_shot(shot)
    k = frames / MEASURED_FRAMES
    parts = {"phase1": PHASE1_STEPS[eff] * STEP_S * k}
    if eff.endswith("draft"):
        parts["decode"] = DRAFT_DECODE_S * k
    else:
        parts["phase2"] = PHASE2_S * k
        parts["decode"] = FINISH_DECODE_S * k
    return eff, frames, parts


def estimate_units(shots, gpu="A100", per_shot_mode=False):
    """ESTIMATE of seconds and units. The runner loads the models once per session, so by default the setup (193 + 322 s) is
    paid ONCE per batch: per-shot rows hold compute only and the batch total adds one setup line.
    per_shot_mode=True is the old runner: the setup is added to every shot row (and so to the total once per shot).
    Units = seconds / 3600 * the GPU rate (A100: 6.73 units per hour)."""
    if gpu not in RATE_UNITS_PER_HOUR:
        raise ValueError(f"no rate for gpu {gpu!r} (known: {', '.join(RATE_UNITS_PER_HOUR)})")
    rate = RATE_UNITS_PER_HOUR[gpu]
    rows = []
    for s in shots:
        eff, frames, parts = _shot_compute(s)
        secs = sum(parts.values()) + (SETUP_S if per_shot_mode else 0)
        rows.append({"id": s.get("id"), "route": eff, "frames": frames, "seconds": round(secs, 1),
                     "units": round(secs / 3600 * rate, 3), "parts_s": {k: round(v, 1) for k, v in parts.items()}})
    compute = sum(sum(_shot_compute(s)[2].values()) for s in shots)
    setup_line = 0 if per_shot_mode or not shots else SETUP_S   # one batch setup line, or the setup already inside each row
    total = compute + (SETUP_S * len(shots) if per_shot_mode else setup_line)
    return {"label": "ESTIMATE", "gpu": gpu, "rate_units_per_hour": rate, "per_shot_mode": per_shot_mode,
            "setup_s_per_batch": SETUP_S, "batch_setup_line_s": setup_line, "scaled_from_frames": MEASURED_FRAMES,
            "shots": rows, "total_seconds": round(total, 1), "total_units": round(total / 3600 * rate, 3)}


def _load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _dump(obj, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")


def _print_estimate(est):
    print(f"{est['label']} ({est['gpu']} at {est['rate_units_per_hour']} units/h, frames scaled from {est['scaled_from_frames']}):")
    for r in est["shots"]:
        print(f"  {r['id']} {r['route']} {r['frames']}f: {r['seconds']} s, {r['units']} units")
    if est["batch_setup_line_s"]:
        print(f"  batch setup (once per session): {est['batch_setup_line_s']} s")
    print(f"  total: {est['total_seconds']} s, {est['total_units']} units" + (" (per-shot setup)" if est["per_shot_mode"] else ""))


def main(argv=None):
    p = argparse.ArgumentParser(prog="plan_d2.py", description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("drafts")
    d.add_argument("shots"); d.add_argument("out_dir"); d.add_argument("--seeds", type=int, default=2)
    f = sub.add_parser("finish")
    f.add_argument("shots"); f.add_argument("picks"); f.add_argument("out_dir")
    e = sub.add_parser("estimate")
    e.add_argument("batch")
    e.add_argument("--per-shot", action="store_true", help="old runner: setup added to every shot")
    a = p.parse_args(argv)
    if a.cmd == "drafts":
        drafts = draft_batch(_load(a.shots), seeds_per_shot=a.seeds)
        out = Path(a.out_dir)
        _dump(drafts, out / "draft_batch.json")
        _dump(picks_template(drafts), out / "picks.json")
        print(f"wrote {len(drafts)} draft entries to {out / 'draft_batch.json'} and {out / 'picks.json'}")
        _print_estimate(estimate_units(drafts))
    elif a.cmd == "finish":
        shots = _load(a.shots)
        picks = _load(a.picks)
        batch = finish_batch(shots, picks)
        _dump(batch, Path(a.out_dir) / "finish_batch.json")
        print(f"wrote {len(batch)} finish entries to {Path(a.out_dir) / 'finish_batch.json'}")
        sw = continuity_switches(shots, picks)
        if sw:
            print(f"continuity groups switched to fallback: {sw}")
        _print_estimate(estimate_units(batch))
    else:
        _print_estimate(estimate_units(_load(a.batch), per_shot_mode=a.per_shot))
    return 0


if __name__ == "__main__":
    sys.exit(main())
