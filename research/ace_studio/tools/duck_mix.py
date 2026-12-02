"""Duck music under voice (owner rules: 0.5 dB broadband duck, calm 1-4 kHz under speech) and mix.

usage: python duck_mix.py <music.wav> <voice.wav> <out_music_ducked.wav> <out_voice_music.wav>
Music is set to MUSIC_LUFS (about 5 dB under the voice), the 1-4 kHz band is dipped by DIP_DB
only while the voice speaks, the whole music bus is ducked by DUCK_DB while the voice speaks,
then voice + music is normalised to -14 LUFS, true peak -1 dBTP (ffmpeg loudnorm).
Prints the F3 check: music level under voice, and 1-4 kHz voice-over-music margin.
"""
import subprocess
import sys

import numpy as np
from scipy.signal import butter, sosfiltfilt

SR = 48000
MUSIC_LUFS = -24.0
DUCK_DB = 0.5
DIP_DB = 8.0
ATTACK, RELEASE = 0.03, 0.30
TOTAL = 121.667


def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)
    n = int(TOTAL * SR)
    return np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]


def lufs(x):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-af", "ebur128",
                          "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode()
    return float([l for l in err.splitlines() if l.strip().startswith("I:")][-1].split()[1])


def save(p, x, extra=()):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", *extra,
                    "-ar", str(SR), "-c:a", "pcm_s24le", p], input=x.astype(np.float32).tobytes(), check=True)


def voice_mask(v):
    """0..1 per sample: 1 while the voice speaks, smoothed with attack/release."""
    hop = 480
    m = v.mean(axis=1)
    n = len(m) // hop
    db = 10 * np.log10((m[: n * hop].reshape(n, hop) ** 2).mean(axis=1) + 1e-12)
    on = (db > db.max() - 40).astype(float)
    hold = int(0.15 * SR / hop)  # bridge short gaps between words
    on = np.convolve(on, np.ones(2 * hold + 1), "same") > 0
    g, out = 0.0, np.zeros(n)
    a, r = hop / (ATTACK * SR), hop / (RELEASE * SR)
    for i, t in enumerate(on):
        g += (t - g) * (a if t > g else r)
        out[i] = g
    return np.pad(np.repeat(out, hop), (0, len(m) - n * hop), mode="edge").reshape(-1, 1)


def band(x, lo, hi):
    return sosfiltfilt(butter(4, [lo, hi], btype="band", fs=SR, output="sos"), x, axis=0)


def main(music_p, voice_p, out_m, out_vm):
    mu, vo = load(music_p), load(voice_p)
    mu *= 10 ** ((MUSIC_LUFS - lufs(mu)) / 20)
    k = voice_mask(vo)
    mid = band(mu, 1000, 4000)
    mu = mu - mid * (1 - 10 ** (-DIP_DB / 20)) * k  # dip 1-4 kHz only under speech
    mu = mu * (1 - (1 - 10 ** (-DUCK_DB / 20)) * k)  # 0.5 dB duck under speech
    save(out_m, mu)
    vm = vo + mu
    vm *= 10 ** ((-14.0 - lufs(vm)) / 20)  # plain gain keeps the master's dynamics
    save(out_vm, vm, ["-af", "alimiter=limit=0.89:level=false:attack=1:release=50"])  # catches peaks above -1 dBFS only
    sp = k[:, 0] > 0.9
    rms = lambda x: 10 * np.log10((x[sp] ** 2).mean() + 1e-12)
    print(f"speech {sp.mean() * 100:.0f}% of time | voice-music under speech {rms(vo) - rms(mu):.1f} dB (gate 2-8) | "
          f"1-4 kHz voice-music {rms(band(vo, 1000, 4000)) - rms(band(mu, 1000, 4000)):.1f} dB (gate >= 8)")


if __name__ == "__main__":
    t = np.zeros((SR, 2)); t[SR // 4: SR // 2] = 0.5
    km = voice_mask(t)
    assert km[SR // 20, 0] < 0.05 and km[int(SR * 0.4), 0] > 0.9  # silent before speech, ducked during
    main(*sys.argv[1:5])
