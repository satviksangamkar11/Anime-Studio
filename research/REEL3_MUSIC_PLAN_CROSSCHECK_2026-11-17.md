# REEL 3 MUSIC: PLAN CROSS-CHECK (version 2, main session, 2026-11-17)

> **REVIEW ROUND 3: `REEL3_MUSIC_ERRATA_R3_2026-11-17.md` also wins (rounded 3-decimal times, impact frames, indian null, R3M-06 fallback mix).**
> **REVIEW ROUND 2: `REEL3_MUSIC_ERRATA_R2_2026-11-17.md` and `REEL3_MUSIC_SECTION_TABLE_2026-11-17.md` are BINDING and win over everything below (23 sections, C13 is ONE section, Option B mandatory, PBIBLE, R3M-01b).**


> **REVIEW ROUND 1 (2026-11-17): `REEL3_MUSIC_ERRATA_R1_2026-11-17.md` is BINDING and overrides any older text in this file where they differ (silent sections DROP0/DROP4, frame clock 121.667 s, hit events, M0 gate, F8 exemptions).**


Version 1 only checked arithmetic and was too thin; the owner ordered "follow all instructions and all files given to Fable, no shortcuts". This version re-reads the plan against the full input list of the Fable brief. Nobody has listened to anything.

## 1. What was read (all of it, by the main session)
`.claude/skills/score-reel/SKILL.md`; research: `SCORE_BUILD_CHECKLIST_STRICT`, `MUSIC_PHASE_CHECKLIST`, `MUSIC_NEEDS_FROM_VIDEO`, `MUSIC_PIPELINE_GUIDE_SERIES`, `HANDOFF_REEL1_TO_MUSIC`; `blot.md` RULES 43-53, 59(6), 64, 65; `MISTAKES_AND_LESSONS.md` section 11 (MU1-MU17); `score/` tool help (cue_sheet, plan_check, sound_select, harmony_check, gate_d_bridge) and the Reel 2 runner `run_r2.py`, `assemble_reel2_v2.py` heads; the Reel 3 plan (all of it); the project log lines for the v6-v8 builds; the v8 piece folders.
NOT re-read in full (named in the brief, only listed): `ABLETON_BUILD_LOG_REEL1`, `REVIEW_ABLETON_BUILD`, `STYLE_STUDY_Anirudh_Sai`, `SCORING_SYSTEM_PLAN`, `BIBLE_STYLE_FIX_SPEC`, the music memory files, the Reel 2 score files beyond the runner. The orders make agents read the style study (plan j5). Luna is asked to look at what I may have missed.
NOT re-measured: the audio facts of plan section 0 (R3M-01 re-measures them). NOT checked: any musical judgement.

## 2. The brief's own cross-check list, answered
| Brief item | Result |
|---|---|
| Every one of the 20 shots covered | YES. Plan section e has 20 rows; shot table recomputed from the start times, sum = 121.653 s |
| All times add up to 121.65 s | YES. Shot lengths, frame counts (2920 frames = 5,840,000 samples; delivered 5,839,344) and cue lengths in bars recomputed; cues contiguous incl. DROP1, BREATH2, DROP3 |
| Every join has a technique | YES for all 19 cuts (6 bridges, 10 downbeat cue changes, 3 meant breaks). Mapped to the checker's transition list in plan j10. Open point: whether `plan_check` accepts `key_colour_on_downbeat` at every cut the cue sheet calls `hard_cut` (we cannot know until R3M-02 runs; no riser is used, RULE 64(3), MU5) |
| Voice lines never masked | By design (F2/F3/F7, union windows of both languages). NOT PROVEN until R3M-07 measures it |
| English and Hindi both work | The same music file sits under the UNION of both windows (SKILL rule 10); the largest differences (013B Hindi +1.57 s, 015A +0.65 s) are inside the union |
| No rule of the strict checklist missing | Checked A1-A15 and B1-B7 of the strict checklist against the plan (see section 3); gaps found and fixed below |
| No step needs a paid service | YES. The only possible install is demucs (free) and only if no Ableton plugin does the job (owner 2026-11-17) |

## 3. Gaps and contradictions found, and what was done
| # | Found | Fix |
|---|---|---|
| G1 | Voice coverage figure 73.94 s / 61 % did not match the plan's own table (it adds to 76.0 s / 62.5 %) | FIXED in the plan section 0.2 |
| G2 | F7 (music 3 dB under in SFX gaps) collided with the full peak C13 over the model swell at 103.8-104.3 s | FIXED: plan F7b thins C13 from 103.8 s |
| G3 | F8 test ("0.5 s window") could never fail on a 0.417 s drop-out | FIXED: reworded to "no silent span longer than 0.45 s" |
| G4 | Risk R4 text was garbled | FIXED |
| G5 | Plan said voice and SFX cannot be separated in v8 (R8). Wrong: v8 is per-shot pieces + voice takes with known gains | FIXED in plan j1: R3M-01 recovers the two stems and PROVES the rebuild against v8; fallback stated |
| G6 | SKILL rule 2 / RULE 48 / `gate_d_bridge` presence check say music 15-21.5 dB under the voice; RULE 64(6) / MU8 (later) say about 2 dB under with carve. The plan used the later rule but did not say the old check would fail | FIXED: plan D11 (old presence check is not a pass test; other Gate D checks stay) |
| G7 | SFX gain: Reel 2 final used 0.175 (RULE 64(6)); Reel 3 v8 uses x0.5 / x0.03. Plan kept v8 gains without saying so | FIXED: plan j2 and decision D12 (default: keep v8 gains) |
| G8 | RULE 65: mixing is done in Ableton on CLEAN stems (`prep_mix_stems.py`). The plan only said "Ableton pass later" and had no clean-stem step | FIXED: agent R3M-04b |
| G9 | The plan's god-theme entries (SHIVA 8.000 and 109.083, BRAHMA 13.300 and 36.284) have no drop-out and BRAHMA runs in normal feel; `plan_check` A6/A8 and SKILL rule 8 require drop-out 0.4 s + half feel + no drop. The plan would fail its own checker | FIXED by default in plan j9 (0.417 s drop-out cut from the end of the earlier cue before SHIVA; BRAHMA stays section content); decision D13; never waive |
| G10 | Cue-sheet impacts come from blocking sound_cues; Reel 3 has none | plan j11 / R3M-01 reports it; picture hits are written as plan events anyway |
| G11 | Orders v1 had no full paths, no commands, no per-agent acceptance numbers, no parallel/dependency plan, no reviewer pass details, no reply template with fixed fields | FIXED: orders v2 (agents R3M-01 to R3M-11) |
| G12 | Deliverables v1 named the videos `..._v9_music.mp4`, had no 7-layer to brief-map for the stems, no Ableton project path, no per-shot sync table | FIXED: deliverables v2 (names as in the brief: `FINAL_REEL3_ENGLISH_v9_MUSIC.mp4`) |
| G13 | Demucs / voice-only removal for the six model-voice clips was an open owner question | owner answered 2026-11-17: Ableton plugin first, demucs only if nothing else; written as R3M-11 (gated for the Ableton option) |
| G14 | Plan style step: the 120 BPM single tempo is the owner's order but the style study / SKILL use 128 BPM BUILD and `tempo_candidates` | listed as D2 + waiver R2 (source: owner order); not changed |

## 4. Still open (owner or later steps)
- D1 Ableton busy: v9 is the offline mix, v10 after Ableton (RULE 65 asks for the Ableton mix; the open Reel 2 set blocks it).
- D12 SFX gain, D13 god-theme drop-outs, D11 level target: defaults chosen, owner may change at M1.
- Whether `plan_check` passes with data only (R3M-02), whether the stem recovery proof passes (R3M-01), whether enough distinct beds exist (plan R6): unknown until run.
- The lips of the six model-voice clips follow old words: not a music job.

## 4b. Review round 1 (outside review, 28 findings, 14 HIGH)
All findings were checked or accepted and are fixed in `REEL3_MUSIC_ERRATA_R1_2026-11-17.md` plus the edited orders. Gap G9 (drop-outs as 'cut from the cue end') was WRONG for the tools: silent sections DROP0/DROP4 are needed (E1). Gap G12-style numbers (121.653 s) were wrong for the tool clock (E2). Section 2 row 'plan_check accepts key_colour_on_downbeat?' is answered by the source: yes on a same-act hard cut, no on a hard act change (E23).

## 5. Verdict
After the fixes above, the four files are consistent with the Fable brief, the skill, the strict checklist and the owner rules I read. They are NOT yet proven to run (nothing was executed). Luna (high, read-only) reviews the corrected versions next; M1 waits for that.
