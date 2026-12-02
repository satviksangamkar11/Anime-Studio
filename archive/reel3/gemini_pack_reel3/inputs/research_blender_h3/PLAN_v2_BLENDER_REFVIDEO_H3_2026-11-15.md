# Reel 3 plan v2: minimal Blender reference video -> MiniMax H3 (revised 2026-11-15)
Evidence: video 1 Kdj9EDKz8ic (frames + transcript studied), video 2 c3c03dbd "New MiniMax H3" (frames + whisper transcript c3c03dbd_NewMiniMaxH3_whisper.txt). Owner: max 10 people, only in a summary shot; typical shot 1-3.

## What video 2 adds (Singularity V2 INT8 community fine-tune, ComfyUI)
- TEXT-ONLY fast action is NOT reliable: fights show weird hands, third character glitches, a dancer "really weird" even with motion LoRA; "good results sometimes, weird artifacts sometimes". => proves we need the Blender reference video for complex action; do not rely on the prompt.
- Good at close-ups and talking; distant faces still weak (even improved) => keep faces large.
- Prompt about 5,000 characters max; put the style in keywords (photoreal / 3D CG / cinematic CG).
- Speed on low VRAM: 8 steps with a Turbo LoRA, CFG 1, 5 s clip; 0.4 MP about 11 min, 0.8 MP 45-60 min; upscale after (DLSS node). Colour sometimes too dark even with anti-burn LoRA.
- 32 GB model file (INT8 pruned version exists). Not usable on the 6 GB laptop.

## The simple plan (per shot = 3 inputs)
1. Video 1 = Blender reference: black or flat background, checkerboard/detail floor, 1-3 colour-coded stand-ins that MOVE (the action), keyframed camera. 24 fps, 124 frames (17n+5), 9:16 540x960.
2. Pictures = identity: character sheet crop (Picture 1..2) + environment plate (last Picture). One job each.
3. Prompt = sections (subject, composition, action, camera, style, soundscape, music) naming Video 1 and each colour: "cyan stand-in = Brahma, magenta = Yoganidra; Video 1 gives layout, motion and camera only; no boxes or frames appear in the final video".

## Order of work (stop at each gate)
G0 Owner approves 016A (or changes it). No render before.
G1 Runner check (UNVERIFIED): confirm the H3 runner we use on Colab (G4) accepts a reference video input (Ref2VA / video-to-video). If not, use Layer AI Max 3D to Video or a ComfyUI Singularity ref-to-video workflow. Decide with owner.
G2 Blender kit v2: checkerboard floor, black bg, colour-coded capsule/silhouette stand-ins, camera keyframes, 124 frames. Build 2 versions of ONE complex shot: (A) wire/solid colour stand-ins (video-1 method), (B) our textured cutouts (016A method). Moving figure, not a still push-in.
G3 Pilot: run A and B for that shot, 2-5 takes each; judge: action followed? identity kept? boxes leaked? colour too dark? faces ok?
G4 Pick the winner; rewrite 21 H3 prompts in the section format; render references for 016A + 006B; run 2-unit pilot; then 5-unit POC; then the rest.
G5 Later fights: same kit; fast action needs fight/fast-motion LoRA or more takes (video 2).

## Rules from both videos
- Few stand-ins; minimal props; ground grid so camera moves read; keep subject large.
- Name every colour/reference in the prompt; forbid proxy shapes (hit-or-miss, so judge every clip).
- Budget 2-5 takes per shot; save every clip to PC/Drive at once.
- Scale camera moves ~0.7x (H3 overshoots), log amplitude.
- Give the environment plate as a reference to limit colour shift; check brightness.

## Open items
Drive link from owner (1m4JcGyCiiZo78GoKoMIhedN7M6KnqI_B): Drive connector says it needs more permissions; not read. Owner to reconnect or download/paste it.
