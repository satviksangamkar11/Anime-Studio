"""Persistent job queue worker (E5): processes jobs.json one job at a time with login watch."""
from __future__ import annotations

import datetime
import json
import os
import shutil
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from easy_studio import (
    checks,
    cli_runner,
    final_reel,
    ledger as ledger_mod,
    locks,
    logins,
    reel as reel_mod,
    render_reel,
)

DEFAULT_REELS_DIR = Path(__file__).resolve().parent / "reels"
DEFAULT_STATE_DIR = Path(__file__).resolve().parent / "state"
DEFAULT_LOG_PATH = Path("D:/aai work/anime_studio/PROJECT_LOG.md")


def _atomic_write_json(data: Any, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    fd, tmp_name = tempfile.mkstemp(
        dir=str(path.parent), prefix=f".{path.name}.", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


class JobWorker:
    """Processes easy_studio/state/jobs.json one job at a time with crash recovery."""

    def __init__(
        self,
        *,
        reels_dir: str | Path = DEFAULT_REELS_DIR,
        state_dir: str | Path = DEFAULT_STATE_DIR,
        log_path: str | Path = DEFAULT_LOG_PATH,
        outputs_dir: str | Path | None = None,
        root: str | Path | None = None,
        config_path: str | Path = ledger_mod.CONFIG_PATH,
        music_catalog_path: str | Path = final_reel.DEFAULT_MUSIC_CATALOG,
        builder: Callable[..., Any] | None = None,
        check_fn: Callable[..., dict[str, Any]] | None = None,
        cli_job_runner: Any | None = None,
        login_check_fn: Callable[[str], list[str]] | None = None,
        disk_usage_fn: Callable[[str | Path], Any] = shutil.disk_usage,
        now: Callable[[], float] = time.time,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self.reels_dir = Path(reels_dir)
        self.state_dir = Path(state_dir)
        self.jobs_path = self.state_dir / "jobs.json"
        self.log_path = Path(log_path)
        self._outputs_dir_override = Path(outputs_dir) if outputs_dir is not None else None
        self.root = Path(root) if root is not None else None
        self.config_path = Path(config_path)
        self.music_catalog_path = Path(music_catalog_path)
        self.builder = builder
        self.check_fn = check_fn
        self.cli_job_runner = cli_job_runner
        self.login_check_fn = login_check_fn
        self.disk_usage_fn = disk_usage_fn
        self.now = now
        self.sleep = sleep
        self.ledger = ledger_mod.Ledger(self.state_dir / "ledger.json")

    def _config(self) -> dict[str, Any]:
        return ledger_mod.load_config(self.config_path)

    def _outputs_dir(self) -> Path:
        if self._outputs_dir_override is not None:
            return self._outputs_dir_override
        return Path(self._config()["outputs_dir"])

    def _log(self, job_id: str, result: str) -> None:
        stamp = datetime.datetime.now().strftime("%m-%d %H:%M")
        line = f"{stamp} | easy-studio | WORKER | {job_id} | {result}\n"
        with locks.STATE_LOCK:
            try:
                self.log_path.parent.mkdir(parents=True, exist_ok=True)
                with self.log_path.open("a", encoding="utf-8") as fh:
                    fh.write(line)
            except OSError:
                pass

    def _load_jobs(self) -> list[dict[str, Any]]:
        if not self.jobs_path.is_file():
            return []
        try:
            return json.loads(self.jobs_path.read_text(encoding="utf-8"))
        except Exception:
            return []

    def _save_jobs(self, jobs: list[dict[str, Any]]) -> None:
        _atomic_write_json(jobs, self.jobs_path)

    def _update_job(self, job_id: str, **updates: Any) -> dict[str, Any]:
        with locks.STATE_LOCK:
            jobs = self._load_jobs()
            target: dict[str, Any] | None = None
            for job in jobs:
                if job.get("id") == job_id:
                    job.update(updates)
                    job["updated"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
                    target = job
                    break
            if target is None:
                raise KeyError(f"Unknown job {job_id!r}")
            self._save_jobs(jobs)
        state = updates.get("state", target.get("state"))
        msg = updates.get("message_hi", "")
        self._log(job_id, f"{state} {msg}".strip())
        return dict(target)

    def recover_running_jobs(self) -> list[dict[str, Any]]:
        """Mark any job left 'running' at startup as failed; never re-run automatically."""
        recovered: list[dict[str, Any]] = []
        with locks.STATE_LOCK:
            jobs = self._load_jobs()
            changed = False
            for job in jobs:
                if job.get("state") == "running":
                    job["state"] = "failed"
                    job["message_hi"] = "बीच में रुक गया, फिर से शुरू करें"
                    job["updated"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
                    changed = True
                    recovered.append(dict(job))
            if changed:
                self._save_jobs(jobs)
        for job in recovered:
            self._log(job["id"], "failed recovered_from_running")
        return recovered

    def _run_clip_check(self, mp4: Path, clip: dict[str, Any], cfg: dict[str, Any]) -> dict[str, Any] | None:
        try:
            if self.check_fn is not None:
                return self.check_fn(mp4, clip)
            return checks.check_clip(mp4, clip, config=cfg, log_path=self.log_path)
        except Exception as exc:
            self._log(f"check_{clip['id']}", f"ignored_error {type(exc).__name__}: {exc}")
            return None

    def _run_render_job(self, job: dict[str, Any], backend: render_reel.ColabBackend) -> dict[str, Any]:
        reel_name = job["reel"]
        stage = job["stage"]
        clips = list(job.get("clips") or [])
        reel_path = self.reels_dir / reel_name / "reel.json"
        cfg = self._config()
        out_dir = self._outputs_dir()

        res = render_reel.render(
            reel_path,
            stage,
            clips or None,
            backend,
            ledger=self.ledger,
            config=cfg,
            root=self.root,
            outputs_dir=out_dir,
            builder=self.builder,
            disk_usage_fn=self.disk_usage_fn,
            now=self.now,
            sleep=self.sleep,
        )

        if res["status"] in ("done", "skipped"):
            with locks.STATE_LOCK:
                reel = reel_mod.load(reel_path)
                clip_order = [c["id"] for c in reel["clips"]]
                clips_by_id = {c["id"]: c for c in reel["clips"]}
                target_clips = clips or clip_order
                prefix = "draft" if stage == "draft" else "2k"
                to_check: list[tuple[str, Path, dict[str, Any]]] = []
                for cid in target_clips:
                    aid = f"{prefix}_{cid}"
                    if aid not in reel["artefacts"]:
                        continue
                    shot_num = 1 + clip_order.index(cid)
                    pver = render_reel.clip_prompt_version(reel, cid)
                    mp4 = render_reel.clip_output_path(
                        out_dir, reel["name"], stage, shot_num, reel["seed"], pver
                    )
                    reel_mod.bump(reel, aid)
                    reel["artefacts"][aid]["path"] = str(mp4)
                    to_check.append((aid, mp4, clips_by_id[cid]))
                reel_mod.save(reel, reel_path)

            check_results: dict[str, dict[str, Any]] = {}
            for aid, mp4, clip_obj in to_check:
                chk = self._run_clip_check(mp4, clip_obj, cfg)
                if chk is not None:
                    check_results[aid] = chk

            if check_results:
                with locks.STATE_LOCK:
                    reel = reel_mod.load(reel_path)
                    for aid, chk in check_results.items():
                        if aid in reel["artefacts"]:
                            reel["artefacts"][aid]["checks"] = chk
                    reel_mod.save(reel, reel_path)

            if res.get("alert"):
                return self._update_job(
                    job["id"],
                    state="needs_owner",
                    message_hi="वीडियो बन गया, लेकिन सतविक को जाँच करनी है।",
                    result=res,
                )
            return self._update_job(job["id"], state="done", message_hi="", result=res)

        if res.get("alert"):
            return self._update_job(
                job["id"],
                state="needs_owner",
                message_hi="काम रुक गया, कृपया सतविक को बताएं।",
                result=res,
            )
        return self._update_job(
            job["id"],
            state="failed",
            message_hi="वीडियो नहीं बन सका, फिर से कोशिश करें।",
            result=res,
        )

    def _run_story_job(self, job: dict[str, Any]) -> dict[str, Any]:
        reel_name = job["reel"]
        reel_path = self.reels_dir / reel_name / "reel.json"
        runner = self.cli_job_runner or cli_runner.ClaudeRunner(config_path=self.config_path)
        reel = reel_mod.load(reel_path)
        res = runner.run_job(
            "story",
            reel_path.parent,
            {
                "reel": reel_name,
                "template": reel["story"]["template"],
                "words": reel["story"]["text"],
                "characters": [c["key"] for c in reel["characters"]],
            },
        )
        if res.get("needs_owner"):
            return self._update_job(
                job["id"],
                state="needs_owner",
                message_hi=res.get("reason_hi", "यह सतविक से पूछना होगा।"),
                result=res,
            )
        return self._update_job(job["id"], state="done", message_hi="", result=res)

    def _run_final_job(self, job: dict[str, Any]) -> dict[str, Any]:
        reel_name = job["reel"]
        reel_path = self.reels_dir / reel_name / "reel.json"
        out_dir = self._outputs_dir()
        res = final_reel.make_final(
            reel_path,
            outputs_dir=out_dir,
            root=self.root,
            music_catalog_path=self.music_catalog_path,
        )
        return self._update_job(job["id"], state="done", message_hi="", result=res)

    def run_once(self, backend: render_reel.ColabBackend) -> dict[str, Any] | None:
        """Pick the next queued job, check logins, execute it, and persist transitions."""
        with locks.STATE_LOCK:
            jobs = self._load_jobs()
            queued = next((j for j in jobs if j.get("state") == "queued"), None)
        if queued is None:
            return None

        job_id = queued["id"]
        kind = queued.get("kind") or ("final" if queued.get("stage") == "final" else "render")

        if self.login_check_fn is not None:
            missing = self.login_check_fn(kind)
            if missing:
                acc = missing[0]
                label = logins.ACCOUNTS.get(acc, {}).get("label_hi", acc)
                return self._update_job(
                    job_id,
                    state="waiting_login",
                    account=acc,
                    message_hi=f"{label} से लॉग आउट हो गया है। नीचे बटन दबाकर लॉग इन करें।",
                )

        job = self._update_job(job_id, state="running", message_hi="")

        try:
            if kind == "final":
                return self._run_final_job(job)
            if kind == "story":
                return self._run_story_job(job)
            return self._run_render_job(job, backend)
        except (ledger_mod.CapError, render_reel.DiskSpaceError) as exc:
            return self._update_job(job_id, state="failed", message_hi=str(exc))
        except Exception as exc:
            return self._update_job(
                job_id,
                state="failed",
                message_hi="काम पूरा नहीं हो सका। कृपया सतविक को बताएं।",
                error=str(exc),
            )

    def loop(
        self,
        backend: render_reel.ColabBackend,
        stop_event: threading.Event | None = None,
        poll_s: float = 1.0,
    ) -> None:
        """Background worker loop: recovers crashed running jobs, then polls queued jobs."""
        self.recover_running_jobs()
        while stop_event is None or not stop_event.is_set():
            ran = self.run_once(backend)
            if ran is None:
                if stop_event is not None:
                    stop_event.wait(poll_s)
                else:
                    self.sleep(poll_s)
