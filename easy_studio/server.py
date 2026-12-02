"""Easy Studio local HTTP server (127.0.0.1:8790 only, stdlib only)."""
from __future__ import annotations

import datetime
import json
import mimetypes
import os
import shutil
import sys
import tempfile
import threading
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

from easy_studio import ledger as ledger_mod, reel as reel_mod, render_reel

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8790
DEFAULT_REELS_DIR = Path(__file__).resolve().parent / "reels"
DEFAULT_STATE_DIR = Path(__file__).resolve().parent / "state"
DEFAULT_UI_DIR = Path(__file__).resolve().parent / "ui"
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
    """Compute UI step: kahani | tasveeren | chhota | bada | final."""
    artefacts = reel.get("artefacts", {})
    if not _artefacts_approved(artefacts, ("script",)):
        return "kahani"
    if not _artefacts_approved(artefacts, ("previs", "prompt")):
        return "tasveeren"
    if not _artefacts_approved(artefacts, ("draft",)):
        return "chhota"
    if not _artefacts_approved(artefacts, ("2k",)):
        return "bada"
    return "final"


def drafts_approved(reel: dict[str, Any]) -> bool:
    return _artefacts_approved(reel.get("artefacts", {}), ("draft",))


class StudioContext:
    """Holds injected paths and locks for the HTTP server."""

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
        disk_usage_fn: Callable[[str | Path], Any] = shutil.disk_usage,
    ) -> None:
        self.reels_dir = Path(reels_dir)
        self.state_dir = Path(state_dir)
        self.ui_dir = Path(ui_dir).resolve()
        self.log_path = Path(log_path)
        self.config_path = Path(config_path)
        self.picture_root = (
            Path(picture_root).resolve()
            if picture_root is not None
            else _default_picture_root().resolve()
        )
        self._outputs_dir_override = Path(outputs_dir) if outputs_dir is not None else None
        self.disk_usage_fn = disk_usage_fn
        self.ledger = ledger_mod.Ledger(self.state_dir / "ledger.json")
        self.jobs_path = self.state_dir / "jobs.json"
        self._lock = threading.Lock()

    def config(self) -> dict[str, Any]:
        return ledger_mod.load_config(self.config_path)

    def outputs_dir(self) -> Path:
        if self._outputs_dir_override is not None:
            return self._outputs_dir_override
        return Path(self.config()["outputs_dir"])

    def log_cmd(self, path: str, result: str) -> None:
        stamp = datetime.datetime.now().strftime("%m-%d %H:%M")
        line = f"{stamp} | easy-studio | CMD | {path} | {result}\n"
        with self._lock:
            try:
                self.log_path.parent.mkdir(parents=True, exist_ok=True)
                with self.log_path.open("a", encoding="utf-8") as fh:
                    fh.write(line)
            except OSError:
                pass

    def load_all_reels(self) -> list[dict[str, Any]]:
        reels: list[dict[str, Any]] = []
        if not self.reels_dir.is_dir():
            return reels
        for reel_file in sorted(self.reels_dir.glob("*/reel.json")):
            try:
                reels.append(reel_mod.load(reel_file))
            except Exception:
                continue
        return reels

    def load_reel_by_name(self, name: str) -> dict[str, Any] | None:
        if not name or "/" in name or "\\" in name or ".." in name:
            return None
        candidate = self.reels_dir / name / "reel.json"
        if not candidate.is_file():
            return None
        return reel_mod.load(candidate)

    def is_busy(self) -> bool:
        return any(r.get("run_state") is not None for r in self.load_all_reels())

    def append_job(self, reel_name: str, stage: str, clips: list[str]) -> dict[str, Any]:
        with self._lock:
            jobs: list[dict[str, Any]] = []
            if self.jobs_path.is_file():
                try:
                    jobs = json.loads(self.jobs_path.read_text(encoding="utf-8"))
                except Exception:
                    jobs = []
            job = {
                "id": f"job_{uuid.uuid4().hex[:8]}",
                "reel": reel_name,
                "stage": stage,
                "clips": clips,
                "state": "queued",
                "created": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            }
            jobs.append(job)
            _atomic_write_json(jobs, self.jobs_path)
            return job


class EasyStudioServer(ThreadingHTTPServer):
    allow_reuse_address = True

    def __init__(self, server_address: tuple[str, int], ctx: StudioContext) -> None:
        self.ctx = ctx
        super().__init__(server_address, EasyStudioHandler)


class EasyStudioHandler(BaseHTTPRequestHandler):
    server: EasyStudioServer

    def log_message(self, format: str, *args: Any) -> None:
        # Suppress default stderr noise; API requests are logged to PROJECT_LOG.md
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

    def _send_json(self, payload: Any, status: int = HTTPStatus.OK, log_result: str | None = None) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        if self._should_log():
            self.server.ctx.log_cmd(self.path, log_result or f"HTTP {int(status)}")
        self.end_headers()
        self.wfile.write(raw)

    def _send_file(self, file_path: Path, content_type: str) -> None:
        raw = file_path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        if self._should_log():
            self.server.ctx.log_cmd(self.path, "OK")
        self.end_headers()
        self.wfile.write(raw)

    def _send_not_found(self, reason: str = "not found") -> None:
        self._send_json({"error": reason}, status=HTTPStatus.NOT_FOUND, log_result=f"404 {reason}")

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

        if route == "/api/reels":
            cards: list[dict[str, Any]] = []
            for r in ctx.load_all_reels():
                first_key = r["characters"][0]["key"] if r.get("characters") else ""
                pic_url = (
                    f"/api/picture?reel={urllib.parse.quote(r['name'])}&key={urllib.parse.quote(first_key)}"
                    if first_key
                    else ""
                )
                cards.append(
                    {
                        "name": r["name"],
                        "title": r["story"]["text"],
                        "picture": pic_url,
                        "step": compute_step(r),
                        "clips": [c["id"] for c in r["clips"]],
                        "drafts_approved": drafts_approved(r),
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

            # Skip clips already done (same resume rule as render_reel.render)
            out_dir = ctx.outputs_dir()
            seed = r["seed"]
            todo: list[str] = []
            for cid in selected:
                shot_num = 1 + clip_order.index(cid)
                mp4 = render_reel.clip_output_path(out_dir, r["name"], stage, shot_num, seed)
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
            return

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
            return

        parsed = urllib.parse.urlsplit(self.path)
        route = parsed.path
        ctx = self.server.ctx

        if route != "/api/start":
            self._send_not_found("unknown route")
            return

        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            body = json.loads(raw.decode("utf-8"))
        except Exception:
            self._send_json(
                {"error": "invalid body"},
                status=HTTPStatus.BAD_REQUEST,
                log_result="REFUSED invalid json",
            )
            return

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

        job = ctx.append_job(reel_name, stage, clip_list)
        self._send_json(
            {"queued": True, "id": job["id"]},
            status=HTTPStatus.OK,
            log_result=f"QUEUED {job['id']}",
        )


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
    disk_usage_fn: Callable[[str | Path], Any] = shutil.disk_usage,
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
        disk_usage_fn=disk_usage_fn,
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
