# REEL 3 MUSIC: SECTION TABLE (binding, 2026-11-17, review round 2)

Single source of truth for the 23 plan sections. It REPLACES plan c.1 times, plan d acts and plan e layers where they differ (the plan body was not rewritten). Times are frame/24 values rounded to 3 decimals: write `start_s = round(start_frame / 24, 3)` and `end_s = round(end_frame / 24, 3)` in score_plan.json (cue_sheet.py rounds total_s and the act spans to 3 decimals and plan_check compares at 1e-6 s, so unrounded floats fail PLAN_COVERAGE and SECTION_ACT_MISMATCH; errata R3 F1). Total 2920 frames = 121.6667 s. Acts are the BIBLE acts (HOOK/BUILD/DROP/OUTRO) and must equal the cue-sheet act of the span; the genre is the BIBLE tempo_map genre of the act and never changes inside an act, so TEMPO_CHANGE_OFF_ACT cannot fire at the 10 mid-shot section boundaries. Act cuts (genre may change only here): 29.292 (HOOK->BUILD, shot 005), 73.125 (BUILD->DROP, shot 012A), 109.083 (DROP->OUTRO, shot 016B). Hits: every `hit` event time must sit in a section whose hit layer is active (otherwise the builder drops it).

| # | Section | Start frame | End frame | Start s | End s | Length s | Act | Genre | Layers active | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C01 | 0 | 182 | 0.0000 | 7.5833 | 7.5833 | HOOK | ambient | bed groove bass chords indian_perc indian_lead hit | warm F major, logo hit 0.000 |
| 2 | DROP0 | 182 | 192 | 7.5833 | 8.0000 | 0.4167 | HOOK | ambient | (silent) | 0.417 s drop-out before SHIVA |
| 3 | C02 | 192 | 319 | 8.0000 | 13.2917 | 5.2917 | HOOK | ambient | bed bass indian_lead | SHIVA horn enters 8.000, half feel |
| 4 | C03 | 319 | 607 | 13.2917 | 25.2917 | 12.0000 | HOOK | ambient | bed groove bass chords indian_perc indian_lead hit | accent hit 19.292 (hit layer active, soft) |
| 5 | C04 | 607 | 703 | 25.2917 | 29.2917 | 4.0000 | HOOK | ambient | bed groove bass chords indian_perc indian_lead hit | feature cue; hit 25.292 and 28.792 |
| 6 | C05 | 703 | 871 | 29.2917 | 36.2917 | 7.0000 | BUILD | hypnotic_techno | bed groove bass chords indian_perc indian_lead hit | bloom hit 29.292, F major |
| 7 | C06 | 871 | 1090 | 36.2917 | 45.4167 | 9.1250 | BUILD | hypnotic_techno | bed groove bass chords indian_perc indian_lead | no hit event |
| 8 | C07 | 1090 | 1361 | 45.4167 | 56.7083 | 11.2917 | BUILD | hypnotic_techno | bed bass indian_lead | quiet moment, no drums |
| 9 | C08 | 1361 | 1488 | 56.7083 | 62.0000 | 5.2917 | BUILD | hypnotic_techno | bed bass chords indian_perc hit | pickup hit 61.500 |
| 10 | C09 | 1488 | 1745 | 62.0000 | 72.7083 | 10.7083 | BUILD | hypnotic_techno | bed groove bass chords indian_perc indian_lead hit | re-hook hit 62.000, accent 67.958 |
| 11 | DROP1 | 1745 | 1755 | 72.7083 | 73.1250 | 0.4167 | BUILD | hypnotic_techno | (silent) | 0.417 s drop-out |
| 12 | C10 | 1755 | 1915 | 73.1250 | 79.7917 | 6.6667 | DROP | drum_and_bass | bed bass chords indian_lead hit | low hit 73.125, no kit |
| 13 | C11 | 1915 | 2197 | 79.7917 | 91.5417 | 11.7500 | DROP | drum_and_bass | bed bass chords indian_perc hit | soft hits 85.667 and 91.042 (hit layer active, soft) |
| 14 | C12 | 2197 | 2418 | 91.5417 | 100.7500 | 9.2083 | DROP | drum_and_bass | bed groove bass chords indian_perc hit | accent hit 96.000 (hit layer active, soft) |
| 15 | BREATH2 | 2418 | 2428 | 100.7500 | 101.1667 | 0.4167 | DROP | drum_and_bass | bed (low, not silent) | 0.417 s low breath |
| 16 | C13 | 2428 | 2510 | 101.1667 | 104.5833 | 3.4167 | DROP | drum_and_bass | bed groove bass chords indian_perc indian_lead hit | PEAK hit 101.167; F7b thinning 103.792-104.583 done in run_r3.py (errata R2 E7R) |
| 17 | DROP3 | 2510 | 2520 | 104.5833 | 105.0000 | 0.4167 | DROP | drum_and_bass | (silent) | 0.417 s drop-out |
| 18 | C14 | 2520 | 2568 | 105.0000 | 107.0000 | 2.0000 | DROP | drum_and_bass | bed bass | roar alone, low only |
| 19 | C15 | 2568 | 2608 | 107.0000 | 108.6667 | 1.6667 | DROP | drum_and_bass | bed bass chords indian_lead hit | answer hit 107.000 |
| 20 | DROP4 | 2608 | 2618 | 108.6667 | 109.0833 | 0.4167 | DROP | drum_and_bass | (silent) | 0.417 s drop-out before SHIVA |
| 21 | C16 | 2618 | 2728 | 109.0833 | 113.6667 | 4.5833 | OUTRO | unplugged | bed bass indian_lead | SHIVA horn enters 109.083, half feel |
| 22 | C17 | 2728 | 2872 | 113.6667 | 119.6667 | 6.0000 | OUTRO | unplugged | bed bass chords indian_lead hit | soft hit 113.667 |
| 23 | C18 | 2872 | 2920 | 119.6667 | 121.6667 | 2.0000 | OUTRO | unplugged | bed bass hit(end sting) | end sting 121.208 |

Silent sections: DROP0, DROP1, DROP3, DROP4 (10 frames = 0.4167 s each). BREATH2 is low bed, not silent. 23 sections.
Sum of lengths = 2920 frames = 121.6667 s (checked by script).
