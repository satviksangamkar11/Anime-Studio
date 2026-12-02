"""Run any built Colab batch (director/colab_batches/<batch>/run.py) with the official `colab` CLI. DRY RUN unless --go (a real run spends units).
  python run_colab_batch.py BATCH --results OUT_DIR                  -> prints the commands only
  python run_colab_batch.py BATCH --results OUT_DIR --go --gpu G4    -> runs them (spends units)
Sequence (render pre-flight review 2026-11-09, blot RULE 28): usage, new, `exec -f run.py` as a background process, PROOF within 180 s that the
script started on the VM (`ls /content` shows out/), else kill the exec and stop the session at once; wait for the run; list + download every
file; stop. The session is stopped on EVERY exit path except one: once the script has started and the clips are still on the VM, a failed
download keeps the session (stopping it would delete the clips) and prints the stop command. Never --logtostderr."""
import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "t0_pack"))
import run_t0_colab as t0  # noqa: E402
import runner_safety as rs  # noqa: E402
sys.path.insert(0, str(HERE.parent))     # repo root: the h3 package (render_controller, fallback_policy)
import chain_step  # noqa: E402
import post_fetch_qa  # noqa: E402
from h3 import fallback_policy as fp  # noqa: E402
from h3.asset_manifest import atomic_write_json  # noqa: E402
from h3.render_controller import DRIFT_ORDER, record_drift_step, render_allowed  # noqa: E402

# clip_qa knows route S (no end keyframe) and SE only; the start-only and reference variants map onto them
QA_ROUTE = {"S": "S", "REF_S": "S", "SE": "SE", "REF_SE": "SE", "SOFT_SE": "SE"}

ENV = {**os.environ, "MSYS_NO_PATHCONV": "1"}
COLAB = os.environ["COLAB_CMD"].split("|") if os.environ.get("COLAB_CMD") else ["colab"]   # 11-27: a second account runs through its own CLI wrapper     # Git Bash would turn /content into C:/Program Files/Git/content
EXEC_TIMEOUT = 6 * 3600    # exec --timeout is an IDLE limit (seconds)
PROOF_SECONDS = 180
HF_TOKEN_FILE = "D:/aai work/secrets/huggingface/hf_token.txt"    # one line, never printed or logged; a missing file means no token (429 retries only)
CLI_TIMEOUT = 600               # seconds for any single colab command except the long exec of run.py
CLIP_POLL_SECONDS = 60         # how often finished clips are copied to this PC while the render runs
MIN_CLIP_BYTES = 50_000         # a smaller mp4 is not a finished clip
MAX_PART_MB = 3.0               # owner decision D6 (2026-11-11): no script size cap; every upload part <= 3 MiB
WAN2GP_GIT = "https://github.com/deepbeepmeep/Wan2GP.git"
FRAME_SECONDS_ESTIMATE = 0.75   # dead-man estimate in seconds per frame (W-11)
MAX_BATCH_SECONDS = 3 * 3600    # hard wall-clock cap of the whole run (about 2090 frames is expected to take 1 h): then the clips so far are fetched and the session stopped
MODES = ("batch", "sequential", "per-shot")   # owner 2026-11-27: batch and per-shot keep today's flow; the mode is baked into run.py at build time
INBOX = "/content/inbox"        # sequential mode: one settings file per shot, the VM worker takes them in order
SHOT_ID_RE = re.compile(r"SHOT-[0-9A-Za-z-]+")


class RunError(Exception):
    pass


def run_cli(args, stdin=None, capture=False, check=True, timeout=CLI_TIMEOUT):
    """One colab command. Returns stdout when capture=True. Every command has a time limit (render review R4: a hung CLI call must not
    block the runner and leave a billable session running)."""
    print("$ colab " + " ".join(args), flush=True)
    try:
        r = subprocess.run([*COLAB, *args], text=True, env=ENV, input=stdin, stdin=None if stdin is not None else subprocess.DEVNULL,
                           capture_output=capture, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise RunError(f"colab {args[0]} did not finish in {timeout} s")
    if check and r.returncode:
        raise RunError(f"colab {args[0]} failed (exit {r.returncode})")
    return r.stdout if capture else r.returncode


def started(name):
    """True once the script has created /content/out on the VM."""
    out = run_cli(["ls", "-s", name, "/content"], capture=True, check=False) or ""
    return "out/" in out


def fetch(name, results):
    results.mkdir(parents=True, exist_ok=True)
    run_cli(["download", "-s", name, f"{t0.OUT}/FILES.txt", str(results / "FILES.txt")])
    failed = []
    for rel in [x.strip() for x in (results / "FILES.txt").read_text(encoding="utf-8").splitlines() if x.strip()]:   # one path per line: clip names contain spaces
        dst = results / rel
        if dst.exists() and dst.stat().st_size > MIN_CLIP_BYTES and dst.suffix == ".mp4":
            continue            # already home (fetch_ready got it as soon as its shot finished)
        dst.parent.mkdir(parents=True, exist_ok=True)
        try:
            run_cli(["download", "-s", name, f"{t0.OUT}/{rel}", str(dst)])
        except RunError as e:   # one bad file must not strand the rest: go on, report at the end
            print("download failed:", rel, e, flush=True)
            failed.append(rel)
    if failed:
        raise RunError(f"{len(failed)} file(s) did not come home: {failed}")


def hardware(name):
    """The Hardware: field of this session in `colab sessions`, e.g. G4 (None when the session is not listed)."""
    out = run_cli(["sessions"], capture=True, check=False) or ""
    for line in out.splitlines():
        if line.startswith(f"[{name}]"):
            m = re.search(r"Hardware: (\S+)", line)
            return m.group(1) if m else None
    return None


def script_finished(timeline):
    """0 when the on-VM timeline says ALL DONE, 1 when it says FAILED / SETUP FAILED, None while the script is still running."""
    try:
        text = Path(timeline).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    if re.search(r"\] ALL DONE\s*$", text, re.M):
        return 0
    if re.search(r"\] (SETUP FAILED|FAILED:)", text):
        return 1
    return None


def fetch_ready(name, results, got, expected, probe_frames=None):
    """Owner rule 2026-11-09: every clip is saved to this PC as soon as its shot is done (a lost session must not lose clips).
    Reads timeline.txt, and for every `END SHOT-nnn rc=0` not in `got` downloads that shot's mp4 files; the shot id joins `got` only when every
    file came home with a plausible size. Returns the number of shots that came home now."""
    results.mkdir(parents=True, exist_ok=True)
    tl = results / "timeline.txt"
    if run_cli(["download", "-s", name, f"{t0.OUT}/timeline.txt", str(tl)], check=False) or not tl.exists():
        return 0
    timeline_text = tl.read_text(encoding="utf-8", errors="replace")
    active = re.findall(r"START (SHOT-[0-9A-Za-z-]+)", timeline_text)
    snapshots = []
    if active and active[-1] in expected:
        snapshots = ["gpu.csv", f"wgp_{active[-1]}.log"]
    for rel in snapshots:  # Preserve failure evidence before a VM can vanish; optional logs never block clip fetches.
        try:
            run_cli(["download", "-s", name, f"{t0.OUT}/{rel}", str(results / rel)], check=False, timeout=15)
        except (RunError, OSError) as e:
            print(f"Optional live log unavailable ({rel}): {e}", flush=True)
    n = 0
    for line in timeline_text.splitlines():
        # batch mode (one WanGP queue) writes END lines only when the whole queue ends; its per-shot "saved <id>.mp4 to" line is the done signal
        # (narasimha drafts 11-27: 10 clips sat on the VM until the end)
        m = re.search(r"END (SHOT-[0-9A-Za-z-]+) rc=0", line) or re.search(r"saved (SHOT-[0-9A-Za-z-]+)\.mp4 to ", line)
        if not m or m.group(1) in got:
            continue
        sid = m.group(1)
        if sid not in expected:
            print(f"NOT IN THIS BATCH (not marked home): {sid}", flush=True)
            continue
        listing = run_cli(["ls", "-s", name, f"{t0.OUT}/{sid}"], capture=True, check=False) or ""
        files = [x.strip() for x in listing.splitlines() if x.strip().lower().endswith(".mp4")]
        ok = bool(files)
        for f in files:
            dst = results / sid / f
            dst.parent.mkdir(parents=True, exist_ok=True)
            if run_cli(["download", "-s", name, f"{t0.OUT}/{sid}/{f}", str(dst)], check=False) or not dst.exists() or dst.stat().st_size < MIN_CLIP_BYTES:
                ok = False
        if ok and rs.clip_verified(results, sid, expected[sid], probe_frames=probe_frames):
            got.add(sid)
            n += 1
            print(f"CLIP HOME: {sid} -> {results / sid}", flush=True)
        elif ok:
            print(f"CLIP NOT VERIFIED ({expected[sid]} frames expected), not marked home: {sid}", flush=True)
    return n


def batch_limit(expected, deadline_seconds=None, max_batch_seconds=None):
    """Wall-clock limit of the whole batch. Default: the dead-man estimate. --deadline-seconds replaces that estimate (round 17: the
    estimate fired at 1974 s while shot 1 was still at step 5/6 on an A100). Capped by max_batch_seconds (--max-batch-seconds, default MAX_BATCH_SECONDS).
    No flag at all (owner order 2026-12-02): no time limit, float("inf")."""
    if not deadline_seconds and not max_batch_seconds:
        return float("inf")
    cap = max_batch_seconds or MAX_BATCH_SECONDS
    est = deadline_seconds if deadline_seconds else rs.deadman_seconds(FRAME_SECONDS_ESTIMATE * max(expected.values()), len(expected))
    return min(cap, est)


def new_session(name, gpu):
    """colab new, with the stray-session check of a failed new (MISTAKES W16)."""
    try:
        run_cli(["new", "-s", name, "--gpu", gpu] + (["--high-mem"] if os.environ.get("COLAB_HIGH_MEM") else []))   # owner 2026-11-19: A100 High-RAM
    except Exception:     # 2026-11-09: a ConnectionError left an unnamed G4 billing 10 units/hour that the CLI could not stop (MISTAKES W16)
        print("colab new FAILED: a VM may have been created anyway. Sessions and usage now:", flush=True)
        for line in (run_cli(["sessions"], capture=True, check=False) or "").splitlines():
            if line.startswith("["):
                print("STRAY SESSION?: " + line, flush=True)
        run_cli(["usage"], check=False)
        print("A listed session the CLI cannot stop: Colab > Runtime > Manage sessions > its trash icon (not 'Terminate other sessions').", flush=True)
        raise


def upload_parts(name, run_py, sleep=time.sleep):
    """The pictures go up in small parts (a big single exec hangs); each part is repeated up to 3 times (attempt S009-6)."""
    for up in sorted(Path(run_py).parent.glob("upload_*.py")):
        for attempt in (1, 2, 3):      # attempt S009-6: one upload died with 'socket is already closed'; an upload only writes a file, so repeating it is safe
            try:
                run_cli(["exec", "-s", name, "-f", str(up), "--timeout", "300"], timeout=300)
                break
            except Exception:
                if attempt == 3:
                    raise
                print(f"upload {up.name} failed (attempt {attempt}/3): trying again in 20 s", flush=True)
                sleep(20)


def send_hf_token(name, hf_token_file, sleep=time.sleep):
    if hf_token_file and Path(hf_token_file).is_file():     # owner's HF token: to the VM through stdin only (run_cli prints the arguments, never stdin)
        for attempt in (1, 2, 3):   # 2026-11-27 narasimha drafts: one "Connection was lost" here hung 600 s and killed a paid A100 session; writing the file again is safe
            try:
                run_cli(["exec", "-s", name], stdin="open('/content/.hf_token', 'w').write(" + repr(Path(hf_token_file).read_text().strip()) + ")", timeout=120)
                break
            except Exception:
                if attempt == 3:
                    raise
                print(f"HF token send failed (attempt {attempt}/3): trying again in 20 s", flush=True)
                sleep(20)
        print("HF token sent to the VM (not printed)", flush=True)


def prove_started(name, proc, proof_seconds, poll, sleep):
    """PROOF: the script must create /content/out within proof_seconds (never sleeps past the deadline, W-01)."""
    waited, ok = 0, False
    while waited < proof_seconds:
        if started(name):
            ok = True
            break
        if proc.poll() is not None:
            break
        step = min(poll, proof_seconds - waited)
        sleep(step)
        waited += step
    if not ok and not started(name):
        raise RunError(f"the script did not start on the VM within {proof_seconds} s (no /content/out): stopping the session")


def batch(name, gpu, run_py, results, proof_seconds=PROOF_SECONDS, poll=15, popen=subprocess.Popen, sleep=time.sleep, max_seconds=None,
          clip_poll=CLIP_POLL_SECONDS, clock=time.monotonic, hf_token_file=HF_TOKEN_FILE, expected=None, probe_frames=None, deadline_seconds=None):
    if not expected:
        raise ValueError("batch needs the expected frame count of every shot")
    max_seconds = batch_limit(expected, deadline_seconds, max_seconds)
    run_cli(["usage"])
    new_session(name, gpu)
    vm_deadline = clock() + max_seconds  # Include billable upload/proof time in the whole-batch cap.
    keep = False      # True only when the clips may exist on the VM and are not home yet
    proc = None
    try:
        got_hw = hardware(name)
        if got_hw != gpu:    # review R4: a VM that is not the asked GPU is stopped at once (H3 is proven on the G4 only)
            raise RunError(f"the session is {got_hw}, not {gpu}: stopping it")
        upload_parts(name, run_py, sleep)
        send_hf_token(name, hf_token_file)
        print(f"$ colab exec -s {name} -f {run_py} (background)", flush=True)
        proc = popen([*COLAB, "exec", "-s", name, "-f", str(run_py), "--timeout", str(EXEC_TIMEOUT)], env=ENV)
        prove_started(name, proc, proof_seconds, poll, sleep)
        keep = True
        got, end = set(), vm_deadline
        missing_session_polls = 0
        while True:
            try:
                rc = proc.wait(timeout=clip_poll)
                break
            except subprocess.TimeoutExpired:
                try:
                    fetch_ready(name, Path(results), got, expected, probe_frames)       # each finished clip comes home at once
                except (RunError, OSError) as e:
                    print("fetch_ready problem (the final fetch will retry):", e, flush=True)
                done = script_finished(Path(results) / "timeline.txt")
                if done is not None:       # W17: the local `colab exec` does not exit when run.py ends, and the VM kept billing for 10 minutes
                    print(f"run.py finished on the VM ({'ALL DONE' if done == 0 else 'FAILED'}): stopping the wait", flush=True)
                    proc.kill()
                    rc = done
                    break
                # KLD 11-24: a vanished VM left the local exec waiting to the batch deadline.
                try:
                    sessions = run_cli(["sessions"], capture=True, timeout=60) or ""
                except RunError as e:
                    missing_session_polls = 0
                    print(f"Session health unavailable (render left running): {e}", flush=True)
                else:
                    listed = any(line.startswith(f"[{name}]") for line in sessions.splitlines())
                    missing_session_polls = 0 if listed else missing_session_polls + 1
                    if missing_session_polls >= 3:
                        raise RunError(f"session {name} absent on 3 successful checks; local wait ends, no remote stop or rerender issued")
                if clock() > end:
                    print(f"BATCH DEADLINE {max_seconds} s reached: stopping the wait, fetching what finished", flush=True)
                    proc.kill()
                    rc = 124
                    break
        fetch_ready(name, Path(results), got, expected, probe_frames)
        run_cli(["exec", "-s", name], stdin=t0.LIST_CODE)
        fetch(name, Path(results))
        keep = False
        if rc:
            raise RunError(f"run.py exited {rc}; the clips that finished are in {results}")
        d = rs.stop_decision(list(expected), Path(results), all_done=(rc == 0), expected_frames=expected, probe_frames=probe_frames)
        if not d["stop"]:       # every shot must have a verified clip (frame count) before the session may stop
            keep = True
            print(d["reason"], flush=True)
            raise RunError(d["reason"])
    finally:
        if proc is not None and proc.poll() is None:
            proc.kill()         # never leave a local colab exec behind (also on the kept-session path)
        if keep:
            print(f"SESSION KEPT (clips may still be on the VM): fix the download, then run: colab stop -s {name}", flush=True)
        else:
            run_cli(["stop", "-s", name], check=False)
        try:
            listed = run_cli(["sessions"], capture=True, check=False) or ""
        except RunError:
            listed = ""
        if not keep and any(line.startswith(f"[{name}]") for line in listed.splitlines()):
            print(f"SESSION STILL LISTED: {name} (check colab sessions by hand)", flush=True)


def has_inbox(run_py):
    """A sequential run.py reads /content/inbox; a batch or per-shot run.py does not (the mode is fixed at build time)."""
    return INBOX in Path(run_py).read_text(encoding="utf-8")


def shot_settings(run_py, sid):
    """The settings of one shot, as the inbox file wants them: the run.py settings blob (same blob the manifest checks use), plus output_filename = shot id."""
    import build_h3_batch as bh   # lazy: its imports are heavy
    if not SHOT_ID_RE.fullmatch(sid or ""):
        raise RunError(f"not a shot id: {sid!r}")
    text = run_text_inline(Path(run_py).parent, run_py)
    m = bh.SETTINGS_RE.search(text)
    if not m:
        raise RunError("settings blob not found in run.py")
    settings = json.loads(base64.b64decode(m.group(1)))
    if sid not in settings:
        raise RunError(f"{sid}: no settings in run.py")
    out = dict(settings[sid])
    out["output_filename"] = sid      # the clip is <shot id>.mp4 (same rule as the batch queue)
    return out


def inbox_code(sid, settings):
    """Tiny python for the VM: writes /content/inbox/<sid>.json in one step (temp file, then rename), so the worker never reads half a file."""
    payload = json.dumps(settings, indent=1)
    if len(payload.encode("utf-8")) > MAX_PART_MB * 1024 * 1024:
        raise RunError(f"{sid}: settings file larger than {MAX_PART_MB} MB")
    return ("import os\n"
            f"os.makedirs({INBOX!r}, exist_ok=True)\n"
            f"tmp = '/content/.inbox_{sid}.tmp'\n"
            f"open(tmp, 'w', encoding='utf-8').write({payload!r})\n"
            f"os.replace(tmp, {INBOX + '/' + sid + '.json'!r})\n")


STOP_CODE = ("import os\n"
             f"os.makedirs({INBOX!r}, exist_ok=True)\n"
             f"open({INBOX + '/STOP'!r}, 'w').write('stop')\n")


PENDING_CODE = ("import os\n"
                f"d = {INBOX!r}\n"
                "n = len([f for f in os.listdir(d) if f.endswith('.json')]) if os.path.isdir(d) else 0\n"
                "print('PENDING', n)\n")
STATE_NAME = "sequential_state.json"     # written next to run.py after --go: session name, GPU, start time, local colab exec PID
UNITS_PER_HOUR = {"A100": 6.73, "G4": 10.05}   # owner's rates; the spend line is an ESTIMATE, the real figure is colab usage


def state_path(run_py):
    return Path(run_py).parent / STATE_NAME


def write_state(run_py, name, gpu, pid, watcher_pid=None):
    state = {"session": name, "gpu": gpu, "pid": pid, "watcher_pid": watcher_pid, "started": time.time()}
    state_path(run_py).write_text(json.dumps(state, indent=1), encoding="utf-8")


def read_state(run_py):
    try:
        return json.loads(state_path(run_py).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def elapsed_hours(state, now=None):
    return ((now if now is not None else time.time()) - float(state["started"])) / 3600


def print_spend(state):
    """Elapsed time and the ESTIMATE of the units spent since the session started. Returns the elapsed hours (None without a state)."""
    if not state:
        print("SPEND: no sequential_state.json for this batch: elapsed time and estimate unknown", flush=True)
        return None
    hours = elapsed_hours(state)
    rate = UNITS_PER_HOUR.get(state.get("gpu"), 0.0)
    print(f"ELAPSED: {hours:.2f} h since the session {state.get('session')} started ({state.get('gpu')})", flush=True)
    print(f"ESTIMATE: {hours * rate:.2f} units ({hours:.2f} h x {rate} units/h, {state.get('gpu')}); the real figure is colab usage", flush=True)
    return hours


def kill_pid(pid):
    """Stop the local colab exec by PID only (never by a command-line pattern: that could match our own shell)."""
    if pid is None:
        return
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(int(pid)), "/T", "/F"], check=False, capture_output=True)
    else:
        try:
            os.kill(int(pid), 15)
        except ProcessLookupError:
            pass
    print(f"PID {pid}: stopped", flush=True)


def inbox_pending(name):
    """How many inbox files the VM still holds (None when the VM does not answer)."""
    out = run_cli(["exec", "-s", name], stdin=PENDING_CODE, capture=True, check=False) or ""
    m = re.search(r"PENDING (\d+)", out)
    return int(m.group(1)) if m else None


def send_shot(name, sid, settings):
    """Upload one shot's inbox file (small exec, settings through stdin: never printed, never in an argument)."""
    run_cli(["exec", "-s", name], stdin=inbox_code(sid, settings))
    print(f"SENT TO INBOX: {sid} ({INBOX}/{sid}.json)", flush=True)


def session_listed(name):
    try:
        out = run_cli(["sessions"], capture=True, check=False, timeout=60) or ""
    except RunError:
        return True          # unknown: keep waiting, the wait is bounded
    return any(line.startswith(f"[{name}]") for line in out.splitlines())


def note_lines(results, sid):
    """The VM log lines that say DONE or FAILED for this shot."""
    try:
        text = (Path(results) / "timeline.txt").read_text(encoding="utf-8", errors="replace")
    except OSError:
        print("no VM log at home yet", flush=True)
        return
    for line in text.splitlines():
        if sid in line and re.search(r"\b(DONE|FAILED)\b", line):
            print("VM LOG: " + line, flush=True)


def stop_and_list(name):
    """Stop the session and print the session list and the usage (W17: the session must always be stopped)."""
    run_cli(["stop", "-s", name], check=False)
    try:
        listed = run_cli(["sessions"], capture=True, check=False) or ""
    except RunError:
        listed = ""
    print(listed, end="", flush=True)
    if any(line.startswith(f"[{name}]") for line in listed.splitlines()):
        print(f"SESSION STILL LISTED: {name} (check colab sessions by hand)", flush=True)
    run_cli(["usage"], check=False)


def sequential_go(name, gpu, run_py, results, first_sid, first_settings, hint, popen=None, sleep=time.sleep,
                  proof_seconds=PROOF_SECONDS, poll=15, hf_token_file=None, watch_argv=None, watch_popen=None):
    """Start a sequential run: usage, new session, uploads, run.py in the background, PROOF within proof_seconds, then the FIRST shot only.
    The session is left running (billing) on success; any failure stops it."""
    popen = popen or subprocess.Popen     # looked up at call time (tests patch it)
    hf_token_file = HF_TOKEN_FILE if hf_token_file is None else hf_token_file
    run_cli(["usage"])
    new_session(name, gpu)
    proc = None
    try:
        if hardware(name) != gpu:
            raise RunError(f"the session is not {gpu}: stopping it")
        upload_parts(name, run_py, sleep)
        send_hf_token(name, hf_token_file)
        print(f"$ colab exec -s {name} -f {run_py} (background: the worker stays up)", flush=True)
        proc = popen([*COLAB, "exec", "-s", name, "-f", str(run_py), "--timeout", str(EXEC_TIMEOUT)], env=ENV)
        prove_started(name, proc, proof_seconds, poll, sleep)
        send_shot(name, first_sid, first_settings)
        watcher_pid = start_watcher(watch_argv, Path(run_py).parent, watch_popen) if watch_argv else None   # a failed start stops the session below
        write_state(run_py, name, gpu, getattr(proc, "pid", None), watcher_pid)
    except BaseException:
        if proc is not None and proc.poll() is None:
            proc.kill()
        stop_and_list(name)
        raise
    print("", flush=True)
    print(f"SEQUENTIAL RUN STARTED. THE SESSION IS BILLING NOW. Only the first shot was sent: {first_sid}", flush=True)
    print("Look at its clip (the PC gets it when it is done), then:", flush=True)
    print(f"  {hint} --send <SHOT_ID> --go     (sends the next shot, fetches finished clips)", flush=True)
    print(f"  {hint} --stop --go               (stops the worker, fetches all clips, stops the session)", flush=True)
    return 0


def sequential_send(name, results, expected, sid, settings):
    send_shot(name, sid, settings)
    pending = inbox_pending(name)
    if pending is not None and pending > 1:
        print(f"queued behind {pending - 1} shots (the VM takes the inbox oldest first)", flush=True)
    print("The shot renders on the VM now. Fetching what has finished so far (run --send or --stop later for the rest).", flush=True)
    fetch_ready(name, Path(results), set(), expected)
    note_lines(results, sid)


def worker_done(timeline):
    """The VM worker is over: run.py wrote ALL DONE / FAILED, or the worker stopped by itself (idle, wall cap, stuck shot)."""
    try:
        text = Path(timeline).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    return script_finished(timeline) is not None or "WORKER STOPPED" in text


def sequential_stop(name, results, expected, sleep=time.sleep, clock=time.monotonic, wait_seconds=MAX_BATCH_SECONDS, poll=15,
                    state=None, state_file=None):
    """Write STOP, wait (bounded) for the worker to finish its current shot, fetch every clip, stop the session, print sessions and usage."""
    keep = False
    try:
        try:
            run_cli(["exec", "-s", name], stdin=STOP_CODE)
            print("STOP written to the inbox", flush=True)
        except RunError as e:
            print("STOP not written:", e, "(the worker ends at its idle timeout)", flush=True)
        end = clock() + wait_seconds
        while session_listed(name):
            try:
                fetch_ready(name, Path(results), set(), expected)
            except (RunError, OSError) as e:
                print("fetch problem (the final fetch will retry):", e, flush=True)
            if worker_done(Path(results) / "timeline.txt"):
                print("the worker has finished", flush=True)
                break
            if clock() > end:
                print(f"WAIT LIMIT {wait_seconds} s reached: fetching what is finished", flush=True)
                break
            sleep(poll)
        run_cli(["exec", "-s", name], stdin=t0.LIST_CODE)
        fetch(name, Path(results))
    except (RunError, OSError) as e:
        keep = True
        print("CLIPS NOT ALL HOME:", e, flush=True)
    finally:
        if state and state.get("pid"):
            kill_pid(state["pid"])            # the run is over (or the wait ended): the local colab exec goes too
        if state and state.get("watcher_pid"):
            kill_pid(state["watcher_pid"])    # the watcher (--watch) goes too; a watcher that runs this stop has no watcher_pid in its copy
        if keep:
            print(f"SESSION KEPT (clips may still be on the VM): fix the download, then run: colab stop -s {name}", flush=True)
        else:
            stop_and_list(name)
            if state_file is not None and Path(state_file).exists():
                Path(state_file).unlink()     # the session is stopped: nothing left to track
        if keep:
            try:
                print(run_cli(["sessions"], capture=True, check=False) or "", end="", flush=True)
            except RunError:
                pass
            run_cli(["usage"], check=False)


def _win32_only(line):
    """True only when the line's environment marker is sys_platform == "win32" (the word win32 in a name does not count)."""
    marker = line.split(";", 1)[1] if ";" in line else ""
    return bool(re.search(r"sys_platform\s*==\s*[\"']win32[\"']", marker))


def preflight_urls(req_text):
    """URLs the runner must reach: Wan2GP's git and every `@ https://` requirement that is not win32-only. chumpy is vendored (wheel_ok checks it)."""
    urls = [WAN2GP_GIT]
    for line in req_text.splitlines():
        s = line.strip()
        if not s or s.startswith("#") or "@ https://" not in s or _win32_only(s) or "chumpy" in s.lower():
            continue
        urls.append(s.split("@", 1)[1].split(";")[0].strip())
    return urls


def run_text_inline(folder, run_py):
    """run.py text with the split blobs put back: build_h3_batch.split_blobs moves a huge base64 literal into upload_NN.py parts that write
    /content/_blobK.txt, and run.py reads that file. Each open("<path>").read() becomes the literal "<data>", so SETTINGS_RE finds the settings."""
    text = Path(run_py).read_text(encoding="utf-8")
    parts = {}
    for f in sorted(Path(folder).glob("upload_*.py"), key=lambda p: (len(p.name), p.name)):   # numeric order: upload_100 after upload_99
        src = f.read_text(encoding="utf-8")
        p = re.search(r'open\("([^"]+)", "[wa]"\)', src)
        c = re.search(r'^c = "([A-Za-z0-9+/=]*)"', src, re.M)
        if p and c:
            parts[p.group(1)] = parts.get(p.group(1), "") + c.group(1)
    for path, data in parts.items():
        text = text.replace('open("' + path + '").read()', '"' + data + '"')
    return text


def settings_failures(folder, run_py):
    """The settings in run.py must be the ones render_manifest.json was written from (W-09 settings_sha256, per shot and per batch)."""
    import build_h3_batch as bh   # lazy: its imports are heavy
    try:
        manifest = json.loads((Path(folder) / "render_manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return ["manifest unreadable: " + str(e)]
    try:
        fresh = json.loads(json.dumps(manifest))
        bh.add_settings_sha(fresh, run_text_inline(folder, run_py))
    except (OSError, ValueError) as e:
        return ["settings check failed: " + str(e)]
    recorded = {s.get("id"): s.get("settings_sha256") for s in manifest.get("shots", [])}
    fails = [sh["id"] + ": settings_sha256 differs from the manifest (settings changed after the manifest was written)"
             for sh in fresh.get("shots", []) if recorded.get(sh["id"]) != sh["settings_sha256"]]
    if manifest.get("settings_sha256") != fresh.get("settings_sha256"):
        fails.append("batch settings_sha256 differs from the manifest")
    return fails


def free_checks(batch_dir, results, req_path, min_free_gb, head=None, disk_usage=None, wheel=None):
    """One gate for a dry run AND --go: URLs, free disk on the results drive, upload parts <= 3 MiB, the chumpy wheel, and the runner's
    settings against the manifest. Returns the failures (empty list = pass). wheel: (path, sha256) for tests; default is the verified wheel."""
    import build_h3_batch as bh   # lazy: its imports are heavy
    folder = Path(batch_dir)
    run_py = folder / "run.py"
    try:
        req_text = Path(req_path).read_text(encoding="utf-8")
    except OSError as e:
        return ["requirements unreadable: " + str(e)]
    disk = Path(results).resolve()
    while not disk.exists() and disk != disk.parent:
        disk = disk.parent
    wheel_path, wheel_sha = wheel if wheel is not None else (bh.WHEEL, bh.WHEEL_SHA256)
    fails = rs.preflight(preflight_urls(req_text), disk, min_free_gb=min_free_gb, script_path=run_py,
                         part_paths=sorted(folder.glob("upload_*.py")), max_part_mb=MAX_PART_MB, head=head, disk_usage=disk_usage)
    if not rs.wheel_ok(wheel_path, wheel_sha):
        fails.append("chumpy wheel missing or sha256 differs: " + str(wheel_path))
    return fails + settings_failures(folder, run_py)


def canary_problems(manifest, proof):
    """--go with more than one shot needs a one-shot canary proof: a shot of this batch, the same settings_sha256, a verified clip, owner_ok."""
    shots = {s["id"]: s for s in manifest.get("shots", [])}
    if len(shots) <= 1:
        return []
    if proof is None:
        return [f"{len(shots)} shots: --go needs --canary-proof (a one-shot canary, clip verified, owner_ok)"]
    problems = []
    sid = proof.get("shot")
    if sid not in shots:
        problems.append(f"canary shot {sid!r} is not in this batch")
    elif proof.get("settings_sha256") != shots[sid].get("settings_sha256"):
        problems.append(f"{sid}: canary settings_sha256 differs from this manifest")
    if proof.get("clip_verified") is not True:
        problems.append("canary clip not verified")
    if proof.get("owner_ok") is not True:
        problems.append("canary proof has no owner_ok")
    return problems


def write_canary_proof(manifest, results, out_path, owner_ok, probe_frames=None):
    """Offline: after a one-shot canary, verify its clip against the expected frames and write the proof that --go reads."""
    shots = manifest.get("shots", [])
    if len(shots) != 1:
        raise RunError("the canary proof is written from a one-shot batch only")
    if not owner_ok:
        raise RunError("--owner-ok is required: the owner has watched the clip")
    sh = shots[0]
    if not rs.clip_verified(results, sh["id"], sh["frames"], probe_frames=probe_frames):
        raise RunError(f"{sh['id']}: clip not verified ({sh['frames']} frames): no proof written")
    proof = {"shot": sh["id"], "settings_sha256": sh["settings_sha256"], "frames": sh["frames"], "clip_verified": True, "owner_ok": True}
    Path(out_path).write_text(json.dumps(proof, indent=1), encoding="utf-8")
    return proof


def qa_inputs(shot_id, sheet, routes, pack):
    """clip_qa.qa_shot inputs for one shot: route from the shot router's routes map, and chain_prev = the saved last kept PNG
    of the previous shot when the blocking sheet has chain_from (a missing PNG is refused, never skipped silently)."""
    entry = (routes.get("routes") or {}).get(shot_id)
    if not entry:
        raise ValueError(f"{shot_id}: no route in the routes file")
    route = QA_ROUTE.get(entry.get("route"))
    if route is None:
        raise ValueError(f"{shot_id}: route {entry.get('route')!r} has no clip QA")
    chain_prev = None
    prev = sheet.get("chain_from")
    if prev:
        png = chain_step.chain_png_path(pack, prev)
        if not Path(png).is_file():
            raise ValueError(f"{shot_id}: chain from {prev} but {png} is missing")
        chain_prev = png
    return {"route": route, "chain_prev": chain_prev}


def render_gate(history, shot_ids, owner_flag=False, drift_log=None, drift_step=None):
    """Render discipline before a live run (M-24/M-26): render_allowed per shot (3 renders, a 4th needs the owner flag);
    a re-render (renders already recorded) needs a drift step in DRIFT_ORDER. Returns (problems, new drift log); writes nothing."""
    log = {k: list(v) for k, v in (drift_log or {}).items()}
    problems = []
    for sid in shot_ids:
        ok, reason = render_allowed(history, sid, owner_flag)
        if not ok:
            problems.append(reason)
            continue
        if fp.attempts_for(history, sid):
            if drift_step is None:
                problems.append(f"{sid}: re-render needs a drift step (--drift-step, one of {list(DRIFT_ORDER)})")
                continue
            try:
                log[sid] = record_drift_step(log.get(sid, []), drift_step)
            except ValueError as e:
                problems.append(f"{sid}: {e}")
    return problems, log


def record_render(history_path, shot, drift_step=None, qa_skipped=False):
    """Append one render of a shot (a manifest shot dict) to fallback_history.json: render_version, settings sha, seed, drift step.
    render_allowed counts these records, so the 3-render stop sees every fetched render."""
    doc = fp.load_history(str(history_path))
    recs = doc["shots"].setdefault(shot["id"], [])
    rec = {"n": len(recs) + 1, "kind": "render", "render_version": shot.get("render_version"),
           "settings_sha256": shot.get("settings_sha256"), "seed": shot.get("seed"), "drift_step": drift_step}
    if qa_skipped:      # G8: the owner ran --no-qa; the history says so
        rec["qa_skipped"] = True
        doc["qa_skipped"] = True
    recs.append(rec)
    atomic_write_json(str(history_path), doc)
    return rec


def record_fetched(history_path, results, shots, drift_log=None, qa_skipped=False):
    """Record a render for every manifest shot whose clip is on this PC (an mp4 of a plausible size). Returns the shot ids recorded."""
    done = []
    for sh in shots:
        sid = sh.get("id")
        if sid and any(f.stat().st_size >= MIN_CLIP_BYTES for f in (Path(results) / sid).glob("*.mp4")):
            record_render(history_path, sh, ((drift_log or {}).get(sid) or [None])[-1], qa_skipped)
            done.append(sid)
    return done


WATCH_POLL_SECONDS = 60


def detached_kwargs(log):
    """Popen options for the watcher: it must keep running after this script ends (self-finishing runs, project rule)."""
    kw = {"stdin": subprocess.DEVNULL, "stdout": log, "stderr": subprocess.STDOUT, "close_fds": True, "env": ENV}
    if os.name == "nt":
        kw["creationflags"] = 0x00000008 | 0x00000200     # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    else:
        kw["start_new_session"] = True
    return kw


def start_watcher(argv, folder, popen=None):
    popen = popen or subprocess.Popen
    with open(Path(folder) / "watch.log", "a", encoding="utf-8") as log:
        p = popen(argv, **detached_kwargs(log))
    print(f"WATCHER started (PID {p.pid}): it runs the --stop sequence when the VM worker stops; log {Path(folder) / 'watch.log'}", flush=True)
    return p.pid


def run_watch(run_py, results, expected, sleep=time.sleep, poll=WATCH_POLL_SECONDS):
    """The watcher process: every poll seconds reads the VM timeline (clips come home as they finish). When the worker stopped
    (WORKER STOPPED), the run finished, or the session is gone, it runs exactly the --stop sequence and returns."""
    state = read_state(run_py)
    if state is None:
        print("WATCH: no sequential_state.json: nothing to watch", flush=True)
        return 1
    name = state["session"]
    got = set()
    tl = Path(results) / "timeline.txt"
    while True:
        if not session_listed(name):
            reason = "session gone"
        else:
            try:
                fetch_ready(name, Path(results), got, expected)
            except (RunError, OSError) as e:
                print("WATCH fetch problem (retried next poll):", e, flush=True)
            text = tl.read_text(encoding="utf-8", errors="replace") if tl.exists() else ""
            if "WORKER STOPPED" in text:
                reason = "WORKER STOPPED"
            elif worker_done(tl):
                reason = "run finished"
            else:
                reason = None
        if reason:
            print(f"WATCH: {reason}: running the --stop sequence now", flush=True)
            sequential_stop(name, Path(results), expected, sleep=sleep, state={k: v for k, v in state.items() if k != "watcher_pid"},
                            state_file=state_path(run_py))
            return 0
        sleep(poll)


def sequential_control(a, name, run_py):
    """--send SHOT_ID or --stop (sequential mode). Without --go nothing is called: a dry run prints what it would do."""
    folder = run_py.parent
    results = Path(a.results)
    fails = settings_failures(folder, run_py)
    if fails:
        for f in fails:
            print("FAILED CHECK:", f)
        return 1
    manifest = json.loads((folder / "render_manifest.json").read_text(encoding="utf-8"))
    expected = {s["id"]: s["frames"] for s in manifest.get("shots", [])}
    state = read_state(run_py)
    if a.watch:
        return run_watch(run_py, Path(a.results), expected)
    if a.send is not None:
        sid = a.send
        if sid not in expected:
            print("REFUSED: not a shot of this batch:", sid)
            return 1
        if state is None and a.go:
            print("REFUSED: no sequential session is recorded for this batch (start one with --mode sequential --go)")
            return 1
        if state is None:
            print("DRY RUN: no session is recorded yet; --go would refuse")
        hours = print_spend(state)
        if hours is None:
            hours = 0.0
        cap = a.max_hours if a.max_hours is not None else MAX_BATCH_SECONDS / 3600
        if hours > cap:
            print(f"REFUSED: the session has run {hours:.2f} h, over the {cap:g} h cap: run --stop --go (then start a new session)")
            return 1
        try:
            settings = shot_settings(run_py, sid)
        except (RunError, ValueError, OSError, KeyError) as e:
            print("REFUSED:", e)
            return 1
        if not a.go:
            print(f"DRY RUN: colab exec -s {name} (stdin: write {INBOX}/{sid}.json, no colab call made)")
            print(f"DRY RUN: then fetch the finished clips of this batch into {results}")
            print("dry run printed")
            return 0
        try:
            sequential_send(name, results, expected, sid, settings)
        except (RunError, OSError) as e:
            print("SEND FAILED:", e, "(the session is still running: run --stop when you are done)")
            return 1
        return 0
    print_spend(state)
    if not a.go:
        print(f"DRY RUN: colab exec -s {name} (stdin: write {INBOX}/STOP, no colab call made)")
        print(f"DRY RUN: wait up to {MAX_BATCH_SECONDS} s for the worker to finish, then fetch all clips into {results}")
        print(f"DRY RUN: colab stop -s {name}, then colab sessions and colab usage")
        print("dry run printed")
        return 0
    sequential_stop(name, results, expected, state=state, state_file=state_path(run_py))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("batch")
    ap.add_argument("--results", required=True, help="local folder for the clips and logs")
    ap.add_argument("--go", action="store_true"); ap.add_argument("--gpu", default="G4", choices=("G4", "A100", "H100"))   # H100 80 GB added 11-27 (owner): G4/A100 kept refusing
    ap.add_argument("--mode", default="batch", choices=MODES, help="batch (default, one queue), sequential (one shot at a time: --go, --send, --stop) or per-shot (old loop)")
    ap.add_argument("--send", default=None, metavar="SHOT_ID", help="sequential: send this shot to the inbox, then fetch finished clips")
    ap.add_argument("--stop", action="store_true", help="sequential: write STOP, wait, fetch all clips, stop the session, print sessions and usage")
    ap.add_argument("--watch", action="store_true", help="sequential: the watcher process started by --go (internal): stops the session when the VM worker stops")
    ap.add_argument("--max-hours", type=float, default=None, help="sequential: --send refuses once the session is older than this (default MAX_BATCH_SECONDS = 3 h); --stop always works")
    ap.add_argument("--min-free-gb", type=float, default=None, help="free space the results drive must keep (owner decision D5: no default; required for a start)")
    ap.add_argument("--requirements", default=None, help="the pinned requirements.txt of Wan2GP (required for a start)")
    ap.add_argument("--canary-proof", default=None, help="proof of a one-shot canary (required with --go for a batch of more than one shot)")
    ap.add_argument("--write-canary-proof", action="store_true", help="offline: write --canary-proof from a one-shot batch whose clip is verified")
    ap.add_argument("--owner-ok", action="store_true", help="with --write-canary-proof: the owner has watched the clip")
    ap.add_argument("--owner-waives-canary", action="store_true", help="owner order (printed, log it): run a multi-shot --go without a one-shot canary proof")
    ap.add_argument("--deadline-seconds", type=float, default=None, help="wall-clock limit of the whole batch; replaces the dead-man estimate; capped by --max-batch-seconds")
    ap.add_argument("--max-batch-seconds", type=float, default=None, help="cap of the whole batch for this run (default MAX_BATCH_SECONDS = 10800)")
    ap.add_argument("--fallback-history", default=None, help="fallback_history.json of the batch (renders per shot); none = no renders recorded")
    ap.add_argument("--drift-step", default=None, choices=DRIFT_ORDER, help="the one variable this re-render changes (required for a re-render)")
    ap.add_argument("--owner-render-flag", action="store_true", help="the owner allows a 4th render of a shot")
    ap.add_argument("--qa-plan", default=None, help="post-fetch clip QA plan (post_fetch_qa.py); needs --routes and --pack")
    ap.add_argument("--no-qa", action="store_true", help="owner only: --go without post-fetch clip QA; recorded in the history")
    ap.add_argument("--routes", default=None, help="routes.json of the shot router (route per shot, for the QA)")
    ap.add_argument("--pack", default=None, help="blocking pack folder (chain PNGs, for the QA)")
    a = ap.parse_args(argv)
    if a.send and a.stop:
        print("REFUSED: --send and --stop are separate commands")
        return 1
    if (a.send or a.stop or a.watch) and a.mode != "sequential":
        print("REFUSED: --send, --stop and --watch need --mode sequential (the run must have been built in sequential mode)")
        return 1
    if not (a.send or a.stop or a.watch):      # a start needs both (argparse exit 2, as before); --send and --stop do not
        missing = [flag for flag, v in (("--min-free-gb", a.min_free_gb), ("--requirements", a.requirements)) if v is None]
        if missing:
            ap.error("the following arguments are required: " + ", ".join(missing))
    run_py = HERE / "colab_batches" / a.batch / "run.py"
    if not run_py.exists():
        print(f"missing {run_py}: build it first (build_h3_batch.py or run_kaggle.py --target colab)")
        return 1
    name = a.batch.replace("_", "-")
    folder = run_py.parent
    if a.write_canary_proof:      # offline: no free_checks (no HEAD requests), no colab call
        if not a.canary_proof:
            print("--write-canary-proof needs --canary-proof <file>")
            return 1
        try:
            manifest = json.loads((folder / "render_manifest.json").read_text(encoding="utf-8"))
            write_canary_proof(manifest, Path(a.results), a.canary_proof, owner_ok=a.owner_ok)
        except (RunError, OSError, ValueError) as e:
            print("CANARY PROOF NOT WRITTEN:", e)
            return 1
        print("canary proof written:", a.canary_proof)
        return 0
    print(f"MODE: {a.mode}" + ("" if a.mode == "batch" else " (fixed in run.py at build time: checked here)"))
    if a.mode == "sequential" and not has_inbox(run_py):
        print(f"REFUSED: {run_py} has no {INBOX} reader: it was not built in sequential mode")
        return 1
    if a.send or a.stop or a.watch:
        return sequential_control(a, name, run_py)
    failures = free_checks(folder, Path(a.results), a.requirements, a.min_free_gb)
    if failures:
        for f in failures:
            print("FAILED CHECK:", f)
        return 1
    manifest = json.loads((folder / "render_manifest.json").read_text(encoding="utf-8"))
    shots = manifest.get("shots", [])
    history_path = a.fallback_history or str(Path(a.results) / "fallback_history.json")
    history = fp.load_history(history_path)
    drift_path = Path(a.results) / "drift_log.json"
    drift_log = json.loads(drift_path.read_text(encoding="utf-8")) if drift_path.is_file() else {}
    problems, new_log = render_gate(history, [s["id"] for s in shots if "id" in s], a.owner_render_flag, drift_log, a.drift_step)
    if problems:
        for p in problems:
            print("REFUSED:", p)
        return 1
    if not a.go:
        for line in (["usage"], ["new", "-s", name, "--gpu", a.gpu], ["exec", "-s", name, "-f", "upload_NN.py (each part, 300 s limit)"],
                     ["exec", "-s", name, "-f", str(run_py), "(background)"],
                     ["ls", "-s", name, "/content", f"(proof within {PROOF_SECONDS} s: out/ must appear, else stop)"],
                     ["exec", "-s", name, "(list files)"], ["download", "-s", name, f"{t0.OUT}/FILES.txt", "..."], ["stop", "-s", name]):
            print("DRY RUN: colab " + " ".join(line))
        if len(shots) > 1:
            print(f"CANARY: {len(shots)} shots; --go needs --canary-proof of one shot of this manifest (a one-shot batch of that shot, "
                  "same settings, then --write-canary-proof --owner-ok)")
        else:
            print("CANARY: none needed (one shot)")
        limit = batch_limit({s['id']: s['frames'] for s in shots}, a.deadline_seconds, a.max_batch_seconds)
        if limit == float("inf"):
            print("NO TIME LIMIT: the run ends only when it finishes, fails, or you stop it")
        else:
            print(f"MAXBATCH: {a.max_batch_seconds or MAX_BATCH_SECONDS} s cap" + (" (owner --max-batch-seconds)" if a.max_batch_seconds else " (default)"))
            print(f"DEADLINE: {limit} s used"
                  + (" (owner --deadline-seconds)" if a.deadline_seconds else " (dead-man estimate; no --deadline-seconds)"))
        if a.mode == "sequential" and shots:
            print(f"SEQUENTIAL: --go starts the worker and sends ONLY the first shot ({shots[0]['id']}); the session then bills until --stop")
        print("dry run printed")
        return 0
    if len(shots) > 1 and a.owner_waives_canary:
        print("CANARY WAIVED BY THE OWNER'S ORDER (--owner-waives-canary): no one-shot proof for this batch; log it")
    elif len(shots) > 1:
        proof = None
        if a.canary_proof:
            try:
                proof = json.loads(Path(a.canary_proof).read_text(encoding="utf-8"))
            except (OSError, ValueError) as e:
                print("CANARY PROOF UNREADABLE:", e)
                return 1
        problems = canary_problems(manifest, proof)
        if problems:
            for p in problems:
                print("REFUSED:", p)
            return 1
    try:
        expected = {s["id"]: s["frames"] for s in shots}
    except KeyError as e:
        print("REFUSED: a manifest shot has no frame count:", e)
        return 1
    if a.qa_plan and not (a.routes and a.pack):
        print("REFUSED: --qa-plan needs --routes and --pack")
        return 1
    if a.no_qa and a.qa_plan:
        print("REFUSED: --no-qa and --qa-plan together")
        return 1
    if not a.qa_plan and not a.no_qa:      # G8: fail closed, before any compute is spent
        print("REFUSED: --go needs --qa-plan (post-fetch clip QA); pass --no-qa to skip it on purpose")
        return 1
    if new_log != drift_log:
        Path(a.results).mkdir(parents=True, exist_ok=True)
        drift_path.write_text(json.dumps(new_log, indent=1), encoding="utf-8")
    if a.mode == "sequential":
        print("LIVE RUN (sequential): this starts a billing session; only the first shot is sent", flush=True)
        if not shots:
            print("REFUSED: the manifest has no shots")
            return 1
        hint = f"python run_colab_batch.py {a.batch} --mode sequential --results {a.results}"
        try:
            first = shots[0]["id"]
            watch_argv = [sys.executable, str(Path(__file__).resolve()), a.batch, "--mode", "sequential", "--results", a.results, "--watch"]
            sequential_go(name, a.gpu, run_py, a.results, first, shot_settings(run_py, first), hint, watch_argv=watch_argv)
        except (RunError, OSError, ValueError, KeyError) as e:
            print("STOPPED:", e)
            return 1
        return 0
    print("LIVE RUN: this spends compute units", flush=True)
    stopped = None
    try:
        batch(name, a.gpu, run_py, a.results, expected=expected, deadline_seconds=a.deadline_seconds,
              max_seconds=a.max_batch_seconds)
    except (RunError, OSError) as e:
        stopped = e
    recorded = record_fetched(history_path, a.results, shots, new_log, a.no_qa)      # a fetched clip is a spent render, even when the run stopped
    print("renders recorded in", history_path, ":", recorded, flush=True)
    if stopped:
        print("STOPPED:", stopped)
        return 1
    print(f"done: clips and logs in {a.results}")
    if not a.qa_plan:
        print("POST-FETCH QA NOT RUN: no --qa-plan given (each clip still needs clip_qa)")
        return 0
    qa = post_fetch_qa.run_from_files(a.qa_plan, a.results, a.routes, a.pack, [s["id"] for s in shots])
    for sid, v in qa.items():
        print(("QA PASS " if v["ok"] else "QA FAIL ") + sid + ": " + v["reason"] if "reason" in v else sid)
    return post_fetch_qa.exit_code(qa)


if __name__ == "__main__":
    sys.exit(main())
