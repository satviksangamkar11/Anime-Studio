# Reverse engineering Mickmumpitz "This new AI Render Engine is amazing!" (Q2oVBVQNQ_U, 1080p, 2026-08-12)
Source file: videos_1080/Q2oVBVQNQ_U_mickmumpitz_1080.mp4 (1920x1080, 24 fps, 92 MB). Frames read at 1080p (workflow chapters 01:55-08:35). The free workflow file itself is on Patreon (post 166463119) and is NOT in hand; everything below is read from the screen. Not yet read: example scenes (09:06-13:10) frame by frame.

## 1. Workflow layout (ComfyUI, 6 groups)
1 LOAD MINIMAX H3 MODELS, 2 SPEED, 3 SETTINGS, 4 INPUT, 5 RENDER, 6 OUTPUT.

## 2. Models (names shown in the Missing-Models panel and loader nodes)
- Diffusion: minimax_h3_ref2va_pruned_int8_convrot.safetensors (about 21 GB, "diffusion_models"); weight_dtype default.
- Text encoder: qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors (CLIP loader, type minimax).
- VAEs: minimax_h3_video_vae_fp16.safetensors and minimax_h3_audio_vae_fp32.safetensors.
- Speed LoRA: minimax_h3_turbo_v4_step600_ema_pruned_comfyui.safetensors (620 MB, strength 1.0): "lets you render in 8 steps instead of 20".
- Custom node pack to install: ComfyUI-VideoHelperSuite (video loader).
- A lighter pruned build is also offered for old GPUs (about 12 GB).

## 3. Speed group
LoRA (above) -> MiniMax H3 Sigma Shift (shift_video 12.0, shift_audio 5.0, BETA) -> EasyCache (reuse_threshold 0.20, start_percent 0.15, end_percent 0.95). Bypass all (Ctrl+B) and use 20 steps for maximum quality.

## 4. Settings group
steps 8 (20 without the LoRA); seed 11111, control after generate FIXED. Sampler: SamplerCustomAdvanced + RandomNoise, BasicScheduler scheduler "simple", denoise 1.00, KSamplerSelect "res_multistep". Preview during sampling shows a blurry low-res image (progressive); makes sampling a bit slower.
Resolution: nothing to set. Canvas is read from the CLAY VIDEO's aspect ratio (not what you type; a wrong size gives a zoom that cuts edges, no letterbox). H3's internal rule: short edge 768, capped at 768x1344, rounded to 32. Table on screen: 1920x1080 -> 1344x768; 1080x1920 -> 768x1344 (our 9:16); 2048x2048 -> 768x768; 3840x1600 -> 1568x640. Feed a sane pass size (1920x1080 plenty): the loader reads native resolution first, a 4K pass wastes RAM.

## 5. Input group
- CLAY VIDEO (VHS Load Video): force_rate 24, custom_width/height 0, frame_load_cap 0, skip 0, select_every_nth 1. Example clay: pink/brown articulated MANNEQUINS on a plain light-grey gradient, 1920x1080, 24 fps, frames 1-169 in Blender (MPEG-4 container).
- Length node: "length -> 17k+5 grid" = max(5, a - ((a-5) % 17)). Length is read from the clay video and rounded DOWN to the grid: 90, 107, 124, 141, 158, 175, 192, 209, 226, 243 ... 362. Rounding down so the reference covers the whole clip; the tail beyond the grid is dropped, so trim the pass to a grid value first. Clay pass MUST be 24 fps (30 fps gets squeezed in time and motion won't match).
- LOOK PLATE 1/2 (reference images, ref_image_0..3): "The look plate is a still, NOT a frame from the clay video. It shows what the material should look like, not how the scene is built." His demo used a crude flat childlike drawing (blue sky, green hill, pink dress) as a look plate and the model re-rendered the mannequins in that style (Pixar-like characters in an Italian alley).
- AUDIO node (default OFF): when ON it feeds ref_video_audio_0, i.e. it HANGS OFF THE FIRST REFERENCE VIDEO. "A voice only carries over that way. As a standalone ref_audio it does not. The input exists, it just does nothing for speech." Make the clip about as long as the recording (much longer: the model repeats the line to fill the silence). Speech start scatters with the SEED, not the prompt (same line started at 1.3, 2.0, 3.0 s): render dialogue on two seeds and pick. You can also use the clay video's own sound track and skip this node.
- MiniMax H3 Reference to Video node inputs: clip, vae, audio_vae, ref_image_0..3, ref_video_0, ref_video_1, ref_video_audio_0, ref_video_audio_1, ref_audio_0. Author's rule: load only ONE reference video.

## 6. Prompt template (verbatim structure, from the PROMPT box)
"<Video 1> is an untextured grey clay render from Blender, it defines layout, staging and animation.
Follow the composition, subject positions and timing of <Video 1> exactly, frame by frame. Keep the geometry, layout and animation unchanged and give them material, colour and lighting from the description below.
[scene + subject description, e.g.: Two athletes leaping across a sunlit concrete courtyard. The athlete on the left is a man in a grey tank top ... The athlete on the right is a woman in a blue running top ... Dust puffing on landing, hard midday light, photorealistic sports photography.]
Timeline:
[0s-6.58s] <what each subject does, continuously, for the whole clip>.
The camera move comes entirely from <Video 1>. Match its path, speed, height and framing exactly, frame for frame. One continuous take.
Audio: <sounds, present for the whole clip>.
Keep the geometry, layout and animation of <Video 1> unchanged. Render every frame fully. No on-screen text."
(Timeline ends at the clip length, e.g. 6.58 s for 158 frames.) He recommends having an LLM write/adapt this from the template.

## 7. Output group
Save Video, filename prefix video/MICKMUMPITZ_H3_COMPARE; side-by-side compare (clay left, render right) at the clay video's size; sound included.

## 8. Blender side (from the video, 03:50-04:30)
Render engine Workbench, Lighting/Color = MatCap (clay), optional Cavity and Outlines; Output: 1920x1080, 100%, 24 fps, Media Type Video, MPEG-4 container, saved as video directly. Optional extra "outline pass": MatCap -> Flat, colour black, outlines white (gives H3 more freedom to fill in between; helps when markers like low-poly spheres would leak). Frame range e.g. 1-169 (grid value).

## 9. What this changes for Reel 3 (corrections to PLAN_v4)
1. DIALOGUE NEEDS A VIDEO. Voice lines do not work as a standalone audio input; the audio must ride on Video 1 (ref_video_audio_0). So T1 dialogue shots still need a Blender clay clip (static/slow camera is fine) with our ElevenLabs line muxed into it as its audio track, about as long as the line; render on 2 seeds (speech start varies). The mouth-state art is still not needed.
2. Stand-ins are plain MANNEQUINS, not boxes: use a simple posable humanoid clay figure in Blender (a mannequin/rig). Boxes are the leaky option (Kdj9); the mannequin is the clean option (Mickmumpitz). Test both.
3. Our 9:16 canvas = 768x1344 (render the Blender pass at 1080x1920 or 768x1344; short edge 768). 
4. Look plate = a STILL that shows the target look (our Solo-Leveling style frame / merged character+environment image), not a Blender frame.
5. Lengths: 90, 107, 124, 141, 158, 175, 192 frames ... trim the clay pass to one of them; 24 fps only.
6. One reference video only per run. 
7. Run settings to copy: Turbo LoRA v4, 8 steps, seed fixed, res_multistep/simple, sigma shift 12/5, EasyCache 0.20/0.15/0.95; 20 steps without speed-ups for finals.
8. Model: his workflow loads the ORIGINAL H3 ref2va pruned int8 convrot (about 21 GB). Singularity V2 pruned (Abiray, 21.0 GB) is a drop-in candidate; compare both in the pilot.
