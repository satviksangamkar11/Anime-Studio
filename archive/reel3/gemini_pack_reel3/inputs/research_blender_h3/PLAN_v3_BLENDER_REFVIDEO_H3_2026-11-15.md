# Reel 3 plan v3: Blender clay reference video -> MiniMax H3 (supersedes v2; 2026-11-15)
Sources (all transcripts saved in transcripts_v2/): Q2oVBVQNQ_U Mickmumpitz (most complete workflow), Kdj9EDKz8ic (wire-box method, frames studied), iRG44lC6yeo Veteran AI (camera vs motion), c3c03dbd/yy_tzVmwCIY (Singularity V2 test: text-only fast action unreliable). Owner: max 10 people, only in a summary shot; usual shot 1-3.

## The kit (per shot, 3 inputs + optional audio)
1. VIDEO 1 = Blender playblast ("clay"): Workbench engine, Matcap grey, optional Cavity/Outlines; low-poly stand-ins that MOVE (the action) + animated camera. Optional second pass: flat black + white outlines (gives H3 more freedom, avoids clay look; low-poly spheres marking an explosion made the output explosion look like spheres, so keep markers minimal). Floor: grid/checker or detail (white backdrop made the camera "slide"). 24 fps, length 17n+5 (e.g. 124), 9:16.
2. IMAGES = identity + place. Merge ALL references into ONE image (character(s) + environment) with an image-edit model, using the first Blender frame as layout (Mickmumpitz: Flux Klein 9B); fewer inputs = faster and less confusion. For us: Flow (Nano Banana) can do this merge.
3. PROMPT (up to ~5,000 chars; style keywords such as "3D CG / cinematic CG"): name every input and its job: "Video 1 = untextured grey clay render from Blender: layout, staging, animation only. Picture 1 = <character/place>." Say which colour/stand-in is which character. State who makes the motion: "the viewpoint change is made by the CAMERA, the character stays ..." and describe the camera path in detail (Veteran AI: first run ignored the path; second run with precise path worked). Add "no boxes, proxy shapes or frames appear". Optional timeline and an audio/foley/music prompt.
4. AUDIO (optional, BIG for us): give an audio file the SAME LENGTH as the clip + the reference image + a prompt that the character is talking -> H3 makes the mouth talk, even on stylised/3D characters, from a Blender scene where the mouth does not move. => our missing Yoganidra open/mid mouth art is NOT needed for dialogue shots; feed the Hindi/English voice line instead.

## Settings (from videos)
- Pruned model ~12 GB (full ~32 GB). Speed LoRA: 8 steps (4 degrades); 20 steps = max quality, bypass speed LoRA/EasyCache. Low-res base then upscale (2K/4K).
- Run places: Colab G4 (proven for us) or RunningHub / Layer AI. 6 GB laptop cannot.
- Limits: extreme camera moves still break; model only understands reference images (no depth/pose control); darker colour sometimes; distant faces weak; fast fights need fight/fast-motion LoRA or more takes.

## Fights later (owner's long-term goal)
- Veteran AI route: film a real person acting -> SAM 3D Body (mocap) -> FBX -> Blender -> camera on a Follow-Path spline -> clay render -> H3. Multi-person: export each person by track index 0..n, import each FBX, place by hand. Or hand-animate simple stand-ins. Not needed for Reel 3.

## Order of work (gates; no run before owner go)
G0 Owner approves 016A (or changes it).
G1 Verify our Colab H3 runner accepts a reference video and audio input (UNVERIFIED). If not: ComfyUI Singularity/H3 ref-to-video workflow on Colab, RunningHub, or Layer AI. Owner chooses.
G2 Blender kit v3: Workbench matcap clay + grid floor + capsule stand-ins + camera on a spline; ONE complex shot with a moving figure. Render 3 versions: (A) clay, (B) outline pass, (C) our textured cutouts (016A method).
G3 Merge refs into one image in Flow; write the prompt (sections, names, camera sentence). Pilot A/B/C, 2-5 takes each; judge: action followed, identity, leaked shapes, camera, brightness, lip sync if a voice line is used.
G4 Winner -> rewrite 21 prompts, 2-unit pilot (016A, 006B), 5-unit POC, then the rest.

## Open
- Drive file from owner (1m4JcGyCiiZo...) unreadable (connector permission): owner to attach/download.
- Not read yet in full: trigmv53ZuI, psEtMEct_SA, OUuYKiX1mLQ, YXDc3E_bq3E, d_wEd-fZcdg_new (older notes exist); JA/FA transcripts (NCdxWhHC3ok, 2UD9pUR5kdk, _x2NaJnl1_Q) need translation.
