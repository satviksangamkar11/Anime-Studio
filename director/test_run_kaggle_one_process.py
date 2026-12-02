"""Render modes of run_kaggle (BUILD_SPEC_RENDER_MODES.md): "batch" = one WanGP queue (queue.json), "sequential" = one resident
WanGP session fed from the inbox, "per-shot" = the old loop, byte-identical to before. Batch clip saving, 429 retry and the
watcher re-copy are checked by running the generated loop with a fake WanGP."""
import ast
import base64
import json
import os
import re
import shutil
import sys
import threading
import time
import types
from pathlib import Path

import pytest

needs_ffmpeg_marker = pytest.mark.skipif(shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None, reason="ffmpeg not installed")

import run_kaggle
from test_dry_run import FL, REF, embedded_blobs, make_root

WGP_CALL = re.compile(r"wgp\.py --process")
BACKUP = Path("D:/aai work/anime_studio/research/h3_system_v2_2026-11-27/build_refs/backup_before_build/run_kaggle.py")


def built(tmp_path, mode="batch", idle_minutes=15, max_session_hours=6):
    make_root(tmp_path)
    script, _ = run_kaggle.build([FL, REF], tmp_path, "b1", mode=mode, idle_minutes=idle_minutes, max_session_hours=max_session_hours)
    return script


def loop_text(script):
    """The shot loop as the generated script has it: from 'results = {}' up to the finish call."""
    return script[script.index("results = {}\n"):script.index("\nfinish(results)\n") + 1]


def wait_free_clock(now=time.time):
    class Clock:
        sleep = staticmethod(lambda _s: None)
        time = staticmethod(now)
    return Clock


# ---------- batch ----------

def run_batch_loop(script, tmp_path, fail_sids=(), fail_429_once=None):
    """Runs the generated batch loop with a fake WanGP: each queued task writes <output_filename>.mp4 into --output-dir
    (skipped for fail_sids); fail_429_once: on the first WanGP run that shot gets a 429 line and no clip."""
    out, app = tmp_path / "out", tmp_path / "app"
    out.mkdir(); app.mkdir()
    calls = []

    def fake_sh(cmd, log="shell.log"):
        qpath = Path(re.search(r"--process (\S+)", cmd).group(1))
        odir = Path(re.search(r"--output-dir (\S+)", cmd).group(1))
        queue = json.loads(qpath.read_text(encoding="utf-8"))
        calls.append([q["output_filename"] for q in queue])
        with open(out / log, "a") as f:
            for q in queue:
                sid = q["output_filename"]
                if sid in fail_sids:
                    f.write(f"task {sid} failed\n")
                elif fail_429_once == sid and len(calls) == 1:
                    f.write("429 Too Many Requests\n")
                else:
                    (odir / f"{sid}.mp4").write_bytes(b"clip " + sid.encode())
        return 0

    notes = []
    ns = {"json": json, "base64": base64, "shutil": shutil, "threading": threading, "Path": Path, "time": wait_free_clock(),
          "OUT": out, "APP": app, "note": notes.append, "sh": fake_sh}
    exec(compile(loop_text(script), "run_loop", "exec"), ns)
    return ns, notes, calls


def test_batch_script_has_exactly_one_wgp_call_on_a_queue(tmp_path):
    script = built(tmp_path)
    ast.parse(script)
    assert len(WGP_CALL.findall(script)) == 1
    assert "--process {qf}" in script and '"queue.json"' in script


def test_queue_holds_all_shots_in_order(tmp_path):
    script = built(tmp_path)
    settings = next(b for b in embedded_blobs(script) if "SHOT-01" in b)
    _, _, calls = run_batch_loop(script, tmp_path)
    assert calls == [["SHOT-01", "SHOT-02"]]                      # one WanGP run, shot order
    queue = json.loads((tmp_path / "app" / "queue.json").read_text(encoding="utf-8"))
    assert [q["output_filename"] for q in queue] == ["SHOT-01", "SHOT-02"]
    for q in queue:   # every shot's own settings, only the output name added
        assert {k: v for k, v in q.items() if k != "output_filename"} == settings[q["output_filename"]]


def test_clips_are_mapped_by_shot_id_and_saved_at_once(tmp_path):
    script = built(tmp_path)
    ns, notes, _ = run_batch_loop(script, tmp_path)
    assert ns["results"] == {"SHOT-01": "ok", "SHOT-02": "ok"}
    for sid in ("SHOT-01", "SHOT-02"):
        assert (tmp_path / "out" / sid / f"{sid}.mp4").is_file()
        assert any(n.startswith(f"saved {sid}.mp4") for n in notes)
    assert any(n.startswith("QUEUE DONE: 2 of 2 shots") and "2 clips" in n for n in notes)


def test_a_failed_shot_is_failed_and_the_others_stay_ok(tmp_path):
    script = built(tmp_path)
    ns, _, calls = run_batch_loop(script, tmp_path, fail_sids=("SHOT-02",))
    assert ns["results"] == {"SHOT-01": "ok", "SHOT-02": "failed"}
    assert calls == [["SHOT-01", "SHOT-02"]]                      # no 429, so no retry


def test_429_reruns_only_the_shots_without_a_clip(tmp_path):
    script = built(tmp_path)
    ns, _, calls = run_batch_loop(script, tmp_path, fail_429_once="SHOT-02")
    assert calls == [["SHOT-01", "SHOT-02"], ["SHOT-02"]]        # the retry queue has only the missing shot
    assert ns["results"] == {"SHOT-01": "ok", "SHOT-02": "ok"}
    retry = json.loads((tmp_path / "app" / "queue_retry_2.json").read_text(encoding="utf-8"))
    assert [q["output_filename"] for q in retry] == ["SHOT-02"]


def test_retry_condition_is_the_proven_runner_condition(tmp_path):
    """The per-shot runner (RUNNER) retries on the full '429 Too Many Requests' text; the batch loop uses the same text."""
    assert '"429 Too Many Requests" not in' in run_kaggle.RUNNER
    assert '"429 Too Many Requests" not in new_log' in built(tmp_path)


def test_a_clip_that_changes_after_its_copy_is_copied_again(tmp_path):
    """The batch watcher keeps the size each clip had when copied; a clip rewritten later (audio mux) is copied again."""
    script = built(tmp_path)
    text = script[script.index("def watch_clips"):script.index("def run_queue")]
    render = tmp_path / "render"; render.mkdir()
    clip = render / "SHOT-01.mp4"; clip.write_bytes(b"x" * 5)
    copies, notes = [], []

    class Stop:   # pass 1 and 2 not stopped; on pass 3 WanGP has exited and rewrites the clip first
        calls = 0
        def is_set(self):
            Stop.calls += 1
            if Stop.calls == 3: clip.write_bytes(b"x" * 9)
            return Stop.calls >= 3

    ns = {"RENDER": render, "settings_all": {"SHOT-01": {}}, "note": notes.append, "time": wait_free_clock(),
          "save_clip": lambda p: copies.append((p.name, p.stat().st_size))}
    exec(compile(text, "watch", "exec"), ns)
    ns["watch_clips"](Stop())
    assert copies == [("SHOT-01.mp4", 5), ("SHOT-01.mp4", 9)]     # copied when stable, copied again after the change
    assert any("changed after its copy (5 -> 9 bytes)" in n for n in notes)


# ---------- sequential ----------

class FakeErr:
    def __init__(self, message):
        self.message = message
    def __str__(self):
        return self.message


class FakeJob:
    def __init__(self, path, success, errors, stream, stuck=False):
        self._path, self._success, self._errors, self._stream, self._stuck = path, success, errors, stream, stuck
        self.events = self
    def iter(self, timeout=None):
        for text in self._stream:
            yield types.SimpleNamespace(kind="stream", data=types.SimpleNamespace(stream="stdout", text=text))
    def result(self, timeout=None):
        if self._stuck:   # WanGP's SessionJob.result(timeout) raises TimeoutError when the job does not finish in time
            raise TimeoutError("WanGP session job timed out")
        files = [str(self._path)] if self._success else []
        return types.SimpleNamespace(success=self._success, generated_files=files, errors=[FakeErr(e) for e in self._errors])


def run_sequential(script, tmp_path, monkeypatch, plan, clock=None):
    """Runs the generated sequential loop with a fake WanGP API (shared.api.init). plan[sid] is a list of job outcomes:
    "ok", or "429" (one attempt that fails with the HF 429 text). Returns (ns, notes, submitted, init_calls, closed)."""
    out, app = tmp_path / "out", tmp_path / "app"
    out.mkdir(); app.mkdir()
    submitted, init_calls, state = [], [], {"closed": False}

    class FakeSession:
        def submit_task(self, settings):
            sid = settings["output_filename"]
            submitted.append(sid)
            outcome = plan[sid].pop(0)
            path = out / "render_seq" / f"{sid}_gen.mp4"
            path.parent.mkdir(parents=True, exist_ok=True)
            if outcome == "ok":
                path.write_bytes(b"gen " + sid.encode())
                return FakeJob(path, True, [], [f"rendering {sid}"])
            if outcome == "timeout":
                return FakeJob(path, False, [], [], stuck=True)
            if outcome == "fail":
                return FakeJob(path, False, ["model crashed"], ["traceback"])
            return FakeJob(path, False, ["429 Too Many Requests"], ["HF said 429"])
        def close(self):
            state["closed"] = True

    def fake_init(**kwargs):
        init_calls.append(kwargs)
        return FakeSession()

    api = types.ModuleType("shared.api"); api.init = fake_init
    monkeypatch.setitem(sys.modules, "shared", types.ModuleType("shared"))
    monkeypatch.setitem(sys.modules, "shared.api", api)
    monkeypatch.chdir(tmp_path)   # the loop does os.chdir(APP)
    monkeypatch.setattr(sys, "path", list(sys.path))
    inbox = tmp_path / "inbox"; inbox.mkdir()
    for sid in plan:   # the PC side drops one file per shot; the file name is the shot id
        (inbox / f"{sid}.json").write_text("{}", encoding="utf-8")
    notes = []
    ns = {"json": json, "base64": base64, "shutil": shutil, "Path": Path, "os": os, "time": clock or wait_free_clock(),
          "OUT": out, "APP": app, "note": notes.append}
    text = re.sub(r'INBOX = Path\("[^"]+"\)', lambda m: f"INBOX = Path({str(inbox)!r})", loop_text(script), count=1)   # the test inbox
    exec(compile(text, "seq", "exec"), ns)
    return ns, notes, submitted, init_calls, state["closed"]


def test_sequential_script_has_no_wgp_process_call_and_one_init(tmp_path):
    script = built(tmp_path, mode="sequential")
    ast.parse(script)
    assert "wgp.py --process" not in script
    assert script.count("from shared.api import init") == 1
    assert script.count("init(root=APP") == 1 and script.count("session.submit_task(") == 1
    assert "/inbox" in script and "STOP" in script and "IDLE TIMEOUT" in script


def test_sequential_idle_timeout_is_settable_at_build(tmp_path):
    assert "IDLE_LIMIT = 15.0 * 60" in built(tmp_path, mode="sequential")
    assert "IDLE_LIMIT = 2.0 * 60" in built(tmp_path, mode="sequential", idle_minutes=2)


def test_sequential_runs_each_inbox_shot_once_with_one_init(tmp_path, monkeypatch):
    script = built(tmp_path, mode="sequential", idle_minutes=-1)   # idle limit already passed: exit when the inbox is empty
    ns, notes, submitted, init_calls, closed = run_sequential(script, tmp_path, monkeypatch,
                                                              {"SHOT-01": ["ok"], "SHOT-02": ["ok"]})
    assert len(init_calls) == 1 and init_calls[0]["root"] == tmp_path / "app"   # WanGP loaded once
    assert submitted == ["SHOT-01", "SHOT-02"] and closed
    assert ns["results"] == {"SHOT-01": "ok", "SHOT-02": "ok"}
    for sid in ("SHOT-01", "SHOT-02"):
        assert (tmp_path / "out" / sid / f"{sid}.mp4").is_file()
        assert (tmp_path / "inbox" / "done" / f"{sid}.json").is_file() and not (tmp_path / "inbox" / f"{sid}.json").exists()
    assert any(n.startswith("DONE SHOT-01") for n in notes) and any("IDLE TIMEOUT" in n for n in notes)


def test_sequential_retries_a_429_job_and_keeps_running(tmp_path, monkeypatch):
    script = built(tmp_path, mode="sequential", idle_minutes=-1)
    ns, notes, submitted, init_calls, _ = run_sequential(script, tmp_path, monkeypatch,
                                                         {"SHOT-01": ["429", "ok"], "SHOT-02": ["ok"]})
    assert submitted == ["SHOT-01", "SHOT-01", "SHOT-02"]          # the 429 job is retried, the next shot still runs
    assert ns["results"] == {"SHOT-01": "ok", "SHOT-02": "ok"}
    assert len(init_calls) == 1


def test_sequential_failed_job_is_noted_and_worker_keeps_going(tmp_path, monkeypatch):
    script = built(tmp_path, mode="sequential", idle_minutes=-1)
    ns, notes, submitted, _, _ = run_sequential(script, tmp_path, monkeypatch, {"SHOT-01": ["fail"], "SHOT-02": ["ok"]})
    assert ns["results"] == {"SHOT-01": "failed", "SHOT-02": "ok"}
    assert submitted == ["SHOT-01", "SHOT-02"]                    # a failed job is not retried (only 429 is)
    assert any(n.startswith("FAILED SHOT-01: model crashed") for n in notes)
    assert not (tmp_path / "out" / "SHOT-01" / "SHOT-01.mp4").exists()


def test_sequential_stop_file_ends_the_worker(tmp_path, monkeypatch):
    """Idle limit 15 min, so only the STOP file can end the worker: the fake sleep writes it once the inbox is empty."""
    script = built(tmp_path, mode="sequential", idle_minutes=15)
    inbox = tmp_path / "inbox"

    class StopClock:
        time = staticmethod(time.time)
        @staticmethod
        def sleep(_s):
            (inbox / "STOP").write_text("stop", encoding="utf-8")

    ns, notes, submitted, _, closed = run_sequential(script, tmp_path, monkeypatch, {"SHOT-01": ["ok"]}, clock=StopClock)
    assert submitted == ["SHOT-01"] and closed
    assert any(n.startswith("STOP file found") for n in notes)


def test_per_shot_is_byte_identical_to_before(tmp_path):
    script = built(tmp_path, mode="per-shot")
    ast.parse(script)
    assert len(WGP_CALL.findall(script)) == 1 and "--process {f} --output-dir {od}" in script
    assert "queue.json" not in script and "wgp_queue.log" not in script and "IDLE" not in script
    make_root(tmp_path / "root")
    if BACKUP.exists():
        import importlib.util
        spec = importlib.util.spec_from_file_location("backup_run_kaggle", BACKUP)
        old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
        before, _ = old.build([FL, REF], tmp_path / "root", "b1", target="colab")
        after, _ = run_kaggle.build([FL, REF], tmp_path / "root", "b1", target="colab", mode="per-shot")
        assert after == before
    else:
        pytest.skip("backup_before_build copy not on this machine")


def test_modes_are_validated_and_default_is_batch(tmp_path):
    assert run_kaggle.DEFAULT_MODE == "batch" and run_kaggle.MODES == ("batch", "sequential", "per-shot")
    make_root(tmp_path)
    with pytest.raises(ValueError):
        run_kaggle.build([FL], tmp_path, "b2", mode="nope")
    default = run_kaggle.build([FL, REF], tmp_path, "b2")[0]
    assert default == run_kaggle.build([FL, REF], tmp_path, "b2", mode="batch")[0]
    for mode in run_kaggle.MODES:
        ast.parse(run_kaggle.build([FL, REF], tmp_path, "b2", mode=mode)[0])


def test_sequential_wall_cap_is_in_the_template_and_settable(tmp_path):
    script = built(tmp_path, mode="sequential")
    assert "WALL CAP reached" in script and "WALL_CAP = 6.0 * 3600" in script and "WALL_START = time.time()" in script
    assert "WALL_CAP = 2.0 * 3600" in built(tmp_path, mode="sequential", max_session_hours=2)
    assert "WALL CAP" not in built(tmp_path, mode="batch")


def test_sequential_wall_cap_stops_the_worker_before_the_next_shot(tmp_path, monkeypatch):
    script = built(tmp_path, mode="sequential", idle_minutes=15, max_session_hours=-1)   # cap already reached
    _, notes, submitted, _, closed = run_sequential(script, tmp_path, monkeypatch, {"SHOT-01": ["ok"]})
    assert submitted == [] and closed                                # no shot runs, the session is still closed
    assert any(n.startswith("WALL CAP reached") for n in notes)
    assert (tmp_path / "inbox" / "SHOT-01.json").exists()           # the shot stays in the inbox


def test_sequential_writes_the_end_line_per_shot_like_batch(tmp_path, monkeypatch):
    script = built(tmp_path, mode="sequential", idle_minutes=-1)
    _, notes, _, _, _ = run_sequential(script, tmp_path, monkeypatch, {"SHOT-01": ["ok"], "SHOT-02": ["fail"]})
    assert "END SHOT-01 rc=0 files=['SHOT-01.mp4']" in notes
    assert "END SHOT-02 rc=1 files=[]" in notes
    assert [n for n in notes if n.startswith("END ")] == ["END SHOT-01 rc=0 files=['SHOT-01.mp4']", "END SHOT-02 rc=1 files=[]"]


def test_build_h3_batch_settings_regex_finds_the_blob_in_every_mode(tmp_path):
    """build_h3_batch.add_settings_sha (SETTINGS_RE) reads the settings blob from the runner: it must match in all three modes."""
    import build_h3_batch
    for mode in run_kaggle.MODES:
        script = built(tmp_path, mode=mode)
        m = build_h3_batch.SETTINGS_RE.search(script)
        assert m, mode
        assert set(json.loads(base64.b64decode(m.group(1)))) == {"SHOT-01", "SHOT-02"}, mode


BACKUP_H3 = BACKUP.with_name("build_h3_batch.py")


def hardened(tmp_path, mode, cmd_limit=5400):
    import build_h3_batch
    return build_h3_batch.harden(built(tmp_path, mode=mode), cmd_limit=cmd_limit, mode=mode)


def test_harden_per_shot_is_byte_identical_to_the_backup(tmp_path):
    """The per-shot runner hardened now equals the hardened script from before the owner decision (backup build_h3_batch.py)."""
    import importlib.util
    if not BACKUP_H3.exists():
        pytest.skip("backup_before_build copy not on this machine")
    saved_path, saved_mods = list(sys.path), set(sys.modules)
    spec = importlib.util.spec_from_file_location("backup_build_h3_batch", BACKUP_H3)
    old = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(old)   # the backup module puts its own folder first on sys.path: undo that and its imports below
        expected_per_shot = old.harden(built(tmp_path, mode="per-shot")), old.harden(built(tmp_path, mode="per-shot"), cmd_limit=600)
    finally:
        sys.path[:] = saved_path
        for name in set(sys.modules) - saved_mods:
            if "backup_before_build" in (getattr(sys.modules[name], "__file__", "") or ""):
                del sys.modules[name]
    assert hardened(tmp_path, "per-shot") == expected_per_shot[0]
    assert hardened(tmp_path, "per-shot", cmd_limit=600) == expected_per_shot[1]


def test_default_harden_has_no_numeric_queue_limit(tmp_path):
    """2026-12-02 owner order: default harden() = no time limit; the queue call gets limit=None, not len(q) * number."""
    s = hardened(tmp_path, "batch", cmd_limit=None)
    assert "def run_limited(cmd, f, limit=None):" in s
    assert "rc = run_limited(cmd, f, limit)" in s
    assert "\"wgp_queue.log\", limit=None)" in s
    assert "len(q) *" not in s


def test_batch_limit_scales_with_the_shot_count(tmp_path):
    s = hardened(tmp_path, "batch")
    assert "def sh(cmd, log=\"shell.log\", limit=None):" in s
    assert "rc = run_limited(cmd, f, limit or 5400)" in s
    assert "\"wgp_queue.log\", limit=len(q) * 5400)" in s          # a queue of N shots gets N x the per-command cap
    assert "limit=len(q) * 600)" in hardened(tmp_path, "batch", cmd_limit=600)


def test_sequential_harden_sets_a_result_timeout_and_the_worker_stops_on_it(tmp_path, monkeypatch):
    script = hardened(tmp_path, "sequential")
    assert "result = job.result(timeout=5400)" in script
    ns, notes, submitted, _, closed = run_sequential(script, tmp_path, monkeypatch,
                                                     {"SHOT-01": ["timeout"], "SHOT-02": ["ok"]})
    assert submitted == ["SHOT-01"]                                  # the stuck job ends the worker: SHOT-02 is not run
    assert ns["results"] == {"SHOT-01": "failed"} and not closed     # the session is not closed on a stuck job
    assert any(n.startswith("TIMEOUT SHOT-01") for n in notes)
    assert (tmp_path / "inbox" / "SHOT-02.json").exists()


def test_429_retry_is_the_bare_429_in_every_mode(tmp_path):
    for mode in run_kaggle.MODES:
        s = hardened(tmp_path, mode)
        assert "\"429 Too Many Requests\"" not in s, mode      # the proven runner's rule, hardened: any 429 retries
    assert "if \"429\" not in lg.read_bytes()" in hardened(tmp_path, "per-shot")
    assert "\"429\" not in new_log" in hardened(tmp_path, "batch")
    assert "\"429\" in errors + " in hardened(tmp_path, "sequential")


@needs_ffmpeg_marker
def test_new_shots_builder_works_in_all_modes(tmp_path):
    import build_new_shots_batch as nb
    from test_build_new_shots_batch import make_pack
    pack = make_pack(tmp_path / "pack")
    for mode in run_kaggle.MODES:
        folder = nb.build(pack, folder=tmp_path / mode, batch="synthetic", mode=mode)
        script = (folder / "run.py").read_text(encoding="utf-8")
        ast.parse(script)
        if mode == "sequential":
            assert "job.result(timeout=None)" in script and "/inbox" in script
        if mode == "batch":
            assert "wgp_queue.log\", limit=None)" in script
        if mode == "per-shot":
            assert "queue.json" not in script
