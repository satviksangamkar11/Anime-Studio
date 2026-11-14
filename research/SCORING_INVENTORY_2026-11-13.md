# Scoring inventory for Reel 2 (built 2026-11-13, read-only audit)

Sources read: `anime_studio/PROJECT_LOG.md` (5322 lines; music-related lines grepped and read, 11-07 to 11-13), `anime_studio_merge/blot.md` (rules 43-56), `anime_studio_merge/MISTAKES_AND_LESSONS.md` (music items: only P7/Q2/Q7/W6 are music-adjacent; no dedicated music section exists), `stories/kalika_puran_bhag1/music_bible.json`, `score/*.py` docstrings, `.claude/skills/score-reel/SKILL.md`, `D:/aai work/reel score/` (STYLE_STUDY_Anirudh_Sai_2026-11-09.md, SCORING_SYSTEM_PLAN_2026-11-09.md, SKILL.md copy), reel 1 score folder `stories/kalika_puran_bhag1/pack_opus_high_20261108_v4_deva/score/ep1/` (score_plan.json, M1_table.md, sound/selection.json, sound/SELECTION_BOARD.md, sound/sample_log_v5.json, sound/EQ_REPORT_v5.md, mix_v6/MIX_REPORT_v6.md, ableton_stems/renders/).

Line references: `PL:<n>` = PROJECT_LOG.md line; `blot R<n>` = blot.md rule; `pack:` = the reel 1 pack folder above.

Counts: section 1 = 24 bullets, section 2 = 22 bullets, section 3 = 21 bullets, section 4 = 15 bullets, section 5 = 12 bullets, section 6 = 11 bullets.

---

## 1. Owner decisions and taught style rules (newest first)

- 2026-11-12/13 (blot R53-R56, the rules about loop and Opus): R56 (2026-11-11) no Opus call of any kind until the owner says; free models carry the work; no gap postponed. Relevant to Reel 2 score authoring. (blot R56)
- 2026-11-11 20:55 owner: standardise delivery loudness at -14 LUFS for Reels and Shorts, single source core/core.json (was -16). (PL:4175; blot line 223 "Delivery loudness is -14 LUFS")
- 2026-11-11 (R55) every code job runs on a checklist, coder and reviewer, evidence per line. Applies to any Reel 2 score job. (blot R55)
- 2026-11-10 (R52, R53) order of work locked: voice before video; reel 1 closed forever (final_reel1_v8b); reel 2 is the worked example. (blot R52, R53; PL:3473, 3523)
- 2026-11-09 16:14 owner: mix Indian and modern in EVERY section: modern carries beat, bass and harmony; Indian carries rhythm colour, lead timbres and voices. (PL:3213; bible `indian_layer.rule`; blot R49(2))
- 2026-11-09 16:08 owner: all beds, grooves and chords come from produced loops; MIDI only for the five theme motifs (text cut in the log: "MIDI only for 5 theme motifs + ..."). (PL:3203)
- 2026-11-09 16:04 owner: "sounds shit": reject stock-synth sketches and default Ableton patches; sound must be produced royalty-free library samples; libraries named by owner: KSHMR Vol 4 and Vol 5 Dharma (Indian vocals, war horns, sitar, flute), Indian Perc Bagal Bachha, PML Melodic House and Afro House, 678 Serum presets. (PL:3186; blot R48)
- 2026-11-09 16:04 owner: "never send the owner a stock-synth or init-patch sketch as music again". (blot R48)
- 2026-11-09 15:56 owner: build properly in Ableton with built-in instruments and samples before the owner hears it (overrides the earlier "no Ableton before M1"). (PL:3164)
- 2026-11-09 15:30 owner gate M0: "bible approved as drafted". Status line in bible: "APPROVED at gate M0 by the owner, 2026-11-09". (PL:3133-3134)
- 2026-11-09 14:02 owner: use any Ableton library samples that fit (blot R45 amendment). (PL:2900)
- 2026-11-09 14:00 owner: study wins (genre colour per shot at the same BPM); Serum vocal stand-in marked temporary; A/B 0-18 s at gate M1; Ableton stock drums. (PL:2896; blot R45 items 1-4)
- 2026-11-09 13:18 owner: "the style is the main thing (why research and files were given); then stop". (PL:2862; blot R44 "MAIN RULE")
- 2026-11-09 13:40 owner: finish music producer work only; reel score folder = rules + style; coders Haiku MEDIUM, reviewer Haiku HIGH, owner observes. (PL:2870)
- 2026-11-09 13:13 owner: "did you take shortcuts / study core and my curated docs?" Admitted: bible written from SKILL.md only; Ableton docs read by agents, not by Claude. Owner: start the study. (PL:2849)
- 2026-11-09 12:42 owner correction for the score phase: BGM only; BACKEND only wired into the pipeline; do not touch ui/; real reel 1; follow the owner's score-reel skill exactly; owner gates M0, M1, M2 only; use the owner's Ableton MCP. (PL:2752; blot R43)
- 2026-11-09 04:56 owner: score every reel, BGM only, transitions per emotion, Ableton + Serum via the owner's own MCP. (PL:2728)
- 2026-11-09 04:56 owner: modern style, no ragas; experiment trance / techno / hypnotic / DnB; Anirudh + Sai Abhyankkar style. (PL:2729; blot R45 "no ragas")
- 2026-11-09 (blot R43 rules 1-4, the taught base rules): study first; agents are Haiku medium coders and reviewers, one writer per file; voice windows from FINAL_TEXT_v2.json are permission, not speech; Ableton read-before-mutate with readback after each mutation; unsupported operations recorded as manual. (blot R43)
- 2026-11-09 (blot R45): genre colour may change at a shot boundary inside an act when BPM stays the same; BPM changes only at act changes. Owner answers on vocal horn (Serum formant stand-in marked TEMPORARY), A/B 0-18 s, Ableton stock Drum Rack for drums. (blot R45)
- 2026-11-09 (blot R44): the style study and the score skill are the main rule; if a convenience or test fights the style, stop and ask. (blot R44)
- 2026-11-09 (blot R47): one shared per-language timeline for the reel; frozen before M1. (blot R47)
- 2026-11-09 (blot R42/R43 rule 3): retention, loudness, voice priority: score sits 15 to 21.5 dB under voice. (blot R43; SKILL rule 2)
- 2026-11-09 (blot R43/R44 bible facts): key D minor; tempo map HOOK 60, BUILD 128 (alt 124), DROP 176, OUTRO 60; sonic logo vocal horn D2 A3 D4; MAIN, KALI, KAMADEVA, BRAHMA, SANDHYA, MUNIS, SHIVA themes; never sample a film or song recording. (`music_bible.json`)
- 2026-11-07 16:02 owner loudness, earlier value: -16 LUFS integrated, max -1 dBTP, single source core.json. Superseded by the -14 decision of 11-11. (PL:805-808; blot line 223 says -14)
- 2026-11-07 (rule 13 and 15 era): owner set the default style pack (Deva Neon) for all new stories; not music. (PL:1249-1252)

## 2. Tools and skills that exist and what each does

Score package `anime_studio_merge/score/` (all pure stdlib or numpy unless noted; never calls a model):

- `cue_sheet.py` (S1): cue sheet on the reel clock from pack rows and the timeline lock; acts, cuts, impacts (`in_voice`), voice windows and gaps, retention, tempo candidates. Lock required since X-19 (PL:4134); `--editorial` retired (PL:4314-4316). Used for reel 1 (PL:2754, 3120-3130, 3239).
- `plan_check.py` (S2): checks `score_plan.json` v1 (plan coverage, tempo candidates, cut pairing, hit timing, busy roles under voice, retention windows, one peak, bible themes). Used for reel 1 plans A and B (PL:2798, 3141-3144, 3162).
- `note_writer.py` (S5): exact notes per track role on the reel clock plus a clock-mode MIDI file. Used for reel 1 M0 and M1 auditions and the Ableton notes (PL:2817, 3090, 3156, 3162).
- `ableton_build.py` (D): Ableton build recipe and Serum sound briefs for the owner's AbletonMCP server (never calls Ableton). Module written and tested (PL:2775-2784, 2834). NOT FOUND: no log line shows `build_recipe` was executed; the Ableton build was done by agent ABL with direct MCP calls (PL:3172-3180).
- `audition.py`: M0 and M1 audition files (stock numpy sketches, phone listening). Used (PL:3030-3040, 3066, 3163).
- `gate_d_bridge.py` (S4): checks the score stem and writes the BGM manifest for Gate D. Module and 35 tests (PL:2769-2772, 2801-2809). `bgm_manifest_v4.json` exists in `pack:score/ep1/sound/`, but it holds placeholders (`bpm: 128`, `lufs: -30.0`). Use in the final reel path: NOT FOUND.
- `harmony_check.py`: scale, themes, chords, bass, MIDI round trip; 5 checks plus report. Used on reel 1: 10 flags, all kept on purpose (PL:3206-3212, 3247; blot R49(4)).
- `key_estimate.py`: measured musical key (chroma + Krumhansl-Schmuckler). Used by the sample index (PL:3201-3216).
- `sample_index.py`: indexes owner libraries read-only (15,216 files; 7,350 tonal keys measured). Used (PL:3197, 3216; `research/sample_index_reel_libs.json`).
- `sound_select.py` (SMP2): per slot filter (folder category, BPM within 12 %, measured key D minor or F major, shift at most 3, no words, audio-feature score), top 3 conformed 6 s snippets, SELECTION_BOARD.md, `--set SLOT=RANK`. Used on reel 1 (PL:3227-3259; `sound/selection.json`, `sound/SELECTION_BOARD.md`).
- `stem_builder.py` (SMP2, EQ1): conform with rubberband, tile whole bars, cut on frames, voice gate, sidechain, EQ dip, low cut, bus glue and limiter, gain riding to -18.25 dB per window. Used for stems v4 and v5 (PL:3233-3270, 3330-3345).
- `eq_plan.py` (EQ1, v5): masking measurement, sustained clash cuts, EQ chains per layer, sidechain helpers. Used for v5 (PL:3327-3345; `sound/EQ_REPORT_v5.md`).
- `reel_mixer.py` (MIX1): SFX policy (hit windows, 22/12 dB beds), 1-4 kHz dip, voice-priority ducker, loudness and true-peak correction. Used for v6 (PL:3329-3362).
- `sfx_study.py`: SFX study per shot (KEEP / LOWER / MUTE). Used on reel 1 (PL:3308-3319; `sfx_study/SFX_STUDY_REEL1.md`).
- `tests/`: unit tests for every module; score suite reached 463 pass, 1 skip (PL:3359).

Skill and docs:

- `.claude/skills/score-reel/SKILL.md`: the owner's specification (12 rules), style table, cut and hook tables, tempo rules, 9 steps, `score_plan.json` v1 format, checker list. Its "Build status" paragraph (lines 88-90) is stale (says steps 2-8 are not built). Read by agents at PL:2767, 3138.
- `music_bible.json` (story level, `stories/kalika_puran_bhag1/`): status APPROVED at M0; themes, roles, presets (names are placeholders KP_*), signature sounds, emotion templates, quiet moment, A/B test window, indian_layer, set pieces, entry cues, reel format.
- `D:/aai work/reel score/STYLE_STUDY_Anirudh_Sai_2026-11-09.md`: style study (sections: bottom line, recent films, toolkits, critics, pattern library, our version with 60/128/176 grid, reel 1 shot-by-shot style table). Copy also in `anime_studio_merge/research/`.
- `D:/aai work/reel score/SCORING_SYSTEM_PLAN_2026-11-09.md`: system plan (inputs, architecture, bible, tempo map, scoring rules per shot and cut, Ableton and Serum engine, Gate D hand-off, owner gates, build order).
- `research/MUSIC_PIPELINE_GUIDE_SERIES.md` (PL:3188): series guide, 263 lines; update when the route changes (blot R48).
- `research/ABLETON_BUILD_LOG_REEL1_2026-11-09.md` (PL:3179-3193): build log of the Ableton set.
- `research/HANDOFF_REEL1_TO_MUSIC_2026-11-09.md`: handoff for the music session (v4 timeline frozen, cut table, beat residuals).
- `research/MUSIC_NEEDS_FROM_VIDEO_2026-11-09.md` (PL:3092): music needs for the video session.
- Owner tool: AbletonMCP (`D:/ableton claude final best/serum2/ableton/ableton_mcp_extended/server.py`) used for tracks, notes, devices (Drift, Electric, 808 Core, Reverb, Glue Compressor, EQ Eight, Compressor, Limiter), readbacks (PL:3172-3193, 3365-3370).
- Owner library: serum-mcp `generate_preset.py` (read only). Serum presets: NOT FOUND in reel 1 render (no log line shows a Serum preset loaded).
- Doseedo film-scoring MCP: hosted remote MCP, research only (PL:2485-2491). Used in reel 1: NOT FOUND.
- Owner "Adaptive Reverse Engine" bundle (Max for Live reverse swell, granular): checked, not solving the SFX problem (PL:3304; blot R49(8)). Used: NOT FOUND.

## 3. What reel 1 actually used

Final picture and timeline (reel 1, locked; blot R53 says never edit):
- Editorial cut frames 1748, 72.833 s; 10 shots; `timeline_lock` v5 (PL:3099, 3103, 3117, 5088).
- Plan B sections (score_plan.json): 0-6 HOOK 60 ambient; 6-11.375 HOOK 60 ambient; 11.375-18.833 BUILD 128 hypnotic techno; 18.833-26.833 BUILD 128 melodic techno; 26.833-35.125 BUILD 128 club and folk groove; 35.125-49.792 DROP 176 drum and bass; 49.792-66.833 DROP 176 half-time DnB (feel "half", 88 felt); 66.833-72.833 OUTRO 60 unplugged. (`pack:score/ep1/score_plan.json`; PL:2734, blot R45 shot table)
- Genres per shot (bible `tempo_map.shot_genres`): SHOT-003 hypnotic_techno; SHOT-004 melodic_techno; SHOT-005 club_folk_groove; SHOT-008 and SHOT-009 half_time_dnb. (`music_bible.json`)
- Quiet moment 64-70 s: piano, pad, drone, drums; MAIN unplugged. Sonic logo at 0 s (D2 A3 D4 in bible; asset not found in sample log).
- Re-hook at 40.25 s (MAIN); Shiva elevation 48.0 s after a 0.4 s drop-out; end sting 69.85 s. (bible `set_pieces`; plan events)

Library sample families actually chosen (`pack:score/ep1/sound/selection.json`, `sample_log_v5.json` `files` list):
- Sounds of KSHMR Vol 4 Complete Edition: bed (KSHMR Wind, Stab, Sprinkles), bass (Slap House, Rolling Bass, Synth Bass Loop 38, 808 Top Layer, 808 19), chords, grooves (Dance 07 125 BPM, Tribal Loop 16, Orchestral Drum Loop 30, Hip Hop Stompy 04), Dhol loops (22, 23, 25, 31, 01, 05), hits (Riser 07, Synth Reverse 02, Impact Mid 02, Synth reverse), War Horn 37, Flute One Shot 08, Flute Drone.
- Dharma Studio, Sounds of KSHMR Vol 5 Complete: Indian lead and vocals (Vocal Melody Soaring Jay, Choir One Shot Golden Nave, Choir Loop Mourning Call), tabla (Open Low), sitar loops (Dm Elephant, Rickshaw), 808 Insane Scorch, Sub Hit Hammer, Orchestral Brass Stab, Cello Solitude, Big Reverb Snare, Rolling Bass Prism, Retro SS chords.
- PML Melodic House and PML Afro House sample packs: kick (PML_MH4_Kick_010_A), fill and perc (PML_AH4_Fill_007_Perc_122BPM), piano loop (PML_MH4_Instrument_Loop_009_Piano_123BPM_D#min).
- Splice Sounds, Chords of KSHMR: chords (simple chord 07, pretty plucks).
- Not chosen (per selection and log): Bagal Bachha Indian Perc, 678 Serum presets, Dharma sitar as set-piece sound beyond S5/S7. (Not in selection.json.)

Slots: selection.json has 57 slots; active count at the 16:34 run was 43 active, 2 empty (S5-bass, S7-bass), 11 off (PL:3252). Empty slot fix: nearest-D 808 fallback (|shift| <= 5) (PL:3264).

Instruments and presets in the Ableton set (MCP, PL:3172-3193, 3365-3370):
- Drift (pad, plucks, lead), Electric (piano), 808 Core (hits, bass fallback); Reverb on tracks 6, 11-14; Glue Compressor on track 8 (PL:3190-3193); EQ Eight on tracks 7-16 (PL:3368); Compressor sidechains (PL:3369); Main Glue threshold -6 dB; Limiter ceiling -1.5 dB true peak (PL:3370).
- Preset names KP_DRONE_D, KP_CHOIR_PAD, KP_SUB_MONO, KP_GLASS_LEAD, KP_HITS etc. from the bible: not loaded (placeholders; no Serum build).

Mix levels and loudness numbers:
- Score target: -18.25 dB per voice window (sample_log_v5 `level.per_window_db`); global gain -25.9 dB; riding gains per window (PL:3233-3270).
- Required window margin: 15 to 21.5 dB under voice (SKILL rule 2; blot R43); v4 achieved 17.11-17.25 dB in 15/15 windows (PL:3301).
- Sidechain (sample_log_v5 `sidechains`): kick>bass depth 5.0 dB, attack 3 ms, release 0.5 beat (S3-S7 234/170 ms), max GR 5.0 dB; kick>pads on bed and chords (PL:3233-3270).
- Ableton r8: MUSIC comp -18 dB, 3.12:1, +7.2 dB output, MUSIC fader 0 dB, bed -3 dB (PL:3381-3382). r10 (chosen): bed v2 and chords v2, ending -10 dB (PL:3394-3401).
- v6 (stems v4, mixer): LUFS en -16.11, hi -16.03, mr -16.03; true peak -0.86 to -0.98 (PL:3334). v6 round 2: LUFS -16.12 / -16.02 / -16.01; TP -1.62 / -1.56 / -1.59; min voice over bus full band 16.57 / 16.3 / 15.16 dB; 1-4 kHz min 19.78 / 20.87 / 23.42 dB (MIX_REPORT_v6; PL:3352).
- v7 Ableton r10 (en): voice over music+SFX median 20.6 dB, min 9.1 dB (end sting), 11.3 dB at 13.7 s, below the 12 dB target, accepted to stop iterating (PL:3401).
- Final reel loudness v4 (final_reel1_v4): en -16.3, hi -16.1 LUFS (PL:3103).

Ableton renders (`pack:score/ep1/ableton_stems/renders/`): ableton_mix_en_r5, _r6, _r7, _r8, _r9, _r10; ableton_mix_hi_r10; ableton_mix_mr_r10; ableton_noSFX_en_r8; ableton_busdiff_en_r5, _r6, _r7; ableton_voice_en_v1. r1 to r4 were overwritten (PL:3371 text cut; not on disk).

A/B tests:
- M1 A/B plan (0-18.833 s): A = score_plan_A_0_18.json (cinematic, build 101 BPM), B = score_plan.json (electronic 128); audio M1_A_0_18.mp3 and M1_B_0_18.mp3 (PL:3143-3149, 3162). Owner choice between A and B: NOT FOUND (owner reply at PL:3164 was "stock sketches not acceptable").

Final files named in the log (not verified on disk under anime_studio_merge at depth 4; names come from the log and blot):
- final_reel1_v4 (72.833 s, 1748 frames, voices 1.00x) (PL:3103)
- final_reel1_v5 phone en/hi/mr (PL:3324)
- final_reel1_v6 export + phone (PL:3334)
- final_reel1_v7_ableton (PL:3402-3403; blot R50)
- final_reel1_v8b (captions v2, blot R51 "Reel 1 result: final_reel1_v8b"; blot R53 says closed)

## 4. Mistakes and lessons to avoid

- Owner rejected stock-synth sketches and default Ableton init patches as music; never send one again (PL:3164, 3186; blot R48).
- MIDI themes played robotically; owner: "still robotic" (PL:3203). Fix used: produced loops and chords from the owner's libraries.
- Bible written from SKILL.md only; 11 direction errors found once the style study was read (PL:2849, 2891; SHIVA D2-D3 all under 200 Hz = silent on phones, PL:2874, blot R43 rule 11).
- Mute the VOICE fader to measure the bus: it also removes the sidechain key; r1-r3 were wasted (blot R50(3); PL:3373-3376). Right method: bus = mix render minus voice-only render.
- Trial-and-error ducking: r3 ducking far too strong (voice over bus min 33.5 dB, music vanished) (PL:3376). Owner: compute settings from one split measurement (blot R50(4); PL:3387).
- Verify levels yourself from written files; an agent once reported the target as the measurement (blot R49(5)).
- Ableton MCP cannot clear notes of an existing clip; delete session clips by hand, then rewrite. Session clips override the arrangement until "Back to Arrangement" (blot R49(6); PL:3281, 3298).
- Ableton set wrong-track loads: Glue went on a NEW bass track and on the wrong track; select the target track first (PL:3370; blot R50(5)).
- Cue sheet top-5 cap dropped valid OUTRO candidates; removed (PL:3125-3127).
- Half-time sine and sub under 200 Hz: phones cannot hear it; mid harmonic needed (SKILL rule 11; PL:2874).
- Note writer lost notes: SHIVA on lead kept 2 of 4 notes; SANDHYA fourth note lost (PL:2817, 2996). Fixed with feel quad and hang rule (Decision 28/29).
- Stem gain once read the wrong target value: check numbers from files (blot R49(5)).
- Score ducking measured against the wrong reference: jumble cause = H3 model SFX as loud as voice (-18.6 vs -18.4 dBFS) (PL:3305).
- Agents stalled or went silent for 30+ minutes; log line required every 5 minutes (PL:1263, 1299; blot R43).
- Ableton agent duplicated a clip and created session clips twice (PL:3298).
- Music files kept in a cloud worktree; log on D: not reachable at one point (PL:2727, backfilled 2749).
- Serum presets and the Serum build were specified but never executed; no lesson recorded that says why (NOT FOUND).

## 5. Things taught or built but NOT used yet in reel 1 (candidates for Reel 2)

- Serum presets and the `serum_briefs` output of `ableton_build.py` (bible presets KP_*): built in spec, not used in reel 1 render. Candidate if owner wants Serum back.
- `ableton_build.build_recipe` (recipe of MCP calls, markers track, automation macros): module tested, never executed on reel 1 (PL:2784, 3172-3180). Candidate.
- MARKERS MIDI track with one empty clip per shot (bible `track_roles.markers`): not found in reel 1 Ableton set (16 tracks = 4 defaults + 12 KP tracks, PL:3179). Candidate.
- Automation macros 1-4 (brightness, motion, width, space) per preset: spec only; not found in reel 1 build.
- Sonic logo (vocal horn LOGO_VOCAL_HORN, D2 A3 D4, 0.8 s): spec only in bible; no audio asset found in the sample log. Candidate. (owner library fitting vocal horn; SKILL rule 12)
- Conch-like horn for Shiva (`KP_CONCH_HORN`): spec only. Reel 1 used War Horn 37 (KSHMR), not conch. Candidate.
- Bagal Bachha Indian Perc library (owner-named, PL:3186): not in selection.json. Candidate.
- 678 Serum presets (owner-named library, PL:3186): not used. Candidate.
- Stock Ableton Drum Rack / `ABLETON_LIBRARY_KIT` for drums and `ABLETON_LIBRARY_FOLK_KIT` (blot R45 item 4; bible presets): drums in reel 1 came from KSHMR and PML loop packs; stock Drum Rack use: NOT FOUND.
- `gate_d_bridge` BGM manifest into the build_final_reel BGM slot (blot R46 amendment): manifest exists with placeholders; use in final reel path: NOT FOUND.
- Doseedo film-scoring MCP (PL:2485-2491): research only, never used.
- Owner's Adaptive Reverse Engine (Max for Live reverse swell): checked, not used (PL:3304).
- Harmony_check remaining flags: 10 flags, all kept on purpose (PL:3247); not a candidate as such, but the checker is ready.

## 6. Open items and risks

- Loudness standard: -14 LUFS for Reels and Shorts (PL:4175, 11-11) supersedes -16 (PL:805-808, 11-07). Reel 1 measured at -16. Reel 2 must use -14 (blot line 223).
- Serum vs samples: bible `style_note` says "no sampled recordings, original only"; blot R48-R49 and selection use owner library samples. Owner amendment (blot R45) allows library samples. Confirm the rule to Reel 2 explicitly.
- Serum presets: specified in bible and SKILL step 6; not built in reel 1. Open.
- SFX problem: blot R49(8) OPEN (model SFX as loud as voice). Rule 43 still says "keep model SFX"; R50(6) then says keep only script-cue hits, mute model tones (SFX policy). The two are not reconciled in writing (superseded in practice by R50).
- Voice margin: reel 1 en min 9.1 dB at the end sting and 11.3 dB at 13.7 s, below the 12 dB target; accepted by Claude to stop iteration (PL:3401). Owner did not approve that number in the log.
- Owner A/B choice (cinematic vs electronic, 0-18 s): NOT FOUND in the log.
- Gate M2 (owner preview) and Gate D preview of the score with picture: NOT FOUND in the log.
- SKILL.md "Build status" (lines 88-90) is stale: says `plan_check`, note writer, check_score not built; all were built later (PL:2798, 2817). Update the skill when reel 2 starts.
- bgm_manifest_v4.json holds placeholder values (bpm 128, lufs -30.0). Do not reuse as-is.
- Mono check (blot R43 / SKILL rule 11) for the phone mix: no log line that measures mono compatibility: NOT FOUND.
- Sonic logo asset: NOT FOUND in the reel 1 audio sources.
- Two code trees (anime_studio and anime_studio_merge) can drift (blot W6; PL:2727 log on D: not reachable from the cloud worktree). The score code lives in anime_studio_merge; the log in anime_studio.
- Opus: blot R56 forbids Opus calls until the owner says so; Reel 2 score authoring must use free models or Haiku per owner rules.

## Contradictions between sources (short)

1. Loudness: -16 LUFS (PL:805-808, 11-07; core.json then) vs -14 LUFS (PL:4175, 11-11; blot line 223).
2. Sound source: bible `style_note` "no sampled recordings" and SKILL rule 12 vs blot R45 amendment and R48-R49 (library samples allowed; sample-only route used in reel 1).
3. Serum: blot R43 and SKILL step 6 and owner PL:2728 say Serum; reel 1 used stock Ableton instruments (Drift, Electric, 808 Core) and samples (PL:3172-3193).
4. SFX: blot R43 "keep model SFX" vs blot R49(8) OPEN vs blot R50(6) mute model tones, keep script-cue hits.
5. SKILL.md build-status paragraph (lines 88-90) vs the score package and PL:2798-2817.
6. Owner rule 3 of R43 (no Ableton before M1) vs owner PL:3164 (build in Ableton before send).
