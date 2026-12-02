"""Offline tests for run_colab_batch.batch: stop on every exit path, the 180 s start proof, and the kept-session case. No colab calls."""
import base64
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_colab_batch as r  # noqa: E402

EXP = {"SHOT-001": 175, "SHOT-002": 175}     # W-11: batch and fetch_ready take the expected frame count of every shot


@pytest.fixture(autouse=True)
def _clips_verified(monkeypatch):
    """W-11 tests of the real clip_verified live in test_run_colab_batch_w11.py; here clips count as verified."""
    monkeypatch.setattr(r.rs, "clip_verified", lambda *a, **k: True)


class FakeProc:
    def __init__(self, rc=0):
        self.rc = rc
        self.killed = False
        self.pid = None

    def poll(self):
        return None if not self.killed else -9

    def wait(self, timeout=None):
        if self.rc == "hang":
            raise subprocess.TimeoutExpired("colab", timeout)
        return self.rc

    def kill(self):
        self.killed = True


def setup(monkeypatch, started_answers, fetch_ok=True, rc=0):
    calls = []
    proc = FakeProc(rc)
    answers = iter(started_answers)

    def fake_cli(args, stdin=None, capture=False, check=True, timeout=None):
        calls.append(args[0])
        if args[0] == "sessions":
            return "[n] gpu-g4-s-x | Hardware: G4 | Shape: Standard | Variant: GPU\n"
        if args[0] == "ls":
            return "out/\n" if next(answers, True) else ".config/\n"
        if args[0] == "download" and not fetch_ok:
            raise r.RunError("download failed")
        return ""
    monkeypatch.setattr(r, "run_cli", fake_cli)
    monkeypatch.setattr(r, "fetch", (lambda n, p: None) if fetch_ok else (lambda n, p: (_ for _ in ()).throw(r.RunError("download failed"))))
    return calls, proc


def test_script_never_starts_stops_the_session(monkeypatch):
    calls, proc = setup(monkeypatch, [False] * 50)
    with pytest.raises(r.RunError, match="did not start"):
        r.batch("n", "G4", Path("x.py"), "res", expected=EXP,proof_seconds=30, poll=15, popen=lambda *a, **k: proc, sleep=lambda s: None)
    assert proc.killed and calls[-2:] == ["stop", "sessions"]


def test_start_proof_stops_at_the_deadline(monkeypatch):
    """W-01 review (Luna): the proof loop slept past 180 s (13 sleeps of 15 s = 195 s) before stopping."""
    calls, proc = setup(monkeypatch, [False] * 50)
    slept = []
    with pytest.raises(r.RunError, match="did not start"):
        r.batch("n", "G4", Path("x.py"), "res", expected=EXP,proof_seconds=180, poll=15, popen=lambda *a, **k: proc,
                sleep=slept.append)
    assert sum(slept) == 180 and calls[-2:] == ["stop", "sessions"]


def test_normal_run_stops_after_fetch(monkeypatch):
    calls, proc = setup(monkeypatch, [True])
    r.batch("n", "G4", Path("x.py"), "res", expected=EXP,popen=lambda *a, **k: proc, sleep=lambda s: None)
    assert calls[0] == "usage" and "new" in calls and calls[-2:] == ["stop", "sessions"]


def test_failed_download_keeps_the_session(monkeypatch, capsys):
    calls, proc = setup(monkeypatch, [True], fetch_ok=False)
    with pytest.raises(r.RunError):
        r.batch("n", "G4", Path("x.py"), "res", expected=EXP,popen=lambda *a, **k: proc, sleep=lambda s: None)
    assert "stop" not in calls and "SESSION KEPT" in capsys.readouterr().out


def test_run_error_after_fetch_still_stops(monkeypatch):
    calls, proc = setup(monkeypatch, [True], rc=1)
    with pytest.raises(r.RunError, match="exited 1"):
        r.batch("n", "G4", Path("x.py"), "res", expected=EXP,popen=lambda *a, **k: proc, sleep=lambda s: None)
    assert calls[-2:] == ["stop", "sessions"]


def test_hard_deadline_fetches_then_stops(monkeypatch):
    calls, proc = setup(monkeypatch, [True], rc="hang")
    with pytest.raises(r.RunError, match="exited 124"):
        r.batch("n", "G4", Path("x.py"), "res", expected=EXP,popen=lambda *a, **k: proc, sleep=lambda s: None, max_seconds=5,
                clock=iter(range(0, 1000, 100)).__next__)
    assert proc.killed and calls[-2:] == ["stop", "sessions"]


def test_lost_session_ends_local_wait_without_stopping_remote(monkeypatch, tmp_path):
    calls, proc = setup(monkeypatch, [True], rc="hang")
    original = r.run_cli
    checks = 0

    def cli(args, **kwargs):
        nonlocal checks
        if args[0] == "sessions":
            checks += 1
            if checks > 1:
                calls.append("sessions")
                return "[colab] No active sessions found on server.\n"
        return original(args, **kwargs)

    monkeypatch.setattr(r, "run_cli", cli)
    monkeypatch.setattr(r, "fetch_ready", lambda *a: 0)
    with pytest.raises(r.RunError, match="absent on 3 successful checks"):
        r.batch("n", "G4", tmp_path / "run.py", tmp_path / "res", expected=EXP,
                popen=lambda *a, **k: proc, sleep=lambda s: None, clock=lambda: 0)
    assert proc.killed and "stop" not in calls


def test_batch_deadline_includes_billable_upload_time(monkeypatch, tmp_path):
    (tmp_path / "upload_00.py").write_text("x=1", encoding="utf-8")
    calls, proc = setup(monkeypatch, [True], rc="hang")
    original = r.run_cli
    elapsed = [0]
    waits = []

    def cli(args, **kwargs):
        if args[:1] == ["exec"] and "-f" in args and "upload_00.py" in args[args.index("-f") + 1]:
            elapsed[0] += 4
        return original(args, **kwargs)

    def wait(timeout=None):
        waits.append(timeout)
        elapsed[0] += 1
        raise subprocess.TimeoutExpired("colab", timeout)

    proc.wait = wait
    monkeypatch.setattr(r, "run_cli", cli)
    monkeypatch.setattr(r, "fetch_ready", lambda *a: 0)
    with pytest.raises(r.RunError, match="exited 124"):
        r.batch("n", "G4", tmp_path / "run.py", tmp_path / "res", expected=EXP,
                popen=lambda *a, **k: proc, sleep=lambda s: None, max_seconds=5, clock=lambda: elapsed[0])
    assert len(waits) == 2 and elapsed[0] == 6


def test_transient_missing_session_and_health_errors_leave_render_running(monkeypatch, tmp_path):
    calls, proc = setup(monkeypatch, [True], rc="hang")
    original = r.run_cli
    health = iter([True, False, False, "error", False, False, True])
    polls = 0

    def cli(args, **kwargs):
        if args[0] == "sessions":
            state = next(health, True)
            if state == "error":
                raise r.RunError("temporary network error")
            if not state:
                return "[colab] No active sessions found on server.\n"
        return original(args, **kwargs)

    def ready(*args):
        nonlocal polls
        polls += 1
        if polls == 7:
            proc.rc = 0
        return 0

    monkeypatch.setattr(r, "run_cli", cli)
    monkeypatch.setattr(r, "fetch_ready", ready)
    r.batch("n", "G4", tmp_path / "run.py", tmp_path / "res", expected=EXP,
            popen=lambda *a, **k: proc, sleep=lambda s: None, clock=lambda: 0)
    assert polls >= 7 and calls[-2:] == ["stop", "sessions"]


def test_clip_is_saved_as_soon_as_its_shot_ends(monkeypatch, tmp_path):
    state = {"timeline": "START SHOT-001\nEND SHOT-001 rc=0 files=['a.mp4']\nSTART SHOT-002\n"}
    downloads = []

    def fake_cli(args, stdin=None, capture=False, check=True, timeout=None):
        if args[0] == "download" and args[3].endswith("timeline.txt"):
            Path(args[4]).write_text(state["timeline"], encoding="utf-8")
            return 0
        if args[0] == "ls":
            return "a.mp4\nnotes.txt\n"
        if args[0] == "download":
            Path(args[4]).write_bytes(b"x" * 60_000)
            if args[3].endswith(".mp4"):
                downloads.append(args[3])
            return 0
        return 0
    monkeypatch.setattr(r, "run_cli", fake_cli)
    got = set()
    assert r.fetch_ready("n", tmp_path, got, EXP) == 1 and got == {"SHOT-001"}
    assert (tmp_path / "SHOT-001" / "a.mp4").stat().st_size == 60_000
    assert r.fetch_ready("n", tmp_path, got, EXP) == 0 and len(downloads) == 1     # not fetched twice
    state["timeline"] += "END SHOT-002 rc=0 files=['b.mp4']\n"
    assert r.fetch_ready("n", tmp_path, got, EXP) == 1 and got == {"SHOT-001", "SHOT-002"}


def test_live_log_timeout_does_not_strand_finished_clip(monkeypatch, tmp_path):
    def cli(args, **kwargs):
        if args[0] == "download" and args[3].endswith("timeline.txt"):
            Path(args[4]).write_text("START SHOT-001\nEND SHOT-001 rc=0\n", encoding="utf-8")
            return 0
        if args[0] == "download" and args[3].endswith(("gpu.csv", ".log")):
            assert kwargs["timeout"] == 15
            raise r.RunError("optional snapshot timeout")
        if args[0] == "ls":
            return "a.mp4\n"
        if args[0] == "download":
            Path(args[4]).write_bytes(b"x" * 60000)
        return 0

    monkeypatch.setattr(r, "run_cli", cli)
    got = set()
    assert r.fetch_ready("n", tmp_path, got, EXP) == 1 and got == {"SHOT-001"}


def test_final_listing_preserves_setup_errors_and_space_names(tmp_path):
    names = ["a clip.mp4", "timeline.txt", "setup.log", "shell.log", "wgp_SHOT-001.log"]
    for name in names:
        (tmp_path / name).write_text("evidence", encoding="utf-8")
    (tmp_path / "unrelated.txt").write_text("not an output", encoding="utf-8")
    code = r.t0.LIST_CODE.replace('out = "/content/out"', f"out = {str(tmp_path)!r}")
    exec(code, {})
    assert set((tmp_path / "FILES.txt").read_text(encoding="utf-8").splitlines()) == set(names)


def test_a_failed_shot_is_not_marked_home(monkeypatch, tmp_path):
    def fake_cli(args, stdin=None, capture=False, check=True, timeout=None):
        if args[0] == "download" and args[3].endswith("timeline.txt"):
            Path(args[4]).write_text("END SHOT-001 rc=1 files=[]\n", encoding="utf-8")
            return 0
        return 0
    monkeypatch.setattr(r, "run_cli", fake_cli)
    got = set()
    assert r.fetch_ready("n", tmp_path, got, EXP) == 0 and not got


def test_uploads_run_before_the_script(monkeypatch, tmp_path):
    (tmp_path / "upload_00.py").write_text("x=1")
    (tmp_path / "upload_01.py").write_text("x=2")
    calls, proc = setup(monkeypatch, [True])
    r.batch("n", "G4", tmp_path / "run.py", "res", expected=EXP,popen=lambda *a, **k: proc, sleep=lambda s: None)
    assert calls[:5] == ["usage", "new", "sessions", "exec", "exec"] and calls[-2:] == ["stop", "sessions"]


def test_wrong_gpu_is_stopped(monkeypatch):
    calls = []

    def fake_cli(args, stdin=None, capture=False, check=True, timeout=None):
        calls.append(args[0])
        return "[n] gpu-t4-s-x | Hardware: T4 | Shape: Standard\n" if args[0] == "sessions" else ""
    monkeypatch.setattr(r, "run_cli", fake_cli)
    with pytest.raises(r.RunError, match="not G4"):
        r.batch("n", "G4", Path("x.py"), "res", expected=EXP,popen=lambda *a, **k: FakeProc(), sleep=lambda s: None)
    assert "exec" not in calls and calls[-2:] == ["stop", "sessions"]


def test_one_failed_download_does_not_strand_the_rest(monkeypatch, tmp_path):
    got = []

    def fake_cli(args, stdin=None, capture=False, check=True, timeout=None):
        if args[0] == "download" and args[3].endswith("FILES.txt"):
            Path(args[4]).write_text("a/a.mp4\nb/b clip with spaces.mp4\n", encoding="utf-8")
        elif args[0] == "download" and args[3].endswith("a.mp4"):
            raise r.RunError("boom")
        elif args[0] == "download":
            Path(args[4]).write_bytes(b"x" * 60_000)
            got.append(args[3])
        return ""
    monkeypatch.setattr(r, "run_cli", fake_cli)
    with pytest.raises(r.RunError, match="did not come home"):
        r.fetch("n", tmp_path)
    assert any(g.endswith("b clip with spaces.mp4") for g in got)      # a name with spaces stays ONE path


def spy_cli(monkeypatch):
    inner, seen = r.run_cli, []

    def spy(args, stdin=None, **kw):
        seen.append((args, stdin))
        return inner(args, stdin=stdin, **kw)
    monkeypatch.setattr(r, "run_cli", spy)
    return seen


def test_hf_token_goes_to_the_vm_through_stdin_only(monkeypatch, tmp_path, capsys):
    tok = tmp_path / "t.txt"
    tok.write_text("hf_SECRET123\n")
    calls, proc = setup(monkeypatch, [True])
    seen = spy_cli(monkeypatch)
    r.batch("n", "G4", Path("x.py"), "res", expected=EXP,popen=lambda *a, **k: proc, sleep=lambda s: None, hf_token_file=tok)
    sent = [(a, s) for a, s in seen if s and "hf_SECRET123" in s]
    assert len(sent) == 1 and sent[0][0] == ["exec", "-s", "n"]                       # stdin of one exec writes /content/.hf_token
    assert not any("hf_SECRET123" in " ".join(a) for a, _ in seen)                    # never in an argument
    assert "hf_SECRET123" not in capsys.readouterr().out                              # never printed


def test_no_token_file_means_no_token_call(monkeypatch, tmp_path):
    calls, proc = setup(monkeypatch, [True])
    seen = spy_cli(monkeypatch)
    r.batch("n", "G4", Path("x.py"), "res", expected=EXP,popen=lambda *a, **k: proc, sleep=lambda s: None, hf_token_file=tmp_path / "missing.txt")
    assert not any(s and "hf_token" in s for _, s in seen)


def test_failed_new_checks_for_a_stray_session(monkeypatch, capsys):
    seen = []

    def fake_cli(args, stdin=None, capture=False, check=True, timeout=None):
        seen.append(args[0])
        if args[0] == "new":
            raise r.RunError("colab new failed (exit 1)")
        return ""
    monkeypatch.setattr(r, "run_cli", fake_cli)
    with pytest.raises(r.RunError):
        r.batch("n", "G4", Path("x.py"), "res", expected=EXP,popen=lambda *a, **k: FakeProc(), sleep=lambda s: None)
    assert seen == ["usage", "new", "sessions", "usage"] and "Manage sessions" in capsys.readouterr().out


def test_a_dropped_upload_is_repeated(monkeypatch, tmp_path):
    (tmp_path / "upload_00.py").write_text("print(1)")
    calls, proc = setup(monkeypatch, [True])
    inner = r.run_cli
    state = {"n": 0}

    def flaky(args, stdin=None, **kw):
        if args[0] == "exec" and "-f" in args and args[args.index("-f") + 1].endswith("upload_00.py"):
            state["n"] += 1
            if state["n"] == 1:
                raise r.RunError("colab exec failed (exit 1)")
        return inner(args, stdin=stdin, **kw)
    monkeypatch.setattr(r, "run_cli", flaky)
    r.batch("n", "G4", tmp_path / "run.py", "res", expected=EXP,popen=lambda *a, **k: proc, sleep=lambda s: None)
    assert state["n"] == 2 and calls[-2:] == ["stop", "sessions"]


def test_the_wait_ends_when_the_timeline_says_all_done(monkeypatch, tmp_path):
    calls, proc = setup(monkeypatch, [True], rc="hang")                 # the local colab exec never exits (W17)

    def fake_ready(name, results, got, *a, **k):
        results.mkdir(parents=True, exist_ok=True)
        (results / "timeline.txt").write_text("[  1.0s] START SHOT-009\n[ 514.4s] ALL DONE\n")
        return 0
    monkeypatch.setattr(r, "fetch_ready", fake_ready)
    monkeypatch.setattr(r, "fetch", lambda *a, **k: None)
    r.batch("n", "G4", Path("x.py"), tmp_path / "res", expected=EXP,popen=lambda *a, **k: proc, sleep=lambda s: None)
    assert proc.killed and calls[-2:] == ["stop", "sessions"]


def test_script_finished_reads_the_timeline(tmp_path):
    t = tmp_path / "t.txt"
    assert r.script_finished(t) is None
    t.write_text("[ 5.0s] START SHOT-009\n")
    assert r.script_finished(t) is None
    t.write_text("[ 5.0s] SETUP FAILED: see setup.log\n")
    assert r.script_finished(t) == 1
    t.write_text("[ 9.0s] FAILED: SHOT-009\n")
    assert r.script_finished(t) == 1
    t.write_text("[ 9.0s] ALL DONE\n")
    assert r.script_finished(t) == 0


def test_deadline_option_replaces_deadman_and_is_capped():
    """Round 17: --deadline-seconds replaces the dead-man estimate; default unchanged; never above MAX_BATCH_SECONDS."""
    ten = {f"SHOT-T0-A-S{i}": 141 for i in range(10)}
    assert r.batch_limit(ten) == float("inf")      # 2026-12-02: no flag = no time limit
    assert r.batch_limit(ten, 2000) == 2000
    assert r.batch_limit(ten, 10800) == 10800
    assert r.batch_limit(ten, 99999) == r.MAX_BATCH_SECONDS


def test_max_batch_seconds_replaces_the_cap_and_deadline_can_use_it():
    """Round 18: --max-batch-seconds replaces MAX_BATCH_SECONDS for one run; 21600 s deadline needs both options."""
    ten = {f"SHOT-T0-A-S{i}": 141 for i in range(10)}
    assert r.batch_limit(ten, 21600) == r.MAX_BATCH_SECONDS          # default cap 10800 still applies
    assert r.batch_limit(ten, 21600, 21600) == 21600
    assert r.batch_limit(ten, None, 21600) == r.rs.deadman_seconds(r.FRAME_SECONDS_ESTIMATE * 141, 10)   # estimate below the cap
    assert r.batch_limit(ten, 99999, 21600) == 21600


# ---- sequential mode (owner 2026-11-27): --go sends the first shot, --send, --stop ------------------
# Fake colab CLI: every call is recorded as (command, stdin). The batch folder is named "bat", so the session is "[bat]".

SEQ_SETTINGS = {"SHOT-001": {"seed": 1, "prompt": "p1"}, "SHOT-002": {"seed": 2, "prompt": "p2"}}


def _seq_batch(tmp_path, ids=("SHOT-001",), inbox=True):
    folder = tmp_path / "colab_batches" / "bat"
    folder.mkdir(parents=True, exist_ok=True)
    blob =base64.b64encode(json.dumps({i: SEQ_SETTINGS[i] for i in ids}).encode()).decode()
    head = "/content/inbox\n" if inbox else "print(1)\n"
    (folder / "run.py").write_text(head + 'for sid, settings in json.loads(base64.b64decode("%s")):\n    pass\n' % blob, encoding="utf-8")
    (folder / "render_manifest.json").write_text(json.dumps({"shots": [{"id": i, "frames": 175} for i in ids]}), encoding="utf-8")
    return folder


def _seq_cli(monkeypatch, timeline=None, files_fail=False, listed=True, ls_out="out/\n"):
    calls = []

    def fake(args, stdin=None, capture=False, check=True, timeout=None):
        calls.append((args[0], stdin))
        if args[0] == "sessions":
            return "[bat] gpu-g4-s-x | Hardware: G4 | Shape: Standard\n" if listed else "[colab] No active sessions found on server.\n"
        if args[0] == "ls":
            return ls_out
        if args[0] == "download":                      # download -s NAME SRC DST
            src, dst = args[3], args[4]
            if src.endswith("FILES.txt"):
                if files_fail:
                    raise r.RunError("download failed")
                Path(dst).write_text("", encoding="utf-8")
            elif src.endswith("timeline.txt") and timeline is not None:
                Path(dst).write_text(timeline, encoding="utf-8")
        return ""
    monkeypatch.setattr(r, "run_cli", fake)
    return calls


def _main_seq(tmp_path, monkeypatch, ids=("SHOT-001",)):
    _seq_batch(tmp_path, ids)
    (tmp_path / "req.txt").write_text("", encoding="utf-8")
    monkeypatch.setattr(r, "HERE", tmp_path)
    monkeypatch.setattr(r, "free_checks", lambda *a, **k: [])
    monkeypatch.setattr(r, "settings_failures", lambda *a, **k: [])
    return ["bat", "--mode", "sequential", "--results", str(tmp_path / "res")]


def test_sequential_start_sends_only_the_first_shot(monkeypatch, tmp_path, capsys):
    calls = _seq_cli(monkeypatch)
    proc = FakeProc()
    r.sequential_go("bat", "G4", tmp_path / "run.py", tmp_path / "res", "SHOT-001", {"seed": 1, "output_filename": "SHOT-001"}, "hint",
                    popen=lambda *a, **k: proc, sleep=lambda s: None, hf_token_file=tmp_path / "none.txt")
    cmds = [c for c, _ in calls]
    sends = [s for c, s in calls if s and "/content/inbox/" in s]
    assert cmds == ["usage", "new", "sessions", "ls", "exec"]          # usage, new, hardware, proof, the one send
    assert len(sends) == 1 and "SHOT-001.json" in sends[0] and "SHOT-002" not in sends[0]
    assert "stop" not in cmds and not proc.killed                       # the session keeps running
    assert "BILLING" in capsys.readouterr().out


def test_sequential_failed_proof_stops_the_session(monkeypatch, tmp_path):
    calls = _seq_cli(monkeypatch, ls_out=".config/\n")
    proc = FakeProc()
    with pytest.raises(r.RunError, match="did not start"):
        r.sequential_go("bat", "G4", tmp_path / "run.py", tmp_path / "res", "SHOT-001", {}, "hint",
                        popen=lambda *a, **k: proc, sleep=lambda s: None, proof_seconds=30, hf_token_file=tmp_path / "none.txt")
    cmds = [c for c, _ in calls]
    assert proc.killed and cmds[-3:] == ["stop", "sessions", "usage"]
    assert not any(s and "/content/inbox/" in s for _, s in calls)      # nothing sent


def test_send_writes_the_inbox_file_and_prints_the_done_line(monkeypatch, tmp_path, capsys):
    calls = _seq_cli(monkeypatch, timeline="[ 1.0s] START SHOT-001\n[ 500.0s] DONE SHOT-001\n")
    r.sequential_send("bat", tmp_path / "res", {"SHOT-001": 175}, "SHOT-001", {"seed": 1, "output_filename": "SHOT-001"})
    sends = [s for c, s in calls if s and "/content/inbox/" in s]
    assert len(sends) == 1 and "SHOT-001.json" in sends[0]
    assert "VM LOG: [ 500.0s] DONE SHOT-001" in capsys.readouterr().out
    assert "stop" not in [c for c, _ in calls]


def test_stop_writes_stop_fetches_and_always_stops(monkeypatch, tmp_path, capsys):
    calls = _seq_cli(monkeypatch, timeline="[ 1.0s] START SHOT-001\n[ 9.0s] ALL DONE\n")
    r.sequential_stop("bat", tmp_path / "res", {"SHOT-001": 175}, sleep=lambda s: None, clock=lambda: 0)
    cmds = [c for c, _ in calls]
    assert cmds[0] == "exec" and any(s and "/content/inbox/STOP" in s for _, s in calls)
    assert cmds[-3:] == ["stop", "sessions", "usage"]
    assert "SESSION KEPT" not in capsys.readouterr().out


def test_stop_with_a_failed_download_keeps_the_session(monkeypatch, tmp_path, capsys):
    calls = _seq_cli(monkeypatch, timeline="[ 9.0s] ALL DONE\n", files_fail=True)
    r.sequential_stop("bat", tmp_path / "res", {"SHOT-001": 175}, sleep=lambda s: None, clock=lambda: 0)
    cmds = [c for c, _ in calls]
    assert "stop" not in cmds and cmds[-2:] == ["sessions", "usage"]
    assert "SESSION KEPT" in capsys.readouterr().out


def test_stop_wait_is_bounded(monkeypatch, tmp_path, capsys):
    calls = _seq_cli(monkeypatch, timeline="[ 1.0s] START SHOT-001\n")          # never finishes
    slept, ticks = [], iter(range(0, 100000, 100))
    r.sequential_stop("bat", tmp_path / "res", {"SHOT-001": 175}, sleep=slept.append, clock=lambda: next(ticks), wait_seconds=250, poll=15)
    assert "WAIT LIMIT" in capsys.readouterr().out and len(slept) == 2
    assert [c for c, _ in calls][-3:] == ["stop", "sessions", "usage"]


def test_sequential_dry_run_spends_nothing(tmp_path, monkeypatch, capsys):
    base = _main_seq(tmp_path, monkeypatch, ids=("SHOT-001", "SHOT-002"))
    calls = _seq_cli(monkeypatch)
    assert r.main(base + ["--min-free-gb", "1", "--requirements", str(tmp_path / "req.txt")]) == 0
    out = capsys.readouterr().out
    assert calls == [] and "MODE: sequential" in out and "ONLY the first shot (SHOT-001)" in out and "dry run printed" in out


def test_send_and_stop_dry_runs_call_nothing(tmp_path, monkeypatch, capsys):
    base = _main_seq(tmp_path, monkeypatch, ids=("SHOT-001", "SHOT-002"))
    calls = _seq_cli(monkeypatch)
    assert r.main(base + ["--send", "SHOT-002"]) == 0
    assert r.main(base + ["--stop"]) == 0
    out = capsys.readouterr().out
    assert calls == [] and "SHOT-002.json" in out and "colab stop -s bat" in out


def test_send_and_stop_need_sequential_mode(tmp_path, monkeypatch):
    _main_seq(tmp_path, monkeypatch)
    calls = _seq_cli(monkeypatch)
    assert r.main(["bat", "--results", str(tmp_path / "res"), "--send", "SHOT-001"]) == 1
    assert r.main(["bat", "--results", str(tmp_path / "res"), "--stop", "--go"]) == 1
    assert calls == []


def test_sequential_refused_for_a_run_built_in_batch_mode(tmp_path, monkeypatch):
    base = _main_seq(tmp_path, monkeypatch)
    _seq_batch(tmp_path, inbox=False)            # overwrites run.py: no /content/inbox reader
    calls = _seq_cli(monkeypatch)
    assert r.main(base + ["--min-free-gb", "1", "--requirements", str(tmp_path / "req.txt"), "--go", "--no-qa"]) == 1
    assert calls == []


def test_sequential_go_through_main_leaves_the_session_running(tmp_path, monkeypatch):
    base = _main_seq(tmp_path, monkeypatch)
    calls = _seq_cli(monkeypatch)
    proc = FakeProc()
    monkeypatch.setattr(r.subprocess, "Popen", lambda *a, **k: proc)
    monkeypatch.setattr(r, "HF_TOKEN_FILE", str(tmp_path / "no_token.txt"))     # never read the real token in a test
    code = r.main(base + ["--min-free-gb", "1", "--requirements", str(tmp_path / "req.txt"), "--go", "--no-qa"])
    cmds = [c for c, _ in calls]
    assert code == 0 and cmds == ["usage", "new", "sessions", "ls", "exec"] and "stop" not in cmds and not proc.killed


def test_inbox_code_writes_one_file_atomically_and_has_a_size_cap():
    code = r.inbox_code("SHOT-001", {"seed": 7, "output_filename": "SHOT-001"})
    compile(code, "inbox", "exec")
    assert "/content/inbox/SHOT-001.json" in code and "os.replace" in code
    with pytest.raises(r.RunError):
        r.inbox_code("SHOT-001", {"x": "a" * (4 * 1024 * 1024)})


def test_shot_id_is_checked_before_any_file_is_read(tmp_path):
    with pytest.raises(r.RunError, match="not a shot id"):
        r.shot_settings(tmp_path / "run.py", "../../etc")


def _old_state(tmp_path, hours, gpu="G4", pid=4242):
    import time
    state = {"session": "bat", "gpu": gpu, "pid": pid, "started": time.time() - hours * 3600}
    (tmp_path / "colab_batches" / "bat" / "sequential_state.json").write_text(json.dumps(state), encoding="utf-8")
    return state


def test_sequential_go_records_pid_session_gpu_and_start(monkeypatch, tmp_path):
    calls = _seq_cli(monkeypatch)
    proc = FakeProc()
    proc.pid = 4242
    r.sequential_go("bat", "G4", tmp_path / "run.py", tmp_path / "res", "SHOT-001", {"seed": 1}, "hint",
                    popen=lambda *a, **k: proc, sleep=lambda s: None, hf_token_file=tmp_path / "none.txt")
    state = json.loads((tmp_path / "sequential_state.json").read_text(encoding="utf-8"))
    assert state["pid"] == 4242 and state["session"] == "bat" and state["gpu"] == "G4" and state["started"] > 0


def test_stop_kills_the_recorded_pid_and_removes_the_state(monkeypatch, tmp_path):
    calls = _seq_cli(monkeypatch, timeline="[ 9.0s] ALL DONE\n")
    killed = []
    monkeypatch.setattr(r, "kill_pid", killed.append)
    state_file = tmp_path / "sequential_state.json"
    state_file.write_text("{}", encoding="utf-8")
    r.sequential_stop("bat", tmp_path / "res", {"SHOT-001": 175}, sleep=lambda s: None, clock=lambda: 0,
                      state={"pid": 4242, "session": "bat", "gpu": "G4", "started": 0}, state_file=state_file)
    assert killed == [4242] and not state_file.exists()
    assert [c for c, _ in calls][-3:] == ["stop", "sessions", "usage"]


def test_send_refuses_an_old_session_and_stop_still_works(tmp_path, monkeypatch, capsys):
    base = _main_seq(tmp_path, monkeypatch, ids=("SHOT-001", "SHOT-002"))
    _old_state(tmp_path, hours=4)
    calls = _seq_cli(monkeypatch, timeline="[ 9.0s] ALL DONE\n")
    killed = []
    monkeypatch.setattr(r, "kill_pid", killed.append)
    assert r.main(base + ["--send", "SHOT-002", "--go"]) == 1
    assert calls == []
    out = capsys.readouterr().out
    assert "ELAPSED: 4.00 h" in out and "ESTIMATE" in out and "run --stop" in out
    assert r.main(base + ["--stop", "--go"]) == 0
    assert killed == [4242] and [c for c, _ in calls][-3:] == ["stop", "sessions", "usage"]
    assert not (tmp_path / "colab_batches" / "bat" / "sequential_state.json").exists()


def test_send_without_a_recorded_session_is_refused(tmp_path, monkeypatch):
    base = _main_seq(tmp_path, monkeypatch, ids=("SHOT-001", "SHOT-002"))
    calls = _seq_cli(monkeypatch)
    assert r.main(base + ["--send", "SHOT-002", "--go"]) == 1 and calls == []


def test_stop_dry_run_prints_the_estimate_and_calls_nothing(tmp_path, monkeypatch, capsys):
    base = _main_seq(tmp_path, monkeypatch, ids=("SHOT-001", "SHOT-002"))
    _old_state(tmp_path, hours=2, gpu="A100")
    calls = _seq_cli(monkeypatch)
    assert r.main(base + ["--stop"]) == 0
    out = capsys.readouterr().out
    assert calls == [] and "ELAPSED: 2.00 h" in out and "13.46 units" in out and "6.73 units/h" in out


def test_send_reports_how_many_shots_are_queued_behind(monkeypatch, tmp_path, capsys):
    calls = _seq_cli(monkeypatch)
    inner = r.run_cli

    def wrapped(args, stdin=None, capture=False, **kw):
        if stdin and "listdir" in stdin:
            return "PENDING 3\n"
        return inner(args, stdin=stdin, capture=capture, **kw)
    monkeypatch.setattr(r, "run_cli", wrapped)
    r.sequential_send("bat", tmp_path / "res", {"SHOT-001": 175}, "SHOT-001", {"seed": 1, "output_filename": "SHOT-001"})
    assert "queued behind 2 shots" in capsys.readouterr().out


def _state_file(tmp_path, pid=4242, watcher_pid=4343, gpu="G4"):
    import time
    state = {"session": "bat", "gpu": gpu, "pid": pid, "watcher_pid": watcher_pid, "started": time.time()}
    p = tmp_path / "colab_batches" / "bat" / "sequential_state.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(state), encoding="utf-8")
    return p


def test_go_starts_a_detached_watcher_and_records_its_pid(monkeypatch, tmp_path):
    _seq_cli(monkeypatch)
    proc, watch = FakeProc(), FakeProc()
    proc.pid, watch.pid = 4242, 4343
    seen = []

    def watch_popen(argv, **kw):
        seen.append((argv, kw))
        return watch
    r.sequential_go("bat", "G4", tmp_path / "run.py", tmp_path / "res", "SHOT-001", {"seed": 1}, "hint",
                    popen=lambda *a, **k: proc, sleep=lambda s: None, hf_token_file=tmp_path / "none.txt",
                    watch_argv=["py", "run_colab_batch.py", "bat", "--watch"], watch_popen=watch_popen)
    argv, kw = seen[0]
    assert "--watch" in argv and kw["stdin"] is r.subprocess.DEVNULL and kw["close_fds"] is True
    assert kw.get("creationflags") == 0x208 or kw.get("start_new_session") is True
    state = json.loads((tmp_path / "sequential_state.json").read_text(encoding="utf-8"))
    assert state["watcher_pid"] == 4343 and state["pid"] == 4242


def test_watcher_stops_the_session_after_worker_stopped(monkeypatch, tmp_path):
    calls = _seq_cli(monkeypatch, timeline="[ 9.0s] START SHOT-001\n[ 10.0s] WORKER STOPPED\n")
    killed = []
    monkeypatch.setattr(r, "kill_pid", killed.append)
    state_file = _state_file(tmp_path)
    assert r.run_watch(tmp_path / "colab_batches" / "bat" / "run.py", tmp_path / "res", {"SHOT-001": 175}, sleep=lambda s: None) == 0
    assert killed == [4242]                  # the watcher does not kill itself
    assert not state_file.exists()
    assert [c for c, _ in calls][-3:] == ["stop", "sessions", "usage"]


def test_watcher_stops_when_the_session_is_gone(monkeypatch, tmp_path):
    calls = _seq_cli(monkeypatch, listed=False)
    monkeypatch.setattr(r, "kill_pid", lambda pid: None)
    _state_file(tmp_path)
    assert r.run_watch(tmp_path / "colab_batches" / "bat" / "run.py", tmp_path / "res", {"SHOT-001": 175}, sleep=lambda s: None) == 0
    assert "stop" in [c for c, _ in calls]


def test_watcher_without_a_state_file_does_nothing(tmp_path, capsys):
    assert r.run_watch(tmp_path / "colab_batches" / "bat" / "run.py", tmp_path / "res", {"SHOT-001": 175}, sleep=lambda s: None) == 1


def test_stop_also_kills_the_watcher(tmp_path, monkeypatch):
    base = _main_seq(tmp_path, monkeypatch, ids=("SHOT-001", "SHOT-002"))
    _state_file(tmp_path)
    _seq_cli(monkeypatch, timeline="[ 9.0s] ALL DONE\n")
    killed = []
    monkeypatch.setattr(r, "kill_pid", killed.append)
    assert r.main(base + ["--stop", "--go"]) == 0
    assert killed == [4242, 4343]


def test_dry_run_starts_no_watcher_and_no_process(tmp_path, monkeypatch):
    base = _main_seq(tmp_path, monkeypatch, ids=("SHOT-001", "SHOT-002"))
    calls = _seq_cli(monkeypatch)

    def boom(*a, **k):
        raise AssertionError("a dry run must start nothing")
    monkeypatch.setattr(r.subprocess, "Popen", boom)
    monkeypatch.setattr(r, "start_watcher", boom)
    assert r.main(base + ["--min-free-gb", "1", "--requirements", str(tmp_path / "req.txt")]) == 0
    assert calls == []


def test_no_flags_means_no_time_limit_and_a_flag_keeps_the_old_cap():
    """2026-12-02: no --deadline-seconds and no --max-batch-seconds = float('inf'); with a flag the old capped value is kept."""
    ten = {f"SHOT-T0-A-S{i}": 141 for i in range(10)}
    assert r.batch_limit(ten) == float("inf")
    assert isinstance(r.batch_limit(ten, 21600, 21600), int) and r.batch_limit(ten, 21600, 21600) == 21600
    assert r.batch_limit(ten, None, 21600) == r.rs.deadman_seconds(r.FRAME_SECONDS_ESTIMATE * 141, 10)
