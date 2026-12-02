"""O2 login watch: check Claude, Colab, Gemini, ChatGPT login status and open login flows."""
from __future__ import annotations

import json
import subprocess
import sys
import time
import webbrowser
from pathlib import Path
from typing import Any, Callable

ACCOUNTS: dict[str, dict[str, str]] = {
    "claude": {"label_hi": "Claude Code", "url": ""},
    "colab": {"label_hi": "Colab", "url": "https://colab.research.google.com"},
    "gemini": {"label_hi": "Gemini", "url": "https://gemini.google.com"},
    "chatgpt": {"label_hi": "ChatGPT", "url": "https://chatgpt.com"},
}

CHROME_CACHE_TTL_S = 600.0
_CHROME_CACHE: dict[str, tuple[float, bool]] = {}


def clear_cache() -> None:
    _CHROME_CACHE.clear()


def _default_run(cmd: list[str], timeout: float = 15.0) -> tuple[int, str]:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False)
        return proc.returncode, (proc.stdout or "") + "\n" + (proc.stderr or "")
    except Exception as exc:
        return 1, str(exc)


def check_claude(run_fn: Callable[[list[str]], tuple[int, str]] = _default_run) -> bool:
    rc, out = run_fn(["claude", "auth", "status"])
    low = out.lower()
    if rc != 0:
        return False
    if "not logged in" in low or "logged out" in low or "unauthenticated" in low:
        return False
    return True


def check_colab(run_fn: Callable[[list[str]], tuple[int, str]] = _default_run) -> bool:
    rc, out = run_fn(["colab", "usage"])
    low = out.lower()
    if rc != 0 or "not signed in" in low or "login" in low and "expired" in low:
        return False
    return True


def check_browser_site(
    account: str,
    *,
    run_fn: Callable[[list[str]], tuple[int, str]] = _default_run,
    now_fn: Callable[[], float] = time.time,
    force: bool = False,
) -> bool:
    if account not in ("gemini", "chatgpt"):
        raise ValueError(f"Unsupported browser account: {account!r}")
    now = now_fn()
    if not force and account in _CHROME_CACHE:
        ts, cached = _CHROME_CACHE[account]
        if (now - ts) < CHROME_CACHE_TTL_S:
            return cached

    url = ACCOUNTS[account]["url"]
    prompt = (
        f"Open {url} in Chrome and check if the user is signed in. "
        'Return JSON {"logged_in": true} or {"logged_in": false}.'
    )
    rc, out = run_fn(
        [
            "claude",
            "-p",
            prompt,
            "--chrome",
            "--permission-mode",
            "dontAsk",
            "--no-session-persistence",
            "--output-format",
            "json",
        ]
    )
    logged_in = False
    if rc == 0:
        try:
            data = json.loads(out)
            inner = data.get("structured_output") or data.get("result") or data
            if isinstance(inner, str):
                inner = json.loads(inner)
            logged_in = bool(inner.get("logged_in"))
        except Exception:
            logged_in = '"logged_in": true' in out.lower()
    _CHROME_CACHE[account] = (now, logged_in)
    return logged_in


def check_account(
    account: str,
    *,
    run_fn: Callable[[list[str]], tuple[int, str]] = _default_run,
    now_fn: Callable[[], float] = time.time,
    force: bool = False,
) -> bool:
    if account not in ACCOUNTS:
        raise ValueError(f"Unknown account: {account!r}")
    if account == "claude":
        return check_claude(run_fn)
    if account == "colab":
        return check_colab(run_fn)
    return check_browser_site(account, run_fn=run_fn, now_fn=now_fn, force=force)


def required_accounts_for_job(kind: str) -> list[str]:
    if kind == "render":
        return ["colab"]
    if kind in ("story", "prompts", "fix_prompt", "fix_pictures", "crop_propose"):
        return ["claude"]
    if kind == "review":
        return ["claude", "gemini", "chatgpt"]
    return []


def check_for_job(
    kind: str,
    *,
    run_fn: Callable[[list[str]], tuple[int, str]] = _default_run,
    now_fn: Callable[[], float] = time.time,
    force: bool = False,
) -> list[str]:
    """Return list of required accounts that are currently logged out."""
    missing: list[str] = []
    for acc in required_accounts_for_job(kind):
        if not check_account(acc, run_fn=run_fn, now_fn=now_fn, force=force):
            missing.append(acc)
    return missing


def check_all(
    *,
    run_fn: Callable[[list[str]], tuple[int, str]] = _default_run,
    now_fn: Callable[[], float] = time.time,
    force: bool = False,
    include_browser: bool = False,
) -> dict[str, dict[str, Any]]:
    keys = ["claude", "colab", "gemini", "chatgpt"] if include_browser else ["claude", "colab"]
    out: dict[str, dict[str, Any]] = {}
    for acc in keys:
        ok = check_account(acc, run_fn=run_fn, now_fn=now_fn, force=force)
        out[acc] = {
            "account": acc,
            "label_hi": ACCOUNTS[acc]["label_hi"],
            "logged_in": ok,
        }
    return out


def open_login(account: str) -> bool:
    """Open the login page or visible Claude login console. Never types/stores passwords."""
    if account not in ACCOUNTS:
        raise ValueError(f"Unknown account: {account!r}")
    if account == "claude":
        flags = getattr(subprocess, "CREATE_NEW_CONSOLE", 0)
        subprocess.Popen(["claude", "auth", "login"], creationflags=flags)
        return True
    url = ACCOUNTS[account]["url"]
    return bool(webbrowser.open(url))
