"""Step S5 tests: shared STATE_LOCK, change loop, redo/PIN caps, crop loop, and E6 checks."""
from __future__ import annotations

import hashlib
import json
import subprocess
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

from easy_studio import change, checks, final_reel, ledger as ledger_mod, reel as reel_mod, server, worker
from easy_studio.tests.test_s2 import FakeBackend, FakeClock

LOST_CHILD_REEL = REPO_ROOT / "easy_studio" / "reels" / "lost_child_v29" / "reel.json"
DiskUsage = namedtuple("DiskUsage", ["total", "used", "free"])


def _req(
    base_url: str,
    path: str,
    *,
    method: str = "GET",
    body: Any = None,
    headers: dict[str, str] | None = None,
) -> tuple[int, bytes]:
    hdrs = dict(headers or {})
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(f"{base_url}{path}", data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as err:
        return err.code, err.read()


def _copy_reel(tmp_path: Path) -> tuple[Path, Path]:
    reels_dir = tmp_path / "reels"
    data = reel_mod.load(LOST_CHILD_REEL)
    rpath = reels_dir / "lost_child_v29" / "reel.json"
    reel_mod.save(data, rpath)
    return reels_dir, rpath


def test_shared_state_lock_concurrent_jobs_no_lost_updates(tmp_path: Path):
    reels_dir, _ = _copy_reel(tmp_path)
    state_dir = tmp_path / "state"
    log_path = tmp_path / "PROJECT_LOG.md"

    ctx = server.StudioContext(
        reels_dir=reels_dir,
        state_dir=state_dir,
        log_path=log_path,
        outputs_dir=tmp_path / "outputs",
    )
    w = worker.JobWorker(
        reels_dir=reels_dir,
        state_dir=state_dir,
        log_path=log_path,
        outputs_dir=tmp_path / "outputs",
    )

    # Seed 50 jobs that the worker thread will update while server thread appends 50 new jobs
    seed_ids = [ctx.append_job("lost_child_v29", "draft", ["A"])["id"] for _ in range(50)]

    errors: list[BaseException] = []

    def server_appender():
        try:
            for _ in range(50):
                ctx.append_job("lost_child_v29", "draft", ["B"])
        except BaseException as exc:
            errors.append(exc)

    def worker_updater():
        try:
            for jid in seed_ids:
                w._update_job(jid, state="done")
        except BaseException as exc:
            errors.append(exc)

    t1 = threading.Thread(target=server_appender)
    t2 = threading.Thread(target=worker_updater)
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    assert errors == []
    all_jobs = ctx.load_jobs()
    assert len(all_jobs) == 100
    by_id = {j["id"]: j for j in all_jobs}
    assert all(by_id[jid]["state"] == "done" for jid in seed_ids)
    assert sum(1 for j in all_jobs if j["state"] == "queued") == 50


def test_chip_stage_mapping():
    assert change.CHIPS["face_wrong"]["stage"] == "pictures"
    assert change.CHIPS["missing"]["stage"] == "prompt"
    assert change.CHIPS["too_dark"]["stage"] == "final"
    assert change.CHIPS["wrong_place"]["stage"] == "prompt"
    assert change.CHIPS["other"]["stage"] == "prompt"


def test_propose_accept_prompt_and_invalid_result(tmp_path: Path):
    reels_dir, reel_path = _copy_reel(tmp_path)
    state_dir = tmp_path / "state"

    runner = change.FakeRunner(
        {
            "sentence_hi": "हम प्रॉम्प्ट में पिल्ले को साफ़ दिखाएंगे।",
            "stage": "prompt",
            "cost": "draft",
            "changes": {"prompt_text": "Single line updated prompt with <Subject 1> in <Picture 1>."},
        }
    )
    prop = change.propose(reel_path, "draft_A", "missing", "puppy missing", runner, state_dir=state_dir)
    assert prop["state"] == "proposed"
    assert prop["result"]["sentence_hi"] == "हम प्रॉम्प्ट में पिल्ले को साफ़ दिखाएंगे।"
    assert "₹" in prop["cost_hi"]

    before_ver = reel_mod.load(reel_path)["artefacts"]["prompt_A"]["version"]
    accepted = change.accept(prop["id"], reels_dir=reels_dir, state_dir=state_dir)
    assert accepted["state"] == "accepted"

    updated = reel_mod.load(reel_path)
    assert updated["artefacts"]["prompt_A"]["version"] == before_ver + 1
    assert updated["artefacts"]["draft_A"]["stale"] is True
    assert updated["artefacts"]["2k_A"]["stale"] is True
    # Accepting queues NO job
    assert not (state_dir / "jobs.json").exists()

    # Invalid result.json -> needs_owner
    bad_runner = change.FakeRunner({"sentence_hi": "bad", "stage": "prompt"})
    bad_prop = change.propose(reel_path, "draft_B", "other", "fix", bad_runner, state_dir=state_dir)
    assert bad_prop["state"] == "needs_owner"


def test_too_dark_stores_clamped_light_aim_and_build_graph_uses_it(tmp_path: Path):
    reels_dir, reel_path = _copy_reel(tmp_path)
    state_dir = tmp_path / "state"

    runner = change.FakeRunner(
        {
            "sentence_hi": "इस हिस्से की रोशनी थोड़ी बढ़ा देंगे।",
            "stage": "final",
            "cost": "free",
            "changes": {"light_aim": 150},  # should clamp to 110
        }
    )
    prop = change.propose(reel_path, "draft_A", "too_dark", "", runner, state_dir=state_dir)
    assert prop["state"] == "proposed"
    assert prop["cost_hi"] == "यह मुफ़्त है"

    change.accept(prop["id"], reels_dir=reels_dir, state_dir=state_dir)
    assert not (state_dir / "jobs.json").exists()

    updated = reel_mod.load(reel_path)
    assert updated["clips"][0]["light_aim"] == 110.0
    graph = final_reel.build_graph(updated, (1.34, 1.56, 1.24))
    # Clip A now has gamma lift derived from light_aim=110
    assert "[0:v]trim=end_frame=305" in graph
    assert "eq=gamma=1.53[va]" in graph


def test_redo_caps_and_owner_pin_and_lockout(tmp_path: Path):
    reels_dir, reel_path = _copy_reel(tmp_path)
    state_dir = tmp_path / "state"
    cfg_path = tmp_path / "config.json"

    cfg = ledger_mod.load_config()
    cfg["owner_pin_sha256"] = hashlib.sha256(b"2468").hexdigest()
    cfg_path.write_text(json.dumps(cfg), encoding="utf-8")

    # Mark clip A as already having 2 draft redos
    data = reel_mod.load(reel_path)
    data["clips"][0]["redos"] = {"draft": 2, "finish": 0}
    reel_mod.save(data, reel_path)

    clock = FakeClock(start=10000.0)
    runner = change.FakeRunner(
        {
            "sentence_hi": "नया प्रॉम्प्ट तैयार है।",
            "stage": "prompt",
            "cost": "draft",
            "changes": {"prompt_text": "Updated prompt line."},
        }
    )

    # 3rd draft redo -> needs_owner
    p3 = change.propose(reel_path, "draft_A", "missing", "", runner, state_dir=state_dir, config_path=cfg_path)
    assert p3["state"] == "needs_owner"

    # Wrong PIN -> 403
    code, payload = change.verify_owner_pin_and_grant(
        reel_path, "A", "draft", "0000", state_dir=state_dir, config_path=cfg_path, now_fn=clock.now
    )
    assert code == 403
    assert payload["ok"] is False

    # Right PIN -> 200 and grants exactly one extra redo
    code, payload = change.verify_owner_pin_and_grant(
        reel_path, "A", "draft", "2468", state_dir=state_dir, config_path=cfg_path, now_fn=clock.now
    )
    assert code == 200
    assert payload["ok"] is True

    p_extra = change.propose(reel_path, "draft_A", "missing", "", runner, state_dir=state_dir, config_path=cfg_path)
    assert p_extra["state"] == "proposed"
    change.accept(p_extra["id"], reels_dir=reels_dir, state_dir=state_dir)

    # Next redo after the granted one is blocked again
    p_blocked = change.propose(reel_path, "draft_A", "missing", "", runner, state_dir=state_dir, config_path=cfg_path)
    assert p_blocked["state"] == "needs_owner"

    # 5 wrong PINs within 10 minutes -> locked (429)
    for i in range(4):
        c, _ = change.verify_owner_pin_and_grant(
            reel_path, "A", "draft", "9999", state_dir=state_dir, config_path=cfg_path, now_fn=clock.now
        )
        assert c == 403
    c5, p5 = change.verify_owner_pin_and_grant(
        reel_path, "A", "draft", "9999", state_dir=state_dir, config_path=cfg_path, now_fn=clock.now
    )
    assert c5 == 429
    assert p5["locked"] is True

    # Even the right PIN is rejected while locked
    c_locked, _ = change.verify_owner_pin_and_grant(
        reel_path, "A", "draft", "2468", state_dir=state_dir, config_path=cfg_path, now_fn=clock.now
    )
    assert c_locked == 429


def test_crop_two_rejections_and_preview_route_security(tmp_path: Path):
    reels_dir, reel_path = _copy_reel(tmp_path)
    state_dir = tmp_path / "state"
    out_dir = tmp_path / "outputs"
    log_path = tmp_path / "PROJECT_LOG.md"

    crop_runner = change.FakeRunner(
        {
            "a": 0,
            "b": 10,
            "w": 0.7,
            "h": 0.7,
            "y": 0.1,
            "x": 0.2,
            "x2": None,
            "pan_a": None,
            "pan_b": None,
        }
    )

    p1 = change.propose_crop(reel_path, "B", crop_runner, outputs_dir=out_dir, state_dir=state_dir)
    assert p1["state"] == "proposed"
    r1 = change.reject(p1["id"], reels_dir=reels_dir, state_dir=state_dir)
    assert r1["state"] == "rejected"

    p2 = change.propose_crop(reel_path, "B", crop_runner, outputs_dir=out_dir, state_dir=state_dir)
    r2 = change.reject(p2["id"], reels_dir=reels_dir, state_dir=state_dir)
    assert r2["state"] == "needs_owner"

    # Subsequent crop proposal is also needs_owner
    p3 = change.propose_crop(reel_path, "B", crop_runner, outputs_dir=out_dir, state_dir=state_dir)
    assert p3["state"] == "needs_owner"

    # Create a preview JPEG and verify /api/crop_preview serves it and refuses bad paths
    pdir = change.crop_preview_dir(out_dir, "lost_child_v29", "B")
    pdir.mkdir(parents=True, exist_ok=True)
    (pdir / "preview_0.jpg").write_bytes(b"\xff\xd8\xff\xd9")

    srv = server.make_server(
        "127.0.0.1",
        0,
        reels_dir=reels_dir,
        state_dir=state_dir,
        log_path=log_path,
        outputs_dir=out_dir,
        disk_usage_fn=lambda _: DiskUsage(100 * 1024**3, 80 * 1024**3, 20 * 1024**3),
    )
    port = srv.server_address[1]
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    try:
        base = f"http://127.0.0.1:{port}"
        code, raw = _req(base, "/api/crop_preview?reel=lost_child_v29&clip=B&i=0")
        assert code == 200
        assert raw == b"\xff\xd8\xff\xd9"

        code_bad, _ = _req(base, "/api/crop_preview?reel=lost_child_v29&clip=../etc&i=0")
        assert code_bad == 403

        code_bad_i, _ = _req(base, "/api/crop_preview?reel=lost_child_v29&clip=B&i=../0")
        assert code_bad_i == 403
    finally:
        srv.shutdown()
        srv.server_close()


def _make_color_clip(path: Path, color: str, frames: int) -> None:
    dur = frames / 24.0
    subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-f",
            "lavfi",
            "-i",
            f"color=c={color}:s=64x112:r=24:d={dur:.4f}",
            "-f",
            "lavfi",
            "-i",
            f"sine=frequency=440:sample_rate=48000:duration={dur:.4f}",
            "-af",
            "volume=0.2",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            str(path),
        ],
        check=True,
    )


def test_checks_on_synthetic_clips_and_vision_timeout_redacts_key(tmp_path: Path):
    dark_frozen = tmp_path / "dark_frozen.mp4"
    _make_color_clip(dark_frozen, "black", 15)  # 15 frames != 22, black -> dark + frozen

    log_path = tmp_path / "PROJECT_LOG.md"
    secret_key = "nvapi-SUPERSECRETKEY1234567890"

    def timeout_post(url: str, headers: dict[str, str], payload: dict[str, Any], timeout: float):
        raise TimeoutError(f"timed out using {secret_key}")

    res = checks.check_clip(
        dark_frozen,
        {"id": "A", "render_frames": 22},
        post_fn=timeout_post,
        log_path=log_path,
        pool_state_path=tmp_path / "pool.json",
        env={"NVIDIA_API_KEY_01": secret_key},
    )

    assert res["status"] == "warn"
    codes = {it["code"] for it in res["items"]}
    assert "frame_count" in codes
    assert "too_dark" in codes
    assert "frozen" in codes
    assert res["vision"] == {"status": "skipped"}

    # Log line written, and secret key NEVER appears in log or result
    log_text = log_path.read_text(encoding="utf-8")
    assert "vision skipped" in log_text
    assert secret_key not in log_text
    assert secret_key not in json.dumps(res)

    assert checks.check_prompt("Good single block prompt.") is True
    assert checks.check_prompt("Line one\n\nLine two") is False
    assert checks.check_prompt("   ") is False
    assert checks.check_previs_frames(22) is True
    assert checks.check_previs_frames(20) is False


def test_worker_stores_checks_on_artefact_after_render(tmp_path: Path):
    reels_dir, reel_path = _copy_reel(tmp_path)
    state_dir = tmp_path / "state"
    out_dir = tmp_path / "outputs"
    log_path = tmp_path / "PROJECT_LOG.md"

    # Pre-create jobs.json with one queued draft job for clip B
    state_dir.mkdir(parents=True, exist_ok=True)
    (state_dir / "jobs.json").write_text(
        json.dumps(
            [
                {
                    "id": "job_chk",
                    "kind": "render",
                    "reel": "lost_child_v29",
                    "stage": "draft",
                    "clips": ["B"],
                    "state": "queued",
                    "created": "2026-12-03T00:00:00+00:00",
                }
            ]
        ),
        encoding="utf-8",
    )

    clock = FakeClock()
    backend = FakeBackend({"A100": ["no_gpu"], "G4": ["ready", "done"]})
    fake_check = lambda mp4, clip: {
        "status": "warn",
        "items": [{"code": "too_dark", "msg_hi": "बहुत अंधेरा", "detail": "YAVG 60"}],
        "vision": {"status": "skipped"},
    }

    w = worker.JobWorker(
        reels_dir=reels_dir,
        state_dir=state_dir,
        log_path=log_path,
        outputs_dir=out_dir,
        root=tmp_path,
        builder=lambda *a: [],
        check_fn=fake_check,
        disk_usage_fn=lambda _: DiskUsage(10**12, 0, 10**12),
        now=clock.now,
        sleep=clock.sleep,
    )

    ran = w.run_once(backend)
    assert ran is not None
    assert ran["state"] == "done"

    updated = reel_mod.load(reel_path)
    art_b = updated["artefacts"]["draft_B"]
    assert art_b["checks"] is not None
    assert art_b["checks"]["status"] == "warn"
    assert art_b["checks"]["items"][0]["code"] == "too_dark"
    assert "NVIDIA_API_KEY" not in reel_path.read_text(encoding="utf-8")
