"""Step S4 tests: new crop schema, final_reel graph + ffmpeg run, worker, decisions, clip Range."""
from __future__ import annotations

import copy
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

from easy_studio import final_reel, reel as reel_mod, server, worker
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
) -> tuple[int, bytes, dict[str, str]]:
    hdrs = dict(headers or {})
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(f"{base_url}{path}", data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, resp.read(), dict(resp.headers.items())
    except urllib.error.HTTPError as err:
        return err.code, err.read(), dict(err.headers.items())


def test_schema_accepts_new_crop_and_rejects_invalid():
    data = reel_mod.load(LOST_CHILD_REEL)
    assert data["music_mood"] == "bhakti_tense"
    assert data["clips"][0]["keep"] == [0, 305]
    assert data["clips"][1]["crop"]["pan_a"] == 53
    assert data["clips"][2]["light_shots"] == [[0, 45], [45, 77], [77, 128]]

    bad_x2 = copy.deepcopy(data)
    bad_x2["clips"][1]["crop"]["x2"] = 1.5
    with pytest.raises(reel_mod.ReelValidationError):
        reel_mod.validate(bad_x2)

    bad_range = copy.deepcopy(data)
    bad_range["clips"][1]["crop"]["a"] = 130
    bad_range["clips"][1]["crop"]["b"] = 124
    with pytest.raises(reel_mod.ReelValidationError):
        reel_mod.validate(bad_range)


def test_build_graph_matches_make_final_lost_child():
    data = reel_mod.load(LOST_CHILD_REEL)
    graph = final_reel.build_graph(data, (1.34, 1.56, 1.24))

    expected_substrings = [
        "[0:v]trim=end_frame=305,setpts=PTS-STARTPTS",
        "[1:v]split=3[b0][b1][b2]",
        "[b0]trim=end_frame=53,setpts=PTS-STARTPTS",
        "if(lt(n,53),iw*0.284,if(lt(n,63),iw*0.284-(n-53)*(iw*0.227/10),iw*0.057))",
        "crop=w='trunc(iw*0.716/2)*2':h='trunc(ih*0.700/2)*2'",
        "y='trunc(ih*0.078/2)*2'",
        "[b2]trim=start_frame=124:end_frame=167,setpts=PTS-STARTPTS",
        "[2:v]split=3[c0][c1][c2]",
        "eq=gamma=1.34[vc0]",
        "eq=gamma=1.56[vc1]",
        "eq=gamma=1.24[vc2]",
        "concat=n=7:v=1:a=0[vout]",
        "atrim=end_sample=610000",
        "atrim=end_sample=334000",
        "atrim=end_sample=256000",
        "atrim=end_sample=1200000,asetpts=PTS-STARTPTS,volume=0.85[mus]",
        "[h3][mus]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=0[aout]",
    ]
    for sub in expected_substrings:
        assert sub in graph, f"Missing expected filtergraph fragment: {sub}"


def _make_synth_clip(path: Path, seconds: float, freq: int) -> None:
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
            f"testsrc=size=64x112:rate=24:duration={seconds}",
            "-f",
            "lavfi",
            "-i",
            f"sine=frequency={freq}:sample_rate=48000:duration={seconds}",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-ar",
            "48000",
            str(path),
        ],
        check=True,
    )


def test_final_reel_real_ffmpeg_tiny_clips(tmp_path: Path):
    clips_dir = tmp_path / "clips"
    clips_dir.mkdir()
    clip_a = clips_dir / "A.mp4"
    clip_b = clips_dir / "B.mp4"
    clip_c = clips_dir / "C.mp4"
    music = clips_dir / "music.mp4"

    _make_synth_clip(clip_a, 1.5, 440)  # 36 frames
    _make_synth_clip(clip_b, 1.5, 550)  # 36 frames
    _make_synth_clip(clip_c, 1.5, 660)  # 36 frames
    _make_synth_clip(music, 4.0, 220)   # 96 frames

    music_cat = tmp_path / "music.json"
    music_cat.write_text(
        json.dumps(
            {
                "moods": [
                    {
                        "key": "test_mood",
                        "label_hi": "टेस्ट",
                        "file": str(music),
                        "volume": 0.5,
                    }
                ]
            }
        ),
        encoding="utf-8",
    )

    reel = reel_mod.load(LOST_CHILD_REEL)
    reel["name"] = "tiny_test"
    reel["music_mood"] = "test_mood"
    reel["clips"][0]["render_frames"] = 22
    reel["clips"][0]["keep"] = [0, 20]
    reel["clips"][1]["render_frames"] = 22
    reel["clips"][1]["keep"] = [0, 20]
    reel["clips"][1]["crop"] = {
        "a": 4,
        "b": 14,
        "w": 0.75,
        "h": 0.75,
        "y": 0.1,
        "x": 0.2,
        "x2": 0.05,
        "pan_a": 4,
        "pan_b": 10,
    }
    reel["clips"][2]["render_frames"] = 22
    reel["clips"][2]["keep"] = [0, 20]
    reel["clips"][2]["light_shots"] = [[0, 10], [10, 20]]

    for cid, p in (("A", clip_a), ("B", clip_b), ("C", clip_c)):
        art = reel["artefacts"][f"2k_{cid}"]
        art["path"] = str(p)
        art["approved"] = "2026-12-03"
        art["stale"] = False

    out_dir = tmp_path / "outputs"
    res = final_reel.make_final(
        reel,
        outputs_dir=out_dir,
        root=tmp_path,
        music_catalog_path=music_cat,
    )

    assert res["frames"] == 60
    assert Path(res["master"]).is_file()
    assert Path(res["phone"]).is_file()
    assert Path(res["sheet"]).is_file()
    assert final_reel.count_frames(res["master"]) == 60
    assert not (out_dir / "tiny_test" / "final" / "tmp").exists()


def test_worker_render_job_and_crash_recovery(tmp_path: Path):
    reels_dir = tmp_path / "reels"
    state_dir = tmp_path / "state"
    out_dir = tmp_path / "outputs"
    log_path = tmp_path / "PROJECT_LOG.md"

    data = reel_mod.load(LOST_CHILD_REEL)
    reel_path = reels_dir / "lost_child_v29" / "reel.json"
    reel_mod.save(data, reel_path)

    # Seed jobs.json with one crashed 'running' job and one 'queued' draft render job
    state_dir.mkdir(parents=True, exist_ok=True)
    jobs_path = state_dir / "jobs.json"
    jobs_path.write_text(
        json.dumps(
            [
                {
                    "id": "job_crashed",
                    "kind": "render",
                    "reel": "lost_child_v29",
                    "stage": "draft",
                    "clips": ["A"],
                    "state": "running",
                    "created": "2026-12-03T00:00:00+00:00",
                },
                {
                    "id": "job_ok",
                    "kind": "render",
                    "reel": "lost_child_v29",
                    "stage": "draft",
                    "clips": ["B"],
                    "state": "queued",
                    "created": "2026-12-03T00:01:00+00:00",
                },
            ]
        ),
        encoding="utf-8",
    )

    clock = FakeClock()
    backend = FakeBackend({"A100": ["no_gpu"], "G4": ["ready", "done"]})
    w = worker.JobWorker(
        reels_dir=reels_dir,
        state_dir=state_dir,
        log_path=log_path,
        outputs_dir=out_dir,
        root=tmp_path,
        builder=lambda *a: [],
        disk_usage_fn=lambda _: DiskUsage(10**12, 0, 10**12),
        now=clock.now,
        sleep=clock.sleep,
    )

    # Startup recovery marks running job failed and does NOT re-run it
    recovered = w.recover_running_jobs()
    assert len(recovered) == 1
    assert recovered[0]["id"] == "job_crashed"
    assert recovered[0]["state"] == "failed"
    assert recovered[0]["message_hi"] == "बीच में रुक गया, फिर से शुरू करें"

    # run_once runs only the queued job
    ran = w.run_once(backend)
    assert ran is not None
    assert ran["id"] == "job_ok"
    assert ran["state"] == "done"

    # Next run_once finds nothing else queued
    assert w.run_once(backend) is None

    updated_reel = reel_mod.load(reel_path)
    art_b = updated_reel["artefacts"]["draft_B"]
    assert art_b["path"] is not None
    assert art_b["path"].endswith("SHOT-02-D20261201.mp4")
    assert art_b["approved"] is None
    assert art_b["stale"] is False


@pytest.fixture()
def s4_server_env(tmp_path: Path):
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
            "base_url": f"http://127.0.0.1:{port}",
            "reel_path": reel_path,
            "state_dir": state_dir,
            "outputs_dir": outputs_dir,
            "tmp_path": tmp_path,
        }
    finally:
        srv.shutdown()
        srv.server_close()


def test_decision_and_final_endpoints(s4_server_env):
    base = s4_server_env["base_url"]
    reel_path = s4_server_env["reel_path"]

    # Approve draft_B with crop_later -> approved + needs_crop=True
    code, raw, _ = _req(
        base,
        "/api/decision",
        method="POST",
        body={"reel": "lost_child_v29", "artefact": "draft_B", "choice": "crop_later"},
    )
    assert code == 200
    assert json.loads(raw)["ok"] is True
    r = reel_mod.load(reel_path)
    assert r["artefacts"]["draft_B"]["approved"] is not None
    assert r["clips"][1]["needs_crop"] is True

    # Mark draft_C stale and verify /api/decision refuses approval with 409
    r["artefacts"]["draft_C"]["stale"] = True
    reel_mod.save(r, reel_path)
    code, raw, _ = _req(
        base,
        "/api/decision",
        method="POST",
        body={"reel": "lost_child_v29", "artefact": "draft_C", "choice": "good"},
    )
    assert code == 409
    assert json.loads(raw)["ok"] is False

    # /api/final refused when 2k artefacts are not all approved
    code, raw, _ = _req(
        base,
        "/api/final",
        method="POST",
        body={"reel": "lost_child_v29"},
    )
    assert code == 409
    assert json.loads(raw)["queued"] is False

    # Approve all 2k artefacts -> /api/final queues final job
    r = reel_mod.load(reel_path)
    for aid in ("2k_A", "2k_B", "2k_C"):
        r["artefacts"][aid]["stale"] = False
        r["artefacts"][aid]["approved"] = "2026-12-03"
    reel_mod.save(r, reel_path)

    code, raw, _ = _req(
        base,
        "/api/final",
        method="POST",
        body={"reel": "lost_child_v29"},
    )
    assert code == 200
    resp = json.loads(raw)
    assert resp["queued"] is True

    jobs = json.loads((s4_server_env["state_dir"] / "jobs.json").read_text(encoding="utf-8"))
    assert jobs[-1]["kind"] == "final"


def test_clip_range_and_outside_outputs_dir_refused(s4_server_env):
    base = s4_server_env["base_url"]
    reel_path = s4_server_env["reel_path"]
    out_dir = s4_server_env["outputs_dir"]

    # Create a fake mp4 inside outputs_dir
    inside_mp4 = out_dir / "lost_child_v29" / "draft" / "SHOT-01-D20261201" / "SHOT-01-D20261201.mp4"
    inside_mp4.parent.mkdir(parents=True, exist_ok=True)
    payload = b"0123456789abcdefghijklmnopqrstuvwxyz"
    inside_mp4.write_bytes(payload)

    # Create a file outside outputs_dir
    outside_mp4 = s4_server_env["tmp_path"] / "secret.mp4"
    outside_mp4.write_bytes(b"secret-bytes")

    r = reel_mod.load(reel_path)
    r["artefacts"]["draft_A"]["path"] = str(inside_mp4)
    r["artefacts"]["draft_B"]["path"] = str(outside_mp4)
    reel_mod.save(r, reel_path)

    # Range request returns 206 Partial Content
    code, raw, hdrs = _req(
        base,
        "/api/clip?reel=lost_child_v29&artefact=draft_A",
        headers={"Range": "bytes=0-15"},
    )
    assert code == 206
    assert raw == payload[:16]
    assert hdrs.get("Content-Range") == f"bytes 0-15/{len(payload)}"

    # Outside outputs_dir refused with 403
    code, _, _ = _req(base, "/api/clip?reel=lost_child_v29&artefact=draft_B")
    assert code == 403
