"""Desktop shortcut launcher for Easy Studio (pythonw, no console window)."""
from __future__ import annotations

import datetime
import json
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path
from typing import IO, Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from easy_studio import ledger as ledger_mod, render_reel, server, worker

URL = f"http://{server.DEFAULT_HOST}:{server.DEFAULT_PORT}/"
HEALTH_URL = f"{URL}health"
DEFAULT_LOCK_PATH = server.DEFAULT_STATE_DIR / "app.lock"


def _log(msg: str) -> None:
    stamp = datetime.datetime.now().strftime("%m-%d %H:%M")
    line = f"{stamp} | easy-studio | LAUNCH | {msg}\n"
    try:
        server.DEFAULT_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with server.DEFAULT_LOG_PATH.open("a", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass


def acquire_instance_lock(lock_path: Path = DEFAULT_LOCK_PATH) -> IO[Any] | None:
    """Acquire an exclusive non-blocking process lock; returns open file handle or None."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fh = lock_path.open("a+b")
    try:
        fh.seek(0)
        if fh.tell() == 0:
            fh.write(b"1")
            fh.flush()
            fh.seek(0)
        if sys.platform == "win32":
            import msvcrt

            msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        return fh
    except OSError:
        fh.close()
        return None


def release_instance_lock(fh: IO[Any] | None) -> None:
    if fh is None:
        return
    try:
        fh.seek(0)
        if sys.platform == "win32":
            import msvcrt

            msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl

            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
    except OSError:
        pass
    finally:
        fh.close()


def _health_ok(timeout: float = 1.0) -> bool:
    try:
        with urllib.request.urlopen(HEALTH_URL, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return bool(data.get("ok"))
    except Exception:
        return False


def _open_browser() -> None:
    try:
        subprocess.Popen(["msedge", f"--app={URL}"])
        return
    except OSError:
        pass
    webbrowser.open(URL)


def _run_recovery(backend: render_reel.RealBackend) -> None:
    try:
        reel_paths = sorted(server.DEFAULT_REELS_DIR.glob("*/reel.json"))
        led = ledger_mod.Ledger(server.DEFAULT_STATE_DIR / "ledger.json")
        report = render_reel.recover(reel_paths, backend, led)
        if report:
            _log("recover: " + " ; ".join(report))
    except Exception as exc:
        _log(f"recover error: {exc}")


def main() -> int:
    lock_fh = acquire_instance_lock(DEFAULT_LOCK_PATH)
    if lock_fh is None:
        _open_browser()
        return 0

    stop_event = threading.Event()
    srv = None
    try:
        if _health_ok():
            _open_browser()
            return 0

        backend = render_reel.RealBackend(REPO_ROOT)
        _run_recovery(backend)

        job_worker = worker.JobWorker(
            reels_dir=server.DEFAULT_REELS_DIR,
            state_dir=server.DEFAULT_STATE_DIR,
            log_path=server.DEFAULT_LOG_PATH,
        )
        worker_thread = threading.Thread(
            target=job_worker.loop,
            args=(backend, stop_event),
            daemon=True,
        )
        worker_thread.start()

        srv = server.make_server(server.DEFAULT_HOST, server.DEFAULT_PORT)
        server_thread = threading.Thread(target=srv.serve_forever, daemon=True)
        server_thread.start()

        deadline = time.time() + 20.0
        while time.time() < deadline:
            if _health_ok(timeout=0.5):
                break
            time.sleep(0.25)

        _open_browser()
        server_thread.join()
    except KeyboardInterrupt:
        stop_event.set()
        if srv is not None:
            srv.shutdown()
    finally:
        stop_event.set()
        if srv is not None:
            srv.server_close()
        release_instance_lock(lock_fh)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
