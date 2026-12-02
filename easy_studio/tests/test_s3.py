"""Step S3 tests: HTTP server routes, money box, job queueing, and security checks."""
from __future__ import annotations

import json
import sys
import threading
import urllib.error
import urllib.request
from collections import namedtuple
from pathlib import Path
from typing import Any

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from easy_studio import ledger as ledger_mod, reel as reel_mod, render_reel, server

LOST_CHILD_REEL = REPO_ROOT / "easy_studio" / "reels" / "lost_child_v29" / "reel.json"
DiskUsage = namedtuple("DiskUsage", ["total", "used", "free"])

# Minimal valid 1x1 PNG bytes
TINY_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc`\x00\x00"
    b"\x00\x02\x00\x01H\xaf\xa4q\x00\x00\x00\x00IEND\xaeB`\x82"
)


def _req(base_url: str, path: str, *, method: str = "GET", body: Any = None) -> tuple[int, bytes, str]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Content-Type": "application/json"} if body is not None else {}
    req = urllib.request.Request(f"{base_url}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, resp.read(), resp.headers.get("Content-Type", "")
    except urllib.error.HTTPError as err:
        return err.code, err.read(), err.headers.get("Content-Type", "")


@pytest.fixture()
def studio_env(tmp_path: Path):
    reels_dir = tmp_path / "reels"
    state_dir = tmp_path / "state"
    pic_root = tmp_path / "pic_root"
    outputs_dir = tmp_path / "outputs"
    log_path = tmp_path / "PROJECT_LOG.md"

    # Copy Lost Child reel into temp reels_dir
    data = reel_mod.load(LOST_CHILD_REEL)
    reel_path = reels_dir / "lost_child_v29" / "reel.json"
    reel_mod.save(data, reel_path)

    # Create a real PNG for the first character ("girl")
    girl_pic = pic_root / data["characters"][0]["picture"]
    girl_pic.parent.mkdir(parents=True, exist_ok=True)
    girl_pic.write_bytes(TINY_PNG)

    srv = server.make_server(
        "127.0.0.1",
        0,
        reels_dir=reels_dir,
        state_dir=state_dir,
        log_path=log_path,
        picture_root=pic_root,
        outputs_dir=outputs_dir,
        disk_usage_fn=lambda _: DiskUsage(100 * 1024**3, 80 * 1024**3, 20 * 1024**3),
    )
    port = srv.server_address[1]
    thread = threading.Thread(target=srv.serve_forever, daemon=True)
    thread.start()
    try:
        yield {
            "base_url": f"http://127.0.0.1:{port}",
            "reel_path": reel_path,
            "state_dir": state_dir,
            "outputs_dir": outputs_dir,
            "log_path": log_path,
        }
    finally:
        srv.shutdown()
        srv.server_close()


def test_health_and_ui_routes(studio_env):
    base = studio_env["base_url"]
    code, raw, _ = _req(base, "/health")
    assert code == 200
    assert json.loads(raw) == {"ok": True}

    code, raw, ctype = _req(base, "/")
    assert code == 200
    assert "text/html" in ctype
    assert b"app.js" in raw


def test_static_path_traversal_refused(studio_env):
    base = studio_env["base_url"]
    code, _, _ = _req(base, "/ui/../server.py")
    assert code == 404


def test_reels_and_picture_routes(studio_env):
    base = studio_env["base_url"]
    code, raw, _ = _req(base, "/api/reels")
    assert code == 200
    reels = json.loads(raw)
    assert len(reels) == 1
    card = reels[0]
    assert card["name"] == "lost_child_v29"
    assert card["step"] == "tasveeren"
    assert card["picture"].startswith("/api/picture?")

    # Valid character key
    code, raw, ctype = _req(base, card["picture"])
    assert code == 200
    assert ctype == "image/png"
    assert raw == TINY_PNG

    # Unknown character key refused
    code, _, _ = _req(base, "/api/picture?reel=lost_child_v29&key=not_a_character")
    assert code == 404


def test_status_and_money_box(studio_env):
    base = studio_env["base_url"]
    cfg = ledger_mod.load_config()

    code, raw, _ = _req(base, "/api/status")
    assert code == 200
    st = json.loads(raw)
    assert st["left_today_rupees"] == cfg["cap_rupees_per_day"]
    assert st["disk_free_gb"] == pytest.approx(20.0)
    assert st["disk_low"] is False
    assert st["busy"] is False

    # Money box for 2 draft clips must equal render_reel.estimate(cfg, 2, "draft")
    code, raw, _ = _req(base, "/api/money_box?reel=lost_child_v29&stage=draft&clips=A,B")
    assert code == 200
    mb = json.loads(raw)
    expected = render_reel.estimate(cfg, 2, "draft")
    assert mb["minutes"] == expected["minutes"]
    assert mb["rupees"] == expected["rupees"]
    assert mb["units"] == expected["units"]
    assert mb["allowed"] is True

    # Already-done clip A is not counted
    shot1 = (
        studio_env["outputs_dir"]
        / "lost_child_v29"
        / "draft"
        / "SHOT-01-D20261201"
        / "SHOT-01-D20261201.mp4"
    )
    shot1.parent.mkdir(parents=True, exist_ok=True)
    shot1.write_bytes(b"done")

    code, raw, _ = _req(base, "/api/money_box?reel=lost_child_v29&stage=draft&clips=A,B")
    assert code == 200
    mb_one = json.loads(raw)
    expected_one = render_reel.estimate(cfg, 1, "draft")
    assert mb_one["minutes"] == expected_one["minutes"]
    assert mb_one["rupees"] == expected_one["rupees"]


def test_start_refuses_without_confirm_and_when_busy_and_queues_with_confirm(studio_env):
    base = studio_env["base_url"]
    reel_path = studio_env["reel_path"]

    # Refuses without confirm:true
    code, raw, _ = _req(
        base,
        "/api/start",
        method="POST",
        body={"reel": "lost_child_v29", "stage": "draft", "clips": ["A"]},
    )
    assert code == 400
    assert json.loads(raw)["queued"] is False

    # Refuses when busy
    data = reel_mod.load(reel_path)
    data["run_state"] = {
        "op": "op_busy",
        "sessions": [{"gpu": "G4", "id": "lost-child-v29-A-draftg"}],
        "started": "2026-12-03T00:00:00+00:00",
    }
    reel_mod.save(data, reel_path)

    code, raw, _ = _req(
        base,
        "/api/start",
        method="POST",
        body={"reel": "lost_child_v29", "stage": "draft", "clips": ["A"], "confirm": True},
    )
    assert code == 409
    assert json.loads(raw)["queued"] is False

    # Clear busy, then confirm:true queues into jobs.json
    data["run_state"] = None
    reel_mod.save(data, reel_path)

    code, raw, _ = _req(
        base,
        "/api/start",
        method="POST",
        body={"reel": "lost_child_v29", "stage": "draft", "clips": ["A", "B"], "confirm": True},
    )
    assert code == 200
    resp = json.loads(raw)
    assert resp["queued"] is True

    jobs_file = studio_env["state_dir"] / "jobs.json"
    assert jobs_file.is_file()
    jobs = json.loads(jobs_file.read_text(encoding="utf-8"))
    assert len(jobs) == 1
    assert jobs[0]["reel"] == "lost_child_v29"
    assert jobs[0]["stage"] == "draft"
    assert jobs[0]["clips"] == ["A", "B"]
    assert jobs[0]["state"] == "queued"

    # Log file received CMD lines
    log_text = studio_env["log_path"].read_text(encoding="utf-8")
    assert "| easy-studio | CMD |" in log_text
