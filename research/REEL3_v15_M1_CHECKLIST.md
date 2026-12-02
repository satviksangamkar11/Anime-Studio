# Reel 3 v15 — Stage M1 checklist (bars 37-58, 67.50-108.75 s)
Source plan: research/REEL3_GEMINI_REPLAN_v15_2026-11-17.md. Set: Reel3_music_v15_master.als (128 BPM, 4/4).
Grid: beat = s * 128/60. Bar N starts at beat 4*(N-1). Bar 37 = beat 144 (67.5 s), bar 40 = beat 156 (73.125 s),
bar 55 = beat 216 (101.25 s), bar 57 = beat 224 (105.0 s), bar 59 = beat 232 (108.75 s).

## Decisions taken (log as DECISION)
- D1 Pre-drop vacuum = 0.45 s (skill rule 7 max), not a full beat: music cuts at 72.675 s (beat 155.04), not 72.656 s.
- D2 Divine-reveal rule (skill rule 8) vs plan's techno drop on Yoganidra: owner chose the Anirudh mass drop for v15; keep, flag at checkpoint 1.
- D3 Titan hit (missing file) is at 119 s, outside M1: no substitute now.
- D4 Two on-disk name fixes from FILECHECK: "Low Impact - Character - Forgotten", "Trumpet - Crescendo Growl - Drop (D)".

## Prep
- [x] C: 14.82 GB free (WSL moved to D:, caches cleared)
- [x] Fresh set saved, only VOICE EN + VOICE YOGANIDRA left, tempo 128
- [x] Voice clips unmoved after tempo change (warp off, checked on ruler)
- [ ] Read LESSONS ref files (ref_ig*, ref_mixmaster) - key rules already in score-reel skill READ FIRST

## Build (Haiku medium agents, AbletonMCP only, no key presses)
- [x] A1 Tracks 03 P_KICK_TECHNO, 05 L_PERC_INDIAN, 07 P_SUB_808, 08 L_BASS_SYNTH: create MIDI tracks, Simpler per loop, warp on
- [x] A2 Tracks 09 L_STRINGS_MAIN, 10 L_HOOK_BRASS, 11 L_HOOK_SHEHNAI, 13 L_BRAAMS_HORNS
- [x] A3 Tracks 12 P_HOOK_SERUM + 14 P_BRAAM_SUB_SAW (Serum 2 patches per plan)
- [x] A4 MIDI clips at exact beats for bars 37-58 per plan map (kick 4/4 bars 40-58; hook in gaps only; strip under Yoganidra 86.33-89.87, 96.71-100.54)
- [x] A5 Pre-drop: snare roll bars 37-39, run-up, riser; cut at 72.675 s
- [x] A6 Climax 101.25-108.75: full hook, micro-vacuum before 105.0, double-up at 105.0
- [ ] A7 Faders per plan table; sidechain 3-4.5 dB only (thresh ~-12, ratio 2.5); S/C Listen OFF

## Cross-check (main)
- [x] Every clip start = planned beat (read back arrangement)
- [ ] Nothing bright under voice windows
- [ ] RULE 69 pre-render: mute/solo/fader per track
- [x] NO RENDER (owner 11-17): owner listens inside Ableton
- [ ] OWNER CHECKPOINT 1 — tell owner "ready, play from bar 37"; stop
