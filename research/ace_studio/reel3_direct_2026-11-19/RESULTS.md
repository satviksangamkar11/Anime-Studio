# Reel 3 direct-method takes, round 1 (2026-11-19)

Prompts: PROMPTS.md. Host: api.acemusic.ai, model acemusic/acestep-v1.5-turbo (only model listed, pricing 0), completion mode, thinking on, use_cot_caption on, all four fields set, WAV 48 kHz 16-bit 122.000 s. Batch 2 is ignored in completion mode (1 file per call), so 4 calls with seeds as named. No billing text.
Measured with bgm_prompt_catalog/tools/analyze.py (dsp + whisper relaxed, faster-whisper small). Raw numbers: MEASURE.json.

| take | LUFS | LRA | tempo asked -> measured | key asked -> est. | sub<120 / low 120-500 | sung words | arc (2 s RMS) |
|---|---|---|---|---|---|---|---|
| R3X_DA_s1167 | -17.1 | 8.0 | 167 -> 42 (x4 = 168) | F major -> C/F major | 72% / 13% | 0 | quiet intro 0-14 s, steady -19 dB, BIG lift at ~74 s (picture drop 73.125 s), full to 120 s |
| R3X_DA_s2167 | -14.1 | 6.5 | 167 -> 42.5 (x4 = 170) | F major -> F minor/major | 78% / 12% | 0 | loud from 20 s, flat wall, ends ~116 s |
| R3X_DB_s1137 | -17.2 | 5.9 | 137 -> 136.2 | G minor -> G minor | 32% / 43% | 0 | slow rise to 34 s, steady -16/-17 dB, flat |
| R3X_DB_s2137 | -16.7 | 10.0 | 137 -> 136.3 | G minor -> G minor | 43% / 40% | 0 | most dynamic: dips 2-6 s and 10-14 s, lifts 56-80 s, dip ~86 s |

Notes
- DA is very sub-heavy (72-78% below 120 Hz): needs a high-pass/low-shelf under the voice. DB low end is balanced.
- DA_s1167's main lift lands about 1 s after the picture drop: closest to the timeline of all takes so far.
- Owner has not listened. Suggested order: DA_s1167, DB_s2137, DB_s1137, DA_s2167.
- *_preview.mp3 = 320 kbps copies for phone listening; WAVs are the masters.
