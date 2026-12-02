# REEL 3 MUSIC: ERRATA R1 (review round 1, 2026-11-17) - BINDING

Source: an outside review of the four files (28 findings, 14 HIGH, verdict NOT READY). The main session checked the tool claims against `score/` source (cue_sheet.py:398-399 and 520-524, plan_check.py:395-402 and 120-130, sound_select.py:348-355, 394-404, 884-892, gate_d_bridge.py:243-267, eq_plan.py:274, run_r2.py env use). Every finding is ACCEPTED unless marked otherwise below. Where this file and the plan / orders / deliverables differ, THIS FILE WINS. Agents get its path in every prompt. Nobody has listened to anything; nothing was run.

Triage rule: findings checked against source = VERIFIED; findings about files not re-opened (prep_mix_stems.py internals, assemble_reel2_v2.py lines, voice-onset drift numbers) = ACCEPTED, agent must confirm by reading the file first (stated in the orders) and report if it differs.

## HIGH
| E | Finding | Decision | Rule now |
|---|---|---|---|
| E1 | j9 drop-outs (0.417 s cut from C01 end and C15 end) conflict with plan_check PLAN_COVERAGE (gap <= 1e-6 s) and the builder ignores `preceded_by_dropout_s` | VERIFIED, accepted | Add silent SECTIONS DROP0 (7.583-8.000) and DROP4 (108.667-109.083). C01 becomes 0.000-7.583, C15 107.000-108.667. FOUR silent spans are allowed: DROP0, DROP1, DROP3, DROP4, each 0.35-0.45 s. F8, Deliverables (a)/C5, R3M-05 read "4 silent spans". Any 7.583 / 108.667 cut time must be frame-snapped (24 fps) |
| E2 | The tools run on the 24 fps frame clock: 2920 frames = 121.667 s = 5,840,000 samples; plan said 121.653 / 5,839,344 | VERIFIED, accepted | cue_sheet.json, score_plan.json and the builder use 121.667 s / 5,840,000. The DELIVERED music stem and the final mixes are trimmed to 121.653 s (5,839,344 samples), last 0.15 s faded. R3M-01 acceptance is 121.667 +/- 0.001 for cue_sheet total_s |
| E3 | Voice rebuild at fixed +0.3 s / +1.0 s offsets drifts (0.36 to 1.53 s) | ACCEPTED (numbers from the review, UNVERIFIED by me; they follow from plan 0.1 vs 0.2) | R3M-01 step 5 rebuilds by the same per-shot mux + concat as v8, or at the cross-correlated onsets. No fixed offsets |
| E4 | prep_mix_stems.py cannot be "path-patched" (imports d8_modules, Reel 2 themes, writes LAYER_*.wav + noise VOICE_KEY.wav) | ACCEPTED | R3M-04b writes a NEW `prep_mix_stems_r3.py` exporting per layer / per cue clean WAVs, real voice keys and MANIFEST.md |
| E5 | R3M-06 carved and rode music_stem_v9.wav a second time | ACCEPTED; the agent must read assemble_reel2_v2.py:127-131 first | R3M-06 mixes the stem at unity. No second F2 carve or gain riding |
| E6 | sound_select places hit samples only on `hit` events and stings on `end_sting`; sonic_logo is ignored | VERIFIED (sound_select.py:348-355) | score_plan.json gets a `hit` event at 0.000 and at every planned hit: 0.000, 19.292, 25.292, 28.792, 29.292, 61.500, 62.000, 67.958, 73.125, 85.667, 91.042, 96.000, 101.167, 107.000, 113.667 |
| E7 | builder tiles every layer over the whole section, so F7b (thin C13 from 103.8 s) cannot happen inside one section | ACCEPTED (plan R4 already says a layer cannot be switched off for the last bar) | Split C13 into C13a (101.167-103.792, full peak, all seven layers) and C13b (103.792-104.583, indian_lead and indian_perc off, chords and bed level_db lowered). 103.792 is frame-snapped |
| E8 | score_plan.json schema in R3M-02 was incomplete (act, genre, bpm, harmony, density_per_beat, intensity, voice_gated, bible role names, DROP as sections) | ACCEPTED | R3M-02b reads plan_check.py first and copies the schema of `R2S/score_plan.json`; DROP* / BREATH2 are sections; `voice_gated: true` on busy sections; roles and theme names exist in the approved bible |
| E9 | `--blend` skips fill_empty_bass; `--fill-bass` overwrites S3-indian_perc | VERIFIED (sound_select.py:884-892) | R3M-03 calls `ss.fill_empty_bass(sel, entries, snip_dir=...)` from a script in S/ |
| E10 | check_selection needs an Indian layer in every section that has slots (unless Option B) | VERIFIED (sound_select.py:394-404; empty-slot sections are skipped) | Option B in the approved bible if the owner agrees at M1 (decision D14), else mark the sustained beds of BREATH2 / C14 / C18 `indian: true` only where true |
| E11 | R3M-04a used CMD `set VAR=val`, wrong selection path and wrong output names | VERIFIED (run_r2.py reads os.environ) | POSIX env prefix, `SOUNDDIR=../sound BLENDFILE=../blend_r3.json`, explicit copy commands (see the orders) |
| E12 | `python -m score.gate_d_bridge` always fails at 2-8 dB under voice (no flag skips check_music_presence) | VERIFIED (gate_d_bridge.py:243-267) | R3M-07 imports `check_score_stem(stem_path, cue_sheet)` and calls it directly |
| E13 | F8 "no 0.10 s window below -60 dBFS in the finals" fails inside the intentional drop-outs and the tail | ACCEPTED | F8 for the FINAL mixes exempts DROP0, DROP1, DROP3, DROP4 and the last 0.15 s (RULE 59(6)) |
| E14 | Gate M0 before R3M-03, but R3M-03 wrote the proposed bible: deadlock | ACCEPTED | New R3M-02a writes `music_bible_r3_proposed.json`; M0 sits between R3M-02a and R3M-02b |

## MED
| E | Finding | Decision | Rule now |
|---|---|---|---|
| E15 | Brief asks ONE tempo grid; plan resets the bar at every cue; 006S (+76 ms) and 014 (-125 ms) miss the beat by more than a frame | ACCEPTED | Plan c states: ONE tempo (120 BPM) with a per-cue downbeat reset, not one continuous reel-wide bar count. The two misses are listed as known; decision D15: owner may ask for the 006S and 014 cue starts to move by a frame |
| E16 | Horn one-shots: tonal true fails the key test, tonal false skips pitch check; a one-shot does not loop | ACCEPTED | `tonal: false`, `estimate_f0` check within 20 cents of D, duration at least the cue length (R3M-03 step 2) |
| E17 | Kick sidechain only runs in acts named BUILD / DROP (eq_plan.py:274) | VERIFIED | `run_r3.py` sets `eq.KICK_ACTS` to the grooved act names at run time; `score/` untouched |
| E18 | harmony_check calls write_notes first and fails on a Tier A plan | ACCEPTED | R3M-05 runs it as a non-blocking report; the real check is R3M-10 (Tier B) |
| E19 | Banned-word filter lacks "mantra", "vocal", "spoken" | VERIFIED (sound_select.py:58) | R3M-03 rejects those names by hand |
| E20 | SKILL rule 11 also wants a mid harmonic on the bass for phones; the builder low-passes bass at 250 Hz under speech | ACCEPTED | R3M-05 checks it; if missing, "deferred to R3M-10" is written, owner decides at M2 |
| E21 | j9 hid BRAHMA from plan_check ("never weaken a rule to pass") | ACCEPTED | Decision D14b: the BRAHMA normal-feel entries (13.300, 36.284) are a LISTED waiver in `PLANCHECK_WAIVERS.md` (source: plan j9, owner decides at M1). If the owner refuses: give BRAHMA a 0.417 s drop-out and half feel like SHIVA (two more silent sections DROP0b, DROP2b, 6 in total) |
| E22 | Citation: plan said B64(6)/MU8 set -3 dB under voice and SFX x0.5; the rules say about 2 dB under and SFX 0.175 | ACCEPTED | -3 dB (`VOICE_TARGET=-3`) and the v8 SFX gains (x0.5 / x0.03) are REEL 3 ADJUSTMENTS (D3, D11, D12), not the rule text. The rule text is: music about 2 dB under voice, SFX 0.175 |
| E23 | key_colour_on_downbeat is accepted on a same-act hard cut, rejected (CUT_TRANSITION_BAD) on a hard act-change cut | VERIFIED (plan_check.py:126-127) | R3M-01 does not set `deliberate_flip_marker: "HARD CUT"` on act-change shots; if CUT_TRANSITION_BAD still appears, it is a listed waiver with source RULE 64(3) / MU5 (no swells) |
| E24 | j11 listed a roar hit at 105.000, against F7, plan e row 18 and R3M-02 | ACCEPTED | No hit at 105.000; 113.667 is a non-impact low hit |
| E25 | Orders logic holes: R3M-01 report-vs-STOP, F3 measured only after R3M-06, R3M-11 not in the graph | ACCEPTED | Edge STOP only above 0.25 s; the F3 check runs inside the R3M-06 loop; R3M-11 is an optional branch after v9 |
| E26 | R3M-07 lacked F4 and F6 correlation >= 0.35; per-shot table must mark bridge cuts N/A | ACCEPTED | Added to R3M-07 and Deliverables C |
| E27 | D12 and D13 missing from the plan's OWNER DECISIONS list and the M1 text; audition mp3, BUILD_r3a.md, harmony_r3.*, gate_measure.py missing from Deliverables | ACCEPTED | Added (Deliverables B / D, plan i). New decisions: D14 (Option B / BRAHMA waiver), D15 (006S / 014 beat misses) |

## LOW (E28)
- Plan c.1 row C03: write "6 bars (12.000 s on the frame-snapped cut 13.292-25.292, true span 11.984 s)", not -16 ms.
- Plan cites MU1..MU15: the file has MU1..MU17. Plan a.4 logo hit: GUIDE names LOGO_VOCAL_HORN.
- Plan F5 / h.R8 "voice and SFX cannot be separated" is stale: j1 supersedes it.
- The five brief input files the planner and I only listed (`ABLETON_BUILD_LOG_REEL1`, `REVIEW_ABLETON_BUILD`, `STYLE_STUDY_Anirudh_Sai`, `SCORING_SYSTEM_PLAN`, `BIBLE_STYLE_FIX_SPEC`) and the music memory files are read by the main session before M1 (checklist C17 in Deliverables). The review could not read `music_bible.json`, `core.json`, `sample_index_reel_libs.json`, `build_v6_inputs.py`: those facts stay UNVERIFIED until R3M-01 / R3M-02.

## What stays unproven
Nothing was run. Whether plan_check passes, whether the stem recovery proof passes, whether enough distinct beds exist: unknown until the agents run. One re-review of the corrected files is still owed (no HIGH allowed).
