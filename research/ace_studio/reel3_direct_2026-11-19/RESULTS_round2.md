# Reel 3 direct takes, round 2 (2026-11-19)
Prompts: PROMPTS_round2.md (harmony-first fix after owner: round 1 = drums + one note). Same host settings. Harmony measure: HARMONY.json (numpy chroma 100-2000 Hz; "change" = mean chroma distance between 2 s windows = how often the harmony moves).

| take | LUFS | LRA | tempo asked -> measured | key est. | sub<120 / low | harmony change (round 1 was 0.02-0.12) | sung words |
|---|---|---|---|---|---|---|---|
| R3Y_E1_s3130 orch mass-hero | -12.4 | 6.1 | 130 -> 127.8 | E minor | 65% / 25% | 0.252 | 0 (whisper hallucinated a title) |
| R3Y_E1_s4130 | -14.7 | 6.3 | 130 -> 130.2 | G major / E minor | 59% / 28% | 0.188 | 0 |
| R3Y_E2_s3160 melodic DnB | -12.2 | 4.5 | 160 -> 80 (x2) | C minor | 55% / 31% | 0.188 | 0 |
| R3Y_E2_s4160 | -11.5 | 4.4 | 160 -> 82 (x2) | Eb major / F minor | 32% / 49% | 0.137 | 0 |
| R3Y_E3_s3145 devotional epic | -11.7 | 7.2 | 145 -> 72.4 (x2) | G major | 42% / 39% | 0.194 | 0 ("Music" hallucinations) |
| R3Y_E3_s4145 | -12.5 | 6.9 | 145 -> 73.1 (x2) | G major | 63% / 24% | 0.209 | 0 |

Harmony now moves 2-3x more often than round 1. Owner has not listened. Files: *_MUSIC.mp3 (music only) and *_VOICE_MUSIC_EN.mp3 (raw music at -24 LUFS under the English voice, sum -14 LUFS).
