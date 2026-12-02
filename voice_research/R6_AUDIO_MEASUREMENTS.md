# R6 Voice measurements: Naruto / Naruto Shippuden dubs (Hindi and English)

Private analysis only. Audio clips stay in `voice_research\clips\` and are not shared, uploaded or committed.
Raw numbers: `R6_measurements.json` and `R6_measurements.csv` in this folder. Script: `measure_voice.py`.

## Read this first: reliability

- The pitch tracker is weak on this material. YIN threshold 0.25, 40 ms window, 70-500 Hz range. Only 8 of 29 clips reach the voiced-fraction bar of 0.35 (see `confidence`). On the rest, median F0 is a rough value, and p10-p90 spans of 15-30 semitones are a sign of octave errors and music/SFX contamination.
- Pause measurements are unreliable. The silence threshold (p95 dB minus 40 dB) is too low on clips with a music bed, so pause ratios are near 0 and most clips have no interior pause of 100 ms or more.
- Syllable rates are heavily undercounted on LOW clips because the main proxy counts only voiced peaks. The ungated column (energy peaks on all speech frames) is the more stable one, but it is still a proxy, not a syllable count.
- Loudness (LUFS, LRA) comes from ffmpeg ebur128 and is reliable as a measured value. It is per clip, so it reflects the uploader's mix, not the voice actor.
- Clips are 29 downloaded sections of 40-60 s, not stems. Music and SFX are present in most of them.
- I did not listen to the clips. Contamination flags are automated only.

## Clip inventory (29 measured: HI 19, EN 10)

Clip ids map to `clips\<id>.wav`. URLs and titles are in `clip_list.tsv`.

| Clip id | Character | Source title | Channel | URL |
|---|---|---|---|---|
| hi_naruto_1 | Naruto | Naruto Talked to Nagato (Naruto in Hindi dubbed) | ANIMO INDIA | https://www.youtube.com/watch?v=QbDIluul9JA |
| hi_naruto_2 | Naruto | Naruto vs Nine-Tails full fight, Hindi (fight; shouting intent by title) | Animation UG | https://www.youtube.com/watch?v=ytxyeTjHEVw |
| hi_sasuke_1 | Sasuke | SASUKE VS DANZO FULL FIGHT, Hindi EP 208-211 | NA | https://www.youtube.com/watch?v=xvRevo4heqw |
| hi_kakashi_1 | Kakashi | Kakashi Epic Dialogue in Hindi (Sony Yay) | Hidden Senpai | https://www.youtube.com/watch?v=8CbsS851s6o |
| hi_kakashi_2 | Kakashi | Kakashi vs Pain Hindi Dubbed (fight) | KANISHK_FX | https://www.youtube.com/watch?v=WFlQVsFZXjI |
| hi_jiraiya_1 | Jiraiya | Jiraiya Broke Naruto's Seal (Hindi) | Levinstone | https://www.youtube.com/watch?v=lgcfTdILxQ4 |
| hi_hiruzen_1 | Hiruzen | Orochimaru vs Hiruzen full battle in Hindi (fight) | sum maulik | https://www.youtube.com/watch?v=736ZXqgHITE |
| hi_hagoromo_1 | Hagoromo | Naruto and Hagoromo 1st convo in Hindi | Anime Fan Squad | https://www.youtube.com/watch?v=kAMAjLfEYk0 |
| hi_kurama_1 | Kurama | Nine Tails Fox Hindi voice reveal | Naruto Boy | https://www.youtube.com/watch?v=Q0WiG72RzOc |
| hi_pain_1 | Pain | Itachi Joins Akatsuki Scene, Hindi Dubbed (Pain Hindi Dub) | Kosmo Playz | https://www.youtube.com/watch?v=VfmIcv9RZHI |
| hi_pain_2 | Pain | pain voice hindi dubbed (short) | PAIN | https://www.youtube.com/watch?v=E5GyPCFdJIo |
| hi_madara_1 | Madara | Madara Uchiha (Wake Up to Reality) Hindi Dubbed | See & Feel | https://www.youtube.com/watch?v=-tgdRVfH0BY |
| hi_madara_2 | Madara | Madara vs 80000 Shinobi full fight in Hindi (fight) | SK ANIME HINDI | https://www.youtube.com/watch?v=zFAoFEHB2Gw |
| hi_tsunade_1 | Tsunade | Tsunade Hindi Voice (Sony Yay) | Ani Clover | https://www.youtube.com/watch?v=omi2cMj67Nc |
| hi_kushina_1 | Kushina | minato and kushina love story in Hindi (REPLACEMENT: original video unavailable; Minato may dominate) | Go Naruto | https://www.youtube.com/watch?v=mXa5BXTXChI |
| hi_konan_1 | Konan | Konan Hindi Voice Reveal in Naruto Shippuden | ZYNX FF | https://www.youtube.com/watch?v=shWoB9dGE5c |
| hi_itachi_1 | Itachi | Itachi speech in Hindi dub | MIKEY VERSE (Official) | https://www.youtube.com/watch?v=fQZUWR8ehQU |
| hi_narrator_1 | Narrator (recap-style) | He Awakens the Power of Nine Tailed Monster, explained in Hindi | Animity | https://www.youtube.com/watch?v=PHE0FGJEvKw |
| hi_narrator_2 | Narrator (intro-style) | Naruto Shippuden Hindi Dub is HERE | Daddy Vyuk | https://www.youtube.com/watch?v=FPaMxgh66oA |
| en_naruto_1 | Naruto | Naruto Introduces Himself | Naruto World | https://www.youtube.com/watch?v=HafASrKaCYA |
| en_jiraiya_1 | Jiraiya | Jiraya Death Scene Speech HD | AnotherVerse | https://www.youtube.com/watch?v=hWZeRoRexBQ |
| en_hiruzen_1 | Hiruzen | True STRENGTH of a Shinobi! Hiruzen's Final Words | Nindo Art | https://www.youtube.com/watch?v=mpKy6QAM4TM |
| en_hagoromo_1 | Hagoromo | Naruto and Sasuke meet sage of six paths Hagoromo (English Dub) | Anime By Deea | https://www.youtube.com/watch?v=DJzwUI0Dba8 |
| en_tsunade_1 | Tsunade | Lady Tsunade Talks to Pain English Dubbed | Future Walker | https://www.youtube.com/watch?v=cstkDZerI5c |
| en_pain_1 | Pain | Pain's Cycle of Hatred (English Dub) | Peliconious | https://www.youtube.com/watch?v=18foq__Yut0 |
| en_madara_1 | Madara | Madara's Speech to the Five Kage English Dubbed | Casey O'Connor | https://www.youtube.com/watch?v=7Het_3hAVg0 |
| en_kushina_1 | Kushina | Naruto meets his mother Kushina for the first time (English Dub) | Risca Faca TV | https://www.youtube.com/watch?v=kfLbsRY0z1w |
| en_kurama_1 | Kurama | Kurama talks through Naruto (English Dub) | HardcoreWeeaboo | https://www.youtube.com/watch?v=je7Oqkm0esM |
| en_konan_1 | Konan | Konan vs Tobi (English Dub, fight) | Anime Kombats | https://www.youtube.com/watch?v=6TbZsShiK40 |

NOT FOUND: English narrator / recap voice (no clean candidate in search). Hindi narrator found (2 clips).
Clip-level note: the Hindi clip list has no Kushina and Naruto shouting that is clean. Both are replacements or fight scenes, see confidence.

## Per-clip measurements

F0 in Hz. Semitone range = 12 log2(p90/p10). Syllables/s: `gated` = voiced peaks per second of speech; `ungated` = energy peaks per second of speech. LUFS is integrated loudness. LRA is loudness range. Centroid in Hz. Tilt in dB per octave (100-8000 Hz). Dynamics = 20 log10(p95 RMS / median RMS) over speech frames.

| Lang | Character | Clip id | Median F0 | p10-p90 | Semitone range | Syll/s gated | Syll/s ungated | Pause ratio | Median pause s | LUFS | LRA | Centroid | Tilt | Dynamics dB | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HI | Naruto | hi_naruto_1 | 152 | 89-361 | 24.3 | 0.63 | 2.70 | 0.000 | n/a | -21.6 | 2.0 | 550 | -6.0 | 4.9 | LOW |
| HI | Naruto | hi_naruto_2 | 174 | 113-269 | 15.1 | 1.05 | 2.64 | 0.001 | n/a | -26.2 | 2.1 | 535 | -6.3 | 8.0 | LOW |
| HI | Sasuke | hi_sasuke_1 | 120 | 94-157 | 8.8 | 0.62 | 2.65 | 0.001 | n/a | -21.2 | 2.2 | 298 | -6.8 | 4.3 | LOW |
| HI | Kakashi | hi_kakashi_1 | 154 | 115-328 | 18.2 | 1.77 | 3.16 | 0.003 | n/a | -14.3 | 5.2 | 361 | -8.1 | 12.8 | LOW |
| HI | Kakashi | hi_kakashi_2 | 117 | 98-293 | 18.9 | 0.22 | 2.55 | 0.001 | n/a | -8.8 | 2.6 | 590 | -6.3 | 3.9 | LOW |
| HI | Jiraiya | hi_jiraiya_1 | 119 | 89-231 | 16.6 | 1.39 | 3.27 | 0.005 | 0.20 | -17.2 | 5.8 | 369 | -7.5 | 9.7 | LOW |
| HI | Hiruzen | hi_hiruzen_1 | 267 | 127-400 | 19.9 | 0.86 | 2.76 | 0.069 | 0.16 | -19.2 | 11.9 | 575 | -4.5 | 11.6 | LOW |
| HI | Hagoromo | hi_hagoromo_1 | 116 | 84-225 | 17.1 | 2.53 | 3.27 | 0.073 | 0.28 | -28.4 | 19.6 | 275 | -11.6 | 15.4 | NORMAL |
| HI | Kurama | hi_kurama_1 | 322 | 259-404 | 7.7 | 0.92 | 2.80 | 0.002 | n/a | -25.5 | 8.2 | 517 | -5.5 | 9.9 | LOW |
| HI | Pain | hi_pain_1 | 95 | 85-145 | 9.2 | 1.30 | 2.52 | 0.022 | 0.20 | -21.1 | 10.9 | 354 | -8.4 | 13.1 | LOW |
| HI | Pain | hi_pain_2 | 120 | 94-209 | 13.9 | 0.87 | 2.57 | 0.001 | n/a | -17.7 | 12.9 | 316 | -7.9 | 12.1 | LOW |
| HI | Madara | hi_madara_1 | 79 | 72-226 | 19.7 | 2.11 | 3.18 | 0.005 | n/a | -13.5 | 3.2 | 204 | -7.6 | 8.0 | NORMAL |
| HI | Madara | hi_madara_2 | 106 | 89-148 | 8.9 | 0.95 | 2.64 | 0.004 | n/a | -18.0 | 9.7 | 241 | -8.1 | 11.1 | LOW |
| HI | Tsunade | hi_tsunade_1 | 250 | 141-432 | 19.4 | 1.96 | 3.18 | 0.005 | n/a | -31.8 | 12.1 | 450 | -10.3 | 12.6 | NORMAL |
| HI | Kushina | hi_kushina_1 | 259 | 140-384 | 17.4 | 2.65 | 3.87 | 0.005 | 0.19 | -25.8 | 6.5 | 577 | -6.8 | 6.9 | NORMAL (replacement clip) |
| HI | Konan | hi_konan_1 | 208 | 183-411 | 14.0 | 1.17 | 2.21 | 0.006 | n/a | -20.6 | 5.1 | 534 | -8.1 | 7.8 | LOW |
| HI | Itachi | hi_itachi_1 | 129 | 106-391 | 22.6 | 1.98 | 2.94 | 0.001 | n/a | -18.8 | 5.9 | 414 | -7.7 | 14.9 | NORMAL |
| HI | Narrator | hi_narrator_1 | 190 | 134-268 | 12.1 | 3.33 | 4.11 | 0.084 | n/a | -17.7 | 1.7 | 411 | -5.9 | 2.8 | NORMAL |
| HI | Narrator | hi_narrator_2 | 215 | 152-304 | 12.0 | 4.28 | 4.99 | 0.019 | 0.51 | -22.3 | 3.0 | 484 | -6.0 | 8.3 | NORMAL |
| EN | Naruto | en_naruto_1 | 334 | 76-450 | 30.8 | 2.19 | 3.22 | 0.002 | n/a | -16.8 | 3.4 | 686 | -6.9 | 7.0 | NORMAL |
| EN | Jiraiya | en_jiraiya_1 | 177 | 78-394 | 28.0 | 0.53 | 3.40 | 0.055 | 0.46 | -30.3 | 16.5 | 771 | -7.0 | 11.2 | LOW |
| EN | Hiruzen | en_hiruzen_1 | 103 | 74-349 | 26.9 | 0.14 | 2.24 | 0.002 | n/a | -19.3 | 4.6 | 718 | -6.0 | 4.3 | LOW |
| EN | Hagoromo | en_hagoromo_1 | 160 | 105-451 | 25.3 | 1.60 | 3.03 | 0.050 | 0.17 | -28.2 | 11.1 | 519 | -7.9 | 11.2 | LOW |
| EN | Tsunade | en_tsunade_1 | 115 | 79-215 | 17.4 | 0.47 | 3.40 | 0.001 | n/a | -34.0 | 17.4 | 345 | -7.8 | 14.2 | LOW |
| EN | Pain | en_pain_1 | 132 | 82-313 | 23.3 | 0.78 | 2.60 | 0.000 | n/a | -25.6 | 11.5 | 420 | -6.3 | 13.7 | LOW |
| EN | Madara | en_madara_1 | 153 | 83-258 | 19.6 | 1.10 | 2.53 | 0.000 | n/a | -22.2 | 6.9 | 414 | -7.1 | 8.8 | LOW |
| EN | Kushina | en_kushina_1 | 239 | 213-426 | 12.0 | 0.22 | 1.68 | 0.021 | n/a | -23.5 | 6.7 | 518 | -6.4 | 6.9 | LOW |
| EN | Kurama | en_kurama_1 | 116 | 82-186 | 14.1 | 0.13 | 2.06 | 0.017 | n/a | -22.2 | 4.5 | 725 | -9.0 | 6.1 | LOW |
| EN | Konan | en_konan_1 | 154 | 86-205 | 15.1 | 0.65 | 1.70 | 0.002 | n/a | -30.3 | 5.2 | 420 | -6.9 | 7.1 | LOW |

Confidence: NORMAL means the voiced fraction of speech frames is at least 0.35 and the clip is not flagged. LOW means the voiced fraction is below 0.35, so pitch and syllable values are not reliable for that clip. Only 10 of 29 clips are NORMAL.

## Per-character-type summary (median across clips in each type)

Columns: F0 median Hz, semitone range, syll/s ungated, LUFS, LRA, centroid Hz, tilt dB/oct, dynamics dB. n = clips in type, normal = NORMAL clips in type. Medians over all clips, not only NORMAL, so read them as indicative.

| Type | n | normal | F0 Hz | Semitones | Syll/s (ungated) | LUFS | LRA | Centroid Hz | Tilt dB/oct | Dynamics dB |
|---|---|---|---|---|---|---|---|---|---|---|
| Young hero shouting | 1 (HI Naruto_2) | 0 | 174 | 15.1 | 2.64 | -26.2 | 2.1 | 535 | -6.3 | 8.0 |
| Young hero calm | 2 (HI Naruto_1, EN Naruto_1) | 1 | 243 | 27.6 | 2.96 | -19.2 | 2.7 | 618 | -6.5 | 6.0 |
| Elder sage | 6 (Hiruzen, Hagoromo, Jiraiya; HI+EN) | 1 | 139 | 22.6 | 3.15 | -23.8 | 11.5 | 547 | -7.3 | 11.2 |
| God / Pain-type | 6 (Pain, Madara; HI+EN) | 1 | 113 | 16.8 | 2.58 | -19.6 | 10.3 | 335 | -7.7 | 11.6 |
| Monster-god Kurama | 2 (HI, EN) | 0 | 219 | 10.9 | 2.43 | -23.9 | 6.4 | 621 | -7.3 | 8.0 |
| Female authority | 6 (Tsunade, Kushina, Konan; HI+EN) | 2 | 223 | 16.3 | 2.70 | -28.1 | 6.6 | 484 | -7.3 | 7.5 |
| Narrator | 2 (HI only; EN NOT FOUND) | 2 | 202 | 12.1 | 4.55 | -20.0 | 2.4 | 448 | -6.0 | 5.6 |

## Translation to Voice Design words

Thresholds used (from the brief): male median F0 below 110 Hz = deep, 110-150 = mid, above 150 = high. Female median F0 below 170 Hz = low-pitched, 170-230 = mid, above 230 = high. Speaking rate under 3.5 syllables/s = slow, 3.5-5.5 = normal, over 5.5 = fast.

Caveat on rates: all type medians are under 3.5 syll/s, but the ungated proxy is energy-peak counting, not syllable counting, and it undercounts on music-heavy clips. Treat "slow" as a weak signal, not a finding. The narrator clips are the only ones above 3.5.

| Type | Measured (median) | Words the numbers support | Status |
|---|---|---|---|
| Young hero shouting | Only 1 LOW clip. F0 174 Hz, centroid 535 Hz, dynamics 8 dB | Nothing reliable yet. Do not assign a voice word from this type | Insufficient data |
| Young hero calm | 1 NORMAL EN clip: F0 334 Hz (above 150 = high). Only 2 clips, values disagree (HI LOW F0 152). Dynamics 6 dB (narrow) | "high-pitched, bright, even delivery" for the EN Viz-style voice. Hindi calm: unresolved | Measured, weak |
| Elder sage | Median F0 139 Hz (mid for a male). Only 1 NORMAL clip (Hagoromo HI, F0 116 Hz, tilt -11.6 dB/oct, LRA 19.6 LU) | "mid-low male pitch, dark (strongly negative spectral tilt), wide loudness range, long pauses (0.16-0.46 s median pause, measured on 3 clips)" | Partly measured. Pause and dark-tilt words rest on the single NORMAL clip |
| God / Pain-type | Median F0 113 Hz (mid to deep boundary). Dark tilt -7.7 dB/oct, centroid 335 Hz (lowest of the male types) | "deep, dark, low-centroid" is supported on the median. "Raspy" is NOT supported: no harshness metric was measured | Measured on median; "raspy" rejected |
| Monster-god Kurama | Median F0 219 Hz, centroid 621 Hz, syll/s 2.43 (lowest rate, but clips are LOW) | Nothing reliable. Do not assign a voice word. Kurama is a non-human voice, so the pitch thresholds do not apply anyway | Insufficient data |
| Female authority | Median F0 223 Hz (mid for a female), centroid 484 Hz, LRA 6.6 LU, dynamics 7.5 dB | "mid-pitched, moderate loudness variation, clear, controlled". Kushina and Konan are LOW or replacement clips | Measured, moderate |
| Narrator (Hindi only) | Median F0 202 Hz (not a sex-determined value, sex unknown), syll/s 4.55 (normal to fast), LRA 2.4 LU (narrow), pause ratio 0.02-0.08 | "steady, even, quick-paced, low dynamic range" for the recap-style and intro-style Hindi narrators | Measured on 2 NORMAL clips |

Measured versus interpretation:

- Measured (from numbers): median F0, semitone range, LUFS, LRA, centroid, tilt, dynamics, rate proxy. All of these are measured, but on LOW clips they are weak.
- Interpretation (mine, not measured): the descriptive words such as "dark", "clear", "controlled", "steady", "bright", "even". These are word choices built on the numbers, not perceptual tests. I did not listen.
- Not supported and not claimed: "raspy", "breathy", "accent", any voice-actor identity. The source titles do not name voice actors, and I did not attribute any.

## Gaps and next steps

- The voice measurements need a better tracker before they can carry design decisions. A pYIN-style tracker with a Viterbi pass, or Demucs-style vocal separation, would cut the music contamination. Neither is installed, so that is a future step.
- Only 8 of 29 clips are NORMAL. Hindi Naruto (both), Hindi Kakashi, Sasuke, Jiraiya, Hiruzen, Kurama, Pain, Konan and most EN clips are LOW.
- EN narrator: NOT FOUND. Hindi narrator clips are the only narrator evidence.
- hi_kushina_1 is a replacement clip (the original video was unavailable), and it is a Minato-Kushina scene, so Minato may dominate.
- Fight clips (Kakashi vs Pain, Madara vs 80000, Orochimaru vs Hiruzen, Konan vs Tobi, Naruto vs Nine-Tails, Sasuke vs Danzo) are mostly action SFX and music. Their values are for reference only.
- Character-type coverage: 7 of 7 types have at least one clip. Only 5 of 7 types have a NORMAL clip (young hero calm, elder sage, god/pain-type, female authority, narrator). Young hero shouting and Kurama have only LOW clips.

RESULT: PARTIAL. 29 clips measured (HI 19, EN 10), 7/7 types covered, but only 8 clips pass the confidence gate and the EN narrator is NOT FOUND.
