"""Strongest spectral peaks of a wav with note name + cents (12-TET, A440). Usage: py tools_cents.py <file> [max_s]
Reel 3 v17 tuning audit: a D-minor sample should show D/A/F peaks within +-10 c; median cents = Simpler Detune fix."""
import sys, numpy as np, soundfile as sf
NAMES = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
x, sr = sf.read(sys.argv[1], always_2d=True)
x = x.mean(1)[: int(sr * float(sys.argv[2] if len(sys.argv) > 2 else 12))]
n = 1 << 16
spec = np.zeros(n // 2 + 1)
for i in range(0, max(1, len(x) - n), n // 4):
    seg = x[i:i + n]
    if len(seg) < n: seg = np.pad(seg, (0, n - len(seg)))
    spec += np.abs(np.fft.rfft(seg * np.hanning(n)))
f = np.fft.rfftfreq(n, 1 / sr)
m = (f > 40) & (f < 2500)
idx = np.where(m)[0]
s = spec[idx]
pk = [i for i in range(1, len(s) - 1) if s[i] > s[i - 1] and s[i] > s[i + 1]]
pk = sorted(pk, key=lambda i: -s[i])[:10]
cents = []
for i in pk:
    fr = f[idx[i]]
    midi = 69 + 12 * np.log2(fr / 440)
    r = int(round(midi)); c = (midi - r) * 100
    cents.append(c)
    print(f"{fr:8.1f} Hz {NAMES[r % 12]}{r // 12 - 1:<2} {c:+5.0f} c  {20*np.log10(s[i]/s[pk[0]]):6.1f} dB")
print(f"MEDIAN {np.median(cents[:5]):+.0f} c (top 5)")
