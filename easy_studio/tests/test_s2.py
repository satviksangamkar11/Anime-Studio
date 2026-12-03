"""Step S2 tests: GPU race, ledger caps/settlement, resume, disk preflight, recovery."""
from __future__ import annotations

import copy
import sys
from collections import namedtuple
from pathlib import Path
from typing import Any

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from easy_studio import ledger as ledger_mod, reel as reel_mod, render_reel

LOST_CHILD_REEL = REPO_ROOT / "easy_studio" / "reels" / "lost_child_v29" / "reel.json"
DiskUsage = namedtuple("DiskUsage", ["total", "used", "free"])


class FakeClock:
    def __init__(self, start: float = 1000.0) -> None:
        self.t = start

    def now(self) -> float:
        return self.t

    def sleep(self, dt: float) -> None:
        self.t += dt


class FakeBackend:
    """Scripted per-GPU ColabBackend for deterministic tests without Colab."""

    def __init__(
        self,
        scripts: dict[str, list[str]],
        *,
        stubborn_sessions: set[str] | None = None,
        initial_sessions: list[str] | None = None,
        on_start: Any = None,
    ) -> None:
        self.scripts = {k: list(v) for k, v in scripts.items()}
        self.stubborn_sessions = set(stubborn_sessions or ())
        self.active_sessions: set[str] = set(initial_sessions or ())
        self.stop_calls: list[str] = []
        self.start_calls: list[tuple[str, str]] = []
        self.on_start = on_start
        self._handle_seq = 0

    def start(self, batch: str, gpu: str, results_dir: Path) -> dict[str, Any]:
        self._handle_seq += 1
        sess = render_reel.session_name_for_batch(batch)
        self.start_calls.append((batch, gpu))
        if self.on_start is not None:
            self.on_start(batch, gpu)
        return {"id": self._handle_seq, "batch": batch, "gpu": gpu, "session": sess}

    def poll(self, handle: dict[str, Any]) -> str:
        gpu = handle["gpu"]
        seq = self.scripts.get(gpu, ["no_gpu"])
        status = seq.pop(0) if len(seq) > 1 else seq[0]
        if status in ("ready", "running"):
            self.active_sessions.add(handle["session"])
        elif status in ("done", "failed"):
            self.active_sessions.discard(handle["session"])
        return status

    def clips_home(self, handle: dict[str, Any]) -> list[str]:
        return ["SHOT-01"]

    def stop(self, session_name: str) -> None:
        self.stop_calls.append(session_name)
        if session_name not in self.stubborn_sessions:
            self.active_sessions.discard(session_name)

    def list_sessions(self) -> list[str]:
        return sorted(self.active_sessions)


def _copy_reel(tmp_path: Path) -> Path:
    data = reel_mod.load(LOST_CHILD_REEL)
    p = tmp_path / "reel.json"
    reel_mod.save(data, p)
    return p


def test_race_a100_first_only(tmp_path: Path):
    clock = FakeClock()
    backend = FakeBackend(
        {
            "A100": ["ready"] * 10 + ["done"],
            "G4": ["no_gpu"],
        }
    )
    res = render_reel.race(
        "lost_child_v29_A_draft",
        tmp_path,
        backend,
        now=clock.now,
        sleep=clock.sleep,
    )
    assert res.winner == "A100"
    assert res.status == "done"
    assert res.alert is False
    assert [g for g, _, _ in res.sessions_billed] == ["A100"]


def test_race_both_ready_g4_wins_and_stops_a100(tmp_path: Path):
    clock = FakeClock()
    backend = FakeBackend(
        {
            "A100": ["ready"] * 20 + ["done"],
            "G4": ["waiting_gpu"] * 12 + ["ready", "running", "done"],
        }
    )
    res = render_reel.race(
        "lost_child_v29_A_draft",
        tmp_path,
        backend,
        now=clock.now,
        sleep=clock.sleep,
    )
    assert res.winner == "G4"
    assert res.status == "done"
    assert res.alert is False
    a100_sess = "lost-child-v29-A-draft"
    assert a100_sess in backend.stop_calls
    assert a100_sess not in backend.list_sessions()


def test_race_stop_never_disappears_sets_alert(tmp_path: Path):
    clock = FakeClock()
    a100_sess = "lost-child-v29-A-draft"
    backend = FakeBackend(
        {
            "A100": ["ready"] * 15,
            "G4": ["waiting_gpu", "ready", "done"],
        },
        stubborn_sessions={a100_sess},
    )
    res = render_reel.race(
        "lost_child_v29_A_draft",
        tmp_path,
        backend,
        now=clock.now,
        sleep=clock.sleep,
    )
    assert res.winner == "G4"
    assert res.alert is True
    assert backend.stop_calls.count(a100_sess) == 3


def test_no_gpu_retries_cost_zero_and_billing_starts_at_handle_creation(tmp_path: Path):
    clock = FakeClock(start=1000.0)
    backend = FakeBackend(
        {
            "A100": ["no_gpu", "no_gpu", "no_gpu"],
            "G4": ["no_gpu", "no_gpu", "waiting_gpu", "ready", "done"],
        }
    )
    res = render_reel.race(
        "lost_child_v29_A_draft",
        tmp_path,
        backend,
        now=clock.now,
        sleep=clock.sleep,
        max_tries=3,
    )
    assert res.winner == "G4"
    assert res.status == "done"
    assert all(gpu == "G4" for gpu, _, _ in res.sessions_billed)
    assert len(res.sessions_billed) == 1
    _, t0, t1 = res.sessions_billed[0]
    assert t0 == pytest.approx(1010.0)
    assert t1 == pytest.approx(1040.0)
    assert t1 - t0 == pytest.approx(30.0)


@pytest.mark.parametrize(
    "stage,existing_shot_id",
    [
        ("draft", "SHOT-01-D20261201"),
        ("finish", "SHOT-01"),
    ],
)
def test_render_resume_skips_existing_clips(
    tmp_path: Path, stage: str, existing_shot_id: str
):
    reel_path = _copy_reel(tmp_path)
    out_dir = tmp_path / "flow_outputs"
    # prompt_A is at version 29 -> folder includes -P29
    shot1 = out_dir / "lost_child_v29" / stage / f"{existing_shot_id}-P29" / f"{existing_shot_id}.mp4"
    shot1.parent.mkdir(parents=True, exist_ok=True)
    shot1.write_bytes(b"fake-mp4-data")

    built_calls: list[tuple[list[str], str]] = []

    def fake_builder(
        reel_d: dict[str, Any], root: Path, stg: str, cids: list[str], base_batch: str
    ):
        built_calls.append((list(cids), base_batch))
        return []

    clock = FakeClock()
    led = ledger_mod.Ledger(tmp_path / "ledger.json")
    backend = FakeBackend({"A100": ["no_gpu"], "G4": ["ready", "done"]})

    res = render_reel.render(
        reel_path,
        stage,
        ["A", "B"],
        backend,
        ledger=led,
        root=tmp_path,
        outputs_dir=out_dir,
        builder=fake_builder,
        disk_usage_fn=lambda _: DiskUsage(10**12, 0, 10**12),
        now=clock.now,
        sleep=clock.sleep,
    )
    assert res["skipped"] == ["A"]
    assert res["rendered"] == ["B"]
    assert built_calls == [(["B"], f"lost_child_v29_B_{stage}")]


def test_render_failing_builder_leaves_no_reservation_or_run_state(tmp_path: Path):
    reel_path = _copy_reel(tmp_path)
    led = ledger_mod.Ledger(tmp_path / "ledger.json")
    backend = FakeBackend({"A100": ["ready", "done"], "G4": ["no_gpu"]})

    def broken_builder(*args: Any) -> list[dict[str, Any]]:
        raise RuntimeError("missing picture")

    with pytest.raises(RuntimeError, match="missing picture"):
        render_reel.render(
            reel_path,
            "draft",
            ["A"],
            backend,
            ledger=led,
            root=tmp_path,
            outputs_dir=tmp_path / "flow_outputs",
            builder=broken_builder,
            disk_usage_fn=lambda _: DiskUsage(10**12, 0, 10**12),
        )

    assert led.open_reservations() == []
    assert reel_mod.load(reel_path)["run_state"] is None
    assert backend.start_calls == []


def test_render_disk_preflight_refuses(tmp_path: Path):
    reel_path = _copy_reel(tmp_path)
    led = ledger_mod.Ledger(tmp_path / "ledger.json")
    backend = FakeBackend({"A100": ["ready", "done"], "G4": ["no_gpu"]})

    with pytest.raises(render_reel.DiskSpaceError, match="डिस्क"):
        render_reel.render(
            reel_path,
            "draft",
            ["A"],
            backend,
            ledger=led,
            root=tmp_path,
            outputs_dir=tmp_path / "flow_outputs",
            builder=lambda *a: [],
            disk_usage_fn=lambda _: DiskUsage(10**9, 9 * 10**8, 100 * 1024 * 1024),
        )
    assert backend.start_calls == []
    assert led.open_reservations() == []


def test_ledger_caps_and_settle(tmp_path: Path):
    day = ["2026-12-03"]
    led = ledger_mod.Ledger(tmp_path / "ledger.json", today_fn=lambda: day[0])
    caps = {"cap_rupees_per_day": 1500, "cap_rupees_per_reel": 2000}

    led.reserve("op1", "reel_x", 1000.0, caps=caps)
    assert led.left_today(1500) == 500.0

    with pytest.raises(ledger_mod.CapError, match="आज"):
        led.reserve("op2", "reel_y", 600.0, caps=caps)

    settled = led.settle("op1", actual_units=20.0, rate=10.0)
    assert settled["rupees"] == 200.0
    assert led.open_reservations() == []
    assert led.left_today(1500) == 1300.0

    led.reserve("op3", "reel_x", 1200.0, caps=caps)
    led.settle("op3", actual_units=120.0, rate=10.0)
    day[0] = "2026-12-04"
    with pytest.raises(ledger_mod.CapError, match="रील"):
        led.reserve("op4", "reel_x", 700.0, caps=caps)


def test_recover_stops_orphan_and_reconciles_at_full_reserved_amount(tmp_path: Path):
    reel_path = _copy_reel(tmp_path)
    data = reel_mod.load(reel_path)
    orphan_sess = "lost-child-v29-A-draft"
    data["run_state"] = {
        "op": "op_orphan",
        "sessions": [{"gpu": "A100", "id": orphan_sess}],
        "started": "2026-12-03T00:00:00+00:00",
    }
    reel_mod.save(data, reel_path)

    led = ledger_mod.Ledger(tmp_path / "ledger.json")
    led.reserve("op_orphan", "lost_child_v29", 500.0)
    backend = FakeBackend({}, initial_sessions=[orphan_sess])
    clock = FakeClock()

    report = render_reel.recover([reel_path], backend, led, sleep=clock.sleep)
    assert orphan_sess in backend.stop_calls
    assert orphan_sess not in backend.list_sessions()
    assert led.open_reservations() == []
    assert led.left_today(1500) == 1000.0
    assert reel_mod.load(reel_path)["run_state"] is None
    assert any("Stopped orphan session" in line for line in report)
    assert any("Reconciled open reservation" in line for line in report)


def test_render_writes_and_clears_run_state(tmp_path: Path):
    reel_path = _copy_reel(tmp_path)
    seen_run_states: list[Any] = []

    def check_state_on_start(batch: str, gpu: str) -> None:
        seen_run_states.append(copy.deepcopy(reel_mod.load(reel_path)["run_state"]))

    clock = FakeClock()
    led = ledger_mod.Ledger(tmp_path / "ledger.json")
    backend = FakeBackend(
        {"A100": ["no_gpu"], "G4": ["ready", "done"]},
        on_start=check_state_on_start,
    )

    render_reel.render(
        reel_path,
        "draft",
        ["A"],
        backend,
        ledger=led,
        root=tmp_path,
        outputs_dir=tmp_path / "flow_outputs",
        builder=lambda *a: [],
        disk_usage_fn=lambda _: DiskUsage(10**12, 0, 10**12),
        now=clock.now,
        sleep=clock.sleep,
    )

    assert len(seen_run_states) >= 1
    assert seen_run_states[0] is not None
    assert "op" in seen_run_states[0]
    assert len(seen_run_states[0]["sessions"]) == 2
    assert reel_mod.load(reel_path)["run_state"] is None
