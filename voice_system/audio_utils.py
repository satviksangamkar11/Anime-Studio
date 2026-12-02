#!/usr/bin/env python3
"""Shared ffmpeg helpers for the Reel 3 voice scripts. No network.

Silence rule (all Reel 3 voice tools): threshold = clip peak dB minus 40 dB; leading and trailing silence
are trimmed, interior pauses are kept. min_pause is passed by the caller (0.2 s measurement, 0.12 s split).
"""
from __future__ import annotations

import re
import subprocess

import numpy as np

SR = 24000


def _ff(args: list[str]) -> str:
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace").stderr


def duration(path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def peak_db(path) -> float:
    m = re.search(r"max_volume: (-?[\d.]+) dB", _ff(["ffmpeg", "-hide_banner", "-i", str(path),
                                                       "-af", "volumedetect", "-f", "null", "-"]))
    if not m:
        raise SystemExit(f"no audio found in {path}")
    return float(m.group(1))


def intervals_from_log(dur: float, log: str) -> list[tuple[float, float]]:
    intervals, pending = [], None
    for kind, t in re.findall(r"silence_(start|end): (-?[\d.]+)", log):
        if kind == "start":
            pending = float(t)
        elif pending is not None:
            intervals.append((pending, float(t)))
            pending = None
    if pending is not None:
        intervals.append((pending, dur))
    return intervals


def silences(path, min_pause: float) -> tuple[float, list[tuple[float, float]]]:
    dur = duration(path)
    pk = peak_db(path)
    log = _ff(["ffmpeg", "-hide_banner", "-i", str(path), "-af",
               f"silencedetect=noise={pk - 40.0:.2f}dB:d={min_pause}", "-f", "null", "-"])
    return dur, intervals_from_log(dur, log)


def speech_bounds(dur: float, intervals: list[tuple[float, float]]) -> tuple[float, float]:
    """(lead_end, trail_start): speech runs from lead_end to trail_start."""
    lead_end, trail_start = 0.0, dur
    for s, e in intervals:
        if s <= 0.01:
            lead_end = max(lead_end, e)
        if e >= dur - 0.01:
            trail_start = min(trail_start, s)
    return lead_end, trail_start


def decode(path, start: float, end: float) -> np.ndarray:
    """Mono float32 samples of [start, end] at SR, decoded by ffmpeg."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ss", f"{start:.4f}", "-to", f"{end:.4f}",
                          "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype="<f4").astype(np.float32).copy()


def cut(src, dst, start: float, end: float) -> None:
    """Write [start, end] of src to dst (mp3, 192 kbps). dst must be a new file."""
    subprocess.run(["ffmpeg", "-v", "error", "-n", "-i", str(src), "-ss", f"{start:.4f}", "-to", f"{end:.4f}",
                    "-c:a", "libmp3lame", "-b:a", "192k", str(dst)], check=True)
