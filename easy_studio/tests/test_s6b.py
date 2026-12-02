"""Step S6b tests: story wizard routes, library pictures, stills, and login route guards."""
from __future__ import annotations

import json
import re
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

from easy_studio import reel as reel_mod, server

LOST_CHILD_REEL = REPO_ROOT / "easy_studio" / "reels" / "lost_child_v29" / "reel.json"
DiskUsage = namedtuple("DiskUsage", ["total", "used", "free"])

TINY_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc`\x00\x00"
    b"\x00\x02\x00\x01H\xaf\xa4q\x00\x00\x00\x00IEND\xaeB`\x82"
)
TINY_JPG = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00\xff\xd9"


def _req(
    base_url: str,
    path: str,
    *,
    method: str = "GET",
    body: Any = None,
    headers: dict[str, str] | None = None,
) -> tuple[int, bytes, str]:
    hdrs = dict(headers or {})
    data = None
    if body is not None:
        if isinstance(body, (bytes, bytearray)):
            data = bytes(body)
        else:
            data = json.dumps(body).encode("utf-8")
            hdrs.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(f"{base_url}{path}", data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, resp.read(), resp.headers.get("Content-Type", "")
    except urllib.error.HTTPError as err:
        return err.code, err.read(), err.headers.get("Content-Type", "")


@pytest.fixture()
def s6b_env(tmp_path: Path):
    reels_dir = tmp_path / "reels"
    state_dir = tmp_path / "state"
    pic_root = tmp_path / "pic_root"
    outputs_dir = tmp_path / "outputs"
    log_path = tmp_path / "PROJECT_LOG.md"

    data = reel_mod.load(LOST_CHILD_REEL)
    reel_path = reels_dir / "lost_child_v29" / "reel.json"
    reel_mod.save(data, reel_path)

    # Create PNG for first character ("girl")
    girl_pic = pic_root / data["characters"][0]["picture"]
    girl_pic.parent.mkdir(parents=True, exist_ok=True)
    girl_pic.write_bytes(TINY_PNG)

    # Create one valid still in lost_child_v29/previs
    still_dir = reels_dir / "lost_child_v29" / "previs"
    still_dir.mkdir(parents=True, exist_ok=True)
    (still_dir / "clip_A_still_0.jpg").write_bytes(TINY_JPG)

    opened_accounts: list[str] = []

    srv = server.make_server(
        "127.0.0.1",
        0,
        reels_dir=reels_dir,
        state_dir=state_dir,
        log_path=log_path,
        picture_root=pic_root,
        outputs_dir=outputs_dir,
        login_run_fn=lambda cmd: (0, "ok"),
        login_open_fn=lambda acc: (opened_accounts.append(acc) or True),
        disk_usage_fn=lambda _: DiskUsage(100 * 1024**3, 80 * 1024**3, 20 * 1024**3),
    )
    port = srv.server_address[1]
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    try:
        yield {
            "base_url": f"http://127.0.0.1:{port}",
            "reels_dir": reels_dir,
            "state_dir": state_dir,
            "pic_root": pic_root,
            "opened_accounts": opened_accounts,
        }
    finally:
        srv.shutdown()
        srv.server_close()


def test_templates_library_and_library_picture_guards(s6b_env):
    base = s6b_env["base_url"]

    code, raw, _ = _req(base, "/api/templates")
    assert code == 200
    payload = json.loads(raw)
    assert len(payload["templates"]) >= 3
    assert len(payload["moods"]) >= 1

    code, raw, _ = _req(base, "/api/library")
    assert code == 200
    lib = json.loads(raw)
    assert any(item["key"] == "girl" and item["picture"] == "/api/library_picture?key=girl" for item in lib)

    # Valid library picture
    code, raw, ctype = _req(base, "/api/library_picture?key=girl")
    assert code == 200
    assert ctype == "image/png"
    assert raw == TINY_PNG

    # Traversal refused
    code, _, _ = _req(base, "/api/library_picture?key=../server.py")
    assert code == 403

    # Unknown key refused
    code, _, _ = _req(base, "/api/library_picture?key=no_such_char")
    assert code == 404


def test_new_reel_safe_folder_name_and_validation(s6b_env):
    base = s6b_env["base_url"]
    reels_dir = s6b_env["reels_dir"]
    state_dir = s6b_env["state_dir"]

    # Refuses unknown character keys
    code, _, _ = _req(
        base,
        "/api/new_reel",
        method="POST",
        body={
            "text": "Ek chhoti kahani",
            "characters": ["ghost_character"],
            "music_mood": "bhakti_tense",
        },
    )
    assert code == 400

    # Refuses unknown music mood
    code, _, _ = _req(
        base,
        "/api/new_reel",
        method="POST",
        body={
            "text": "Ek chhoti kahani",
            "characters": ["girl"],
            "music_mood": "heavy_metal_999",
        },
    )
    assert code == 400

    # Dangerous raw text produces a strictly safe folder name and queues exactly 1 story job
    code, raw, _ = _req(
        base,
        "/api/new_reel",
        method="POST",
        body={
            "text": "../../x <script>alert(1)</script>",
            "characters": ["girl"],
            "music_mood": "bhakti_tense",
        },
    )
    assert code == 200
    resp = json.loads(raw)
    assert resp["ok"] is True
    name = resp["reel"]
    assert re.fullmatch(r"[a-z0-9_]+", name)
    assert ".." not in name and "<" not in name and "script" not in name

    created_reel = reel_mod.load(reels_dir / name / "reel.json")
    assert created_reel["name"] == name
    assert created_reel["music_mood"] == "bhakti_tense"

    jobs = json.loads((state_dir / "jobs.json").read_text(encoding="utf-8"))
    story_jobs = [j for j in jobs if j["reel"] == name]
    assert len(story_jobs) == 1
    assert story_jobs[0]["kind"] == "story"
    assert story_jobs[0]["state"] == "queued"


def test_still_route_serves_valid_and_refuses_traversal(s6b_env):
    base = s6b_env["base_url"]

    code, raw, ctype = _req(base, "/api/still?reel=lost_child_v29&clip=A&i=0")
    assert code == 200
    assert ctype == "image/jpeg"
    assert raw == TINY_JPG

    # Traversal / outside previs folder refused
    code, _, _ = _req(base, "/api/still?reel=../state&clip=A&i=0")
    assert code == 403
    code, _, _ = _req(base, "/api/still?reel=lost_child_v29&clip=../A&i=0")
    assert code == 403
    code, _, _ = _req(base, "/api/still?reel=lost_child_v29&clip=A&i=9")
    assert code == 403


def test_login_routes_refuse_unknown_account_and_keep_csrf_guards(s6b_env):
    base = s6b_env["base_url"]

    # Unknown account -> 400
    code, _, _ = _req(base, "/api/login_open", method="POST", body={"account": "evil_shell"})
    assert code == 400

    # Valid account -> 200
    code, raw, _ = _req(base, "/api/login_open", method="POST", body={"account": "gemini"})
    assert code == 200
    assert json.loads(raw)["opened"] is True
    assert "gemini" in s6b_env["opened_accounts"]

    # S3 CSRF guard: text/plain refused with 403
    code, _, _ = _req(
        base,
        "/api/login_open",
        method="POST",
        body=json.dumps({"account": "gemini"}).encode("utf-8"),
        headers={"Content-Type": "text/plain"},
    )
    assert code == 403

    # S3 Origin guard: evil origin refused with 403
    code, _, _ = _req(
        base,
        "/api/login_recheck",
        method="POST",
        body={},
        headers={"Origin": "http://evil.example"},
    )
    assert code == 403
