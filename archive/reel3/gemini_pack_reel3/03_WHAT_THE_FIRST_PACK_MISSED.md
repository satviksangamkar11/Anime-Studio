# What the first Gemini/Kimi Reel 3 pack got wrong or missed (do NOT repeat)
Source: our checks of pack_reel3_v442 and the session log of 2026-11-15.

1. WRONG ROLE FOR BLENDER. The pack built a 114 KB "2.5D cutout" Blender script that renders finished-looking shots from flat cut-out planes. Blender is now ONLY a clay reference video. No cutouts, no mouth sprites, no mattes, no textures, no lights.
2. WRONG BLENDER API. It used Blender 4.x calls (EEVEE_NEXT, scene.node_tree, action.fcurves, blend_method) on our Blender 5.2.3, and sandbox asset paths. It could not run without a rewrite.
3. BAD ASSETS. Tiny character crops (53x153 px figures cut from 1024-wide sheets), no alpha masks, Yoganidra mouth MID/OPEN art did not exist, 16 weak cutouts. Not needed any more: identity comes from full sheets and look plates.
4. FRAME COUNTS. gen_frames 120 is invalid (valid = 107+17k). The pack trimmed unit 011 to 86 frames though its slot was 108 (22 frames short in the whole reel). Units shorter than 4.46 s were still given 107-frame renders without a trim plan.
5. CAMERA NUMBERS WERE WRITTEN FOR FLAT PLANES. Figure planes were centred at Z=1.0, 24 mm lenses made faces about 40-60 px, 016B at 135 mm cut the head, two-person staging put both heroes at the same depth 0.44 m apart (001 had Kamadeva and Rati mirrored against the prompt text), 006A (truck, only 0.16 m = about 2 degrees) and 013 (look-at drifting) were weakly specified. Treat the pack camera numbers as STARTING values only.
6. TIMING BEFORE VOICES. Speech windows were set at up to 3.2 words per second before any voice existed. Real voices need 2.4-2.9 w/s for gods and about 2 w/s for the narrator on the Reel 2 model: the timeline was re-locked (voice-first), reel now about 103.7 s.
7. HOOK AND LINES. The hook in the pack text (v3 vs v4.4) was inconsistent; lines were cut to fit and lost meaning. Final lines are now frozen (v5.1): do not touch.
8. PROMPT HYGIENE. Blank lines inside prompts; negative phrasing; "Blender" / "capsule" words that can leak into the picture; mouth modes tied to missing art (LOCKED_CLOSED, PHONEME_ALIGNED, EYESWAP, TIMELAPSE as "Blender" modes). Eye swap (011), time-lapse (008B), seasons (010) and the Shiva memory (003) are PROMPT-ONLY effects now.
9. NO VOICE/AUDIO PLAN FOR H3. No audio-mode choice (A/K/S), the runner refused reference videos that carry audio, no handling of the one-sentence block 015A+015B, no 013N+013B pair, no per-unit audio window.
10. NO IDENTITY BUDGET. Brahma (4 faces) is in 10 units; Yoganidra must keep exactly 4 arms; environment plates contain no characters; no look plates were planned; max 2-3 reference images per unit with one job each was not enforced.
11. NO PILOT / POC / QC. No pilot plan, no five-unit proof of concept, no character board, no rubric for leakage of placeholder shapes, camera overshoot, identity drift, colour drift, mouth sync, SFX survival.
12. SCOPE DRIFT. The pack assumed Marathi in the finals; Marathi is parked (finals EN + HI).
13. PACK FILE FACTS. The prompts JSON had 21 units with Gemini-invented per-unit mouth modes and eye-swap/time-lapse generation modes; the score plan fixed 7 macro arcs and 20 seam bridges (the owner now wants 4 music cues by scene, not per cut; music is a separate later step: do not touch it here).

## Things that must be present this time
- A look-plate plan (merged character+environment still per unit) built from Blender frame 1.
- A prompt per unit that names Video 1 / Picture 1 / Picture 2 and says the camera makes the move.
- Two prompt variants for the 5 speaking units.
- A review of our unit JSONs against the timeline (frames, grid, speaking windows).
- A continuity table and a QC rubric.
- A run manifest per unit: reference video, images, audio file, mode, frames, seed policy (2-3 takes), settings.
