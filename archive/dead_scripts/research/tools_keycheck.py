"""Rough pitch-class profile per wav (Reel 3 v15 key audit). Usage: python -I tools_keycheck.py <folder>"""
import sys, os, numpy as np
from scipy.io import wavfile
NAMES = ["C","C#","D","Eb","E","F","F#","G","Ab","A","Bb","B"]
d = sys.argv[1]
for f in sorted(os.listdir(d)):
    if not f.lower().endswith(".wav"): continue
    try:
        sr, x = wavfile.read(os.path.join(d, f))
    except Exception as e:
        print(f"{f}: read error {e}"); continue
    x = x.astype(np.float64)
    if x.ndim > 1: x = x.mean(1)
    x /= (np.abs(x).max() or 1)
    n, hop = 8192, 4096
    fr = np.fft.rfftfreq(n, 1/sr)
    m = (fr > 60) & (fr < 2000)
    pc = ((np.round(12*np.log2(fr[m]/440.0)) + 9) % 12).astype(int)
    chroma, win = np.zeros(12), np.hanning(n)
    for i in range(0, max(1, len(x)-n), hop):
        np.add.at(chroma, pc, np.abs(np.fft.rfft(x[i:i+n]*win))[m]**2)
    chroma /= chroma.max() or 1
    top = np.argsort(chroma)[::-1][:7]
    flag = [k for k, i in (("E",4),("Eb",3),("C",0),("C#",1)) if chroma[i] > 0.35]
    print(f"{f[:58]:58s} top: {' '.join(NAMES[t]+f'{chroma[t]:.2f}' for t in top)} | strong: {','.join(flag)}")
