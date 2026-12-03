"""Render runner (E3): GPU race, clip-level resume, disk/spend preflight, and recovery."""
from __future__ import annotations

import contextlib
import ctypes
import datetime
import math
import re
import shutil
import subprocess
import sys
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterator, Protocol

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
_BUILDER_DIR = str(REPO_ROOT / "director" / "colab_batches" / "narasimha_v1")
if _BUILDER_DIR not in sys.path:
    sys.path.insert(0, _BUILDER_DIR)

from easy_studio import build_reel, ledger as ledger_mod, reel as reel_mod

A100_CLAIM_WAIT_S = 90.0
DEFAULT_LOSER_STOP_TIMEOUT_S = 300.0
DEFAULT_POLL_INTERVAL_S = 10.0
DEFAULT_STOP_WAIT_S = 5.0
MAX_NO_GPU_TRIES = 600

ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001


class DiskSpaceError(RuntimeError):
    """Raised when free disk space is below the required preflight threshold."""


class ColabBackend(Protocol):
    def start(self, batch: str, gpu: str, results_dir: Path) -> Any: ...
    def poll(self, handle: Any) -> str: ...
    def clips_home(self, handle: Any) -> list[str]: ...
    def stop(self, session_name: str) -> None: ...
    def list_sessions(self) -> list[str]: ...


def batch_name_for_gpu(base_batch: str, gpu: str) -> str:
    return base_batch if gpu == "A100" else f"{base_batch}g"


def session_name_for_batch(batch: str) -> str:
    return batch.replace("_", "-")


def estimate(cfg: dict[str, Any], n_clips: int, stage: str) -> dict[str, Any]:
    """Shared worst-case time, units, and rupees estimate for n_clips at stage."""
    if stage not in ("draft", "finish"):
        raise ValueError(f"Invalid stage {stage!r}; expected 'draft' or 'finish'")
    if n_clips <= 0:
        return {"minutes": 0, "units": 0.0, "rupees": 0.0}

    rates = cfg["rates_units_per_hour"]
    rpu = float(cfg["rupees_per_unit"])
    loser_h = float(cfg["loser_stop_timeout_s"]) / 3600.0
    expected_s_total = n_clips * float(cfg["expected_s"][stage])
    expected_h = expected_s_total / 3600.0
    max_winner_rate = max(float(rates["A100"]), float(rates["G4"]))
    worst_units = (
        (float(rates["A100"]) + float(rates["G4"])) * loser_h
        + max_winner_rate * expected_h
    )
    worst_rupees = round(worst_units * rpu, 2)
    minutes = int(math.ceil(expected_s_total / 60.0))
    return {
        "minutes": minutes,
        "units": round(worst_units, 4),
        "rupees": worst_rupees,
    }


def _default_builder(
    reel: dict[str, Any],
    root: Path,
    stage: str,
    todo: list[str],
    base_batch: str,
) -> list[dict[str, Any]]:
    """Build both A100 and G4 Colab batch folders via build_run_a."""
    import build_run_a as ra

    built_rows = build_reel.rows(reel, root, stage=stage, clip_ids=todo)
    ra.BATCH = base_batch
    ra.build(built_rows)
    ra.BATCH = base_batch + "g"
    ra.build(built_rows)
    return built_rows


@dataclass
class _RealHandle:
    batch: str
    gpu: str
    session_name: str
    results_dir: Path
    log_path: Path
    proc: subprocess.Popen[Any]
    log_file: Any


class RealBackend:
    """Wraps director/run_colab_batch.py and the colab CLI."""

    def __init__(self, repo_root: Path = REPO_ROOT) -> None:
        self.repo_root = Path(repo_root)
        self.director_dir = self.repo_root / "director"
        self.run_script = self.director_dir / "run_colab_batch.py"
        self.requirements = (
            self.director_dir
            / "colab_batches"
            / "lost_child_v14"
            / "requirements_f4cfc12.txt"
        )
        self._attempt = 0

    def start(self, batch: str, gpu: str, results_dir: Path) -> _RealHandle:
        results_dir = Path(results_dir)
        results_dir.mkdir(parents=True, exist_ok=True)
        self._attempt += 1
        log_path = results_dir / f"{batch}_{gpu}_{self._attempt}.log"
        log_file = log_path.open("w", encoding="utf-8")
        cmd = [
            sys.executable,
            str(self.run_script),
            batch,
            "--results",
            str(results_dir),
            "--gpu",
            gpu,
            "--min-free-gb",
            "1",
            "--requirements",
            str(self.requirements),
            "--no-qa",
            "--owner-waives-canary",
            "--go",
        ]
        proc = subprocess.Popen(
            cmd,
            cwd=str(self.director_dir),
            stdout=log_file,
            stderr=subprocess.STDOUT,
        )
        return _RealHandle(
            batch=batch,
            gpu=gpu,
            session_name=session_name_for_batch(batch),
            results_dir=results_dir,
            log_path=log_path,
            proc=proc,
            log_file=log_file,
        )

    def poll(self, handle: _RealHandle) -> str:
        text = (
            handle.log_path.read_text(encoding="utf-8", errors="replace")
            if handle.log_path.is_file()
            else ""
        )
        rc = handle.proc.poll()
        if rc is not None:
            if not handle.log_file.closed:
                handle.log_file.close()
            if "colab new failed" in text:
                return "no_gpu"
            return "done" if rc == 0 else "failed"
        if "Session READY" in text:
            return "ready"
        return "waiting_gpu"

    def clips_home(self, handle: _RealHandle) -> list[str]:
        found: list[str] = []
        if not handle.results_dir.is_dir():
            return found
        for mp4 in sorted(handle.results_dir.glob("SHOT-*/*.mp4")):
            if mp4.is_file() and mp4.stat().st_size > 0:
                found.append(mp4.stem)
        return found

    def stop(self, session_name: str) -> None:
        subprocess.run(
            ["colab", "stop", "-s", session_name],
            capture_output=True,
            text=True,
            check=False,
        )

    def list_sessions(self) -> list[str]:
        proc = subprocess.run(
            ["colab", "sessions"],
            capture_output=True,
            text=True,
            check=False,
        )
        sessions: list[str] = []
        for line in proc.stdout.splitlines():
            m = re.match(r"^\s*\[([^\]]+)\]\s+\S+\s+\|\s+Hardware:", line)
            if m:
                sessions.append(m.group(1))
        return sessions


@contextlib.contextmanager
def _prevent_sleep() -> Iterator[None]:
    """Keep Windows awake during a render; no-op on non-Windows platforms."""
    if sys.platform == "win32":
        ctypes.windll.kernel32.SetThreadExecutionState(
            ES_CONTINUOUS | ES_SYSTEM_REQUIRED
        )
    try:
        yield
    finally:
        if sys.platform == "win32":
            ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)


def stop_and_prove(
    backend: ColabBackend,
    session_name: str,
    sleep: Callable[[float], None] = time.sleep,
    max_tries: int = 3,
    delay_s: float = DEFAULT_STOP_WAIT_S,
) -> bool:
    """Stop a session and prove it disappeared from list_sessions()."""
    for _ in range(max_tries):
        backend.stop(session_name)
        sleep(delay_s)
        if session_name not in backend.list_sessions():
            return True
    return False


@dataclass
class RaceResult:
    winner: str | None
    status: str
    clips_home: list[str] = field(default_factory=list)
    sessions_billed: list[tuple[str, float, float]] = field(default_factory=list)
    alert: bool = False


@dataclass
class _GpuState:
    gpu: str
    batch: str
    session_name: str
    handle: Any = None
    tries: int = 0
    started_at: float = 0.0
    ready_at: float | None = None
    active: bool = True
    stopped: bool = False


def race(
    base_batch: str,
    results_dir: Path,
    backend: ColabBackend,
    loser_stop_timeout_s: float = DEFAULT_LOSER_STOP_TIMEOUT_S,
    now: Callable[[], float] = time.time,
    sleep: Callable[[float], None] = time.sleep,
    poll_interval_s: float = DEFAULT_POLL_INTERVAL_S,
    max_tries: int = MAX_NO_GPU_TRIES,
) -> RaceResult:
    """Race A100 and G4 in parallel per the owner's G4-preferred takeover rules."""
    states: dict[str, _GpuState] = {}
    t0 = now()
    for gpu in ("G4", "A100"):
        bname = batch_name_for_gpu(base_batch, gpu)
        st = _GpuState(
            gpu=gpu,
            batch=bname,
            session_name=session_name_for_batch(bname),
            tries=1,
            started_at=t0,
        )
        st.handle = backend.start(bname, gpu, results_dir)
        states[gpu] = st

    winner: str | None = None
    claim_time: float | None = None
    g4_took_over = False
    alert = False
    billed: list[tuple[str, float, float]] = []

    def _stop_loser(st: _GpuState) -> None:
        nonlocal alert
        if st.stopped:
            return
        st.active = False
        st.stopped = True
        if st.ready_at is not None or st.session_name in backend.list_sessions():
            proven = stop_and_prove(backend, st.session_name, sleep=sleep)
            if not proven:
                alert = True
            if st.ready_at is not None:
                billed.append((st.gpu, st.started_at, now()))
                st.ready_at = None

    while True:
        t = now()

        for gpu in ("G4", "A100"):
            st = states[gpu]
            if not st.active or st.handle is None:
                continue
            status = backend.poll(st.handle)

            if status == "no_gpu":
                can_retry = (
                    winner is None
                    or (
                        gpu == "G4"
                        and winner == "A100"
                        and claim_time is not None
                        and (t - claim_time) < loser_stop_timeout_s
                        and not g4_took_over
                    )
                )
                if can_retry and st.tries < max_tries:
                    st.tries += 1
                    st.started_at = t
                    st.ready_at = None
                    st.handle = backend.start(st.batch, gpu, results_dir)
                else:
                    st.active = False
                    st.stopped = True

            elif status in ("ready", "running"):
                if st.ready_at is None:
                    st.ready_at = t

                if gpu == "G4":
                    if winner is None:
                        winner = "G4"
                        claim_time = t
                        _stop_loser(states["A100"])
                    elif (
                        winner == "A100"
                        and claim_time is not None
                        and (t - claim_time) < loser_stop_timeout_s
                        and not g4_took_over
                    ):
                        g4_took_over = True
                        winner = "G4"
                        claim_time = t
                        _stop_loser(states["A100"])
                    elif winner != "G4":
                        _stop_loser(st)

                elif gpu == "A100":
                    if winner is None:
                        if (t - st.ready_at) >= A100_CLAIM_WAIT_S:
                            winner = "A100"
                            claim_time = t
                    elif winner != "A100":
                        _stop_loser(st)

            elif status in ("done", "failed"):
                if st.ready_at is not None:
                    billed.append((st.gpu, st.started_at, t))
                    st.ready_at = None
                st.active = False
                if winner is None and status == "done":
                    winner = gpu
                if winner == gpu:
                    other = "A100" if gpu == "G4" else "G4"
                    _stop_loser(states[other])
                    clips = backend.clips_home(st.handle) if status == "done" else []
                    return RaceResult(
                        winner=winner,
                        status=status,
                        clips_home=clips,
                        sessions_billed=billed,
                        alert=alert,
                    )

        if (
            winner == "A100"
            and claim_time is not None
            and (t - claim_time) >= loser_stop_timeout_s
            and states["G4"].active
        ):
            _stop_loser(states["G4"])

        if not any(st.active for st in states.values()):
            return RaceResult(
                winner=winner,
                status="failed",
                clips_home=[],
                sessions_billed=billed,
                alert=alert,
            )

        sleep(poll_interval_s)


def clip_prompt_version(reel: dict[str, Any], clip_id: str) -> int:
    """Return the current prompt version for clip_id (0 if unset)."""
    art = reel.get("artefacts", {}).get(f"prompt_{clip_id}")
    if art is not None and "version" in art:
        return int(art["version"])
    for clip in reel.get("clips", []):
        if clip.get("id") == clip_id:
            return int((clip.get("versions") or {}).get("prompt", 0))
    return 0


def clip_output_path(
    outputs_dir: Path,
    reel_name: str,
    stage: str,
    shot_num: int,
    seed: int,
    prompt_version: int = 0,
) -> Path:
    """Versioned clip output path: SHOT-0N-D<seed>-P<ver> (draft) or SHOT-0N-P<ver> (2K); no -P for version 0."""
    base_id = f"SHOT-{shot_num:02d}-D{seed}" if stage == "draft" else f"SHOT-{shot_num:02d}"
    folder = base_id if prompt_version == 0 else f"{base_id}-P{prompt_version}"
    return outputs_dir / reel_name / stage / folder / f"{base_id}.mp4"


_clip_output_path = clip_output_path


def render(
    reel_path: str | Path,
    stage: str,
    clip_ids: list[str] | None,
    backend: ColabBackend,
    *,
    ledger: ledger_mod.Ledger | None = None,
    config: dict[str, Any] | None = None,
    root: str | Path | None = None,
    outputs_dir: str | Path | None = None,
    builder: Callable[[dict[str, Any], Path, str, list[str], str], list[dict[str, Any]]] | None = None,
    disk_usage_fn: Callable[[str | Path], Any] = shutil.disk_usage,
    now: Callable[[], float] = time.time,
    sleep: Callable[[float], None] = time.sleep,
) -> dict[str, Any]:
    """Render selected clips for a reel with versioned resume, disk/spend preflight, and safe run_state."""
    if stage not in ("draft", "finish"):
        raise ValueError(f"Invalid stage {stage!r}; expected 'draft' or 'finish'")

    cfg = config if config is not None else ledger_mod.load_config()
    led = ledger if ledger is not None else ledger_mod.Ledger()
    if root is not None:
        root_path = Path(root)
    else:
        import build_run_a as ra

        root_path = Path(ra.ROOT)
    out_root = Path(outputs_dir) if outputs_dir is not None else Path(cfg["outputs_dir"])
    build_fn = builder if builder is not None else _default_builder

    reel_file = Path(reel_path)
    reel = reel_mod.load(reel_file)
    clip_order = [c["id"] for c in reel["clips"]]
    selected = list(clip_ids) if clip_ids is not None else clip_order
    seed = reel["seed"]

    # (a) Clip-level resume: only skip when the file exists for the CURRENT prompt version
    skipped: list[str] = []
    todo: list[str] = []
    for cid in selected:
        shot_num = 1 + clip_order.index(cid)
        pver = clip_prompt_version(reel, cid)
        mp4 = clip_output_path(out_root, reel["name"], stage, shot_num, seed, pver)
        if mp4.is_file() and mp4.stat().st_size > 0:
            skipped.append(cid)
        else:
            todo.append(cid)

    if not todo:
        return {
            "status": "skipped",
            "skipped": skipped,
            "rendered": [],
            "winner": None,
            "alert": False,
            "actual_rupees": 0.0,
        }

    # (b) Disk preflight
    clip_mb = float(cfg["clip_mb"][stage])
    margin_gb = float(cfg["disk_margin_gb"])
    required_bytes = int(len(todo) * clip_mb * 2 * 1024 * 1024 + margin_gb * 1024**3)
    out_root.mkdir(parents=True, exist_ok=True)
    free_bytes = disk_usage_fn(out_root).free
    if free_bytes < required_bytes:
        raise DiskSpaceError(
            "डिस्क में पर्याप्त खाली जगह नहीं है। कृपया कुछ जगह खाली करें और फिर कोशिश करें।"
        )

    # (c) Build batch folders BEFORE reserving spend (building is free)
    base_batch = f"{reel['name']}_{''.join(todo)}_{stage}"
    build_fn(reel, root_path, stage, todo, base_batch)

    # (d) Worst-case spend reservation BEFORE start
    rates = cfg["rates_units_per_hour"]
    rpu = float(cfg["rupees_per_unit"])
    est = estimate(cfg, len(todo), stage)

    op_id = f"{reel['name']}_{stage}_{uuid.uuid4().hex[:8]}"
    led.reserve(op_id, reel["name"], est["rupees"], caps=cfg)

    a100_sess = session_name_for_batch(batch_name_for_gpu(base_batch, "A100"))
    g4_sess = session_name_for_batch(batch_name_for_gpu(base_batch, "G4"))

    # (e) Record run_state before race
    reel["run_state"] = {
        "op": op_id,
        "sessions": [
            {"gpu": "A100", "id": a100_sess},
            {"gpu": "G4", "id": g4_sess},
        ],
        "started": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }
    reel_mod.save(reel, reel_file)

    results_dir = out_root / reel["name"] / stage
    race_res: RaceResult | None = None
    try:
        with _prevent_sleep():
            race_res = race(
                base_batch=base_batch,
                results_dir=results_dir,
                backend=backend,
                loser_stop_timeout_s=float(cfg["loser_stop_timeout_s"]),
                now=now,
                sleep=sleep,
            )
    finally:
        # B4: on exception (race_res is None) or alert, stop_and_prove both sessions
        unstopped: list[str] = []
        if race_res is None or race_res.alert:
            for sess_id in (a100_sess, g4_sess):
                try:
                    proven = stop_and_prove(backend, sess_id, sleep=sleep)
                except Exception:
                    proven = False
                if not proven:
                    unstopped.append(sess_id)

        # Settle full reservation on exception; otherwise settle actual billed wall time
        if race_res is None:
            actual_units = float(est["rupees"]) / rpu
        else:
            actual_units = 0.0
            for gpu, t_start, t_end in race_res.sessions_billed:
                elapsed_h = max(0.0, (t_end - t_start) / 3600.0)
                actual_units += elapsed_h * float(rates[gpu])
        settled = led.settle(op_id, actual_units, rpu)

        # Keep run_state with unstopped ids if any stop could not be proven
        if unstopped:
            reel["run_state"]["unstopped"] = unstopped
            reel_mod.save(reel, reel_file)
        else:
            reel["run_state"] = None
            reel_mod.save(reel, reel_file)

    return {
        "status": race_res.status if race_res else "failed",
        "skipped": skipped,
        "rendered": todo if (race_res and race_res.status == "done") else [],
        "clips_home": race_res.clips_home if race_res else [],
        "winner": race_res.winner if race_res else None,
        "alert": race_res.alert if race_res else False,
        "actual_rupees": settled["rupees"],
    }


def recover(
    reel_paths: list[str | Path],
    backend: ColabBackend,
    ledger: ledger_mod.Ledger,
    config: dict[str, Any] | None = None,
    sleep: Callable[[float], None] = time.sleep,
) -> list[str]:
    """Startup recovery: stop orphaned sessions in run_state and reconcile open reservations."""
    cfg = config if config is not None else ledger_mod.load_config()
    rpu = float(cfg["rupees_per_unit"])
    report: list[str] = []

    active_sessions = set(backend.list_sessions())

    for rpath in reel_paths:
        path = Path(rpath)
        reel = reel_mod.load(path)
        rs = reel.get("run_state")
        if rs is None:
            continue

        for sess in rs.get("sessions", []):
            sid = sess["id"]
            if sid in active_sessions:
                proven = stop_and_prove(backend, sid, sleep=sleep)
                if proven:
                    report.append(f"Stopped orphan session {sid} ({reel['name']}).")
                else:
                    report.append(
                        f"ALERT: could not prove orphan session {sid} stopped ({reel['name']})."
                    )

        reel["run_state"] = None
        reel_mod.save(reel, path)
        report.append(f"Cleared run_state for {reel['name']} (op {rs['op']}).")

    def _settle_orphan(res: dict[str, Any]) -> tuple[float, float]:
        units = float(res["rupees"]) / rpu
        return (units, rpu)

    reconciled = ledger.reconcile_open(_settle_orphan)
    for rec in reconciled:
        report.append(f"Reconciled open reservation {rec['op_id']} ({rec['reel']}).")

    return report
