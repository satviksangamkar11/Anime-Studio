# Handoff 2026-11-17 night: Reel 3 music (on hold)

## State
- Owner verdict: all Reel 3 music versions (v9-v14 r7) sound basic. Reel 2 was better as a whole. The goal is to lift Reel 2's level to professional, not to replace it with something weaker.
- Owner direction (binding):
  - Real production loops + programming, cut and edited like a producer.
  - Cinematic orchestral, bass-heavy, hard techno kicks, Anirudh style.
  - No chants, shouts or sung hooks (a vocal texture only if it is part of a loop).
  - Library sounds may be reused, but Reel 2's score must NOT be copied with only the drums changed.
- Owner is asking Gemini for a full REPLAN FROM SCRATCH, sound selection included. Input file: `research/REEL3_MUSIC_BRIEF_FOR_SECOND_OPINION_2026-11-17.md` (2 MB). It contains:
  - sections 1-12: the brief;
  - section 13: the Reel 2 files used;
  - section 14: the catalog of all 27,920 indexed sounds.
- Packs for Gemini: `research/REEL3_MUSIC_REPLAN_PACK_LITE_2026-11-17.zip` (12.4 MiB: brief + catalog, Reel 2 final EN, Reel 3 EN picture + voice with no music at 480p, r7 sketch, reference lessons, this handoff) and `REEL3_MUSIC_REPLAN_PACK_2026-11-17.zip` (142 MB, PC only: adds the HI versions, all r1-r7 sketches, all reference videos).
- 22:40 UPDATE: Gemini's plan arrived and is saved in `research/REEL3_GEMINI_REPLAN_v15_2026-11-17.md`.
  - The plan (v15): 128.00 BPM, D Phrygian-harmonic pedal, loops in warped Simplers, 16 tracks in a fresh set, 4 programmed tracks, a 5-note hook, checkpoint 1 = bars 37-58.
  - File check: `REEL3_GEMINI_REPLAN_v15_FILECHECK.md`, 51/54 found. 2 files are renamed in the library; Low Impact - Titan is absent and needs a substitute.
- Next step: when the owner says go, build Stage M1 with strict Haiku briefs, then stop at owner checkpoint 1.

## Where things are
- Sketch work: `stories/kalika_puran_bhag1/reel3_score/ableton/score_v14/`.
  - Generators: `make_sketch.py`, `make_r3.py`, `make_r4.py`. Specs: `sketch_v14.json`, `r3.json`, `r4.json`, `r7_kick2.json`.
  - Renders: `sketch_v14_r1..r7_MUSIC_ONLY.wav` (+ VOICE_MUSIC_EN), with backups in `backup_215525/`.
  - `finish_rN.py` makes the mp3s and preview. `render_by_mouse.md` is the mouse-only render procedure for agents.
- Deliverables sent to the owner: `research/REEL3_v14_SKETCH_r1..r7_*` (music only, voice + music EN, EN preview) and `research/REEL3_HI_VOICE_ONLY_small.mp4`.
- Live set: "Reel3_music_mix_v1Reel3_music_v12_phonk", saved, 79 tracks.
  - Sketch tracks 52-79, with phonk tracks parked at fader 0 (old values in the log).
  - Old v10/v11 groups are at -inf. Voice tracks 12/13 at 0.85.
  - Master: Pro-L 2 only. r8a track EQ applied (not rendered); r8b master chain not done.
- References studied (lessons files in research/):
  - `ref_ig_*`, `ref_ig2..ig9`, `ref_glide_2026-11-17/`;
  - `ref_mixmaster_2026-11-17/` (owner guides: mix/master chain, Anirudh animation scoring);
  - `ref_ig8` (film-scorer progressions).

## Lessons (do not repeat)
1. Programmed one-shots and stock single-sample presets sound like a demo. The owner wants produced loops as the base.
2. Do not chase measurements (punch, bands, width) round after round. The AI cannot hear; agree the musical idea and sound palette first.
3. Sub-agent key presses are blocked on this PC (they get "user interrupt"), but mouse clicks work. Render by mouse: File > Export, default name, then a Bash rename after backing up every existing render.
4. MCP cannot reach the master track, create audio tracks or create groups. Plan UI steps for those.
5. Compressor sidechain at -24 dB on a full-level kick ducked the pads by about 13 dB. Keep the duck to 3-5 dB (threshold about -12 dB, ratio about 2.5).
6. Drum Buss Boom adds a long low tail: the low end grows about 5 dB and the mix sounds thin.
7. C: drive can fill up and block Live renders (Live needs temp space on C:).
