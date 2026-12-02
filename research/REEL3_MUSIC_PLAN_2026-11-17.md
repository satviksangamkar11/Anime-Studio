# REEL 3 MUSIC PLAN (Kalika Puran, English + Hindi, 121.653 s, 9:16)

> **REVIEW ROUND 3: `REEL3_MUSIC_ERRATA_R3_2026-11-17.md` also wins (rounded 3-decimal times, impact frames, indian null, R3M-06 fallback mix).**
> **REVIEW ROUND 2: `REEL3_MUSIC_ERRATA_R2_2026-11-17.md` and `REEL3_MUSIC_SECTION_TABLE_2026-11-17.md` are BINDING and win over everything below (23 sections, C13 is ONE section, Option B mandatory, PBIBLE, R3M-01b).**


> **REVIEW ROUND 1 (2026-11-17): `REEL3_MUSIC_ERRATA_R1_2026-11-17.md` is BINDING and overrides any older text in this file where they differ (silent sections DROP0/DROP4, frame clock 121.667 s, hit events, M0 gate, F8 exemptions).**


Written 2026-11-17 by the music planner (plan only; no music was produced, Ableton was not touched).
Companion files (same folder): `REEL3_MUSIC_EXECUTION_ORDERS_2026-11-17.md`, `REEL3_MUSIC_DELIVERABLES_2026-11-17.md`, `REEL3_MUSIC_PLAN_CROSSCHECK_2026-11-17.md`.

Rule sources used (every rule below names its source):
- SKILL = `.claude/skills/score-reel/SKILL.md`
- B44..B65 = `blot.md` RULE 44, 45, 48, 49, 50, 59(6), 64, 65
- MU1..MU15 = `MISTAKES_AND_LESSONS.md` section 11 (Reel 2 music lessons)
- GUIDE = `research/MUSIC_PIPELINE_GUIDE_SERIES.md`; STRICT = `research/SCORE_BUILD_CHECKLIST_STRICT_2026-11-09.md`
- BRIEF = the owner order for this plan (2026-11-17)
- MEASURED = measured by the planner on `reel3_results/FINAL_REEL3_ENGLISH_v8_FINAL.mp4` and `..._HINDI_v8_FINAL.mp4` (scene detection, cross-correlation of the selected voice takes, RMS scan)

Where two rules disagree, the later owner rule wins (B64/B65 of 2026-11-13 over SKILL of 2026-11-09), and the disagreement is listed in section i (OWNER DECISIONS).

---

## 0. MEASURED FACTS OF THE PICTURE (the music is locked to these)

Clock: the container clock of the v8 finals. Audio starts at 0.000 s. The video stream starts at 0.020 s and its last frame ends at 121.581 s. The audio is 121.653 s. Both languages have the same picture and the same cut times.

### 0.1 Shot table (20 shots, sum = 121.653 s)

| # | Shot | Start s | End s | Length s | Frame-snapped start (1/24 s) | Snap error ms |
|---|---|---|---|---|---|---|
| 1 | 001 | 0.000 | 8.020 | 8.020 | 0.000 (f 0) | 0 |
| 2 | 002S | 8.020 | 13.300 | 5.280 | 8.000 (f 192) | -20 |
| 3 | 003 | 13.300 | 19.284 | 5.984 | 13.292 (f 319) | -8 |
| 4 | 004 | 19.284 | 29.284 | 10.000 | 19.292 (f 463) | +8 |
| 5 | 005 | 29.284 | 36.284 | 7.000 | 29.292 (f 703) | +8 |
| 6 | 006R | 36.284 | 40.860 | 4.576 | 36.292 (f 871) | +8 |
| 7 | 006S | 40.860 | 45.436 | 4.576 | 40.875 (f 981) | +15 |
| 8 | 008A | 45.436 | 51.436 | 6.000 | 45.417 (f 1090) | -19 |
| 9 | 008B | 51.436 | 56.716 | 5.280 | 51.417 (f 1234) | -19 |
| 10 | 009 | 56.716 | 61.996 | 5.280 | 56.708 (f 1361) | -8 |
| 11 | 010 | 61.996 | 67.954 | 5.958 | 62.000 (f 1488) | +4 |
| 12 | 011 | 67.954 | 73.121 | 5.167 | 67.958 (f 1631) | +4 |
| 13 | 012A | 73.121 | 79.809 | 6.688 | 73.125 (f 1755) | +4 |
| 14 | 013B | 79.809 | 85.684 | 5.875 | 79.792 (f 1915) | -17 |
| 15 | 014 | 85.684 | 91.559 | 5.875 | 85.667 (f 2056) | -17 |
| 16 | 015A | 91.559 | 96.017 | 4.458 | 91.542 (f 2197) | -17 |
| 17 | 016A | 96.017 | 101.184 | 5.167 | 96.000 (f 2304) | -17 |
| 18 | 016C | 101.184 | 109.088 | 7.904 | 101.167 (f 2428) | -17 |
| 19 | 016B | 109.088 | 113.664 | 4.576 | 109.083 (f 2618) | -5 |
| 20 | END | 113.664 | 121.653 | 7.989 | 113.667 (f 2728) | +3 |

Sum check: 8.020+5.280+5.984+10.000+7.000+4.576+4.576+6.000+5.280+5.280+5.958+5.167+6.688+5.875+5.875+4.458+5.167+7.904+4.576+7.989 = 121.653 s.
Frame counts (for the cue sheet): 192,127,144,240,168,110,109,144,127,127,143,124,160,141,141,107,124,190,110,192 = 2920 frames = 121.667 s = 5,840,000 samples at 48 kHz (the score tools work on the 24 fps frame grid; the delivered music is trimmed to 121.653 s = 5,839,344 samples). All snap errors are within one frame (41.7 ms), SKILL rule 5.
Note: the clip lengths in the BRIEF (001 8.0, END 7.92, sum 121.49) differ from this table only because the video stream starts 0.020 s late and the audio runs 0.072 s past the last frame. The music follows the container clock above.

### 0.2 Voice windows (19 spoken lines: 18 script lines + the END line), seconds on the reel clock

| Shot | Speaker | English start-end | Hindi start-end | UNION (music must respect) | Free gap after the union |
|---|---|---|---|---|---|
| 001 | Narrator | 0.36-6.44 | 0.41-6.22 | 0.36-6.44 | 1.93 |
| 002S | Narrator | 8.37-12.14 | 8.37-12.00 | 8.37-12.14 | 1.55 |
| 003 | Narrator | 13.69-18.35 | 13.69-18.09 | 13.69-18.35 | 1.34 |
| 004 | Narrator | 19.69-24.78 | 19.72-24.87 | 19.69-24.87 | 4.84 |
| 005 | Narrator | 29.71-34.97 | 29.73-34.98 | 29.71-34.98 | 1.74 |
| 006R | Narrator | 36.73-39.63 | 36.72-39.36 | 36.72-39.63 | 1.68 |
| 006S | Brahma | 41.32-43.28 | 41.31-43.58 | 41.31-43.58 | 2.36 |
| 008A | Narrator | 45.95-49.46 | 45.94-49.94 | 45.94-49.94 | 2.05 |
| 008B | Narrator | 51.99-56.27 | 52.03-55.89 | 51.99-56.27 | 1.01 |
| 009 | Narrator | 57.30-60.81 | 57.28-60.43 | 57.28-60.81 | 1.77 |
| 010 | Narrator | 62.58-67.31 | 62.58-67.17 | 62.58-67.31 | 1.21 |
| 011 | Brahma | 68.53-71.27 | 68.52-71.36 | 68.52-71.36 | 2.36 |
| 012A | Narrator | 73.72-79.19 | 73.74-78.94 | 73.72-79.19 | 1.24 |
| 013B | Brahma | 80.55-83.37 | 80.43-84.94 | 80.43-84.94 | 1.39 |
| 014 | Yoganidra | 86.33-89.88 | 86.34-89.77 | 86.33-89.88 | 2.33 |
| 015A | Brahma | 92.21-94.72 | 92.22-95.37 | 92.21-95.37 | 1.34 |
| 016A | Yoganidra | 96.71-100.55 | 96.74-100.41 | 96.71-100.55 | 9.31 (all of 016C) |
| 016C | none | - | - | - | - |
| 016B | Narrator | 109.86-111.91 | 109.90-111.91 | 109.86-111.91 | 3.23 |
| END | Narrator | 115.19-119.05 | 115.14-118.92 | 115.14-119.05 | 2.60 (to the end) |

Voice coverage (union) = 76.0 s of 121.653 s = 62.5 % (the 19 windows of the table above added up by the main session; the planner's first figure 73.94 s / 61 % did not match its own table; R3M-01 re-measures). The largest language difference is 013B (Hindi ends 1.57 s later than English) and 015A (Hindi ends 0.65 s later). Agent R3M-01 re-measures these and stops if any edge differs by more than 0.10 s.

### 0.3 Model sound effects already in v8 (they stay, BRIEF goal 5)

- v8 loudness: English -15.5 LUFS integrated, true peak -1.5 dBFS; Hindi -14.7 LUFS, true peak -1.4 dBFS.
- Lion roar (016C): starts 105.00 s, full level 105.10-106.80 s (about -7 dBFS RMS, the loudest sound of the reel), gone by 107.00 s.
- DIGITAL SILENCE in v8 (both languages): 100.60 (English) / 100.42 (Hindi) to 101.56 s, and 107.46 to 109.52 s. Near silence (below -55 dBFS): 84.9-86.3, 89.9-92.2, 95.4-96.7 s. The music must fill all of these (B59(6): a digital silence in a final master is a fail).
- Gaps where the model SFX is clearly audible (above -26 dBFS RMS): 6.4-8.4, 12.1-13.7, 49.9-52.0, 56.3-57.3, 103.8-104.3 (swell), 105.0-107.0 (roar), 111.9-115.1, 119.0-121.6 s. In these the music stays out of the SFX band (section f, rule F7).

### 0.4 Mood seen on the contact sheets

001 pink dawn, Kamadeva and Rati, glow between their hands (warm). 002S Shiva alone on a cold night peak (still, cold). 003-004 Brahma in a gold hall, then a cyan hologram of Kamadeva in his hands (worry, stakes). 005 Brahma looks up at giant eyes in a blue cosmos (hope). 006R-006S Brahma and Daksha in the hall (resolve). 008A-008B Daksha sits by a pale ocean, a golden glow in his chest (peace, long time). 009-011 dark Mandara mountain, Brahma on a blue lotus, autumn leaves, hands joined (devotion rising). 012A-014 the dark Goddess on a violet lion with a red sword, gold halo; Brahma bows; her white-eyed close-up (awe, weight, then intimate). 015A-016A plea and promise (lift). 016C she grows many-armed among lightning and galaxies, the lion roars (the peak). 016B Shiva's closed eyes, blue-grey (cold question). END the cosmic Goddess again, slower (closing).

---

## a. MUSICAL CONCEPT AND SERIES CONTINUITY

Concept in one line: "From a warm reunion to a cosmic Mother": the score starts warm and human (001), turns cold on Shiva (002S), carries Brahma's worry on a steady pulse (003-006S), goes almost silent for Daksha's 3000 years (008A-008B, the one quiet melodic moment), climbs with the prayer (009-011), stops for one breath, then gives the Goddess weight without drums (012A-014), builds on the plea and promise (015A-016A), opens fully for the expansion (016C), gives the roar its own space, answers the roar, drops to Shiva's cold horn for the question (016B) and closes unresolved (END).

Style (B44, B45, SKILL "Style"): the electronic-hybrid series style from the Anirudh / Sai Abhyankkar study: Indian instruments + modern beat, bass and chords in every cue where the scene allows (B49(2)), one named sound per character, one set piece for the big turn (016C), one quiet melodic moment, contrast instead of constant loudness. No ragas (B45).

KEEP from Reel 1 and Reel 2 (inspiration, not a copy):
1. Home key D minor, relative F major for warm scenes (story bible, B48).
2. The 7-layer library-sample pipeline that the owner accepted by ear: bed, groove, bass, chords, indian_perc, indian_lead, hit (B49, B64(1), MU1).
3. Dense layers; the voice is protected by the voice-band carve, not by emptying the music (MU3, MU8, B64(6)).
4. Sonic logo sound on frame 0 and an unresolved ending (SKILL rule 6, GUIDE section 3).
5. Shiva = one low held horn on D, question step to Eb (Reel 2 ended on this; Reel 3 quotes it in 002S and 016B, so the two reels are joined by sound).
6. Mix habits: bass mono, voice-band carve under speech, music loud but under the voice, final -14 LUFS (B59(6), B64(6)).
7. No file is used twice in a reel (`score/sound_select.py` check_selection); sample log kept as monetisation proof (B48, GUIDE section 6).

NEW for Reel 3:
1. ONE tempo for the whole reel (BRIEF): 120 BPM, felt 60 in the slow cues. Reel 1 and 2 changed tempo per act.
2. YOGANIDRA sound: wordless female voice + conch-like low horn + choir bed, half-time, no drum kit on her arrival (SKILL rule 8).
3. DAKSHA / tapas sound: bansuri over a tanpura-like drone, no percussion.
4. BRAHMA counsel sound: sitar / santoor phrases over the pulse.
5. The lion roar gets a music drop-out and its own 2 seconds; the music answers after it (SKILL cut table "impact inside a shot", BRIEF goal 5).
6. Six cuts are scored as true bridges (one cue runs across the cut, nothing restarts): see section c.3.

NOT copied from Reel 2: its sample files (new selection run; the selector also refuses repeats inside a reel), its section plan, its tempo map, its Ableton set.

---

## b. MOTIFS

Two tiers, because of B64(2) and MU2 ("no melodies from repitched one-shots; performed loops with labelled and measured keys only") and B48 ("real Ableton presets for MIDI themes, never init patches"):
- TIER A (always built, offline, default delivery): each motif is a PERFORMED library phrase or loop with a measured key (D minor or F major, shift at most 3 semitones), bound to a character. The exact file is picked by agent R3M-03 from the selection board and recorded in `MOTIF_MAP.md`.
- TIER B (only in the Ableton pass, agent R3M-10, after the owner frees Ableton): the exact note cells below are played as MIDI on real instrument presets, each on its own THEME track so the owner can mute it (Reel 2 final v4 shipped with the theme clips disabled; this keeps that choice open).

| Motif | Owner / meaning | Note cell (Tier B) | Intervals | Tier A sound (library) | Where it appears | How it returns (transformed, never plain, GUIDE section 3) |
|---|---|---|---|---|---|---|
| LOGO-MAIN | series identity | D2 under D4-A4-Bb4-A4 (story bible `MAIN`, logo `LOGO_MAIN_CELL`) | P5 up, m2 up, m2 down | one low D sub hit + one bright struck D (hit layer) at 0.000 s | 0.000 s (before the first word at 0.36 s) | END 113.667 s: same cell an octave lower and slower (soft low hit in Tier A) |
| KAMA-RATI | recap of Reel 2: love is back | F4-A4-C5-A4 (F major bounce, dotted) | M3, m3, m3 down | santoor / plucked loop in F major | 001 (0-8.02); 004b 25.3-29.3 (hologram of Kamadeva: same pluck colour in D minor) | major (001) becomes minor (004b): "even Kamadeva might fail" |
| SHIVA | the unmoved one | D2+D3 held, then Eb3 | m2 up (unresolved) | one low war horn held on D (oneshot, measured D within 20 cents; Tier A plays the D only) | 002S 8.00 s; 016B 109.083 s | 016B: same horn, longer, the question; the Eb step is Tier B only |
| BRAHMA | the one who asks | D4-E4-F4-A4 (rising, stops on the 5th) | M2, m2, M3 | sitar / santoor phrase loop in D minor | 003-004a (13.3-25.3), 006R-006S (36.3-45.4) | 006: same instrument, calmer loop, warm bed |
| DAKSHA-TAPAS | patience, 3000 years | A4-G4-F4-D4 (falling, settles on the root) | M2, M2, m3 down | bansuri / flute phrase over a tanpura-like drone | 008A-008B (45.4-56.7) = the quiet melodic moment | 010-011 (62.0-72.7): flute returns over the prayer pulse (Brahma's own tapas); END-a: flute once more, far |
| YOGANIDRA | the Mother arrives | D4-F4-A4-D5, falling back to A4 ("opening lotus") | m3, M3, P4 up, P4 down | (1) conch-like low horn (oneshot) as herald, (2) choir / chant bed, (3) wordless female vocal phrase (only where nobody speaks) | seed: 005 bloom hit + choir bed at 29.292 s; herald horn + choir 012A 73.125 s; full vocal 016C 101.167 s; answer 107.000 s | grows each time: bed only (005) -> horn + choir (012A) -> full voice + drums (016C) -> voice alone after the roar (107.0) |

Rules for all motifs:
- No human-voice sample ever plays inside a voice window (planner rule from SKILL rule 2 and BRIEF goal 3): the vocal phrase is used only in cues C13 and C15 (016C, no speech). Choir or chant BEDS (sustained, no words) may sit under speech with the carve.
- Words or lyrics are never used (B48; the selector's banned-word filter stays on).
- Tier B cells are checked with `score/harmony_check.py` before the owner hears them (B48, B49(4)).

---

## c. TEMPO, KEY AND METER MAP

- ONE TEMPO: 120 BPM, 4/4, for the whole reel (BRIEF). 1 beat = 0.500 s, 1 bar = 2.000 s, 1 eighth note = 0.250 s. Slow cues use half-time feel (felt 60 BPM, which is also the series ambient tempo and the Ableton clock-mode tempo, SKILL "Tempo"). The peak may use double-time hats only as colour.
- Why 120: (1) the library has the most material in range: with the selector's 12 % stretch limit, 937 drum loops, 542 percussion files, 189 bass loops, 186 chord loops and 150 Indian-instrument files fit 120 BPM directly or by half/double time (counted from `research/sample_index_reel_libs.json`); (2) seven shots are whole bars or half bars at 120 (see c.2); (3) seconds-to-beats is trivial for the agents (2 beats per second).
- KEY: D minor home. F major colour (relative major, same notes) in the warm cues C01, C05, C06, C07, C17. Only D minor / F major sources, shift at most 3 semitones, every tonal sample key measured (B48). No modal colours offline; Lydian or Phrygian colours exist only in Tier B MIDI.
- No tempo change anywhere, so SKILL rule 4 ("tempo changes only at act changes") holds trivially.

### c.1 The grid: 21 cues, each cue restarts the bar count

The stem builder restarts every loop at the start of each plan section (`score/stem_builder.py` build: loops are cut to whole bars and placed from the section start). So the grid is: one tempo, and bar 1 beat 1 at the start of every cue. A cue that spans a cut keeps its grid across that cut.

| Cue | Shots | Start s (true) | End s (true) | Start-end used by the tools (frame-snapped) | Length in bars at 120 BPM | Last bar |
|---|---|---|---|---|---|---|
| C01 | 001 | 0.000 | 8.020 | 0.000-8.000 | 4 bars (+20 ms) | complete |
| C02 | 002S | 8.020 | 13.300 | 8.000-13.292 | 2 bars + 2.56 beats | no loop plays (drone + horn), so no broken bar |
| C03 | 003 + 004a | 13.300 | 25.284 | 13.292-25.292 | 6 bars (-16 ms) | complete |
| C04 | 004b | 25.284 | 29.284 | 25.292-29.292 | 2 bars (0 ms) | complete |
| C05 | 005 | 29.284 | 36.284 | 29.292-36.292 | 3 bars + 2 beats (0 ms) | half bar (a 2/4 bar) |
| C06 | 006R + 006S | 36.284 | 45.436 | 36.292-45.417 | 4 bars + 2.30 beats | short: the loops are cut 0.15 s after beat 2 of bar 5; covered by the cut to the ocean and the new quiet cue |
| C07 | 008A + 008B | 45.436 | 56.716 | 45.417-56.708 | 5 bars + 2.56 beats | no drums in this cue |
| C08 | 009 | 56.716 | 61.996 | 56.708-62.000 | 2 bars + 2.56 beats | no kit; sparse tabla only; pickup hit at 61.500 leads into C09 |
| C09 | 010 + 011a | 61.996 | 72.708 | 62.000-72.708 | 5 bars + 1.42 beats | cut on purpose by drop-out DROP1 |
| DROP1 | (in 011) | 72.708 | 73.121 | 72.708-73.125 | silence 0.417 s | meant (SKILL rules 7 and 8) |
| C10 | 012A | 73.121 | 79.809 | 73.125-79.792 | 3 bars + 1.38 beats | sustained sounds only, no pulse |
| C11 | 013B + 014 | 79.809 | 91.559 | 79.792-91.542 | 5 bars + 3.5 beats (0 ms) | soft tabla only; pickup hit at 91.042 |
| C12 | 015A + 016A-a | 91.559 | 100.750 | 91.542-100.750 | 4 bars + 2.42 beats | cut on purpose by BREATH2 |
| BREATH2 | (in 016A) | 100.750 | 101.184 | 100.750-101.167 | 0.417 s, low bed only | meant (not silent, because v8 is digitally silent here) |
| C13 | 016C-a | 101.184 | 104.583 | 101.167-104.583 | 1 bar + 2.83 beats | cut on purpose by DROP3 |
| DROP3 | (in 016C) | 104.583 | 105.000 | 104.583-105.000 | silence 0.417 s | meant: the roar enters alone |
| C14 | 016C roar | 105.000 | 107.000 | 105.000-107.000 | 1 bar | low bed + sub only |
| C15 | 016C answer | 107.000 | 109.088 | 107.000-109.083 | 1 bar + 0.17 beat | ring-out, no loops with pulse |
| C16 | 016B | 109.088 | 113.664 | 109.083-113.667 | 2 bars + 1.17 beats | no loop plays (drone + horn) |
| C17 | END-a | 113.664 | 119.667 | 113.667-119.667 | 3 bars (0 ms) | complete |
| C18 | END-b | 119.667 | 121.653 | 119.667-121.667 | 1 bar | tail + end sting at 121.208 |

Coverage check: the cues are contiguous from 0.000 to 121.653 s with no gap and no overlap (C01 end = C02 start, and so on down the table).

### c.2 Where every one of the 20 shot starts lands (bar / beat / second)

| Shot | Start s | Cue | Bar.beat in the cue grid | Offset to that grid point | What lands there |
|---|---|---|---|---|---|
| 001 | 0.000 | C01 | bar 1 beat 1 | 0 ms | logo hit, all C01 layers start |
| 002S | 8.020 | C02 | bar 1 beat 1 (also C01 bar 5 beat 1) | 0 ms (+20 ms to the C01 grid) | new cue on the downbeat; horn |
| 003 | 13.300 | C03 | bar 1 beat 1 | 0 ms | new cue on the downbeat |
| 004 | 19.284 | C03 | bar 4 beat 1 | -16 ms | BRIDGE: C03 continues; soft accent hit |
| (004b) | 25.284 | C04 | bar 1 beat 1 (also C03 bar 7 beat 1) | 0 ms (-16 ms) | feature cue starts on a bar line, inside the shot, in the 4.84 s voice gap |
| 005 | 29.284 | C05 | bar 1 beat 1 (C04 is exactly 2 bars) | 0 ms | new cue on the downbeat; bloom hit |
| 006R | 36.284 | C06 | bar 1 beat 1 (C05 is exactly 3.5 bars) | 0 ms | new cue on the downbeat |
| 006S | 40.860 | C06 | bar 3 beat 2 | +76 ms | BRIDGE: C06 continues, nothing is placed on this cut |
| 008A | 45.436 | C07 | bar 1 beat 1 | 0 ms | new cue (quiet moment) on the downbeat |
| 008B | 51.436 | C07 | bar 4 beat 1 | 0 ms | BRIDGE: C07 continues |
| 009 | 56.716 | C08 | bar 1 beat 1 | 0 ms | new cue on the downbeat |
| 010 | 61.996 | C09 | bar 1 beat 1 | 0 ms | new cue on the downbeat; re-hook hit; pickup hit one beat before (61.500) |
| 011 | 67.954 | C09 | bar 4 beat 1 | -42 ms | BRIDGE: C09 continues; soft accent hit |
| 012A | 73.121 | C10 | bar 1 beat 1 | 0 ms | after DROP1: low hit + conch horn + choir |
| 013B | 79.809 | C11 | bar 1 beat 1 | 0 ms | new cue on the downbeat |
| 014 | 85.684 | C11 | bar 3 beat 4.75 | off the grid (frame lock wins) | BRIDGE: C11 continues; soft bloom hit on the cut frame |
| 015A | 91.559 | C12 | bar 1 beat 1 | 0 ms | new cue on the downbeat; pickup hit one beat before (91.042) |
| 016A | 96.017 | C12 | bar 3 beat 2 | -42 ms | BRIDGE: C12 continues; accent hit |
| 016C | 101.184 | C13 | bar 1 beat 1 | 0 ms | after BREATH2: the PEAK hit, all layers |
| 016B | 109.088 | C16 | bar 1 beat 1 | 0 ms | new cue on the downbeat; Shiva horn |
| END | 113.664 | C17 | bar 1 beat 1 | 0 ms | new cue on the downbeat; soft low hit (logo reprise) |

Result: 14 shot starts are bar 1 beat 1 of a cue; 5 bridged cuts sit on a bar line or a beat within one frame (19.284, 51.436, 67.954, 96.017) or carry nothing rhythmic (40.860); 1 bridged cut (85.684) carries a hit placed by picture frame, not by the grid (SKILL rule 5: frame lock comes first). No single BPM puts all 19 cuts on one unbroken grid (the planner tested 55-180 BPM: best worst-case miss 91 ms). This cue grid is the honest way to have one tempo and still land every cut.

### c.3 Join list (19 cuts)

- TRUE BRIDGES (6 cuts, the same cue plays through, nothing restarts): 19.284, 40.860, 51.436, 67.954, 85.684, 96.017.
- CUE CHANGE ON THE DOWNBEAT (10 cuts): 8.020, 13.300, 29.284, 36.284, 45.436, 56.716, 61.996, 79.809, 91.559, 113.664.
- MEANT BREAKS (3 cuts): 73.121 (after the 0.417 s drop-out), 101.184 (after the 0.417 s low breath), 109.088 (the answer rings out, then Shiva's cold cue).

---

## d. SECTION MAP BY NARRATIVE ACT (7 acts, energy 0-10)

| Act | Name | Shots | Time s | Cues | Energy curve | What the music says |
|---|---|---|---|---|---|---|
| 1 | Hook | 001-004 | 0.000-29.284 | C01-C04 | 5 -> 3 -> 4 -> 6.5 | love is back (warm), Shiva does not move (cold), Brahma worries (pulse), the world is at stake (feature at 25.3 s) |
| 2 | Worry to hope | 005-011 | 29.284-73.121 | C05-C09, DROP1 | 5 -> 5 -> 3 -> 4 -> 5 -> 6 -> 0 | hope appears (bloom), resolve (warm groove), 3000 years (quiet moment, energy 3), prayer climbs (re-hook at 62.0), one breath of silence |
| 3 | Goddess arrives | 012A-014 | 73.121-91.559 | C10-C11 | 8 -> 6 -> 5 | weight without drums: low hit, conch horn, choir; then intimate under her voice |
| 4 | Plea and promise | 015A-016A | 91.559-101.184 | C12, BREATH2 | 6 -> 8 -> 1 | drums return and build; a low breath before the peak |
| 5 | Expansion and roar | 016C | 101.184-109.088 | C13, DROP3, C14, C15 | 10 -> 0 -> 4 (roar is the star) -> 9 | THE PEAK at 101.167; silence; the roar alone over sub; the music answers at 107.000 and rings |
| 6 | Question | 016B | 109.088-113.664 | C16 | 3 | cold drone + Shiva's horn under the question; 3.2 s of breathing room after the line |
| 7 | Closing | END | 113.664-121.653 | C17-C18 | 5 -> 2 | logo colour returns, the next-part line sits on an unresolved chord, end sting at 121.208 |

Retention (SKILL rule 6, scaled from the 70 s reel: re-hook window = 45 % to 60 % of the reel = 54.7 to 73.0 s; end-hook window = the last 2 s = 119.653 to 121.653 s):
- Sonic logo: 0.000 s.
- Re-hook: 62.000 s (010: pulse + flute + hit enter together). Inside the window.
- One peak only (SKILL rule 7): 101.167 s. The answer hit at 107.000 s is 3 dB lower than the peak hit.
- End sting: 121.208 s, after the last word (119.05 s), inside the end-hook window, tail 0.445 s.
- Something enters or leaves at every shot boundary: see the cue sheet column "At the cut".
- One quiet melodic moment (SKILL "Style"): C07, 45.417-56.708 s.

---

## e. SHOT-BY-SHOT CUE SHEET (all 20 shots)

Layer names = the seven pipeline stems. "Carve" = the standard duck and voice-band carve under speech (section f). Energy in brackets.

| # | Shot | Start-end s (length) | Cue | Layers playing | Main instruments | Dynamics | At the cut INTO this shot (join technique) | Voice-space rule for this shot |
|---|---|---|---|---|---|---|---|---|
| 1 | 001 | 0.000-8.020 (8.020) | C01 | bed, groove, bass, chords, indian_perc, indian_lead, hit | warm pad/strings, light organic percussion, sub pedal, piano/harp chords (F major), soft tabla, santoor/pluck (KAMA-RATI), logo hit at 0.000 | [5] full from frame 0 (owner: scene 1 must not sound empty, MU3) | start of reel: logo hit lands in the 0.36 s before the first word | voice 0.36-6.44: carve; the santoor phrase is free in the gap 6.44-8.02 |
| 2 | 002S | 8.020-13.300 (5.280) | C02 | bed, bass, indian_lead | dark drone, sub D, low war horn held on D (SHIVA) | [3] sudden cold; the drop in density is the contrast | cue change on the downbeat (+20 ms on the C01 grid): warm layers stop, horn enters at 8.000, 0.37 s before the voice | voice 8.37-12.14: horn and drone are low sounds (below 1 kHz), carve; gap 12.14-13.30 leaves the model SFX alone (rule F7) |
| 3 | 003 | 13.300-19.284 (5.984) | C03 | bed, groove, bass, chords, indian_perc, indian_lead | dark strings bed, half-time tension drum loop, dark bass loop, tense string chords, tabla, sitar phrase (BRAHMA) | [4] pulse enters | cue change on the downbeat: the pulse enters on bar 1 | voice 13.69-18.35: carve on everything incl. sitar; gap 18.35-19.69 lets the sitar speak |
| 4 | 004 | 19.284-29.284 (10.000) | C03 then C04 from 25.284 | C03 layers + accent hit at 19.292; C04: bed, groove, bass, chords (arp), indian_perc (dhol), indian_lead (santoor/pluck in D minor = KAMA-RATI turned minor), hit | as 003, then the FEATURE: bigger drum loop, dhol, arp, pluck | [5] then [6.5] at 25.292 | BRIDGE: C03 runs through the cut (bar 4 beat 1, -16 ms) + soft low accent hit in the gap. Inside the shot, C04 enters on a bar line at 25.292 with a low hit; pickup hit at 28.792 leads to 005 | voice 19.69-24.87: carve. The 4.84 s gap 24.87-29.71 is the first place the music is alone: the feature sits exactly there |
| 5 | 005 | 29.284-36.284 (7.000) | C05 | bed, groove, bass, chords, indian_perc, indian_lead, hit | choir/holy bed (YOGANIDRA seed), soft kick pulse, sub, warm F major chords, soft tabla, bansuri | [5] lighter and brighter | cue change on the downbeat (C04 is exactly 2 bars) + soft bloom hit at 29.292, 0.42 s before the voice | voice 29.71-34.98: carve; gap 34.98-36.72 flute free |
| 6 | 006R | 36.284-40.860 (4.576) | C06 | bed, groove, bass, chords, indian_perc, indian_lead | warm pad, organic percussion loop, bass loop, warm chords, tabla, sitar (BRAHMA, calmer) | [5] steady | cue change on the downbeat (C05 is exactly 3.5 bars) | voice 36.72-39.63: carve |
| 7 | 006S | 40.860-45.436 (4.576) | C06 | same as 006R | same | [5] -> [4]: nothing new; Brahma's own words are the new thing | BRIDGE: C06 runs through, nothing is placed on the cut | Brahma speaks 41.31-43.58: carve; gap 43.58-45.94 sitar free |
| 8 | 008A | 45.436-51.436 (6.000) | C07 | bed, bass, indian_lead | tanpura-like drone, soft sub, bansuri (DAKSHA-TAPAS) | [3] THE QUIET MOMENT: no drums, no chords | cue change on the downbeat: every rhythmic layer stops; flute and drone start together | voice 45.94-49.94: flute ducked and carved; gap 49.94-51.99: flute free, but the model SFX (water) is audible here, so no added layers |
| 9 | 008B | 51.436-56.716 (5.280) | C07 | same | same | [3] | BRIDGE: C07 runs through (bar 4 beat 1, 0 ms) | voice 51.99-56.27: carve; gap 56.27-57.28 is only 1.0 s: nothing new placed |
| 10 | 009 | 56.716-61.996 (5.280) | C08 | bed, bass, chords, indian_perc, hit | deep dark drone (mountain), sub, soft tense strings, sparse soft tabla; pickup hit 61.500 | [4] the climb begins | cue change on the downbeat: chords and tabla enter | voice 57.28-60.81: carve; pickup hit at 61.500 is in the gap 60.81-62.58 |
| 11 | 010 | 61.996-67.954 (5.958) | C09 | bed, groove, bass, chords, indian_perc, indian_lead, hit | holy bed, soft kick pulse, bass loop, epic strings (soft), dhol, bansuri (prayer), re-hook hit at 62.000 | [5] RE-HOOK | cue change on the downbeat with a low hit, prepared by the pickup hit one beat earlier | voice 62.58-67.31: carve |
| 12 | 011 | 67.954-73.121 (5.167) | C09 then DROP1 from 72.708 | same as 010 + accent hit at 67.958; then SILENCE 72.708-73.121 | same | [6] then [0] | BRIDGE: C09 runs through (bar 4 beat 1, -42 ms) + soft accent hit in the gap 67.31-68.52 | Brahma speaks 68.52-71.36: carve; gap 71.36-72.708 music alone; then the 0.417 s drop-out (silence beat) before the Goddess |
| 13 | 012A | 73.121-79.809 (6.688) | C10 | bed, bass, chords, indian_lead, hit | choir/chant bed, deep sub, sustained low brass/strings, conch-like horn (YOGANIDRA herald), low hit at 73.125 | [8] weight, half-time feel, NO drum kit (SKILL rule 8) | MEANT BREAK: drop-out 0.417 s, then low hit + horn + choir exactly on the cut frame | the hit and horn land in the 0.6 s before the voice (73.72); then carve; all sounds are sustained and low |
| 14 | 013B | 79.809-85.684 (5.875) | C11 | bed, bass, chords, indian_perc | second holy bed, sub, soft dark pad, very soft slow tabla | [6] | cue change on the downbeat: brass leaves, soft pulse of tabla enters | Brahma speaks 80.43-84.94 (Hindi is long): carve; nothing bright |
| 15 | 014 | 85.684-91.559 (5.875) | C11 | same + soft bloom hit at 85.667; pickup hit 91.042 | same | [5] intimate; v8 is almost silent here, so the bed must stay present | BRIDGE: C11 runs through + soft bloom hit on the cut frame (in the gap 84.94-86.33) | Yoganidra speaks 86.33-89.88: carve; gap 89.88-92.21: pickup hit at 91.042 |
| 16 | 015A | 91.559-96.017 (4.458) | C12 | bed, groove, bass, chords, indian_perc | third holy bed, cinematic drum loop, bass loop, epic strings, dhol | [6] drums are back | cue change on the downbeat, prepared by the pickup hit one beat earlier | Brahma speaks 92.21-95.37: carve |
| 17 | 016A | 96.017-101.184 (5.167) | C12 then BREATH2 from 100.750 | same + accent hit at 96.000; then low bed only | same | [7] -> [8], then [1] for 0.417 s | BRIDGE: C12 runs through (bar 3 beat 2, -42 ms) + accent hit in the gap 95.37-96.71 | Yoganidra speaks 96.71-100.55: carve; the breath 100.750-101.167 starts after her last word |
| 18 | 016C | 101.184-109.088 (7.904) | C13, DROP3, C14, C15 | C13 (101.167-104.583): all seven layers incl. the wordless female voice (YOGANIDRA) and the PEAK hit. DROP3 (104.583-105.000): silence. C14 (105.000-107.000): low bed and sub only. C15 (107.000-109.083): holy bed, sub, sustained epic chords, voice/conch, answer hit at 107.000 | taiko/epic drums, dhol, full strings/brass, female voice | [10] -> [0] -> roar -> [9] ring-out | MEANT BREAK: after the low breath, the peak hit lands on the cut frame (v8 is digitally silent 100.6-101.56, so the hit is heard clean) | no voice. The ROAR (105.00-107.00) is the model's effect: the music is silent for 0.417 s before it and plays only below 150 Hz and above nothing else during it (rule F7). The answer fills the v8 digital silence 107.46-109.09 |
| 19 | 016B | 109.088-113.664 (4.576) | C16 | bed, bass, indian_lead | cold dark drone, sub D, low war horn on D (SHIVA) | [3] sudden hush | MEANT BREAK: C15 has rung down; horn enters on the cut frame, 0.77 s before the voice (v8 is digitally silent until 109.52, the music covers it) | voice 109.86-111.91: carve; then 3.23 s breathing room (111.91-115.14): only drone + horn tail, nothing new |
| 20 | END | 113.664-121.653 (7.989) | C17, C18 | C17: bed, bass, chords, indian_lead, soft hit at 113.667. C18 (from 119.667): bed, bass, end sting at 121.208 | holy bed, sub, sparse piano/harp chords (unresolved), far bansuri; sting = low hit | [5] -> [2] | cue change on the downbeat + soft low hit (logo reprise) in the gap before the line | voice 115.14-119.05: carve; after the last word only bed + sub, then the end sting at 121.208 with a tail of 0.445 s; the music is at zero by 121.653 |

---

## f. MIX RULES

F1. Route (B64(1), MU1): the accepted offline stem pipeline builds the music (`score/stem_builder.py` through a Reel 3 runner copied from `reel2_final_v2/score/stembuild/run_r2.py`), with the settings of the accepted Reel 2 build d7: `VOICE_TARGET=-3`, `DUCK_DB=-4`, `LOW_DUCK_DB=-2`, `CLARITY=1`.
F2. Under every voice window (the UNION of English and Hindi, section 0.2), automatically:
   - all non-lead layers duck 4 dB; bass and hits keep only the band below 250 Hz at -2 dB;
   - voice-band carve on bed, groove, chords, indian_perc and leads: -8 dB at 3 kHz (Q 0.7), -4 dB at 1.2 kHz, -4 dB at 350 Hz (B64(6), MU8);
   - per-window gain riding so that the music sits about 3 dB under the voice (ramps 75 ms).
F3. Measured targets in every voice window, for BOTH languages (music stem against the voice-only reference of that language):
   - full band: music RMS is 2 to 8 dB under the voice RMS (median 3 to 5);
   - 1-4 kHz band: music is at least 8 dB under the voice;
   - speech-recognition check: the final v9 loses no line and at most 10 % of the content words that the v8 final had, per line, per language.
   If any of these fails, the level is lowered in 1 dB steps (`VOICE_TARGET` -4, -5, -6; never louder than -3) and the build repeats, at most 3 times.
F4. Outside voice windows the music is free: gap level about -22 to -14 dBFS RMS. In 016C (C13 and C15) the music may reach -12 dBFS RMS.
F5. Loudness and peaks:
   - music stem (full mix WAV): integrated between -25 and -18 LUFS, true peak at most -1.0 dBTP, no clipping (no sample at or above 0.999);
   - final videos: -14.0 LUFS integrated, tolerance 0.5 LU; true peak at most -1.0 dBTP; LRA above 11 LU is a warning (B59(6));
   - the v8 voice + SFX track is mixed at UNITY with the music (it is never re-balanced); the only change to it is one uniform gain on the whole mix to reach -14 LUFS, and one limiter.
F6. Low end and stereo (SKILL rule 11, B48): bass stem mono; below 200 Hz the side signal is at least 20 dB under the mid; a mono fold-down loses at most 3 dB; left/right correlation at least 0.35.
F7. Model SFX priority (BRIEF goal 5, SKILL cut table):
   - in every SFX-active gap (list in 0.3; agent R3M-01 writes the exact list to `sfx_map.json`), the music in the 150-2000 Hz band stays at least 3 dB under the v8 track;
   - during the roar (105.00-107.00) the music is at least 10 dB under the v8 track in the 150-2000 Hz band;
   - no hit is placed within 0.25 s of an SFX peak except the three picture hits (73.125, 101.167, 107.000), which sit where v8 is quiet or silent.
F7b. Peak versus the model swell (decided by the main session, 2026-11-17): the PEAK hit at 101.167 s and C13 stay as planned, but from 103.8 s to 104.583 s C13 drops its indian_lead and indian_perc layers and ducks chords and bed so that the music is at least 3 dB under v8 in 150-2000 Hz while the model swell (103.8-104.3 s) is audible. The roar rule (10 dB under, 105.00-107.00 s) is unchanged.
F8. No silence gaps: in the music stem no silent span (below -45 dBFS) is longer than 0.45 s, and the only silent spans allowed are DROP0, DROP1, DROP3 and DROP4 (each 0.35 to 0.45 s; errata E1). (Reworded by the main session: the old "0.5 s window" test could never fire on a 0.417 s drop-out.) In the FINAL mixes no 0.10 s window is below -60 dBFS except inside DROP0, DROP1, DROP3, DROP4 and the last 0.15 s container tail (errata E13; the music covers all other v8 digital silences).
F9. Joins: at each of the 10 "cue change on the downbeat" cuts the music level step (250 ms before against 250 ms after) is at most 6 dB; at the 6 bridges at most 3 dB; no click (the builder's 10 ms fades stay on).
F10. Frame lock (SKILL rule 5): the onsets at 0.000, 73.125, 101.167, 107.000, 113.667 and the end sting at 121.208 are within 42 ms of plan; DROP1 and DROP3 are each between 0.35 and 0.45 s long.
F11. Mixing proper (EQ per track, compression, reverb, delay, panning, width, sidechain) belongs in Ableton (B50, B65, MU13). It is planned as the second pass (agent R3M-10) and starts only after the owner has dealt with the open, unsaved `Reel2_music_mix_v1` set. Until then the offline pipeline mix is the delivery (see OWNER DECISIONS D1).

---

## g. WHAT NOT TO DO

Owner music-taste rules (B48, B64, MU1-MU15, memory "Reel 2 final v3 / v4"):
1. No risers, sweeps or pitched "incremental notes" into cuts (MU5, B64(3)). This plan uses none. Joins are: bridge, downbeat cue change, low hit, pickup hit, silence beat.
2. No "[Full]", "Full", "SS" or song-starter files in drum slots; drums-only files there (MU6, B64(4)).
3. No "Fill" pads; pads and beds are sustained and have no attack that restarts (MU5).
4. No melodies made by repitching one-shots; no "low confidence" pitch roots (MU2, B64(2)).
5. No stock-synth sketch or init patch is ever sent as music (B48).
6. No sparse plan: scene 1 and every scene must be audibly scored (MU3). The only thin places are the meant ones: C02, C07, C16, the drop-outs.
7. No mood mismatch: sad or cold scenes take D minor sets, warm scenes F major; no festive dhol under worry (MU7). C02, C03, C04, C08, C16 = dark D minor. C01, C05, C06, C07, C17 = warm.
8. No quiet, inaudible music: loud music plus the carve, not music 18 dB down (MU8).
9. No words, lyrics or mantra samples; no sample of a film or song recording; no Content ID registration (B48, B49(2), GUIDE section 6).
10. No level taken from a fader text or an agent's claim: every level is measured from the written file (MU4, B49(5), B50(3)).
11. No tonality judged on the full mix: per stem and per tonal layer (MU11).
12. No mixing decisions written as code beyond the accepted pipeline settings in F1 (MU13).

Things that are unnatural, loud or over-busy:
13. No drum kit, no EDM-style drop, no comic hit on the Goddess (SKILL rule 8): C10 has no groove layer; the peak C13 is orchestral/taiko + dhol at 120, not a dance drop.
14. No human-voice sample under narration; no bright hit under narration (only low hits, below 250 Hz, SKILL rule 2).
15. No music over the roar's band; no hit on top of an SFX peak (F7).
16. No hard music cut at a shot cut except the three meant breaks; no drop-out longer than 0.45 s (SKILL rule 7); never two peaks.
17. No constant loudness: energy must follow section d (3 at the quiet moment, 10 only once).
18. No tempo-synced effect in Ableton (the set runs in clock mode at 60 BPM): delay and LFO in ms / Hz (SKILL "Tempo").

What fought Reel 2, and the guard here:
19. Detuned bass / flute / sitar (Opus review of Reel 2): guard = per-stem tonality check with cents, agent R3M-05.
20. Dhol loops with a G# (tritone over D): guard = percussion files with a clear pitch outside the D minor scale are rejected in R3M-03 and re-checked in R3M-05.
21. Kick flam (36 ms double hit between two loops): guard = one kick-carrying loop per cue; groove and indian_perc onsets checked for flams (20-60 ms doubles) in R3M-05.
22. Reverb or bed bleeding into speech: guard = F2/F3 measured per window in both languages.
23. Music that nobody listened to was sent as "checked": every report must say plainly "nobody has listened" until the owner has (B64(7)).

Process:
24. Do not open, save, close or change the Ableton set that is open now. Do not use any AbletonMCP tool before the file `ABLETON_GO.txt` exists (Execution Orders, common rules).
25. Do not touch `reel3_results/FROZEN`, the v8 finals, the voice takes, `score/` code, the story music bible or the skill file.
26. No Colab, no ElevenLabs, no Opus, no paid call of any kind.

---

## h. RISKS AND FALLBACKS

| # | Risk | Sign | Fallback |
|---|---|---|---|
| R1 | The cue-sheet tool needs a pack-format `shots.json` and a timeline lock that Reel 3 v8 never had (the cut was assembled directly) | `python -m score.cue_sheet` errors | R3M-01 builds the three inputs with a script modelled on `reel2_final_v2/score/build_v6_inputs.py`. After 3 failed attempts: stop and report (no hand-made cue sheet without the main session's go) |
| R2 | `plan_check` rejects 120 BPM in an act because 120 is not in that act's tempo candidates (the tool expects per-act tempos; the owner ordered one tempo) | error code TEMPO_NOT_CANDIDATE | Record each such error in `PLANCHECK_WAIVERS.md` with the BRIEF as source; do not change the BPM. Every other error class must be fixed in the plan data. No rule is weakened in code |
| R3 | Offline cue changes are butt joins with 10 ms fades (builder behaviour); they can sound like a switch | join level step above 6 dB, or the owner hears a jump | First: `level_db` of the incoming layers. Second: the Ableton pass (reverb/echo tails over the cut). Six cuts are already true bridges |
| R4 | A loop is cut mid-bar at the end of C06 (45.436; C06 is 4.576 bars long, the last bar is short) | audible stumble at 45.4 s | first choose a groove file (rank 2 or 3 of the selection board) with a weak last half bar; if still bad, set the C06 groove layer off for the whole cue and keep tabla and bass (a layer cannot be switched off for only the last bar) |
| R5 | No wordless female vocal phrase in D minor / F major passes the filters | C13/C15 indian_lead slot empty | use a chant/hum bed or a conch/war-horn phrase in that slot; record it in `MOTIF_MAP.md` |
| R6 | Not enough distinct holy/choir beds (6 are needed; no file twice) | selection slot empty or off-mood | widen keywords to pad/strings "sustain"; C11 and C17 may take warm string pads |
| R7 | Hindi windows are longer than English (013B, 015A); the gain riding uses the English reference | Hindi F3 check fails in those windows | the gate already uses the union window; if F3 fails, lower `VOICE_TARGET` one step (F3 loop) |
| R8 | v8 voice + SFX cannot be separated; adding music raises loudness above -14 LUFS | final above -13.5 LUFS | one uniform gain on the whole mix (F5); voice/SFX balance is untouched |
| R9 | The roar start differs from 105.00 s when re-measured | R3M-01 value differs by more than 0.08 s | R3M-02 uses the measured value (frame-snapped): DROP3 = [roar - 0.417, roar], C14 ends at the measured roar end |
| R10 | Speech recognition on Hindi is weak (small model) | low word recall even on v8 | the check is relative to the v8 baseline, not absolute |
| R11 | C: drive is almost full (4.7 GB free) | write errors | all outputs and scratch on D: inside the Reel 3 score folder; nothing written to C: |
| R12 | Ableton is busy with the unsaved Reel 2 set | no `ABLETON_GO.txt` | the offline mix is delivered as v9; the Ableton pass becomes v10 later (D1) |
| R13 | A Haiku agent reports a target value as a measurement (happened before, B49(5)) | numbers too round | the reviewer R3M-09 re-runs every measuring command itself |
| R14 | Tier A cannot play the exact motif notes | motif reads as "a sound", not "a tune" | accepted for v9; exact cells arrive in the Ableton pass on mutable THEME tracks |

---

## i. OWNER DECISIONS (defaults chosen; nothing was asked)

| # | Decision | Default chosen | Why | How to change it |
|---|---|---|---|---|
| D1 | Mix route | v9 = the offline pipeline mix (the route the owner accepted for Reel 1 v5 and Reel 2 v3). The Ableton mix pass (B65) is planned as R3M-10 and delivers v10 once the owner has saved or closed the open Reel 2 set and the main session writes `ABLETON_GO.txt` | Ableton may not be touched now; B65 still asks for an Ableton mix | say "Ableton is free" |
| D2 | One tempo | 120 BPM for the whole reel, cue grid restarts | BRIEF asks for one tempo grid; SKILL expects per-act tempos | name another BPM or allow tempo per act |
| D3 | Music level under the voice | about 3 dB under with the voice-band carve (the accepted Reel 2 d7 settings), lowered automatically if the checks in F3 fail | B64(6); Reel 3 SFX are baked in at full level, so the checks decide | give a number |
| D4 | Risers / reverse swells | none | B64(3), MU5 (the BRIEF lists them only as possible techniques) | say which cuts should get a swell |
| D5 | Human voice sample | wordless female voice only in 016C (C13, C15), never under narration | voice first | allow or forbid it |
| D6 | Exact motif notes (Tier B) and the 4-note logo cell | only in the Ableton pass, on mutable THEME tracks | B64(2) forbids melodies from repitched one-shots offline | - |
| D7 | Music bible | new themes YOGANIDRA and DAKSHA-TAPAS are written to a PROPOSED file `music_bible_r3_proposed.json`; the story bible is not edited (gate M0 is the owner's) | SKILL rule 9, GUIDE section 3 | approve the proposed file |
| D8 | Final loudness | -14 LUFS, -1 dBTP | B59(6) | - |
| D9 | Reviewer effort | Haiku medium for all agents incl. the reviewer | memory: "sub-agents Haiku medium only" (2026-11-12 latest) and RULE 53 amendment | ask for Haiku high for R3M-09 |
| D10 | Gates M1 / M2 | M1 = the owner reads these four files before any agent starts; M2 = the owner listens with the listening checklist | SKILL owner gates | - |
| D11 | Music level checker | The old Gate D presence check (SKILL rule 2, blot RULE 48, `score/gate_d_bridge.py` `presence_levels` / `check_music_presence`: music 15 to 21.5 dB under the voice) is NOT used as a pass test, because the later owner rule B64(6) and MU8 set the music about 2 dB under the voice with a voice-band carve. The F3 numbers are the test. Gate D's other checks (48 kHz, length, mono bass, mono loss, manifest) stay | RULE 64(6) (2026-11-13) is later than RULE 48 / SKILL (2026-11-09); MU8: music 18 dB under the voice was inaudible | say "use 15-21.5 dB" |

---

## j. CORRECTIONS ADDED BY THE MAIN SESSION AFTER READING ALL PLANNER INPUTS (2026-11-17)

The planner's inputs were read in full (SKILL, STRICT checklist, PHASE checklist, NEEDS_FROM_VIDEO, PIPELINE GUIDE, HANDOFF, blot RULES 43-53, 59(6), 64, 65, MISTAKES section 11, `score/` tool sources, the Reel 2 runner). Changes to the plan:

j1. Voice and SFX CAN be rebuilt separately (this replaces plan risk R8 and the "cannot be separated" remark in F5/F7). The v8 picture is a concatenation of per-shot pieces (`reel3_results/v8en/*.mp4`, `v8hi/*.mp4`, list.txt); the v8 audio was made from the clip's own audio (model SFX, gain x0.5 under the narrator, x0.03 under the six spoken-god clips, 0.12 s fade per clip) plus the voice takes (`voice_system/reel3_voice_v6/{en,hi}`, picks in `selected_en.json` / `selected_hi.json`, laid at +0.3 s, closing line at +1.0 s), then loudnorm. The script that did this is not in the repo. Agent R3M-01 therefore does a RECOVERY STEP first: rebuild a voice-only track and an SFX-only track per language from the sources, and PROVE the rebuild: voice + SFX at the recorded gains, normalised the same way, must match v8 within 1.0 dB RMS per 0.5 s window and within 40 ms in every voice onset (measured against the v8 file). If the proof passes, the music is mixed against those two stems (as `assemble_reel2_v2.py` does: voice + SFX gain + music at unity, then two-pass loudnorm). If the proof fails after 3 tries, fall back to the plan as written (music mixed over the finished v8 audio, voice measured with the voice takes as reference) and say so in the report.
j2. SFX gain for the new mix: keep the v8 gains (x0.5 narrator, x0.03 gods) so the picture sounds as the owner approved it. The Reel 2 value 0.175 (RULE 64(6)) is NOT applied unless the owner asks. This is an owner decision, listed as D12 below.
j3. Route and RULE 65: the music is built with `score/stem_builder.py` through a Reel 3 copy of `run_r2.py`; its offline mix is the v9 audition and fallback delivery. RULE 65 says the real mix happens in Ableton on CLEAN stems prepared by `score/stembuild/prep_mix_stems.py` (no EQ, no sidechain, no gate, no riding). R3M-04b runs prep_mix_stems for that, so v10 is ready the minute Ableton is free.
j4. Tools to use (from the sources): `python -m score.cue_sheet --shots ... --episode N --lock ... --vo-report ... --out ...` (needs a timeline lock, X-19; `--editorial` and `--voice-windows` are retired); `python -m score.plan_check --plan P --cue-sheet C --bible B`; `python -m score.sound_select --blend blend_r3.json --out-dir ... --plan score_plan.json --bible ...` (slot ids per section and layer; `--set SLOT=RANK`; `--recheck`); `run_r3.py` with the environment variables `SOUNDDIR`, `BLENDFILE`, `VOICE_TARGET`, `DUCK_DB`, `LOW_DUCK_DB`, `CLARITY` and `--version`; `python -m score.harmony_check` before the owner hears anything (RULE 48/49(4)); `python -m score.gate_d_bridge` for the format checks only (D11).
j5. Style (RULE 44 is the MAIN rule): every agent that writes plan data or briefs gets the style study text in its prompt: `research/STYLE_STUDY_Anirudh_Sai_2026-11-09.md` (it wins on style), `SCORING_SYSTEM_PLAN_2026-11-09.md` and `BIBLE_STYLE_FIX_SPEC_2026-11-09.md` are read too. The plan's 120 BPM single tempo is the owner's order for this reel (BRIEF); the study's 128 BPM BUILD tempo and the tempo-candidate list are waived for it (D2, R2).
j6. Series rule (GUIDE section 3, SKILL step 9): after owner approval the approved plan is copied to `stories/kalika_puran_bhag1/score_examples/` and new emotion templates go to the bible.
j7. Sample log is `sample_log.json` per reel (GUIDE section 6): every library item, its layer and its time; no Content ID registration.
j8. Owner decision D12: SFX gain in the new mix (j2). Default: keep v8 gains.
j9. CONFLICT WITH THE PLAN CHECKER (found by reading `SCORE_BUILD_CHECKLIST_STRICT` A4, A6, A8 and SKILL rule 8; decision D13, default chosen by the main session): `score/plan_check.py` requires (A8) that every `theme_entry` of a god theme (SHIVA, BRAHMA, KALI, VISHNU) has `preceded_by_dropout_s` in (0, 0.45], `feel: "half"`, and no `drop` event within 1.0 s; (A6) every impact hit has a drop-out. The plan as first written enters SHIVA at 8.000 s (002S) and 109.083 s (016B) and BRAHMA at 13.300 s (003) and 36.284 s (006R) straight on a downbeat with no drop-out, and C03/C06 are normal-feel pulses. Default fix: (1) SHIVA at 8.000 and 109.083: the previous cue ends 0.417 s early (C01 music stops at 7.583 s, C15 ring-out stops at 108.667 s), a frame-snapped 0.417 s drop-out, then the horn enters on the cut frame in half feel; (2) BRAHMA theme is NOT written as a `theme_entry` event (it stays section content: a sitar phrase inside the cue, in a voice gap, normal feel), so no waiver is needed; (3) YOGANIDRA is not in the checker's god list but is treated like one: DROP1 and BREATH2 already give it drop-outs. If plan_check still reports GOD_* or DROPOUT_* errors, fix them in the DATA by adding the drop-out; never waive them. Only the tempo errors (R2) are waived. Cue boundary times in section c.1 stay as printed; the drop-outs are cut out of the END of the earlier cue.
j10. CUT TRANSITIONS FOR THE CHECKER (A4): the plan's join techniques map to the checker's list as follows: bridge = `bed_continues` (or `theme_handover` when the lead continues); cue change on the downbeat = `key_colour_on_downbeat`; meant breaks = `key_colour_on_downbeat` after the drop-out. No `reverse_swell_to_cut` / `swell_to_cut` is used (RULE 64(3), MU5, plan g.1). A cut that the cue sheet marks `hard_cut` must therefore use `key_colour_on_downbeat`; if the checker refuses that for a cut, report it to the main session (an owner question), do not add a riser.
j11. IMPACTS: the cue sheet takes impact rows from the blocking `sound_cues` (`--blocking-dir`). Reel 3 has no pack blocking folder for the v8 cut, so the cue sheet may list no impacts. R3M-01 reports which. The planner's picture hits (73.125, 101.167, 107.000, roar 105.000) are written as plan `hit` events anyway, each frame-locked, each with its drop-out, hits under voice with `band: "low"` (A5).
