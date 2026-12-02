# Kdj9EDKz8ic analysed against our problem (2026-11-15)
Source: transcript only (saved in transcripts_v2/Kdj9EDKz8ic.txt). Frames not viewed. Prompt text and Blender figure details are not spoken in the video.

## What he proves (his claim: "works most of the time, not every time")
1. A Blender 3D animation used as the reference video controls BOTH subject movement and camera angle in H3 (ref-to-video).
2. His first reference: 3D animation rebuilt from his earlier 2D video, only the camera changed (background visibly moves = camera really moves).
3. Second reference: 3D space built from ONE image (Codex skill makes boxes covering the people), then manual animation in Blender.
4. Reference images are swapped per run (man, woman) and the PROMPT is rewritten for the new scene (cafe instead of street cart); the object names in the prompt are changed to match.
5. Camera keyframes in Blender: press I on frame 1, move camera (G), go to another frame, move, press I again. That is all the camera path needs.
6. Reference video is downsized so it fits 8 GB VRAM. Settings: ref-to-video, FP8, no LoRA, 6 steps, 5 s clip in 6 min 48 s.

## What fails (his own results)
- Box/proxy shapes show up in the output video; telling the prompt to switch them off is "hit or miss".
- Colour sometimes shifts to a flat animation look.
- Too many objects: camera sometimes does not move at all; moving/overlapping solid objects confuse H3.
- Rare random artefacts (Christmas decoration). He does not know the prompt fix and asks for one.

## What this means for Reel 3 (our problem: ref images + background images + minimal Blender -> H3 for complex actions)
| Need | From this video | Our action |
|---|---|---|
| Minimal Blender | Works with simple stand-ins and a keyframed camera | Keep few objects per shot: our 2.5D cutouts of 1-2 characters + plate; no extra props |
| Complex action | Subject motion is carried by the 3D animation, not by the prompt | Animate the cutout/figure motion in Blender (not just camera); prompt describes the action in the same words |
| Reference images | Swapped per run, each named in the prompt | Picture 1 = character sheet, Picture 2 = environment plate; name them |
| Proxy leakage (boxes) | Biggest failure; prompt alone not reliable | Use textured cutouts of OUR art instead of grey boxes (we already do): leakage becomes the right character, not a box. Also test a "no proxy shapes" line, but do not rely on it |
| Camera not moving | Happens with many objects | Few objects; check amplitude on a pilot; render a visible ground/background detail so the move reads |
| Colour shift to flat look | Happens sometimes | Give H3 the environment plate as a reference image; judge each output; allow reruns |
| Hardware | He runs the open FP8 model on 8 GB with a downsized reference | Our RTX 3050 is 6 GB: use Colab (G4 proven) or Layer AI; downsize the reference video the same way |
| Reliability | "Most of the time", not always | Budget 2-5 takes per shot; pilot before the batch |

## Caveats (honest)
- This is the open ComfyUI H3 setup; the hosted MiniMax H3 may behave differently.
- His subjects are real-looking people, not stylised Solo-Leveling gods with 4 faces/multiple arms: untested for us.
- He gives no prompt wording and no numbers (no scoring); every claim is his narration.

## Next (needs owner)
1. Owner approves the 016A reference video (or tells me what to change). It is a still-cutout push-in; to test COMPLEX ACTION the pilot should also animate the figure.
2. Owner picks where to run (Colab or Layer AI). No run before that.

## UPDATE: owner supplied the video file; frames studied (ffmpeg contact sheets, 854x480, 573 s)
What the frames show (seen, not narrated):
- The reference video is NOT textured figures. It is thin COLOURED WIREFRAME BOXES (cyan = man, magenta = woman, yellow = cat/small object, red = cart) moving on a black background with a CHECKERBOARD floor. One box per subject; boxes move and the camera moves.
- Colours are tied to names in the prompt (text labels man / cat / etc. on the first slide). In ComfyUI the reference video loads as "Video 1", plus 2-3 reference IMAGES (scene still + a picture per person).
- Codex prompt example for the guide: "3D motion guide, 5 dancers..., 2 at the back, 3 in front, background New York street, 5 s, 4:3, 720p". Result: 960x720, 24 fps, 120 frames, checkerboard floor, focal length 35 mm.
- The ComfyUI prompt text has sections (subject definition, composition, evaluation/attribute, detailed description, overall soundscape, non-diegetic music). It says Video 1 gives only layout and motion; images give identity. Text too small to copy exactly.
- Output (cafe): the cyan wire box turned into a dark metal frame/arch with a garland around the man = the "Christmas decoration". So proxy leakage = the box becomes a physical frame object in the scene.
- Cafe result keeps the two people and a camera move, but people/identity come from the reference images, not the boxes.

Owner decision (2026-11-15): we do NOT have many people. Max 10, only in a summary shot; typical shot 1-3. So "too many objects" is not our main risk.

Plan implication (simple): per shot = 1-3 stand-ins + checkerboard/detail floor + animated camera; colour-code each stand-in and name that colour in the prompt; give identity only through reference images; keep stand-in shapes closer to the character silhouette than a plain box so leakage matches the character. Test both: wire-box stand-ins (his method) vs our textured cutouts (016A method) on the same shot.
