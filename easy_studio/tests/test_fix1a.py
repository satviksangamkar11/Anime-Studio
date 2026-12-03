"""Fix Round 1 Part A tests: B1 versioned clip folders, B2 compute_step, B4 finally safety, B5 single instance."""
from __future__ import annotations

import importlib.machinery
import importlib.util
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
from easy_studio.tests.test_s2 import FakeBackend, FakeClock

LOST_CHILD_REEL = REPO_ROOT / "easy_studio" / "reels" / "lost_child_v29" / "reel.json"
DiskUsage = namedtuple("DiskUsage", ["total", "used", "free"])


def _copy_reel(tmp_path: Path) -> tuple[Path, Path]:
    reels_dir = tmp_path / "reels"
    data = reel_mod.load(LOST_CHILD_REEL)
    rpath = reels_dir / "lost_child_v29" / "reel.json"
    reel_mod.save(data, rpath)
    return reels_dir, rpath


def test_b1_prompt_version_in_output_folder_and_resume_mismatch(tmp_path: Path):
    reels_dir, reel_path = _copy_reel(tmp_path)
    out_dir = tmp_path / "outputs"
    state_dir = tmp_path / "state"

    # Version 0 uses no -P suffix
    p0_draft = render_reel.clip_output_path(out_dir, "lost_child_v29", "draft", 1, 20261201, 0)
    p0_2k = render_reel.clip_output_path(out_dir, "lost_child_v29", "finish", 1, 20261201, 0)
    assert p0_draft.parent.name == "SHOT-01-D20261201"
    assert p0_2k.parent.name == "SHOT-01"

    # Version 29 uses -P29
    p29_draft = render_reel.clip_output_path(out_dir, "lost_child_v29", "draft", 1, 20261201, 29)
    p29_draft.parent.mkdir(parents=True, exist_ok=True)
    p29_draft.write_bytes(b"old-v29-video")

    # Bump prompt_A to v30 -> v29 file must NOT cause resume skip in render() or money_box
    data = reel_mod.load(reel_path)
    reel_mod.bump(data, "prompt_A")
    assert data["artefacts"]["prompt_A"]["version"] == 30
    reel_mod.save(data, reel_path)

    clock = FakeClock()
    led = ledger_mod.Ledger(state_dir / "ledger.json")
    backend = FakeBackend({"A100": ["no_gpu"], "G4": ["ready", "done"]})
    res = render_reel.render(
        reel_path,
        "draft",
        ["A"],
        backend,
        ledger=led,
        root=tmp_path,
        outputs_dir=out_dir,
        builder=lambda *a: [],
        disk_usage_fn=lambda _: DiskUsage(10**12, 0, 10**12),
        now=clock.now,
        sleep=clock.sleep,
    )
    assert res["skipped"] == []
    assert res["rendered"] == ["A"]

    # Money box also counts clip A because v30 file does not exist
    srv = server.make_server(
        "127.0.0.1",
        0,
        reels_dir=reels_dir,
        state_dir=state_dir,
        log_path=tmp_path / "PROJECT_LOG.md",
        outputs_dir=out_dir,
        disk_usage_fn=lambda _: DiskUsage(10**12, 0, 10**12),
    )
    port = srv.server_address[1]
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    try:
        with urllib.request.urlopen(
            f"http://127.0.0.1:{port}/api/money_box?reel=lost_child_v29&stage=draft&clips=A",
            timeout=5,
        ) as resp:
            mb = json.loads(resp.read().decode("utf-8"))
        assert mb["allowed"] is True
        assert mb["rupees"] > 0
    finally:
        srv.shutdown()
        srv.server_close()


def test_b2_compute_step_ignores_previs_prompt_and_bump_stays_chhota(tmp_path: Path):
    data = reel_mod.load(LOST_CHILD_REEL)
    # previs_B and prompt_B are unapproved, yet script is approved -> step is chhota
    assert server.compute_step(data) == "chhota"

    # Approve all drafts -> step is bada
    for aid in ("draft_A", "draft_B", "draft_C"):
        data["artefacts"][aid]["approved"] = "2026-12-03"
        data["artefacts"][aid]["stale"] = False
    assert server.compute_step(data) == "bada"

    # Bump prompt_A -> draft_A goes stale, step returns to chhota (never before chhota)
    reel_mod.bump(data, "prompt_A")
    assert server.compute_step(data) == "chhota"

    # Approve all drafts and 2k -> step is final
    for aid in ("draft_A", "draft_B", "draft_C", "2k_A", "2k_B", "2k_C"):
        data["artefacts"][aid]["approved"] = "2026-12-03"
        data["artefacts"][aid]["stale"] = False
    assert server.compute_step(data) == "final"


def test_b4_render_finally_stops_sessions_settles_full_and_keeps_unstopped_busy(tmp_path: Path):
    reels_dir, reel_path = _copy_reel(tmp_path)
    state_dir = tmp_path / "state"
    led = ledger_mod.Ledger(state_dir / "ledger.json")
    cfg = ledger_mod.load_config()
    est = render_reel.estimate(cfg, 1, "draft")

    a100_sess = "lost-child-v29-A-draft"
    g4_sess = "lost-child-v29-A-draftg"

    class CrashingBackend(FakeBackend):
        def poll(self, handle: dict[str, Any]) -> str:
            raise RuntimeError("boom during poll")

    clock = FakeClock()
    backend = CrashingBackend(
        {},
        stubborn_sessions={a100_sess},
        initial_sessions=[a100_sess, g4_sess],
    )

    with pytest.raises(RuntimeError, match="boom during poll"):
        render_reel.render(
            reel_path,
            "draft",
            ["A"],
            backend,
            ledger=led,
            config=cfg,
            root=tmp_path,
            outputs_dir=tmp_path / "outputs",
            builder=lambda *a: [],
            disk_usage_fn=lambda _: DiskUsage(10**12, 0, 10**12),
            now=clock.now,
            sleep=clock.sleep,
        )

    # Both sessions were attempted to be stopped
    assert a100_sess in backend.stop_calls
    assert g4_sess in backend.stop_calls
    # Full reservation was settled (not 0)
    assert led.open_reservations() == []
    assert led.left_today(cfg["cap_rupees_per_day"]) == pytest.approx(
        cfg["cap_rupees_per_day"] - est["rupees"]
    )
    # Unstopped session kept in run_state -> StudioContext.is_busy() stays True
    saved = reel_mod.load(reel_path)
    assert saved["run_state"] is not None
    assert saved["run_state"]["unstopped"] == [a100_sess]

    ctx = server.StudioContext(
        reels_dir=reels_dir,
        state_dir=state_dir,
        log_path=tmp_path / "PROJECT_LOG.md",
        outputs_dir=tmp_path / "outputs",
    )
    assert ctx.is_busy() is True


def test_b5_single_instance_lock_and_no_reuse_address(tmp_path: Path):
    assert server.EasyStudioServer.allow_reuse_address is False

    pyw_path = REPO_ROOT / "easy_studio" / "start_easy_studio.pyw"
    loader = importlib.machinery.SourceFileLoader("start_easy_studio_mod", str(pyw_path))
    spec = importlib.util.spec_from_loader("start_easy_studio_mod", loader)
    assert spec is not None
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)

    lock_file = tmp_path / "app.lock"
    fh1 = mod.acquire_instance_lock(lock_file)
    assert fh1 is not None
    try:
        # Second acquisition while held must fail (return None)
        fh2 = mod.acquire_instance_lock(lock_file)
        assert fh2 is None
    finally:
        mod.release_instance_lock(fh1)

    # After release, lock can be acquired again
    fh3 = mod.acquire_instance_lock(lock_file)
    assert fh3 is not None
    mod.release_instance_lock(fh3)
