# REEL 3 MUSIC: DELIVERABLES AND ACCEPTANCE

> **REVIEW ROUND 3: `REEL3_MUSIC_ERRATA_R3_2026-11-17.md` also wins (rounded 3-decimal times, impact frames, indian null, R3M-06 fallback mix).**
> **REVIEW ROUND 2: `REEL3_MUSIC_ERRATA_R2_2026-11-17.md` and `REEL3_MUSIC_SECTION_TABLE_2026-11-17.md` are BINDING and win over everything below (23 sections, C13 is ONE section, Option B mandatory, PBIBLE, R3M-01b).**


> **REVIEW ROUND 1 (2026-11-17): `REEL3_MUSIC_ERRATA_R1_2026-11-17.md` is BINDING and overrides any older text in this file where they differ (silent sections DROP0/DROP4, frame clock 121.667 s, hit events, M0 gate, F8 exemptions).**


Version 2, 2026-11-17 (main session, follows the Fable brief items (a) to (f)). Producers are the agents of `REEL3_MUSIC_EXECUTION_ORDERS_2026-11-17.md`. Folder names: `S` = `D:/aai work/anime_studio_merge/stories/kalika_puran_bhag1/reel3_score`, `R` = `D:/aai work/anime_studio_merge/reel3_results`.

## A. The six brief deliverables

| Brief | Deliverable | Path | Producer | Acceptance (measured from the written file) |
|---|---|---|---|---|
| (a) | Full music stem WAV | `S/music_stem_v9.wav` | R3M-04a | 48 kHz, stereo, 24-bit or float; 5,839,344 samples (121.653 s) +/- 240 after the trim of the 5,840,000-sample frame-clock build (errata E2); integrated -25 to -18 LUFS; true peak <= -1.0 dBTP; no sample >= 0.999; no silent span (< -45 dBFS) longer than 0.45 s; the only silent spans are DROP0 (7.583-8.000 s), DROP1 (72.708-73.125 s), DROP3 (104.583-105.000 s) and DROP4 (108.667-109.083 s), each 0.35-0.45 s |
| (b0) | R3M-01b outputs | `S/R3M01B_STATUS.md`, `S/shots.json`, `S/timeline_lock_r3.json`, `S/cue_sheet.json`, `S/stems_v8/FALLBACK_OFFICIAL.md` | R3M-01b | see the orders |
| (b) | Separate stems. The skill and RULE 64(1) require the 7 layers: bed, groove, bass, chords, indian_perc, indian_lead, hit. The brief's rhythm / harmony / lead / FX / bass map to them: rhythm = groove + indian_perc, harmony = bed + chords, lead = indian_lead, FX = hit (no risers or sweeps, RULE 64(3), MU5), bass = bass | `S/stembuild/sound/stems/<layer>.wav` (7 files, carved/ridden like the build) and `S/stems_clean/LAYER_<layer>.wav` x7 + `voice_key_en.wav` + `voice_key_hi.wav` (9 files, errata R2 R7) + `MANIFEST.md` (RULE 65: no EQ, sidechain, gate, riding) | R3M-04a, R3M-04b | every stem 48 kHz and 121.653 s +/- 0.005; bass stem mono (below 200 Hz side <= -20 dB under mid, mono fold loss <= 3 dB); MANIFEST lists every layer of every cue with start s and length s |
| (c) | Ableton project file | `S/ableton/Reel3_music_mix_v1.als` (path also in `S/ableton/SET_PATH.txt`) plus `S/MIX_PLAN.md` | R3M-10 (after gate M3) | the file exists and opens; saved before every export; one set per mix pass; `get_session_info` readback logged; every render named `ableton_mix_<lang>_rN.wav` and never replaced. NOT produced in v9: Ableton is busy with the open unsaved Reel 2 set (plan D1) |
| (d) | Final videos | `R/FINAL_REEL3_ENGLISH_v9_MUSIC.mp4`, `R/FINAL_REEL3_HINDI_v9_MUSIC.mp4` (v10 pair after Ableton) | R3M-06 | built from the v8 finals, v8 NOT overwritten (sha256 of both v8 files equal before and after); integrated -14.0 +/- 0.5 LUFS; true peak <= -1.0 dBTP; LRA reported (warning above 11 LU); duration within 0.02 s of v8; video stream sha256 equal to v8's video stream; no 0.10 s window below -60 dBFS except DROP0/1/3/4 and the last 0.15 s (errata E13) |
| (e) | Measured report incl. per-shot sync table | `S/GATE_REPORT.md` and `S/PER_SHOT_SYNC.md` | R3M-07 | one row per rule F2-F10 and per language with command and raw number; the per-shot table has 20 rows: shot, start s, cue, planned bar.beat, planned onset, measured onset, error in ms (limit 42 ms for the 6 frame-locked onsets 0.000, 73.125, 101.167, 107.000, 113.667, 121.208; others listed) |
| (f) | One-page listening checklist | `S/LISTENING_CHECKLIST.md` + `S/listening/` clips | R3M-08 | fits one page; covers the 8 places (0-8, 8-14, 45-57, 61-74, 73-80, 100-110, 109-115, 115-121.6 s) in both languages; has the owner's tick column |

## B. Proof and working files

| # | File | Producer | Content / acceptance |
|---|---|---|---|
| B1 | `S/measure/*.json`, `S/voice_windows.json`, `S/sfx_map.json` | R3M-01 | shot starts, 19 union voice windows, SFX gaps, roar span, digital-silence spans, with commands. Edges within 0.10 s of plan section 0.2 or both numbers reported |
| B2 | `S/stems_v8/voice_<lang>.wav`, `sfx_<lang>.wav`, `PROOF.md` (or `RECOVERY_FAILED.md`) | R3M-01 / R3M-01b | calibrated voice stems (least-squares gain per take vs v8) and `FALLBACK_OFFICIAL.md`; the 1.0 dB stem proof is retired (errata R2 D17); music is mixed onto the finished v8 audio |
| B3 | `S/shots.json`, `timeline_lock_r3.json`, `vo_report_{en,hi}.json`, `cue_sheet.json` | R3M-01b | cue sheet runs without error; total_s 121.667 +/- 0.001 (24 fps frame clock), total_samples 5,840,000 |
| B4 | `S/score_plan.json`, `plan_check_report.txt`, `PLANCHECK_WAIVERS.md` | R3M-02b | only waived tempo errors remain; waiver source named |
| B5 | `S/blend_r3.json`, `S/sound/selection.json`, `SELECTION_BOARD.md`, `MOTIF_MAP.md`, `sample_log.json` | R3M-03, R3M-04a | no file twice (check_selection passes); every slot filled or a recorded fallback; measured key per tonal file; sample log = monetisation proof; no Content ID registration |
| B6 | `S/music_bible_r3_proposed.json` | R3M-02a | new themes only; `music_bible.json` sha256 unchanged; owner gate M0 |
| B7 | `S/STEM_CHECKS.md`, `S/harmony_r3.md`, `S/harmony_r3.json` | R3M-05 | cents per tonal stem, flam scan, silent spans, harmony_check result (non-blocking, Tier A), raw numbers and commands |
| B7b | `S/stembuild/BUILD_r3a.md`, `S/stembuild/score_full_noduck_r3a_audition.mp3` (RULE 64(7)), `S/gate_measure.py`, `S/music_bible_r3_proposed.json` (now R3M-02a) | R3M-04a, R3M-07, R3M-02a | settings and log tail; music-only audition file; the measuring script; proposed bible, sha256 of BIBLE unchanged |
| B8 | `S/mix/mix_report_<lang>.json` | R3M-06 | settings, gains, VOICE_TARGET used, loop count, measured numbers |
| B9 | `S/REVIEW_R3M.md` | R3M-09 | every gate row marked reproduced yes/no; findings by severity |
| B10 | `S/voice_removed/*` (separate job) | R3M-11 | none of the old words found by speech recognition; SFX outside the old span within 1 dB |
| B11 | `S/CHECKLIST_R3M.md` | main session | each row ticked only after the main session READ the number |

## C. Acceptance checklist (the main session ticks; the reviewer reproduces)

- [ ] C1 20 shot starts and the 23 sections of the section table contiguous 0.000-121.667 s; coverage check passes (plan c.1)
- [ ] C2 One tempo, 120 BPM, no tempo change anywhere; the tempo waivers are listed with their source
- [ ] C3 Sonic logo on frame 0 (0.000 s); end sting 121.208 s +/- 42 ms with tail <= 0.45 s and after the last word (119.05 s)
- [ ] C4 Re-hook at 62.000 s inside 54.7-73.0 s; exactly one peak at 101.167 s
- [ ] C5 DROP0, DROP1, DROP3, DROP4 each 0.35-0.45 s (the only 4 silent spans); BREATH2 not silent
- [ ] C6 Roar 105.00-107.00 s: music >= 10 dB under v8 in 150-2000 Hz; swell 103.8-104.3 s: music >= 3 dB under (F7, F7b)
- [ ] C7 Every voice window, EN and HI union: music 2-8 dB under the voice, 1-4 kHz >= 8 dB under (F3)
- [ ] C8 Speech recognition: no line lost and <= 10 % content words lost per line per language against v8 (F3)
- [ ] C9 No digital silence in the finals (F8); v8's silences at 100.6-101.56 and 107.46-109.52 s are covered
- [ ] C10 Stem checks: tonality in cents, no flam, bass mono, stereo checks (F6, B7)
- [ ] C11 Nothing forbidden by plan section g (risers, "Full" loops, words/lyrics, init patches, repitched-one-shot melodies, no sample of a film or song)
- [ ] C12 Reviewer reproduced every gate row (B9); the coordinator triaged every finding; one re-review had no HIGH
- [ ] C13 Unchanged (sha256 before/after): v8 finals, `R/FROZEN`, `B/score/` code, `music_bible.json`, the skill file, V6 voice takes
- [ ] C14 Every agent step has a line in `PROJECT_LOG.md`; NOW block overwritten after each agent
- [ ] C15 No Colab / ElevenLabs / Opus / paid call (agents' logs show none)
- [ ] C17 The main session read the five brief input files that were only listed (errata E28) before M1
- [ ] C18 F4 gap RMS and F6 L/R correlation measured (errata E26)
- [ ] C16 Every report says "nobody has listened" until gate M2 is passed

## D. Owner gates

| Gate | When | The owner does |
|---|---|---|
| M0 | after R3M-02a, before R3M-02b | approves or changes `music_bible_r3_proposed.json` |
| M1 | before any agent | reads the four files (plan, orders, deliverables, crosscheck) and says go; reads `REEL3_MUSIC_ERRATA_R1/R2/R3_2026-11-17.md` and `REEL3_MUSIC_SECTION_TABLE_2026-11-17.md`; decides D1-D17 (D16 C13 body exempt from F7, D17 v8 stem proof retired) (D12 SFX gain, D13 god-theme drop-outs, D14 Option B / BRAHMA waiver, D15 the 006S and 014 beat misses) or accepts the defaults |
| M2 | after R3M-09 | listens with the checklist in both languages; accepts v9 or lists changes |
| M3 | before R3M-10 and the Ableton option of R3M-11 | frees the open Reel 2 set; the main session writes `S/ABLETON_GO.txt` |

## E. NOT promised
- Gate numbers prove limits were met, not that the music is good. Nobody has listened to v9 until the owner does (RULE 64(7)).
- Exact motif notes (Tier B) exist only in the Ableton pass.
- The lips of the six model-voice clips still follow the old words; music and R3M-11 do not fix that.
- The 15-21.5 dB Gate D presence check is not a pass criterion (plan D11, RULE 64(6)).
