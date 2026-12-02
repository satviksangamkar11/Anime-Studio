# Reel 3 plan v4: combined (Kdj9 wire-box video + Singularity V2 video + owner workflow + web research). Supersedes v3. 2026-11-15
Facts behind it: SINGULARITY_V2_RESEARCH_2026-11-15.md; transcripts in transcripts_v2/. Owner: max 10 people, only in the summary; usual shot 1-3.

## What the two videos give, merged
- Kdj9 (Blender -> H3): stand-ins are simple coloured boxes on a checkerboard; colours named in the prompt; identity from reference images; failures = leaked boxes, flat colour.
- Singularity V2 video: the model we would run (pruned INT8 ref2va), settings (8 steps with a Turbo LoRA, SelfLift sampler, Veda sparse attention, DLSS upscale), prompt style. Verdict: strong for close-ups/talk, weak for fast multi-person action driven by text alone.
- Together: our shots are slow and contemplative with 1-3 characters, so the model suits us; use the Blender reference ONLY where motion or camera matter, and use a plain prompt + merged image for simple close-ups and dialogue.

## Shot types (decide per shot)
T1 Dialogue / close-up (most of Reel 3): no Blender. Ref2V with ONE merged reference image + the ElevenLabs audio line (same length as the clip) + prompt. Mouth movement comes from the audio, so no mouth-state art is needed.
T2 Camera-move shot: Blender grey/grid scene with only the CAMERA animated (stand-ins static or lightly animated) + merged image + prompt saying the camera makes the motion and describing the path.
T3 Action shot (Vishnu/Madhu-Kaitabha beats, god movement): Blender stand-ins that MOVE (boxes/capsules, colour-coded) + camera spline + 1-2 merged images + six-part prompt. Max 3 stand-ins; if hard, split into two shorter clips.
T4 Summary / many-person shot (max 10): ONE plate or wide image; slow camera only.

## Input kit
1. Video 1 (T2/T3): Blender Workbench, Matcap grey (or flat colour per stand-in), optional outline pass, grid/checker floor, camera on a spline; 24 fps; 124 frames (17n+5; or 107/141); 9:16; reference length 2-15 s. Scale camera moves to about 0.7x (H3 overshoots). Minimal markers (they leak).
2. Image(s): ONE merged image per shot (character + environment, made in Flow from the first Blender frame). Character-sheet crops as extras only if identity drifts (max 2-3 refs, one job each).
3. Audio (T1): ElevenLabs line, exact clip length.
4. Prompt: six-part structure (subject_definitions, summary, retention_analysis, detailed_description 350-500 words, overall_soundscape, non_diegetic_music), style keywords ("3D CG ..." / "cinematic CG ..."), roles named, camera sentence, "no boxes or proxy shapes", avoid list. Our 3-part h3_prompts_r3_v1.json stays for T1/T4.

## Run settings (first guess from the videos; verify in the pilot)
Model Singularity V2 pruned INT8 ref2va (19.6 GB); 8 steps + turbo LoRA; CFG 1; Veda sparse attention; SelfLift sampler; face close-ups add the facial-realism LoRA; upscale to 2K at the end; 0.6-0.8 MP for finals; 20 steps for maximum quality. Colab G4 (proven for us). Check first: the runner/workflow must have a VIDEO input node.

## Gates (owner decides each; no run before the G1 answer)
G0 Owner approves 016A or says what to change.
G1 Where to run + workflow source: (a) ComfyUI on Colab with Mickmumpitz's free ref-video workflow + Singularity V2 pruned; (b) a hosted H3 ref-to-video service (fal, Runware, Segmind, RunDiffusion, Layer AI); (c) our current Colab runner IF it takes a reference video. Owner picks after I verify (c).
G2 Build Blender kit v4 + ONE T3 test shot with a moving stand-in.
G3 Pilot: (A) grey clay, (B) outline pass, (C) wire boxes, (D) textured cutouts, 2-3 takes each; judge action, identity, leakage, camera, brightness, lip sync from audio.
G4 Winner -> prompts for 21 units by shot type, 016A + 006B pilot, 5-unit POC, then the rest.

## Cuts (simplicity)
- No Flow start/end keyframes (cannot combine with a reference video in one request; they morph).
- No mouth-state art for dialogue: use the audio route.
- No mocap for Reel 3.

## CORRECTIONS after reverse engineering the 1080p Mickmumpitz video (see REVERSE_ENGINEER_MICKMUMPITZ_1080_2026-11-15.md)
- T1 dialogue shots are NOT video-free: the voice only works as the audio track of Video 1 (ref_video_audio_0); a standalone audio input does nothing for speech. Mux the ElevenLabs line into a static/slow-camera clay clip of about the same length; render 2 seeds.
- Stand-ins: plain articulated mannequins (clean) vs boxes (leak) - test both.
- Canvas 768x1344 for 9:16; clay pass 24 fps; length on the grid 90/107/124/141/158/175/192; ONE reference video per run.
- Look plate = a style still (our Solo-Leveling frame / merged image), not a clay frame.
- Prompt = the verbatim template in the reverse-engineering file.
