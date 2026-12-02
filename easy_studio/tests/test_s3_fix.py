"""Step S3 review fixes: CSRF/Host/Origin guards, log filtering, and Ledger.cap_problem."""
from __future__ import annotations

import http.client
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

from easy_studio import ledger as ledger_mod, reel as reel_mod, server

LOST_CHILD_REEL = REPO_ROOT / "easy_studio" / "reels" / "lost_child_v29" / "reel.json"
DiskUsage = namedtuple("DiskUsage", ["total", "used", "free"])


def _req(
    base_url: str,
    path: str,
    *,
    method: str = "GET",
    body: bytes | None = None,
    headers: dict[str, str] | None = None,
) -> tuple[int, bytes]:
    req = urllib.request.Request(
        f"{base_url}{path}", data=body, headers=headers or {}, method=method
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as err:
        return err.code, err.read()


@pytest.fixture()
def studio_env(tmp_path: Path):
    reels_dir = tmp_path / "reels"
    state_dir = tmp_path / "state"
    pic_root = tmp_path / "pic_root"
    outputs_dir = tmp_path / "outputs"
    log_path = tmp_path / "PROJECT_LOG.md"

    data = reel_mod.load(LOST_CHILD_REEL)
    reel_path = reels_dir / "lost_child_v29" / "reel.json"
    reel_mod.save(data, reel_path)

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
            "port": port,
            "base_url": f"http://127.0.0.1:{port}",
            "state_dir": state_dir,
            "log_path": log_path,
        }
    finally:
        srv.shutdown()
        srv.server_close()


def test_post_text_plain_refused_and_no_jobs_file(studio_env):
    payload = json.dumps(
        {"reel": "lost_child_v29", "stage": "draft", "clips": ["A"], "confirm": True}
    ).encode("utf-8")
    code, raw = _req(
        studio_env["base_url"],
        "/api/start",
        method="POST",
        body=payload,
        headers={"Content-Type": "text/plain"},
    )
    assert code == 403
    assert json.loads(raw)["queued"] is False
    assert not (studio_env["state_dir"] / "jobs.json").exists()


def test_post_bad_origin_refused(studio_env):
    payload = json.dumps(
        {"reel": "lost_child_v29", "stage": "draft", "clips": ["A"], "confirm": True}
    ).encode("utf-8")
    code, raw = _req(
        studio_env["base_url"],
        "/api/start",
        method="POST",
        body=payload,
        headers={
            "Content-Type": "application/json",
            "Origin": "http://evil.example",
        },
    )
    assert code == 403
    assert json.loads(raw)["queued"] is False
    assert not (studio_env["state_dir"] / "jobs.json").exists()


def test_get_bad_host_refused(studio_env):
    conn = http.client.HTTPConnection("127.0.0.1", studio_env["port"], timeout=5)
    try:
        conn.putrequest("GET", "/api/reels", skip_host=True)
        conn.putheader("Host", "evil.example:8790")
        conn.endheaders()
        resp = conn.getresponse()
        assert resp.status == 403
    finally:
        conn.close()


def test_log_skips_health_and_ui_but_logs_api_status(studio_env):
    base = studio_env["base_url"]
    log_path = studio_env["log_path"]

    code, _ = _req(base, "/health")
    assert code == 200
    code, _ = _req(base, "/ui/app.js")
    assert code == 200
    assert not log_path.exists()

    code, _ = _req(base, "/api/status")
    assert code == 200
    assert log_path.is_file()
    text = log_path.read_text(encoding="utf-8")
    assert "/api/status" in text
    assert "/health" not in text
    assert "/ui/app.js" not in text


def test_ledger_cap_problem_day_reel_and_none(tmp_path: Path):
    day = ["2026-12-03"]
    led = ledger_mod.Ledger(tmp_path / "ledger.json", today_fn=lambda: day[0])
    caps = {"cap_rupees_per_day": 1000, "cap_rupees_per_reel": 1500}

    # Exceeds daily cap
    msg_day = led.cap_problem("reel_a", 1200.0, caps)
    assert msg_day is not None and "आज" in msg_day

    # Spend 900 on day 1, then move to day 2 so daily cap resets
    led.reserve("op1", "reel_a", 900.0, caps)
    led.settle("op1", actual_units=90.0, rate=10.0)
    day[0] = "2026-12-04"

    # Fits daily cap (700 <= 1000) but exceeds reel cap (900 + 700 > 1500)
    msg_reel = led.cap_problem("reel_a", 700.0, caps)
    assert msg_reel is not None and "रील" in msg_reel

    # Fits both caps (500 <= 1000 and 900 + 500 <= 1500)
    assert led.cap_problem("reel_a", 500.0, caps) is None
