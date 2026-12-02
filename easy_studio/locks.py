"""Shared process-wide state lock for jobs.json, proposals.json, and reel.json."""
from __future__ import annotations

import threading

STATE_LOCK = threading.RLock()
