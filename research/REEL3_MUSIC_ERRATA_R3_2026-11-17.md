# REEL 3 MUSIC: ERRATA R3 (review round 3, 2026-11-17) - BINDING, wins over R2

Gemini round 3 returned NOT READY with 4 HIGH. The main session checked each claim against the source; all four HIGH and the MED items were VERIFIED and are fixed in the orders and the section table. Gemini confirmed R2 R1-R19 mostly FIXED (it listed none of them as wrong in substance).

| F | Finding | Check | Decision |
|---|---|---|---|
| F1 | Unrounded frame/24 floats fail plan_check: cue_sheet rounds total_s and act spans to 3 decimals (`_r`, nd=3); PLAN_COVERAGE compares at 1e-6 s; SECTION_ACT_MISMATCH at 29.2917 < 29.292 | VERIFIED cue_sheet.py:80-81, plan_check.py:560-572 | score_plan.json uses `round(frame/24, 3)`; section table and R3M-02b say so |
| F2 | Impact frames: `look.impact_frames[].at_s` is shot-relative (core/timeline.py line 18); `sfx_cues` use a shot-relative `time_range` string, not t_start/t_end; every plan hit paired with a cue-sheet impact needs `preceded_by_dropout_s` (plan_check.py:680-683) | VERIFIED | Impacts only on 012A (0.0) and 016C (0.0); no impact on 001 (logo) or at 107.000 (no drop-out before the answer hit; plan-only hit). Hits at 73.125 and 101.167 carry `preceded_by_dropout_s: 0.417` (DROP1 and the BREATH2 low breath); roar `time_range "3.833-5.633"` on 016C |
| F3 | `indian: true` returns 0 files for war horn / choir / brass slots (instrument-word rule, NON_INDIAN tokens); real categories are `instrument`, `war_horn`, `vocal_chant`, `vocal_world` | VERIFIED sound_select.py:280-290, sample_index.py:36-42 and the index | those slots use `indian: null` and the real category names; a dry check of `parse_blend` and per-slot candidate counts comes first |
| F4 | R3M-06 still told the agent to use the retired stem rebuild, and called R3M-07's `gate_measure.py` before it exists | VERIFIED | R3M-06 uses the official fallback (music mixed onto the finished v8 audio) and writes `S/f3_check.py` itself; R3M-07 imports it |
| F5 | F7b thinning must run before `sb.write_outputs`; audition mp3 copy; `indian_lead2.wav` extra file | VERIFIED stem_builder.py main | R3M-04a wraps `sb.finish`; copies only the 7 layers and the audition mp3 |
| F6 | `make_vo_reports.py`: end from MP3 length; un-snapped start; `--vo-report` is a plain path | VERIFIED cue_sheet.py:669-710 | R3M-01b fixes both and passes plain paths |
| F7 | harmony_check needs a MAIN theme_entry at 62.000 | ACCEPTED, conditional | added only if the bible has a MAIN theme, else harmony stays non-blocking |
| F8 | Only TEMPO_NOT_CANDIDATE exists (no TEMPO_TOO_FAST_FOR_SPEECH) | VERIFIED by Gemini against plan_check.py | the waiver list names TEMPO_NOT_CANDIDATE only |
| F9 | Stale deliverables text; ordering line | VERIFIED | fixed in DELIVERABLES and orders section 2 |

Nothing was run. Owner decisions unchanged. A round 4 review is still owed; production waits for zero HIGH.
