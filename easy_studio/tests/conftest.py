"""Pytest configuration for Easy Studio tests."""
from __future__ import annotations


def pytest_configure(config) -> None:
    config.addinivalue_line(
        "markers",
        "live: live Claude CLI isolation test (skipped unless EASY_LIVE=1)",
    )
