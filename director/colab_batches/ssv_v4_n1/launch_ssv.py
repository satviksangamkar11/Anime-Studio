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
RESULTS = Path("D:/aai work/flow_outputs/shiva_summons_vasuki/clips_v4_n1")
REQ = Path("D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt")   # Wan2GP f4cfc12 requirements (the runner's --requirements)
MIN_FREE_GB = 5                              # ponytail: owner decision D5 has no default; 5 GB chosen, confirm with owner
G4_WINDOW_S = 900                            # owner 2026-11-19: G4 first, retried up to 15 min, then A100 High-RAM
A100_WINDOW_S = 1800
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
           "--deadline-seconds", "18000", "--max-batch-seconds", "18000", "--no-qa",
           "--owner-waives-canary"]   # owner 2026-11-19: "no time or compute to run it twice" -> N1 alone after the 03:44 VM loss, no drift step
    if go:
        cmd.append("--go")
    return cmd


def session_running(gpu):
    """True when `colab sessions` lists this batch's session on that GPU."""
    out = subprocess.run(["colab", "sessions"], capture_output=True, text=True, timeout=60).stdout
    return any(NAME in line and gpu in line for line in out.splitlines())


def run_attempt(gpu, go, window, env=None):
    """Retry `colab new` (via the runner) until a session on `gpu` is listed or `window` s pass (2026-11-19: both GPUs
    answered 'Service Unavailable'). Returns the runner's code once the session ran, None if it never came up."""
    t0 = time.monotonic()
    while time.monotonic() - t0 < window:
        log(f"ATTEMPT {gpu} start: {' '.join(runner_cmd(gpu, go))}")
        proc = subprocess.Popen(runner_cmd(gpu, go), env=env)
        while proc.poll() is None:
            if session_running(gpu):
                log(f"{gpu} session is running: keep it")
                return proc.wait()
            if time.monotonic() - t0 > window:
                break
            time.sleep(10)
        if proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=120)
        subprocess.run(["colab", "stop", "-s", NAME], check=False)
        restore_drift()
        log(f"{gpu} not up (code {proc.returncode}); retry in 60 s while the window lasts")
        time.sleep(60)
    log(f"{gpu} never came up within {window} s")
    return None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--go", action="store_true")
    a = ap.parse_args(argv)
    if not a.go:
        log("DRY RUN: plan only, nothing started")
        print("1. G4 attempt:", " ".join(runner_cmd("G4", False)))
        print(f"   G4 window: {G4_WINDOW_S} s; no G4 running -> stop attempt, colab stop -s {NAME}")
        print("2. A100 High-RAM fallback (COLAB_HIGH_MEM=1, retried up to", A100_WINDOW_S, "s):", " ".join(runner_cmd("A100", False)))
        print("   (--go runs both with --go; A100 starts only after the G4 window has closed)")
        return 0
    rc = None
    global restore_drift
    drift_before = DRIFT.read_bytes() if DRIFT.exists() else None     # state before any attempt

    def restore_drift():   # an attempt that never ran spent no render: put the ledger back (2026-11-18 20:35 and 21:36)
        if drift_before is None:
            DRIFT.unlink(missing_ok=True)
        else:
            DRIFT.write_bytes(drift_before)
    try:
        rc = run_attempt("G4", True, G4_WINDOW_S)
        if rc is None:
            import os
            rc = run_attempt("A100", True, A100_WINDOW_S, dict(os.environ, COLAB_HIGH_MEM="1"))
    finally:
        subprocess.run(["colab", "stop", "-s", NAME], check=False)
        log(f"launcher finished rc={rc}; colab stop -s {NAME} issued")
    return rc or 0


if __name__ == "__main__":
    sys.exit(main())
