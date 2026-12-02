"""Spend ledger (E8): atomic reservations, daily/reel caps, settlement, and recovery."""
from __future__ import annotations

import datetime
import json
import os
import tempfile
from pathlib import Path
from typing import Any, Callable

CONFIG_PATH = Path(__file__).resolve().parent / "config.json"
DEFAULT_LEDGER_PATH = Path(__file__).resolve().parent / "state" / "ledger.json"


class CapError(RuntimeError):
    """Raised when a reservation would exceed the daily or per-reel rupee cap."""


def load_config(path: str | Path = CONFIG_PATH) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _atomic_write_json(data: dict[str, Any], path: Path) -> Path:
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
    return path


class Ledger:
    """Single-file atomic spend ledger backed by easy_studio/state/ledger.json."""

    def __init__(
        self,
        path: str | Path = DEFAULT_LEDGER_PATH,
        today_fn: Callable[[], str] | None = None,
    ) -> None:
        self.path = Path(path)
        self._today_fn = today_fn or (lambda: datetime.date.today().isoformat())

    def _load(self) -> dict[str, Any]:
        if not self.path.is_file():
            return {"reservations": {}, "actual": []}
        data = json.loads(self.path.read_text(encoding="utf-8"))
        data.setdefault("reservations", {})
        data.setdefault("actual", [])
        return data

    def _save(self, data: dict[str, Any]) -> None:
        _atomic_write_json(data, self.path)

    def _today_total(self, data: dict[str, Any], today: str) -> float:
        actual = sum(
            float(row["rupees"]) for row in data["actual"] if row.get("date") == today
        )
        reserved = sum(
            float(res["rupees"])
            for res in data["reservations"].values()
            if res.get("date") == today
        )
        return actual + reserved

    def _reel_total(self, data: dict[str, Any], reel: str) -> float:
        actual = sum(
            float(row["rupees"]) for row in data["actual"] if row.get("reel") == reel
        )
        reserved = sum(
            float(res["rupees"])
            for res in data["reservations"].values()
            if res.get("reel") == reel
        )
        return actual + reserved

    def cap_problem(
        self,
        reel: str,
        rupees: float,
        caps: dict[str, Any] | None = None,
    ) -> str | None:
        """Return a plain Hindi cap-limit reason if reserving rupees would break a cap, else None."""
        cfg_caps = caps if caps is not None else load_config()
        cap_day = float(cfg_caps["cap_rupees_per_day"])
        cap_reel = float(cfg_caps["cap_rupees_per_reel"])

        data = self._load()
        today = self._today_fn()

        if self._today_total(data, today) + rupees > cap_day:
            return "आज की खर्च सीमा पूरी हो गई है। आज इससे ज़्यादा खर्च नहीं किया जा सकता।"

        if self._reel_total(data, reel) + rupees > cap_reel:
            return "इस रील की खर्च सीमा पूरी हो गई है। इस रील पर और खर्च नहीं किया जा सकता।"

        return None

    def reserve(
        self,
        op_id: str,
        reel: str,
        rupees: float,
        caps: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Reserve worst-case spend before a run; refuse if daily or reel cap would break."""
        msg = self.cap_problem(reel, rupees, caps=caps)
        if msg is not None:
            raise CapError(msg)

        data = self._load()
        today = self._today_fn()
        entry = {
            "op_id": op_id,
            "reel": reel,
            "rupees": round(float(rupees), 2),
            "date": today,
        }
        data["reservations"][op_id] = entry
        self._save(data)
        return entry

    def settle(self, op_id: str, actual_units: float, rate: float) -> dict[str, Any]:
        """Replace an open reservation with actual spend (including failed runs).

        rate = rupees per unit."""
        data = self._load()
        res = data["reservations"].pop(op_id, None)
        today = res["date"] if res is not None else self._today_fn()
        reel = res["reel"] if res is not None else "unknown"
        rupees = round(float(actual_units) * float(rate), 2)

        record = {
            "op_id": op_id,
            "reel": reel,
            "units": round(float(actual_units), 6),
            "rate": float(rate),
            "rupees": rupees,
            "date": today,
        }
        data["actual"].append(record)
        self._save(data)
        return record

    def open_reservations(self) -> list[dict[str, Any]]:
        """Return all currently open (unsettled) reservations."""
        data = self._load()
        return list(data["reservations"].values())

    def left_today(self, cap_rupees_per_day: float | None = None) -> float:
        """Return remaining rupees allowed today."""
        cap = (
            float(cap_rupees_per_day)
            if cap_rupees_per_day is not None
            else float(load_config()["cap_rupees_per_day"])
        )
        data = self._load()
        today = self._today_fn()
        return max(0.0, round(cap - self._today_total(data, today), 2))

    def reconcile_open(
        self,
        settle_fn: Callable[[dict[str, Any]], tuple[float, float] | None],
    ) -> list[dict[str, Any]]:
        """Reconcile all open reservations at startup using settle_fn(reservation)."""
        settled: list[dict[str, Any]] = []
        for res in self.open_reservations():
            outcome = settle_fn(res)
            if outcome is not None:
                actual_units, rate = outcome
                settled.append(self.settle(res["op_id"], actual_units, rate))
        return settled
