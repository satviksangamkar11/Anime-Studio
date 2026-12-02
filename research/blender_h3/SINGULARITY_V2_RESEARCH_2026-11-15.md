# Singularity V2 + H3 reference-to-video: research (2026-11-15)
Sources: owner's workflow file "singularity patreon.json" (Drive, read in the browser tab), video c3c03dbd / yy_tzVmwCIY transcript, comfyui-wiki V2 news (2026-10-22), HF card WarmBloodAban/Minimax-h3_Singularity, RunDiffusion H3 prompt guide, minimaxh3.co reference-to-video guide, web search (fal, Runware, Segmind, Capcut, RunComfy).

## 1. What Singularity V2 is
- Community fine-tune (fusion of H3 ref / fl / b25-49 checkpoints) of MiniMax H3; T2V, I2V, Ref2V, V2V in ComfyUI. License on HF card: Apache-2.0. V2 released 2026-10-21.
- Files (comfyui-wiki): v2 int8 31.7 GB; v2 PRUNED int8 19.6 GB; v2 bf16 61.7 GB; no 4-bit V2 (V1.3 w4a8 11 GB stays V1.3). A community pruned/W4A8 V2 (12.5 GB) is reported by AlphaSignal, date unconfirmed.
- V2 changes: wider action coverage, stronger prompt adherence (prompt up to ~5,000 chars, a ceiling), audio-reference fix (an audio clip can adjust the character's colour tone), better style rendering when the style is named. Unchanged: HDR/less blur, distant-face restoration, less skin gloss, melee/VFX motion, camera response.
- Style keywords (HF/wiki): photoreal "photorealistic, natural lighting, realistic textures"; 3D CG "3D CG, detailed materials, stylized 3D rendering"; cinematic CG "cinematic CG, cinematic lighting, film-quality rendering".
- Speed LoRA: minimax_h3_ref2v_turbo_4step_v0.1 (4 steps; the video author uses 8 steps for quality).
- Video author verdict: use it for close-ups and talking; fast action not ready (weird hands, third character glitches, dancer bad).

## 2. The owner's workflow file (13 top nodes + 2 subgraphs): what it really is
- It is an IMAGE/TEXT-TO-VIDEO graph (MiniMaxH3ImageToVideo node), NOT a reference-video graph: no video-loader node found in the 13 nodes or the subgraphs. Six preset prompt groups: P1 FIGHT, P2 Rainy night in Tokyo, P3 The perfect pasta, P4 close up, P5 samurai, P6 horse.
- Model: Minimax-h3_Singularity_ref2va_v2_Pruned_int8; text encoder Qwen3-VL-32B GGUF Q2_K; video VAE int8; audio VAE fp32; 16:9 at 0.8 MP (1216x672 / 1344x768); duration 5 s -> 124 frames via max(5, round(s*24)) rounded up to 17n+5 (matches our rule); 24 fps, h264 crf 19.
- Sampler: SelfLiftH3Sampler (progressive: low-res then latent upscaler 3D) + BasicScheduler beta 8 steps, euler, CFG 1; LoRAs: taomate_h3_3step, turbo 8-step, facial-realism-closeup; VedaSparseAttention; DLSS5 enhance to 2K at the end. Needs custom nodes ComfyUI-RH-DLSS5 and facok/comfyui-SelfLift.
- Timings (0.4 MP 11 min; 0.6 MP 25 min, 21 min with Veda; 0.8 MP Veda 45-60 min) are for the author's machine.
- Prompt styles inside (useful for us): (a) 4-shot storyboard with timecodes and a camera line; (b) close-up "integrated_multimodal_description: [Shot 1] ... speech in <d>[English] text</d> ..." + overall_soundscape + non_diegetic_music (same 3-part format our h3_prompts_r3_v1.json already uses); (c) samurai: "For the target video, at 0.00 seconds ... <Picture 1> (from [Shot 1]) is fully referenced", time-coded Key Actions, a camera line ("smooth lateral tracking ... subtle five-percent push-in; no cuts, camera shake, orbiting"), constraints and an avoid list.
- So the owner's file helps with settings and prompt style, but it does not contain the Blender reference-video input. The reference-video graph is Mickmumpitz's workflow (free, linked in his video description), which we do not have yet.

## 3. H3 reference-to-video facts (third-party docs; MiniMax's own model card not read)
- API limits: up to 9 reference images, 3 reference videos, 3 reference audio clips, 12 files total; ref video/audio 2-15 s each; output 4-15 s; 768P or 2K; prompt required. RunDiffusion says up to 5 images and a prompt up to 7,000 chars; Segmind lists 4 images + 1 video.
- Ref-to-video CANNOT be combined with start/end-frame generation in one request. So a Blender reference video and Flow keyframes cannot be used together.
- A reference video can give motion, camera, cuts, pacing, timing, voice. Video 1 can be the movement and Video 2 the camera. Name every input with ONE job each: "Image 1 defines the character... Video 1 defines the camera path." Separate subject motion and camera motion into two instructions.
- Prompt order: visual direction, reference roles, opening scene, action in playback order, ONE main camera behaviour per shot, dialogue/sound, ending.
- Six-part structure for complex reference tasks: subject_definitions, summary, retention_analysis (labels fully_preserved / partially_preserved / attribute_transfer / weak_reference), detailed_description (about 350-500 English words), overall_soundscape, non_diegetic_music. The Kdj9 video's on-screen prompt node uses these sections.
- Voice: reference video audio gives timbre/delivery only; map the voice to a speaker ID (S1); write new dialogue; keep lines short. Our own ElevenLabs lines can instead be given as an audio reference (Mickmumpitz: same length as the clip).
- Hosted providers listing H3 ref-to-video: fal.ai (H3 Max camera controls is image-to-video with keyframed orbit/dolly/elevation), Runware, Segmind, RunComfy (camera-motion LoRA), Picsart, RunDiffusion, Layer AI.
- Recommended test order: one image + simple action + slow camera; then one motion/video; then voice; then one extra complexity at a time.

## 4. Gaps / unverified
- MiniMax's own model card; hosted prices for ref-video runs (except Layer AI: 6.34 CU/s, min 31.7).
- Whether our Colab runner or a hosted API takes a reference VIDEO.
- Mickmumpitz's workflow file not obtained.

## 5. Abiray pruned V2 build (HF Abiray/Minimax-h3-Singularity-V2-Pruned; fetched 2026-11-15)
- Files: Minimax-h3_Singularity_ref2va_v2_Pruned_int8.safetensors 21.0 GB ("lossless", INT8 backbone, pruned AdaLN) and Minimax-h3_Singularity_ref2va_v2_Pruned_w4a8.safetensors 12.5 GB (asym W4A8 INT8, low-VRAM). Confirms the 12.5 GB W4A8 V2 exists (earlier only reported by AlphaSignal).
- This is the file the video author's workflow loads (Pruned_int8). Method: 51 AdaLN modulation modules projected to rank 8, -13.03 B params, about 13 GB saved; norms/timestep/heads kept FP32/BF16.
- Load: ComfyUI/models/diffusion_models/ with native INT8 loaders or comfyui-mixed-quantizer nodes; pair with Qwen3-VL text encoder + MiniMax-H3 video and audio VAEs. Compatible with pruned H3 LoRAs / PowerLoRA stack.
- Not stated on the page: VRAM, steps/CFG/resolution, date, known limits, how the reference video/audio input is used, a workflow file.
- LICENSE CONFLICT: this page is tagged "MiniMax H3 Community License Agreement" (minimax-h3-community); the original Singularity card says Apache-2.0. Read the H3 community licence before any commercial use of Reel 3.

## 6. Mickmumpitz video description (yt-dlp metadata read 2026-11-15; video "This new AI Render Engine is amazing!", 2026-08-12)
- FREE WORKFLOWS: https://www.patreon.com/Mickmumpitz/posts/166463119 (free post, Patreon; needs the owner's Patreon login to download)
- Advanced workflows + example files: https://www.patreon.com/Mickmumpitz/posts/166464561 (paid)
- ComfyUI install guide: https://mickmumpitz.ai/posts/comfyui-getting-153738117?l=de-DE
- Model: https://huggingface.co/MiniMaxAI/MiniMax-H3 ; ComfyUI files: https://huggingface.co/Comfy-Org/MiniMax-H3
- Description claims: no ControlNet, no LoRA training, no depth/edge extraction; load playblast + reference images + prompt; any style (photoreal, anime, painted, claymation); sound generated incl. your own dialogue; "only ever load ONE reference video" (his tip, explained in the video).
- Note: his video is dated 2026-08-12 (original H3, before Singularity V2 of 2026-10-21).
