"""Join separately generated ACE parts into one cue, beat-aligned to the picture grid.

usage: python -I assemble_parts.py <out.wav> <P1.wav> <P2.wav> <P3.wav> <P4.wav>
Grid: 130 BPM anchored at the drop 73.125 s. Act windows and drop-outs from
REEL3_MUSIC_SECTION_TABLE_2026-11-17.md. Each part's own beat phase is found from
its onset envelope; the cut point inside the part is chosen so its beats land on the grid.
"""
import subprocess
import sys

import numpy as np

SR = 48000
BPM = 130.0
BEAT = 60.0 / BPM
ANCHOR = 73.125
TOTAL = 121.667
ACTS = [(0.0, 29.292), (29.292, 73.125), (73.125, 109.083), (109.083, TOTAL)]
DROPOUTS = [7.583, 72.708, 104.583, 108.667]  # 0.417 s silences
DROP_LEN = 0.417
XFADE = BEAT  # crossfade at act joins without a silence (29.292)
LEAD_MIN = 2.0  # skip the first seconds of each part (model fade-in)
PART_LUFS = [-19.0, -16.0, -13.0, -18.0]  # energy arc per act


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def beat_phase(x):
    """Offset (s, in [0, BEAT)) of the strongest beat comb in the part."""
    hop = 480  # 10 ms
    mono = x.mean(axis=1)
    n = len(mono) // hop
    e = np.log1p(1e3 * (mono[: n * hop].reshape(n, hop) ** 2).sum(axis=1))
    flux = np.maximum(np.diff(e, prepend=e[0]), 0)
    fps = SR / hop
    best, best_phi = -1.0, 0.0
    for phi in np.arange(0, BEAT, 0.005):
        idx = np.round((phi + np.arange(0, n / fps - phi, BEAT)) * fps).astype(int)
        idx = idx[idx < n]
        s = flux[idx].mean()
        if s > best:
            best, best_phi = s, phi
    return best_phi


def source_start(phi, t0):
    """Smallest s >= LEAD_MIN with (s - phi) == (t0 - ANCHOR) mod BEAT, so source beats map onto grid beats."""
    target = (t0 - ANCHOR) % BEAT
    k = np.ceil((LEAD_MIN - phi - target) / BEAT)
    return phi + target + k * BEAT


def loudness_gain(x, lufs):
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-",
                          "-af", "ebur128", "-f", "null", "-"], input=x.tobytes(), capture_output=True).stderr.decode()
    i = [l for l in raw.splitlines() if l.strip().startswith("I:")][-1]
    return 10 ** ((lufs - float(i.split()[1])) / 20)


def main(out, parts):
    y = np.zeros((int(TOTAL * SR) + 1, 2), dtype=np.float32)
    report = []
    for n, (path, (t0, t1), lufs) in enumerate(zip(parts, ACTS, PART_LUFS)):
        x = load(path)
        phi = beat_phase(x)
        s = source_start(phi, t0)
        pre = XFADE if n > 0 else 0.0  # overlap into the previous act for the crossfade
        a = int(round((s - pre) * SR))
        length = int(round((t1 - t0 + pre + (XFADE if n < 3 else 0)) * SR))
        seg = x[max(a, 0): a + length]
        if len(seg) < length:
            raise SystemExit(f"{path}: too short ({len(x) / SR:.1f} s) for window {t0}-{t1}")
        seg = seg * loudness_gain(seg, lufs)
        f = int(XFADE * SR)
        if n > 0:
            seg[:f] *= np.linspace(0, 1, f)[:, None]
        if n < 3:
            seg[-f:] *= np.linspace(1, 0, f)[:, None]
        o = int(round((t0 - pre) * SR))
        y[o: o + len(seg)] += seg[: len(y) - o]
        report.append(f"{path.split('/')[-1]}: beat phase {phi:.3f} s, source start {s:.3f} s -> picture {t0:.3f} s")
    r = int(0.01 * SR)
    for d in DROPOUTS:
        a, b = int(d * SR), int((d + DROP_LEN) * SR)
        y[a - r: a] *= np.linspace(1, 0, r)[:, None]
        y[a: b] = 0
        y[b: b + r] *= np.linspace(0, 1, r)[:, None]
    peak = np.abs(y).max()
    if peak > 0.89:
        y *= 0.89 / peak
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-",
                    "-c:a", "pcm_s24le", out], input=y.tobytes(), check=True)
    print("\n".join(report))


def _check():
    for phi in (0.0, 0.1, 0.4):
        for t0, _ in ACTS:
            s = source_start(phi, t0)
            k = ((s - phi) - (t0 - ANCHOR)) / BEAT
            assert LEAD_MIN <= s < LEAD_MIN + BEAT and abs(k - round(k)) < 1e-6


if __name__ == "__main__":
    _check()
    main(sys.argv[1], sys.argv[2:6])
