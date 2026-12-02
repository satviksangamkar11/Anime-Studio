"""Launcher for batch ssv_q30ic_v1: try G4 first; if no G4 session is running within G4_WINDOW_S, stop that attempt and start A100 at once.
No parallel G4 + A100. Every attempt is logged to launch_log.txt in this folder.
  python launch_ssv.py            dry run: prints the plan and the commands, starts nothing
  python launch_ssv.py --go       LIVE: spends compute units. Start it detached (Start-Process), not from an open chat.
The runner (run_colab_batch.py) stops its own session at the end and on errors; this launcher also runs `colab stop` for its
session name in a finally block, so a stray session is stopped even when the runner crashes."""
import argparse
import datetime
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIRECTOR = HERE.parent.parent
BATCH = HERE.name
RESULTS = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/clips_v4")
REQ = Path("D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt")   # Wan2GP f4cfc12 requirements (the runner's --requirements)
MIN_FREE_GB = 5                              # ponytail: owner decision D5 has no default; 5 GB chosen, confirm with owner
G4_WINDOW_S = 180                            # owner: G4 answer within about 3 minutes, else A100 at once
DRIFT = RESULTS / "drift_log.json"
LOG = HERE / "launch_log.txt"
NAME = BATCH.replace("_", "-")


def log(msg):
    line = f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
    print(line, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def runner_cmd(gpu, go):
    cmd = [sys.executable, str(DIRECTOR / "run_colab_batch.py"), BATCH, "--results", str(RESULTS), "--gpu", gpu,
           "--min-free-gb", str(MIN_FREE_GB), "--requirements", str(REQ),
           "--deadline-seconds", "10800", "--no-qa",
           "--owner-waives-canary",   # owner order 2026-11-18: "I want 3 in a go"
           "--drift-step", "route_change"]   # SHOT-912 was rendered before (take 1, route q30): this re-render changes the route only
    if go:
        cmd.append("--go")
    return cmd


def g4_running():
    """True when `colab sessions` lists this batch's session with Hardware G4."""
    out = subprocess.run(["colab", "sessions"], capture_output=True, text=True, timeout=60).stdout
    return any(NAME in line and "G4" in line for line in out.splitlines())


def run_attempt(gpu, go):
    log(f"ATTEMPT {gpu} start: {' '.join(runner_cmd(gpu, go))}")
    proc = subprocess.Popen(runner_cmd(gpu, go))
    if gpu != "G4":
        return proc.wait()
    t0 = time.monotonic()
    while time.monotonic() - t0 < G4_WINDOW_S:
        if proc.poll() is not None:
            log(f"G4 attempt ended early with code {proc.returncode}")
            return proc.returncode
        if g4_running():
            log("G4 session is running: keep G4")
            return proc.wait()
        time.sleep(10)
    log(f"G4 not running within {G4_WINDOW_S} s: stopping this attempt, starting A100")
    proc.terminate()
    proc.wait(timeout=120)
    subprocess.run(["colab", "stop", "-s", NAME], check=False)
    return None          # signal the fallback


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--go", action="store_true")
    a = ap.parse_args(argv)
    if not a.go:
        log("DRY RUN: plan only, nothing started")
        print("1. G4 attempt:", " ".join(runner_cmd("G4", False)))
        print(f"   G4 window: {G4_WINDOW_S} s; no G4 running -> stop attempt, colab stop -s {NAME}")
        print("2. A100 fallback:", " ".join(runner_cmd("A100", False)))
        print("   (--go runs both with --go; A100 starts only after the G4 window has closed)")
        return 0
    rc = None
    drift_before = DRIFT.read_bytes() if DRIFT.exists() else None     # state before any attempt
    try:
        rc = run_attempt("G4", True)
        if rc is None:
            # G4 never ran, so that attempt spent no render: put the drift ledger back, else the A100 attempt is refused (2026-11-18 20:35 and 21:36)
            if drift_before is None:
                DRIFT.unlink(missing_ok=True)
            else:
                DRIFT.write_bytes(drift_before)
            log("G4 never ran: drift_log.json restored to its state before the G4 attempt")
            rc = run_attempt("A100", True)
    finally:
        subprocess.run(["colab", "stop", "-s", NAME], check=False)
        log(f"launcher finished rc={rc}; colab stop -s {NAME} issued")
    return rc or 0


if __name__ == "__main__":
    sys.exit(main())
