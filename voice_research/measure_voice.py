"""R6 voice measurement. Pure numpy/scipy/soundfile + ffmpeg ebur128. No librosa/parselmouth/pyloudnorm.

Reads clips\\<name>.wav (mono 24 kHz) and clip_list.tsv metadata.
Writes R6_measurements.json and R6_measurements.csv in voice_research\\.
Audio is never written anywhere else.
"""
import csv
import json
import os
import re
import statistics
import subprocess

import numpy as np
import soundfile as sf
from scipy.signal import find_peaks

ROOT = r"D:\aai work\anime_studio_merge\voice_research"
CLIPS = os.path.join(ROOT, "clips")
LIST = os.path.join(ROOT, "clip_list.tsv")
SR = 24000
HOP = 240          # 10 ms frame hop
W_PITCH = 960      # 40 ms YIN window
W_RMS = 480        # 20 ms RMS window
FMIN, FMAX = 70.0, 500.0
YIN_T = 0.25       # YIN threshold: voiced if CMND below this (0.15 gave ~3-30% voiced on YouTube-compressed speech; 0.25 chosen after diagnosis)
TMIN = int(SR / FMAX)
TMAX = int(SR / FMIN) + 1
NFFT = 1024

# Character -> voice type (assigned from character role; see report)
TYPE_OF = {
    "Naruto": None,  # resolved per clip below
    "Hiruzen": "elder sage",
    "Hagoromo": "elder sage",
    "Jiraiya": "elder sage",
    "Pain": "god/pain-type",
    "Madara": "god/pain-type",
    "Kurama": "monster-god Kurama",
    "Tsunade": "female authority",
    "Kushina": "female authority",
    "Konan": "female authority",
    "Narrator": "narrator",
}
NARUTO_TYPE = {"hi_naruto_1": "young hero calm", "en_naruto_1": "young hero calm",
               "hi_naruto_2": "young hero shouting"}


def load_list():
    rows = []
    with open(LIST, encoding="utf-8") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 6:
                continue
            rows.append({"name": p[0], "id": p[1], "channel": p[2], "title": p[3],
                         "character": p[5], "url": "https://www.youtube.com/watch?v=" + p[1]})
    return rows


def yin_and_frames(x):
    """Returns voiced mask (bool), f0 (Hz, nan if unvoiced), start-aligned frame matrix F."""
    L = W_PITCH + TMAX
    xp = np.concatenate([x, np.zeros(L + HOP)])
    n = 1 + len(x) // HOP
    idx = np.arange(L)[None, :] + HOP * np.arange(n)[:, None]
    F = xp[idx]
    a = F[:, :W_PITCH]
    nfft = 1 << int(np.ceil(np.log2(L + W_PITCH)))
    corr = np.fft.irfft(np.fft.rfft(F, nfft) * np.conj(np.fft.rfft(a, nfft)), nfft)[:, :TMAX + 1]
    E1 = np.sum(a * a, axis=1)
    cs = np.concatenate([np.zeros((n, 1)), np.cumsum(F * F, axis=1)], axis=1)
    tau = np.arange(TMAX + 1)
    E2 = cs[:, tau + W_PITCH] - cs[:, tau]
    d = E1[:, None] + E2 - 2 * corr
    d[:, 0] = 0
    cum = np.cumsum(d[:, 1:], axis=1)
    cmnd = np.ones_like(d)
    cmnd[:, 1:] = d[:, 1:] * np.arange(1, TMAX + 1)[None, :] / np.maximum(cum, 1e-12)
    voiced = np.zeros(n, dtype=bool)
    f0 = np.full(n, np.nan)
    for i in range(n):
        s = cmnd[i, TMIN:TMAX + 1]
        hit = np.where(s < YIN_T)[0]
        if hit.size == 0:
            continue
        k = hit[0]
        # slide to the local minimum of this dip
        while k + 1 < len(s) and s[k + 1] < s[k]:
            k += 1
        t = k + TMIN
        if 1 <= t < TMAX:
            y0, y1, y2 = cmnd[i, t - 1], cmnd[i, t], cmnd[i, t + 1]
            den = 2 * (y0 - 2 * y1 + y2)
            shift = (y0 - y2) / den if den != 0 else 0.0
            t_hat = t + shift
        else:
            t_hat = t
        voiced[i] = True
        f0[i] = SR / t_hat
    return voiced, f0, F


def stft_power(x, n):
    win = np.hanning(NFFT)
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(n)[:, None]
    xp = np.concatenate([x, np.zeros(NFFT + HOP)])
    S = np.abs(np.fft.rfft(xp[idx] * win, axis=1)) ** 2
    return S, np.fft.rfftfreq(NFFT, 1 / SR)


def ebur128(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-hide_banner", "-i", path,
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True)
    text = r.stderr.decode("utf-8", errors="replace")
    summ = text.split("Summary:")[-1]
    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", summ)
    lra = re.search(r"LRA:\s+([\d.]+)\s+LU", summ)
    return (float(i.group(1)) if i else None, float(lra.group(1)) if lra else None)


def measure(path):
    x, sr = sf.read(path, dtype="float64")
    if x.ndim > 1:
        x = x.mean(axis=1)
    assert sr == SR, f"expected {SR} Hz, got {sr}"
    duration = len(x) / SR

    voiced, f0, F = yin_and_frames(x)
    n = len(voiced)
    rms = np.sqrt(np.mean(F[:, :W_RMS] ** 2, axis=1)) + 1e-12
    rms_db = 20 * np.log10(rms)
    thr = np.percentile(rms_db, 95) - 40
    active = (rms_db > thr) & (rms_db > -60)
    voiced = voiced & active

    # F0 over voiced frames
    fv = f0[voiced]
    fv = fv[(fv >= FMIN) & (fv <= FMAX)]
    if fv.size >= 10:
        p10, p50, p90 = np.percentile(fv, [10, 50, 90])
        semis = 12 * np.log2(p90 / p10)
    else:
        p10 = p50 = p90 = semis = float("nan")

    # pauses
    silent = ~active
    pause_ratio = float(silent.mean())
    runs, i = [], 0
    while i < n:
        if silent[i]:
            j = i
            while j < n and silent[j]:
                j += 1
            if i > 0 and j < n and (j - i) >= 10:  # interior runs >= 100 ms
                runs.append((j - i) * HOP / SR)
            i = j
        else:
            i += 1
    pause_med = float(np.median(runs)) if runs else float("nan")

    # syllable nuclei: dB envelope peaks on voiced frames, per second of speech
    env = np.convolve(rms_db, np.ones(5) / 5, mode="same")
    peaks, _ = find_peaks(env, prominence=3, distance=10)
    speech_s = active.sum() * HOP / SR
    peaks_all = [p for p in find_peaks(env, prominence=3, distance=10)[0] if active[p]]
    syl_rate_all = len(peaks_all) / speech_s if speech_s > 0 else float("nan")  # fallback: no voicing gate
    peaks = [p for p in peaks if voiced[p]]
    syl_rate = len(peaks) / speech_s if speech_s > 0 else float("nan")

    # spectral measures on active frames
    S, freqs = stft_power(x, n)
    band = (freqs >= 50) & (freqs <= 8000)
    sel = voiced if voiced.sum() >= 10 else active
    Ssel = S[sel][:, band] + 1e-12
    fb = freqs[band]
    centroid = np.sum(fb[None, :] * Ssel, axis=1) / np.sum(Ssel, axis=1)
    cent_med = float(np.median(centroid))
    tb = (freqs >= 100) & (freqs <= 8000)
    X = np.stack([np.ones(tb.sum()), np.log2(freqs[tb])], axis=1)
    Y = 10 * np.log10(S[sel][:, tb] + 1e-12)
    slope = np.linalg.pinv(X) @ Y.T  # rows: intercept, dB per octave
    tilt_med = float(np.median(slope[1]))

    # energy dynamics over active frames
    ra = rms[active]
    dyn_lin = float(np.percentile(ra, 95) / np.median(ra)) if ra.size else float("nan")
    dyn_db = 20 * np.log10(dyn_lin) if dyn_lin == dyn_lin else float("nan")

    # contamination: loud non-voiced frames and flux in gaps between voiced segments
    logS = 10 * np.log10(S + 1e-12)
    flux = np.concatenate([[0], np.sum(np.maximum(0, np.diff(logS, axis=0)), axis=1)])
    gap = active & ~voiced
    gap_frac = float(gap.sum() / max(active.sum(), 1))
    voiced_frac = float(voiced.sum() / max(active.sum(), 1))
    flux_v = float(np.median(flux[voiced])) if voiced.sum() else float("nan")
    flux_g = float(np.median(flux[gap])) if gap.sum() else float("nan")
    flux_ratio = flux_g / flux_v if flux_v and flux_v == flux_v and flux_g == flux_g else float("nan")
    flags = []
    if voiced_frac < 0.35:
        flags.append(f"voiced fraction of speech frames only {voiced_frac:.2f} (pitch unreliable)")
    # gap-flux ratio is reported but NOT used as a flag: it was ~1.0 on every clip (not discriminative)

    lufs, lra = ebur128(path)
    return {
        "duration_s": round(duration, 1),
        "f0_median": round(p50, 1), "f0_p10": round(p10, 1), "f0_p90": round(p90, 1),
        "f0_semitone_range": round(semis, 1), "voiced_frames": int(voiced.sum()),
        "syll_per_s": round(syl_rate, 2), "syll_peaks": len(peaks), "speech_s": round(speech_s, 1),
        "syll_per_s_ungated": round(syl_rate_all, 2),
        "pause_ratio": round(pause_ratio, 3), "pause_median_s": round(pause_med, 2),
        "pause_count": len(runs), "lufs_i": lufs, "lra": lra,
        "centroid_hz": round(cent_med, 0), "tilt_db_oct": round(tilt_med, 2),
        "dyn_ratio_lin": round(dyn_lin, 2), "dyn_ratio_db": round(dyn_db, 1),
        "voiced_frac_of_speech": round(voiced_frac, 2), "gap_flux_ratio": round(flux_ratio, 2),
        "confidence": "LOW" if flags else "NORMAL",
        "flags": flags,
    }


def main():
    rows = load_list()
    results = {}
    for r in rows:
        path = os.path.join(CLIPS, r["name"] + ".wav")
        if not os.path.exists(path):
            results[r["name"]] = {"status": "NO_AUDIO", **r}
            continue
        m = measure(path)
        m.update(r)
        m["lang"] = "HI" if r["name"].startswith("hi_") else "EN"
        m["status"] = "OK"
        results[r["name"]] = m
    with open(os.path.join(ROOT, "R6_measurements.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    cols = ["name", "lang", "character", "status", "confidence", "f0_median", "f0_p10", "f0_p90",
            "f0_semitone_range", "syll_per_s", "pause_ratio", "pause_median_s", "lufs_i", "lra",
            "centroid_hz", "tilt_db_oct", "dyn_ratio_db", "dyn_ratio_lin", "duration_s", "url"]
    with open(os.path.join(ROOT, "R6_measurements.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for k, v in results.items():
            v["name"] = k
            w.writerow(v)
    for k, v in results.items():
        print(k, v.get("status"), v.get("f0_median"), v.get("syll_per_s"), v.get("lufs_i"),
              v.get("confidence"), v.get("flags", ""))


if __name__ == "__main__":
    main()
