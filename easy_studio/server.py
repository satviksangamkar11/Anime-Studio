"""Easy Studio local HTTP server (127.0.0.1:8790 only, stdlib only)."""
from __future__ import annotations

import datetime
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import uuid
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
_BUILDER_DIR = str(REPO_ROOT / "director" / "colab_batches" / "narasimha_v1")
if _BUILDER_DIR not in sys.path:
    sys.path.insert(0, _BUILDER_DIR)

from easy_studio import (
    change,
    final_reel,
    ledger as ledger_mod,
    locks,
    logins,
    reel as reel_mod,
    render_reel,
)

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8790
DEFAULT_REELS_DIR = Path(__file__).resolve().parent / "reels"
DEFAULT_STATE_DIR = Path(__file__).resolve().parent / "state"
DEFAULT_UI_DIR = Path(__file__).resolve().parent / "ui"
DEFAULT_TEMPLATES_PATH = Path(__file__).resolve().parent / "templates.json"
DEFAULT_LOG_PATH = Path("D:/aai work/anime_studio/PROJECT_LOG.md")
ALLOWED_IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg"}
MAX_BODY_BYTES = 65536


def _default_picture_root() -> Path:
    try:
        import build_run_a as ra

        return Path(ra.ROOT)
    except Exception:
        return Path("D:/aai work/anime_studio")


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


def _artefacts_approved(artefacts: dict[str, Any], kinds: tuple[str, ...]) -> bool:
    matching = [a for a in artefacts.values() if a.get("kind") in kinds]
    if not matching:
        return False
    return all(a.get("approved") is not None and not a.get("stale", False) for a in matching)


def compute_step(reel: dict[str, Any]) -> str:
    """Compute UI step: kahani | chhota | bada | final (previs/prompt are internal)."""
    artefacts = reel.get("artefacts", {})
    if not _artefacts_approved(artefacts, ("script",)):
        return "kahani"
    if not _artefacts_approved(artefacts, ("draft",)):
        return "chhota"
    if not _artefacts_approved(artefacts, ("2k",)):
        return "bada"
    return "final"


def drafts_approved(reel: dict[str, Any]) -> bool:
    return _artefacts_approved(reel.get("artefacts", {}), ("draft",))


def all_2k_approved(reel: dict[str, Any]) -> bool:
    artefacts = reel.get("artefacts", {})
    for clip in reel.get("clips", []):
        art = artefacts.get(f"2k_{clip['id']}")
        if not art or art.get("approved") is None or art.get("stale", False):
            return False
    return bool(reel.get("clips"))


def _has_traversal(token: str) -> bool:
    return not token or "/" in token or "\\" in token or ".." in token


def _make_safe_reel_name(template_key: str) -> str:
    """Create a safe folder name from an allowlisted template key (or 'reel') + date + hex."""
    slug = re.sub(r"[^a-z0-9_]+", "_", (template_key or "").lower()).strip("_")[:24]
    if not slug:
        slug = "reel"
    date_part = datetime.date.today().strftime("%Y%m%d")
    suffix = uuid.uuid4().hex[:6]
    return f"{slug}_{date_part}_{suffix}"


class StudioContext:
    """Holds injected paths and shared STATE_LOCK accessors for the HTTP server."""

    def __init__(
        self,
        *,
        reels_dir: Path = DEFAULT_REELS_DIR,
        state_dir: Path = DEFAULT_STATE_DIR,
        ui_dir: Path = DEFAULT_UI_DIR,
        log_path: Path = DEFAULT_LOG_PATH,
        picture_root: Path | None = None,
        outputs_dir: Path | None = None,
        config_path: Path = ledger_mod.CONFIG_PATH,
        templates_path: Path = DEFAULT_TEMPLATES_PATH,
        music_catalog_path: Path = final_reel.DEFAULT_MUSIC_CATALOG,
        disk_usage_fn: Callable[[str | Path], Any] = shutil.disk_usage,
        change_runner: change.ChangeRunner | None = None,
        login_run_fn: Callable[[list[str]], tuple[int, str]] | None = None,
        login_open_fn: Callable[[str], bool] | None = None,
        now_fn: Callable[[], float] = time.time,
    ) -> None:
        self.reels_dir = Path(reels_dir)
        self.state_dir = Path(state_dir)
        self.ui_dir = Path(ui_dir).resolve()
        self.log_path = Path(log_path)
        self.config_path = Path(config_path)
        self.templates_path = Path(templates_path)
        self.music_catalog_path = Path(music_catalog_path)
        self.picture_root = (
            Path(picture_root).resolve()
            if picture_root is not None
            else _default_picture_root().resolve()
        )
        self._outputs_dir_override = Path(outputs_dir) if outputs_dir is not None else None
        self.disk_usage_fn = disk_usage_fn
        self.change_runner = change_runner if change_runner is not None else change.NotReadyRunner()
        self.login_run_fn = login_run_fn if login_run_fn is not None else logins._default_run
        self.login_open_fn = login_open_fn if login_open_fn is not None else logins.open_login
        self.now_fn = now_fn
        self.ledger = ledger_mod.Ledger(self.state_dir / "ledger.json")
        self.jobs_path = self.state_dir / "jobs.json"
        self.proposals_path = self.state_dir / "proposals.json"

    def config(self) -> dict[str, Any]:
        return ledger_mod.load_config(self.config_path)

    def outputs_dir(self) -> Path:
        if self._outputs_dir_override is not None:
            return self._outputs_dir_override
        return Path(self.config()["outputs_dir"])

    def log_cmd(self, path: str, result: str) -> None:
        stamp = datetime.datetime.now().strftime("%m-%d %H:%M")
        line = f"{stamp} | easy-studio | CMD | {path} | {result}\n"
        with locks.STATE_LOCK:
            try:
                self.log_path.parent.mkdir(parents=True, exist_ok=True)
                with self.log_path.open("a", encoding="utf-8") as fh:
                    fh.write(line)
            except OSError:
                pass

    def reel_path_by_name(self, name: str) -> Path | None:
        if _has_traversal(name):
            return None
        candidate = self.reels_dir / name / "reel.json"
        return candidate if candidate.is_file() else None

    def load_all_reels(self) -> list[dict[str, Any]]:
        reels: list[dict[str, Any]] = []
        if not self.reels_dir.is_dir():
            return reels
        with locks.STATE_LOCK:
            for reel_file in sorted(self.reels_dir.glob("*/reel.json")):
                try:
                    reels.append(reel_mod.load(reel_file))
                except Exception:
                    continue
        return reels

    def load_reel_by_name(self, name: str) -> dict[str, Any] | None:
        candidate = self.reel_path_by_name(name)
        if candidate is None:
            return None
        with locks.STATE_LOCK:
            return reel_mod.load(candidate)

    def load_templates(self) -> list[dict[str, Any]]:
        if not self.templates_path.is_file():
            return []
        try:
            data = json.loads(self.templates_path.read_text(encoding="utf-8"))
            return list(data.get("templates", []))
        except Exception:
            return []

    def load_moods(self) -> list[dict[str, Any]]:
        if not self.music_catalog_path.is_file():
            return []
        try:
            data = json.loads(self.music_catalog_path.read_text(encoding="utf-8"))
            return list(data.get("moods", []))
        except Exception:
            return []

    def load_library(self) -> list[dict[str, Any]]:
        """Collect unique library characters across reels (preserving first-seen order)."""
        seen: dict[str, dict[str, Any]] = {}
        for r in self.load_all_reels():
            for ch in r.get("characters", []):
                key = ch.get("key")
                if key and key not in seen:
                    seen[key] = {
                        "key": key,
                        "label_hi": ch.get("label_hi", key),
                        "picture": ch.get("picture", ""),
                    }
        return list(seen.values())

    def load_jobs(self) -> list[dict[str, Any]]:
        with locks.STATE_LOCK:
            if not self.jobs_path.is_file():
                return []
            try:
                return json.loads(self.jobs_path.read_text(encoding="utf-8"))
            except Exception:
                return []

    def load_proposals(self) -> list[dict[str, Any]]:
        with locks.STATE_LOCK:
            if not self.proposals_path.is_file():
                return []
            try:
                return json.loads(self.proposals_path.read_text(encoding="utf-8"))
            except Exception:
                return []

    def is_busy(self) -> bool:
        if any(r.get("run_state") is not None for r in self.load_all_reels()):
            return True
        return any(j.get("state") in ("queued", "running") for j in self.load_jobs())

    def append_job(
        self,
        reel_name: str,
        stage: str,
        clips: list[str],
        *,
        kind: str = "render",
    ) -> dict[str, Any]:
        with locks.STATE_LOCK:
            jobs = self.load_jobs()
            job = {
                "id": f"job_{uuid.uuid4().hex[:8]}",
                "kind": kind,
                "reel": reel_name,
                "stage": stage,
                "clips": clips,
                "state": "queued",
                "created": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            }
            jobs.append(job)
            _atomic_write_json(jobs, self.jobs_path)
            return job

    def resume_waiting_login_jobs(self) -> list[str]:
        """Re-check logins and move waiting_login jobs whose account is now logged in back to queued."""
        resumed: list[str] = []
        with locks.STATE_LOCK:
            jobs = self.load_jobs()
            changed = False
            for job in jobs:
                if job.get("state") == "waiting_login":
                    acc = job.get("account")
                    if acc and logins.check_account(
                        acc, run_fn=self.login_run_fn, now_fn=self.now_fn, force=True
                    ):
                        job["state"] = "queued"
                        job["message_hi"] = ""
                        job.pop("account", None)
                        changed = True
                        resumed.append(job["id"])
            if changed:
                _atomic_write_json(jobs, self.jobs_path)
        return resumed


class EasyStudioServer(ThreadingHTTPServer):
    allow_reuse_address = False

    def __init__(self, server_address: tuple[str, int], ctx: StudioContext) -> None:
        self.ctx = ctx
        super().__init__(server_address, EasyStudioHandler)


class EasyStudioHandler(BaseHTTPRequestHandler):
    server: EasyStudioServer

    def log_message(self, format: str, *args: Any) -> None:
        return

    def _should_log(self) -> bool:
        route = urllib.parse.urlsplit(self.path).path
        if self.command == "GET" and (
            route in ("/health", "/") or route.startswith("/ui/")
        ):
            return False
        return True

    def _valid_host(self) -> bool:
        port = self.server.server_address[1]
        host = (self.headers.get("Host") or "").strip()
        return host in (f"127.0.0.1:{port}", f"localhost:{port}")

    def _valid_origin(self) -> bool:
        origin = self.headers.get("Origin")
        if origin is None:
            return True
        port = self.server.server_address[1]
        return origin.strip() in (f"http://127.0.0.1:{port}", f"http://localhost:{port}")

    def _send_json(
        self, payload: Any, status: int = HTTPStatus.OK, log_result: str | None = None
    ) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        if self._should_log():
            self.server.ctx.log_cmd(self.path, log_result or f"HTTP {int(status)}")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def _send_file(self, file_path: Path, content_type: str) -> None:
        raw = file_path.read_bytes()
        if self._should_log():
            self.server.ctx.log_cmd(self.path, "OK")
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _send_video_range(self, file_path: Path) -> None:
        size = file_path.stat().st_size
        range_hdr = (self.headers.get("Range") or "").strip()
        if not range_hdr:
            if self._should_log():
                self.server.ctx.log_cmd(self.path, "OK 200")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "video/mp4")
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Length", str(size))
            self.end_headers()
            with file_path.open("rb") as fh:
                shutil.copyfileobj(fh, self.wfile)
            return

        m = re.match(r"^bytes=(\d*)-(\d*)$", range_hdr)
        if not m or (m.group(1) == "" and m.group(2) == ""):
            self._send_json(
                {"error": "invalid range"},
                status=HTTPStatus.REQUESTED_RANGE_NOT_SATISFIABLE,
                log_result="416 invalid range",
            )
            return

        if m.group(1) == "":
            suffix_len = int(m.group(2))
            start = max(0, size - suffix_len)
            end = size - 1
        else:
            start = int(m.group(1))
            end = int(m.group(2)) if m.group(2) else size - 1

        if start >= size or end < start:
            self._send_json(
                {"error": "range out of bounds"},
                status=HTTPStatus.REQUESTED_RANGE_NOT_SATISFIABLE,
                log_result="416 out of bounds",
            )
            return
        end = min(end, size - 1)
        length = end - start + 1

        if self._should_log():
            self.server.ctx.log_cmd(self.path, f"206 {start}-{end}/{size}")
        self.send_response(HTTPStatus.PARTIAL_CONTENT)
        self.send_header("Content-Type", "video/mp4")
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(length))
        self.end_headers()
        with file_path.open("rb") as fh:
            fh.seek(start)
            remaining = length
            while remaining > 0:
                chunk = fh.read(min(65536, remaining))
                if not chunk:
                    break
                self.wfile.write(chunk)
                remaining -= len(chunk)

    def _send_not_found(self, reason: str = "not found") -> None:
        self._send_json({"error": reason}, status=HTTPStatus.NOT_FOUND, log_result=f"404 {reason}")

    def _read_post_json(self) -> dict[str, Any] | None:
        ctype = (self.headers.get("Content-Type") or "").strip().lower()
        if (
            not ctype.startswith("application/json")
            or not self._valid_host()
            or not self._valid_origin()
        ):
            self._send_json(
                {"queued": False, "reason_hi": "यह अनुरोध स्वीकार नहीं किया जा सकता।"},
                status=HTTPStatus.FORBIDDEN,
                log_result="REFUSED csrf/host/origin",
            )
            return None

        try:
            length = int(self.headers.get("Content-Length", "0") or "0")
        except ValueError:
            length = 0
        if length > MAX_BODY_BYTES:
            self._send_json(
                {"queued": False, "reason_hi": "अनुरोध बहुत बड़ा है।"},
                status=HTTPStatus.REQUEST_ENTITY_TOO_LARGE,
                log_result="REFUSED body too large",
            )
            return None

        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            body = json.loads(raw.decode("utf-8"))
            if not isinstance(body, dict):
                raise ValueError("body must be object")
            return body
        except Exception:
            self._send_json(
                {"error": "invalid body"},
                status=HTTPStatus.BAD_REQUEST,
                log_result="REFUSED invalid json",
            )
            return None

    def do_GET(self) -> None:
        if not self._valid_host():
            self._send_json(
                {"error": "forbidden host"},
                status=HTTPStatus.FORBIDDEN,
                log_result="REFUSED bad host",
            )
            return

        parsed = urllib.parse.urlsplit(self.path)
        route = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)
        ctx = self.server.ctx

        if route == "/health":
            self._send_json({"ok": True}, log_result="OK")
            return

        if route == "/":
            index_file = ctx.ui_dir / "index.html"
            if not index_file.is_file():
                self._send_not_found("missing index.html")
                return
            self._send_file(index_file, "text/html; charset=utf-8")
            return

        if route.startswith("/ui/"):
            rel = urllib.parse.unquote(route[len("/ui/") :])
            try:
                target = (ctx.ui_dir / rel).resolve()
                target.relative_to(ctx.ui_dir)
            except ValueError:
                self._send_not_found("invalid ui path")
                return
            if not target.is_file():
                self._send_not_found("ui file missing")
                return
            ctype, _ = mimetypes.guess_type(str(target))
            if not ctype:
                ctype = "application/octet-stream"
            elif ctype.startswith("text/") or ctype == "application/javascript":
                ctype = f"{ctype}; charset=utf-8"
            self._send_file(target, ctype)
            return

        if route == "/api/logins":
            status = logins.check_all(run_fn=ctx.login_run_fn, now_fn=ctx.now_fn)
            self._send_json(status, log_result="OK")
            return

        if route == "/api/templates":
            self._send_json(
                {"templates": ctx.load_templates(), "moods": ctx.load_moods()},
                log_result="OK",
            )
            return

        if route == "/api/library":
            items = [
                {
                    "key": ch["key"],
                    "label_hi": ch["label_hi"],
                    "picture": f"/api/library_picture?key={urllib.parse.quote(ch['key'])}",
                }
                for ch in ctx.load_library()
            ]
            self._send_json(items, log_result=f"OK ({len(items)} library)")
            return

        if route == "/api/library_picture":
            key = (qs.get("key") or [""])[0]
            if _has_traversal(key):
                self._send_json(
                    {"error": "invalid key"},
                    status=HTTPStatus.FORBIDDEN,
                    log_result="REFUSED library_picture traversal",
                )
                return
            entry = next((c for c in ctx.load_library() if c["key"] == key), None)
            if entry is None:
                self._send_not_found("unknown library key")
                return
            try:
                pic_path = (ctx.picture_root / entry["picture"]).resolve()
                pic_path.relative_to(ctx.picture_root)
            except ValueError:
                self._send_json(
                    {"error": "invalid picture path"},
                    status=HTTPStatus.FORBIDDEN,
                    log_result="REFUSED library_picture outside root",
                )
                return
            if not pic_path.is_file() or pic_path.suffix.lower() not in ALLOWED_IMAGE_SUFFIXES:
                self._send_not_found("picture missing")
                return
            ctype = "image/png" if pic_path.suffix.lower() == ".png" else "image/jpeg"
            self._send_file(pic_path, ctype)
            return

        if route == "/api/still":
            reel_name = (qs.get("reel") or [""])[0]
            clip_id = (qs.get("clip") or [""])[0]
            idx_raw = (qs.get("i") or [""])[0]
            if _has_traversal(reel_name) or not re.fullmatch(r"[A-Z]", clip_id) or idx_raw not in ("0", "1", "2"):
                self._send_json(
                    {"error": "invalid still params"},
                    status=HTTPStatus.FORBIDDEN,
                    log_result="REFUSED invalid still params",
                )
                return
            reel_path = ctx.reel_path_by_name(reel_name)
            if reel_path is None:
                self._send_not_found("unknown reel")
                return
            previs_dir = (reel_path.parent / "previs").resolve()
            try:
                target = (previs_dir / f"clip_{clip_id}_still_{idx_raw}.jpg").resolve()
                target.relative_to(previs_dir)
            except ValueError:
                self._send_json(
                    {"error": "invalid still path"},
                    status=HTTPStatus.FORBIDDEN,
                    log_result="REFUSED still traversal",
                )
                return
            if not target.is_file():
                self._send_not_found("still missing")
                return
            self._send_file(target, "image/jpeg")
            return

        if route == "/api/reels":
            out_dir = ctx.outputs_dir().resolve()
            all_jobs = ctx.load_jobs()
            cards: list[dict[str, Any]] = []
            for r in ctx.load_all_reels():
                reel_dir = ctx.reels_dir / r["name"]
                first_key = r["characters"][0]["key"] if r.get("characters") else ""
                pic_url = (
                    f"/api/picture?reel={urllib.parse.quote(r['name'])}&key={urllib.parse.quote(first_key)}"
                    if first_key
                    else ""
                )
                clip_items: list[dict[str, Any]] = []
                stills_map: dict[str, list[int]] = {}
                previs_dir = reel_dir / "previs"
                for clip in r["clips"]:
                    cid = clip["id"]
                    d_aid = f"draft_{cid}"
                    f_aid = f"2k_{cid}"
                    d_art = r["artefacts"].get(d_aid, {})
                    f_art = r["artefacts"].get(f_aid, {})
                    d_path = d_art.get("path")
                    f_path = f_art.get("path")
                    stills_map[cid] = [
                        i
                        for i in range(3)
                        if (previs_dir / f"clip_{cid}_still_{i}.jpg").is_file()
                    ]
                    clip_items.append(
                        {
                            "id": cid,
                            "draft_artefact": d_aid,
                            "draft_ready": bool(d_path and Path(d_path).is_file()),
                            "draft_approved": d_art.get("approved") is not None and not d_art.get("stale", False),
                            "draft_decision": d_art.get("decision"),
                            "draft_note": d_art.get("note") or "",
                            "draft_checks": d_art.get("checks"),
                            "needs_crop": bool(clip.get("needs_crop", False)),
                            "finish_artefact": f_aid,
                            "finish_ready": bool(f_path and Path(f_path).is_file()),
                            "finish_approved": f_art.get("approved") is not None and not f_art.get("stale", False),
                            "finish_decision": f_art.get("decision"),
                            "finish_note": f_art.get("note") or "",
                            "finish_checks": f_art.get("checks"),
                        }
                    )

                script_file = reel_dir / "script.md"
                script_text = (
                    script_file.read_text(encoding="utf-8")
                    if script_file.is_file()
                    else ""
                )
                done_story_jobs = [
                    j
                    for j in all_jobs
                    if j.get("reel") == r["name"]
                    and j.get("kind") == "story"
                    and j.get("state") == "done"
                ]
                clip_lines_hi: list[str] = []
                if done_story_jobs:
                    res = done_story_jobs[-1].get("result") or {}
                    if isinstance(res.get("clip_lines_hi"), list):
                        clip_lines_hi = [str(x) for x in res["clip_lines_hi"]]

                script_art = r.get("artefacts", {}).get("script", {})
                phone_mp4 = final_reel.final_phone_path(out_dir, r["name"])
                cards.append(
                    {
                        "name": r["name"],
                        "title": r["story"]["text"],
                        "picture": pic_url,
                        "step": compute_step(r),
                        "clips": [c["id"] for c in r["clips"]],
                        "clip_items": clip_items,
                        "story_view": {
                            "script_text": script_text,
                            "clip_lines_hi": clip_lines_hi,
                            "stills": stills_map,
                            "script_approved": script_art.get("approved") is not None
                            and not script_art.get("stale", False),
                        },
                        "drafts_approved": drafts_approved(r),
                        "all_2k_approved": all_2k_approved(r),
                        "final_phone_ready": phone_mp4.is_file() and phone_mp4.stat().st_size > 0,
                    }
                )
            self._send_json(cards, log_result=f"OK ({len(cards)} reels)")
            return

        if route == "/api/picture":
            reel_name = (qs.get("reel") or [""])[0]
            key = (qs.get("key") or [""])[0]
            r = ctx.load_reel_by_name(reel_name)
            if r is None:
                self._send_not_found("unknown reel")
                return
            char = next((c for c in r.get("characters", []) if c["key"] == key), None)
            if char is None:
                self._send_not_found("unknown character key")
                return
            try:
                pic_path = (ctx.picture_root / char["picture"]).resolve()
                pic_path.relative_to(ctx.picture_root)
            except ValueError:
                self._send_not_found("invalid picture path")
                return
            if not pic_path.is_file() or pic_path.suffix.lower() not in ALLOWED_IMAGE_SUFFIXES:
                self._send_not_found("picture missing")
                return
            ctype = "image/png" if pic_path.suffix.lower() == ".png" else "image/jpeg"
            self._send_file(pic_path, ctype)
            return

        if route == "/api/clip":
            reel_name = (qs.get("reel") or [""])[0]
            artefact_id = (qs.get("artefact") or [""])[0]
            r = ctx.load_reel_by_name(reel_name)
            if r is None:
                self._send_not_found("unknown reel")
                return
            out_dir = ctx.outputs_dir().resolve()
            if artefact_id == "final_phone":
                raw_path = str(final_reel.final_phone_path(out_dir, r["name"]))
            else:
                art = r.get("artefacts", {}).get(artefact_id)
                if not art or not art.get("path"):
                    self._send_not_found("artefact missing")
                    return
                raw_path = art["path"]

            try:
                clip_path = Path(raw_path).resolve()
                clip_path.relative_to(out_dir)
            except ValueError:
                self._send_json(
                    {"error": "path outside outputs_dir"},
                    status=HTTPStatus.FORBIDDEN,
                    log_result="REFUSED clip outside outputs_dir",
                )
                return

            if not clip_path.is_file() or clip_path.suffix.lower() != ".mp4":
                self._send_not_found("clip file missing")
                return
            self._send_video_range(clip_path)
            return

        if route == "/api/crop_preview":
            reel_name = (qs.get("reel") or [""])[0]
            clip_id = (qs.get("clip") or [""])[0]
            idx_raw = (qs.get("i") or [""])[0]
            r = ctx.load_reel_by_name(reel_name)
            if r is None:
                self._send_not_found("unknown reel")
                return
            if not re.fullmatch(r"[A-Z]", clip_id) or idx_raw not in ("0", "1", "2"):
                self._send_json(
                    {"error": "invalid preview params"},
                    status=HTTPStatus.FORBIDDEN,
                    log_result="REFUSED invalid crop_preview params",
                )
                return
            out_dir = ctx.outputs_dir().resolve()
            preview_root = change.crop_preview_dir(out_dir, r["name"], clip_id).resolve()
            try:
                preview_root.relative_to(out_dir)
                target = (preview_root / f"preview_{idx_raw}.jpg").resolve()
                target.relative_to(preview_root)
            except ValueError:
                self._send_json(
                    {"error": "invalid preview path"},
                    status=HTTPStatus.FORBIDDEN,
                    log_result="REFUSED crop_preview traversal",
                )
                return
            if not target.is_file():
                self._send_not_found("preview missing")
                return
            self._send_file(target, "image/jpeg")
            return

        if route == "/api/proposals":
            reel_filter = (qs.get("reel") or [""])[0]
            props = ctx.load_proposals()
            if reel_filter:
                props = [p for p in props if p.get("reel") == reel_filter]
            self._send_json(props, log_result=f"OK ({len(props)} proposals)")
            return

        if route == "/api/jobs":
            reel_filter = (qs.get("reel") or [""])[0]
            cfg = ctx.config()
            jobs = ctx.load_jobs()
            if reel_filter:
                jobs = [j for j in jobs if j.get("reel") == reel_filter]
            enriched: list[dict[str, Any]] = []
            for j in jobs:
                item = dict(j)
                stage = j.get("stage")
                if stage in ("draft", "finish"):
                    est = render_reel.estimate(cfg, max(1, len(j.get("clips") or [])), stage)
                    item["expected_minutes"] = est["minutes"]
                else:
                    item["expected_minutes"] = 2
                enriched.append(item)
            self._send_json(enriched, log_result=f"OK ({len(enriched)} jobs)")
            return

        if route == "/api/status":
            cfg = ctx.config()
            left = ctx.ledger.left_today(cfg["cap_rupees_per_day"])
            out_dir = ctx.outputs_dir()
            probe_dir = out_dir if out_dir.exists() else out_dir.parent
            if not probe_dir.exists():
                probe_dir = ctx.state_dir
                probe_dir.mkdir(parents=True, exist_ok=True)
            free_gb = round(ctx.disk_usage_fn(probe_dir).free / (1024**3), 2)
            payload = {
                "left_today_rupees": left,
                "disk_free_gb": free_gb,
                "disk_low": free_gb < 5.0,
                "busy": ctx.is_busy(),
            }
            self._send_json(payload, log_result="OK")
            return

        if route == "/api/money_box":
            reel_name = (qs.get("reel") or [""])[0]
            stage = (qs.get("stage") or [""])[0]
            clips_raw = (qs.get("clips") or [""])[0]

            r = ctx.load_reel_by_name(reel_name)
            if r is None or stage not in ("draft", "finish"):
                self._send_json(
                    {"error": "invalid reel or stage"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED bad params",
                )
                return

            clip_order = [c["id"] for c in r["clips"]]
            if clips_raw.strip():
                selected = [c.strip() for c in clips_raw.split(",") if c.strip()]
                if any(c not in clip_order for c in selected):
                    self._send_json(
                        {"error": "unknown clip id"},
                        status=HTTPStatus.BAD_REQUEST,
                        log_result="REFUSED unknown clip",
                    )
                    return
            else:
                selected = list(clip_order)

            out_dir = ctx.outputs_dir()
            seed = r["seed"]
            todo: list[str] = []
            for cid in selected:
                shot_num = 1 + clip_order.index(cid)
                pver = render_reel.clip_prompt_version(r, cid)
                mp4 = render_reel.clip_output_path(
                    out_dir, r["name"], stage, shot_num, seed, pver
                )
                if not (mp4.is_file() and mp4.stat().st_size > 0):
                    todo.append(cid)

            cfg = ctx.config()
            est = render_reel.estimate(cfg, len(todo), stage)
            left_today = ctx.ledger.left_today(cfg["cap_rupees_per_day"])

            allowed = True
            reason_hi = ""
            if ctx.is_busy():
                allowed = False
                reason_hi = "अभी एक वीडियो बन रहा है। कृपया उसके पूरा होने का इंतज़ार करें।"
            elif stage == "finish" and not drafts_approved(r):
                allowed = False
                reason_hi = "पहले छोटा नमूना देखकर मंज़ूर करें, फिर बड़ा वीडियो बनाएं।"
            elif not todo:
                allowed = False
                reason_hi = "ये सभी हिस्से पहले से तैयार हैं।"
            else:
                cap_msg = ctx.ledger.cap_problem(r["name"], est["rupees"], cfg)
                if cap_msg is not None:
                    allowed = False
                    reason_hi = cap_msg

            payload = {
                "minutes": est["minutes"],
                "rupees": est["rupees"],
                "units": est["units"],
                "left_today": left_today,
                "allowed": allowed,
                "reason_hi": reason_hi,
            }
            self._send_json(payload, log_result=f"OK allowed={allowed}")
            return

        self._send_not_found("unknown route")

    def do_POST(self) -> None:
        body = self._read_post_json()
        if body is None:
            return

        parsed = urllib.parse.urlsplit(self.path)
        route = parsed.path
        ctx = self.server.ctx

        if route == "/api/new_reel":
            template_key = str(body.get("template") or "").strip()
            raw_text = str(body.get("text") or "").strip()
            char_keys = body.get("characters")
            music_mood = str(body.get("music_mood") or "").strip()

            templates = {t["key"]: t for t in ctx.load_templates()}
            if template_key and template_key not in templates:
                self._send_json(
                    {"ok": False, "reason_hi": "कहानी का विकल्प सही नहीं है।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED unknown template",
                )
                return

            story_text = raw_text or (templates[template_key]["seed_text"] if template_key else "")
            if not story_text:
                self._send_json(
                    {"ok": False, "reason_hi": "कृपया कहानी चुनें या लिखें।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED empty story",
                )
                return

            library = {c["key"]: c for c in ctx.load_library()}
            if not isinstance(char_keys, list) or not char_keys:
                self._send_json(
                    {"ok": False, "reason_hi": "कृपया कम से कम एक पात्र चुनें।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED empty characters",
                )
                return

            selected_chars: list[dict[str, Any]] = []
            seen_keys: set[str] = set()
            for ck in char_keys:
                if not isinstance(ck, str) or ck not in library:
                    self._send_json(
                        {"ok": False, "reason_hi": "चुने गए पात्र सही नहीं हैं।"},
                        status=HTTPStatus.BAD_REQUEST,
                        log_result="REFUSED unknown character",
                    )
                    return
                if ck not in seen_keys:
                    seen_keys.add(ck)
                    selected_chars.append(dict(library[ck]))

            valid_moods = {m["key"] for m in ctx.load_moods()}
            if music_mood not in valid_moods:
                self._send_json(
                    {"ok": False, "reason_hi": "संगीत का विकल्प सही नहीं है।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED unknown mood",
                )
                return

            reel_name = _make_safe_reel_name(template_key)
            seed = int(datetime.date.today().strftime("%Y%m%d"))
            pic_keys = [c["key"] for c in selected_chars]

            clips = [
                {
                    "id": cid,
                    "render_frames": 141,
                    "pictures": list(pic_keys),
                    "subject_pictures": [1],
                    "previs": f"previs/clip_{cid}_previs.mp4",
                    "prompt_file": "prompts.md",
                    "prompt_block": idx,
                    "crop": None,
                    "versions": {"previs": 0, "prompt": 0},
                }
                for idx, cid in enumerate(("A", "B", "C"))
            ]

            artefacts: dict[str, Any] = {
                "script": {
                    "kind": "script",
                    "version": 1,
                    "made_from": [],
                    "path": "script.md",
                    "approved": None,
                    "stale": False,
                }
            }
            for cid in ("A", "B", "C"):
                artefacts[f"previs_{cid}"] = {
                    "kind": "previs",
                    "version": 0,
                    "made_from": ["script"],
                    "path": None,
                    "approved": None,
                    "stale": False,
                }
                artefacts[f"prompt_{cid}"] = {
                    "kind": "prompt",
                    "version": 0,
                    "made_from": ["script", f"previs_{cid}"],
                    "path": None,
                    "approved": None,
                    "stale": False,
                }
                artefacts[f"draft_{cid}"] = {
                    "kind": "draft",
                    "version": 0,
                    "made_from": [f"previs_{cid}", f"prompt_{cid}"],
                    "path": None,
                    "approved": None,
                    "stale": False,
                }
                artefacts[f"2k_{cid}"] = {
                    "kind": "2k",
                    "version": 0,
                    "made_from": [f"draft_{cid}"],
                    "path": None,
                    "approved": None,
                    "stale": False,
                }

            new_reel = {
                "name": reel_name,
                "story": {
                    "template": template_key or "custom",
                    "text": story_text,
                    "script": "script.md",
                },
                "characters": selected_chars,
                "music_mood": music_mood,
                "seed": seed,
                "clips": clips,
                "artefacts": artefacts,
                "run_state": None,
                "spend": {"reservations": [], "actual": []},
            }

            with locks.STATE_LOCK:
                reel_path = ctx.reels_dir / reel_name / "reel.json"
                reel_mod.save(new_reel, reel_path)
                job = ctx.append_job(reel_name, "story", ["A", "B", "C"], kind="story")

            self._send_json(
                {"ok": True, "reel": reel_name, "job_id": job["id"]},
                status=HTTPStatus.OK,
                log_result=f"NEW_REEL {reel_name} job={job['id']}",
            )
            return

        if route == "/api/login_open":
            account = str(body.get("account") or "")
            if account not in logins.ACCOUNTS:
                self._send_json(
                    {"ok": False, "reason_hi": "खाता सही नहीं है।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED bad account",
                )
                return
            opened = ctx.login_open_fn(account)
            self._send_json(
                {"ok": True, "opened": bool(opened)},
                status=HTTPStatus.OK,
                log_result=f"LOGIN_OPEN {account}",
            )
            return

        if route == "/api/login_recheck":
            resumed = ctx.resume_waiting_login_jobs()
            status = logins.check_all(run_fn=ctx.login_run_fn, now_fn=ctx.now_fn, force=True)
            self._send_json(
                {"ok": True, "resumed": resumed, "logins": status},
                status=HTTPStatus.OK,
                log_result=f"LOGIN_RECHECK resumed={len(resumed)}",
            )
            return

        if route == "/api/start":
            if body.get("confirm") is not True:
                self._send_json(
                    {"queued": False, "reason_hi": "शुरू करने से पहले मंज़ूरी ज़रूरी है।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED missing confirm",
                )
                return

            if ctx.is_busy():
                self._send_json(
                    {"queued": False, "reason_hi": "अभी एक वीडियो बन रहा है। कृपया इंतज़ार करें।"},
                    status=HTTPStatus.CONFLICT,
                    log_result="REFUSED busy",
                )
                return

            reel_name = str(body.get("reel") or "")
            stage = str(body.get("stage") or "")
            clips = body.get("clips")
            r = ctx.load_reel_by_name(reel_name)
            if r is None or stage not in ("draft", "finish"):
                self._send_json(
                    {"queued": False, "reason_hi": "रील की जानकारी सही नहीं है।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED bad reel/stage",
                )
                return

            clip_order = [c["id"] for c in r["clips"]]
            if not clips:
                clip_list = list(clip_order)
            else:
                clip_list = [str(c) for c in clips]
                if any(c not in clip_order for c in clip_list):
                    self._send_json(
                        {"queued": False, "reason_hi": "हिस्से की जानकारी सही नहीं है।"},
                        status=HTTPStatus.BAD_REQUEST,
                        log_result="REFUSED bad clips",
                    )
                    return

            job = ctx.append_job(reel_name, stage, clip_list, kind="render")
            self._send_json(
                {"queued": True, "id": job["id"]},
                status=HTTPStatus.OK,
                log_result=f"QUEUED {job['id']}",
            )
            return

        if route == "/api/decision":
            reel_name = str(body.get("reel") or "")
            artefact_id = str(body.get("artefact") or "")
            choice = str(body.get("choice") or "")
            note = str(body.get("note") or "").strip()

            reel_path = ctx.reel_path_by_name(reel_name)
            if reel_path is None or choice not in ("good", "change", "crop_later"):
                self._send_json(
                    {"ok": False, "reason_hi": "जानकारी सही नहीं है।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED bad decision params",
                )
                return

            with locks.STATE_LOCK:
                r = reel_mod.load(reel_path)
                if artefact_id not in r["artefacts"]:
                    self._send_not_found("unknown artefact")
                    return

                art = r["artefacts"][artefact_id]
                if choice in ("good", "crop_later"):
                    try:
                        reel_mod.approve(r, artefact_id)
                    except ValueError:
                        self._send_json(
                            {"ok": False, "reason_hi": "यह पुराना हो गया है, पहले नया वीडियो बनाएं।"},
                            status=HTTPStatus.CONFLICT,
                            log_result=f"REFUSED stale {artefact_id}",
                        )
                        return
                    art["decision"] = choice
                    if note:
                        art["note"] = note
                    if choice == "crop_later" and "_" in artefact_id:
                        cid = artefact_id.split("_", 1)[1]
                        for clip in r["clips"]:
                            if clip["id"] == cid:
                                clip["needs_crop"] = True
                                break
                else:
                    art["approved"] = None
                    art["decision"] = "change"
                    art["note"] = note

                reel_mod.save(r, reel_path)

            self._send_json(
                {"ok": True, "artefact": art, "step": compute_step(r)},
                status=HTTPStatus.OK,
                log_result=f"DECISION {artefact_id}={choice}",
            )
            return

        if route == "/api/change":
            reel_name = str(body.get("reel") or "")
            artefact_id = str(body.get("artefact") or "")
            chip = str(body.get("chip") or "")
            words = str(body.get("words") or "")

            reel_path = ctx.reel_path_by_name(reel_name)
            if reel_path is None or chip not in change.CHIPS:
                self._send_json(
                    {"ok": False, "reason_hi": "जानकारी सही नहीं है।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED bad change params",
                )
                return

            try:
                prop = change.propose(
                    reel_path,
                    artefact_id,
                    chip,
                    words,
                    ctx.change_runner,
                    state_dir=ctx.state_dir,
                    config_path=ctx.config_path,
                )
            except KeyError:
                self._send_not_found("unknown artefact")
                return

            self._send_json(
                {"ok": True, "proposal": prop},
                status=HTTPStatus.OK,
                log_result=f"CHANGE {prop['id']} state={prop['state']}",
            )
            return

        if route == "/api/crop_propose":
            reel_name = str(body.get("reel") or "")
            clip_id = str(body.get("clip") or "")
            reel_path = ctx.reel_path_by_name(reel_name)
            if reel_path is None or not re.fullmatch(r"[A-Z]", clip_id):
                self._send_json(
                    {"ok": False, "reason_hi": "जानकारी सही नहीं है।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED bad crop_propose params",
                )
                return
            try:
                prop = change.propose_crop(
                    reel_path,
                    clip_id,
                    ctx.change_runner,
                    outputs_dir=ctx.outputs_dir(),
                    state_dir=ctx.state_dir,
                )
            except KeyError:
                self._send_not_found("unknown clip")
                return
            self._send_json(
                {"ok": True, "proposal": prop},
                status=HTTPStatus.OK,
                log_result=f"CROP_PROPOSE {prop['id']} state={prop['state']}",
            )
            return

        if route == "/api/proposal_decision":
            prop_id = str(body.get("id") or "")
            choice = str(body.get("choice") or "")
            if not prop_id or choice not in ("yes", "no"):
                self._send_json(
                    {"ok": False, "reason_hi": "जानकारी सही नहीं है।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED bad proposal_decision params",
                )
                return
            try:
                if choice == "yes":
                    prop = change.accept(
                        prop_id,
                        reels_dir=ctx.reels_dir,
                        state_dir=ctx.state_dir,
                    )
                else:
                    prop = change.reject(
                        prop_id,
                        reels_dir=ctx.reels_dir,
                        state_dir=ctx.state_dir,
                    )
            except KeyError:
                self._send_not_found("unknown proposal")
                return
            except ValueError as exc:
                self._send_json(
                    {"ok": False, "reason_hi": str(exc)},
                    status=HTTPStatus.CONFLICT,
                    log_result=f"REFUSED proposal_decision {prop_id}",
                )
                return

            self._send_json(
                {"ok": True, "proposal": prop},
                status=HTTPStatus.OK,
                log_result=f"PROPOSAL {prop_id}={prop['state']}",
            )
            return

        if route == "/api/owner_ok":
            reel_name = str(body.get("reel") or "")
            clip_id = str(body.get("clip") or "")
            stage = str(body.get("stage") or "")
            pin = str(body.get("pin") or "")
            reel_path = ctx.reel_path_by_name(reel_name)
            if reel_path is None:
                self._send_not_found("unknown reel")
                return

            status_code, payload = change.verify_owner_pin_and_grant(
                reel_path,
                clip_id,
                stage,
                pin,
                state_dir=ctx.state_dir,
                config_path=ctx.config_path,
                now_fn=ctx.now_fn,
            )
            self._send_json(
                payload,
                status=status_code,
                log_result=f"OWNER_OK status={status_code}",
            )
            return

        if route == "/api/final":
            reel_name = str(body.get("reel") or "")
            r = ctx.load_reel_by_name(reel_name)
            if r is None:
                self._send_json(
                    {"queued": False, "reason_hi": "रील नहीं मिली।"},
                    status=HTTPStatus.BAD_REQUEST,
                    log_result="REFUSED unknown reel",
                )
                return
            if ctx.is_busy():
                self._send_json(
                    {"queued": False, "reason_hi": "अभी एक वीडियो बन रहा है। कृपया इंतज़ार करें।"},
                    status=HTTPStatus.CONFLICT,
                    log_result="REFUSED busy",
                )
                return
            if not all_2k_approved(r):
                self._send_json(
                    {
                        "queued": False,
                        "reason_hi": "पहले सभी बड़े वीडियो देखकर मंज़ूर करें, फिर पूरी रील बनाएं।",
                    },
                    status=HTTPStatus.CONFLICT,
                    log_result="REFUSED 2k not approved",
                )
                return

            job = ctx.append_job(
                reel_name,
                "final",
                [c["id"] for c in r["clips"]],
                kind="final",
            )
            self._send_json(
                {"queued": True, "id": job["id"]},
                status=HTTPStatus.OK,
                log_result=f"QUEUED final {job['id']}",
            )
            return

        if route == "/api/open_folder":
            reel_name = str(body.get("reel") or "")
            r = ctx.load_reel_by_name(reel_name)
            if r is None:
                self._send_not_found("unknown reel")
                return
            out_dir = ctx.outputs_dir().resolve()
            phone = final_reel.final_phone_path(out_dir, r["name"]).resolve()
            try:
                phone.relative_to(out_dir)
            except ValueError:
                self._send_json(
                    {"opened": False},
                    status=HTTPStatus.FORBIDDEN,
                    log_result="REFUSED invalid path",
                )
                return
            if not phone.is_file():
                self._send_not_found("final phone video missing")
                return
            opened = False
            if sys.platform == "win32":
                subprocess.Popen(["explorer", f"/select,{phone}"])
                opened = True
            self._send_json(
                {"opened": opened},
                status=HTTPStatus.OK,
                log_result=f"OPEN_FOLDER {reel_name}",
            )
            return

        self._send_not_found("unknown route")


def make_server(
    host: str = DEFAULT_HOST,
    port: int = DEFAULT_PORT,
    *,
    reels_dir: str | Path = DEFAULT_REELS_DIR,
    state_dir: str | Path = DEFAULT_STATE_DIR,
    ui_dir: str | Path = DEFAULT_UI_DIR,
    log_path: str | Path = DEFAULT_LOG_PATH,
    picture_root: str | Path | None = None,
    outputs_dir: str | Path | None = None,
    config_path: str | Path = ledger_mod.CONFIG_PATH,
    templates_path: str | Path = DEFAULT_TEMPLATES_PATH,
    music_catalog_path: str | Path = final_reel.DEFAULT_MUSIC_CATALOG,
    disk_usage_fn: Callable[[str | Path], Any] = shutil.disk_usage,
    change_runner: change.ChangeRunner | None = None,
    login_run_fn: Callable[[list[str]], tuple[int, str]] | None = None,
    login_open_fn: Callable[[str], bool] | None = None,
    now_fn: Callable[[], float] = time.time,
) -> EasyStudioServer:
    """Create a configured EasyStudioServer bound to 127.0.0.1."""
    ctx = StudioContext(
        reels_dir=Path(reels_dir),
        state_dir=Path(state_dir),
        ui_dir=Path(ui_dir),
        log_path=Path(log_path),
        picture_root=Path(picture_root) if picture_root is not None else None,
        outputs_dir=Path(outputs_dir) if outputs_dir is not None else None,
        config_path=Path(config_path),
        templates_path=Path(templates_path),
        music_catalog_path=Path(music_catalog_path),
        disk_usage_fn=disk_usage_fn,
        change_runner=change_runner,
        login_run_fn=login_run_fn,
        login_open_fn=login_open_fn,
        now_fn=now_fn,
    )
    return EasyStudioServer((host, port), ctx)


if __name__ == "__main__":
    srv = make_server(DEFAULT_HOST, DEFAULT_PORT)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
