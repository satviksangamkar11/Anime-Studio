# MiniMax H3 official sources: Blender blockout check (B)
Date: 2026-11-13. Method: WebFetch of each link; claims marked UNVERIFIED where the fetched text did not state them. "not stated" = absent from fetched text.

## Summary of model variants (across sources)
- H3 (video): open checkpoints H3-Base-FL2VA (text / first-last frame) and H3-Base-Ref2VA (omni-reference). H3-Regenerate-2K and H3-Context-IR are hosted only, not open-sourced.
- H3-Max: not found on any fetched page.
- H3-Image: an IMAGE model, not video. Platform lists MiniMax-H3-Image (text-to-image, image edit, 1-16 reference images) and MiniMax-H3-Image-Highspeed. Not relevant to video reference input.

---

## 1. https://www.minimax.io/blog/minimax-h3
- Fetched: YES.
- What it is: MiniMax Research announcement dated 2026-07-31, "a general-purpose multimodal generation model".
- STRUCTURE: Multimodal context understanding; H3 Use Cases; Design Philosophy; From Specialized to General-Purpose; Technical Choices (H3-Contextual Omni Representation, H3-VAE, H3-Omni Transformer, H3-In-context Regeneration); Vision and What's Next.
- Key facts: default 2K; "up to 15 seconds at 2K". Inputs: text, images, video, audio, "unified context". Example uses Video 1 for camera movement ("Reference the Hitchcock camera movement from Video 1") and lists "V2V motion transfer". Native stereo audio, jointly modelled.
- Pricing: no absolute price. "Less than a third of mainstream models" per second at 2K (relative claim only).
- Weights: promised "in the coming days, subject to applicable laws"; licence name not stated.
- Known limits (company): multimodal understanding has "significant room to improve"; full tech report "soon".

## 2. https://github.com/MiniMax-AI/MiniMax-H3
- Fetched: YES.
- What it is: open release repo. "General-purpose, omni-modal generative system", native stereo audio. Holds model components, deployment guidance, prompt skill, API/app links. Context-IR and 2K modules NOT open-sourced.
- STRUCTURE: Prompt Writing Skill; Online API; Online App; System Overview (Model Variants, Input Specifications); Model Architecture (H3-Context-IR, H3-Base with H3-Encoder/H3-VAE/H3-Omni-Transformer, H3-Regenerate-2K); Recommended Workflow (Local H3-Base, Full 2K Workflow, Prompting Guidance); License; Contact.
- Key facts: duration 4-15 s; shorter side 768 px default; 2K only via H3-Regenerate-2K (hosted). 24 fps. Audio 32 kHz stereo. Aspect 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 (non-exhaustive).
- Ref2VA limits: images <= 9; videos <= 3 clips, each 2-15 s, total <= 15 s; audio <= 3 clips, each 2-15 s, total <= 15 s; <= 12 files total. FL2VA: 0, 1 or 2 images.
- Hardware: VRAM not stated. Example: SGLang with 4 GPUs, Ulysses degree 4.
- Quantization: not stated; checkpoints BF16, CFG-distilled.
- Licence: "MiniMax H3 Community License Agreement".
- Known limits: open release is FULL attention only (no sparse attention); content moderation may block, false positives/negatives acknowledged.
- Prompt skill: install `npx skills add https://github.com/MiniMax-AI/MiniMax-H3 --skill h3-prompt-writing`. Guides at `skills/h3-prompt-writing/references/base-en.txt` and `ref-en.txt`. The filenames VIDEO_PROMPT_WRITING_GUIDE_*.md do NOT appear in the repo (they appear only in our summary). Eight style skills at `skills/<name>/SKILL.md`: minimalist-product-ad-generator, 3d-animation-short-generator, papercraft-stop-motion-explainer, brand-promo-video-generator, music-video-subtitle-generator, co-op-game-intro-generator, paper-collage-explainer-generator, handdrawn-live-video-generator. Page says they target the MiniMax Hub and are "not portable to generic agent harnesses". Their SKILL.md files were NOT fetched.

## 3. https://huggingface.co/MiniMaxAI/MiniMax-H3
- Fetched: YES.
- What it is: model card. Open checkpoint described as a 33B-parameter dense Omni-Transformer.
- STRUCTURE: News; Online API; Online App; System Overview (Model Variants and Input Specifications); Model Architecture; Recommended Workflow (Local H3-Base, Full 2K Workflow, Prompting Guidance); License; Contact.
- Key facts: same numbers as item 2 (4-15 s, 768 px short side, 24 fps, 32 kHz stereo, Ref2VA counts identical).
- Licence: MiniMax H3 Community License Agreement. Application form REQUIRED for users in USA, EU, UK, South Korea.
- Hardware/quantization/API price: not stated. 89 community quantizations listed (not from MiniMax).
- Limits: H3-Context-IR and H3-Regenerate-2K not open; 2K depends on MiniMax APIs. Full attention only.
- Prompting: strongly recommends running prompts through hosted H3-Context-IR or a similar preprocessing step.

## 4. https://huggingface.co/docs/diffusers/api/pipelines/minimax_h3
- Fetched: YES (diffusers v0.43.0 docs).
- What it is: Diffusers Modular Pipeline page for MiniMax-H3. Blocks only; no DiffusionPipeline class.
- STRUCTURE: Checkpoint layout; Two schedulers; Generation constraints; Memory; Text and keyframes; Omni-references; A generation as a reference; MiniMaxH3ModularPipeline; MiniMaxH3Blocks; reference classes.
- Workflows: t2va (prompt), fl2va (prompt + image and/or last_image), ref2va (prompt + references; num_frames REQUIRED).
- Constraints: 24 fps; num_frames snapped to 17n+5; duration 5-15 s in Diffusers (API says 4-15 s, UNVERIFIED which is the true floor); height/width multiples of 32; default canvas 768 short edge; 1344x768 trained; 960x544 about 2.3x faster per step (their claim); default steps 50. Guidance-distilled: no negative prompt, no guidance_scale.
- Refs: MiniMaxH3ImageReference(image) max 9, encoded at 2048 short edge; MiniMaxH3VideoReference(frames, fps=24 default, audio optional, sample_rate) max 3; MiniMaxH3AudioReference(audio, sample_rate) max 3, never alone. Total max 12. Video refs with audio: "conditions on motion alone" if no audio.
- Memory (their claims): transformer 61.7 GB bf16; Qwen3-VL conditioner 62.1 GB. One 80 GB card: ComponentsManager auto offload to host RAM. Consumer 24-32 GB: int8 torchao weight-only on transformer and text encoder, group offload streaming, "around 75 GB host RAM at int8". 12-16 GB: same recipe with small canvas, "expect" host RAM use. Two 80 GB cards: full bf16 split across cards. Two 48 GB: int8 on both.
- Licence: not stated on this page.
- ControlNet / depth / normal / pose: NOT in the diffusers blocks inputs (no control argument listed).

## 5. https://platform.minimax.io/docs/guides/models-intro
- Fetched: YES.
- What it is: MiniMax platform model list.
- STRUCTURE: Language; Video; Image; Audio; Music (each with Legacy accordion).
- Video entry: MiniMax-H3, "next-gen open general-purpose multimodal video model", T2V, I2V, FLF, multimodal reference; 768P / 2K; 4-15 s; 24 fps.
- Image: MiniMax-H3-Image and -Image-Highspeed. No H3-Max entry.
- Pricing, rate limits, licence on this page: not stated.
- Notice: paid Music/Lyrics APIs close to new users 2026-08-20 (not relevant to video).

## 6. https://platform.minimax.io/docs/guides/video-generation
- Fetched: YES.
- What it is: API doc for H3 video generation (async create-then-poll).
- STRUCTURE: Supported Modes; Model Specs and Input Requirements; Workflow; Features and Code Examples; Results; H3-Context-IR task; Video Regeneration (768P to 2K); Recommended Reading.
- Only model: MiniMax-H3. Requires Pay-as-you-go API.
- Limits table: 768P/2K; 4-15 s integer; prompt <= 7000 characters; first/last images 0-2; reference images <= 9; reference videos <= 3, each 2-15 s, total <= 15 s; reference audio <= 3, each 2-15 s, total <= 15 s; mixed <= 12. Dimensions each in [256, 5760], aspect 2:5 to 5:2. Image formats JPG/JPEG/PNG/WEBP/HEIC/HEIF, <= 30 MB. Video H.264/H.265, <= 50 MB. Audio WAV/MP3, <= 15 MB. Request body <= 64 MB.
- Reference video: passed as `video_url` item with `role: reference_video`. Page says references can carry "motion, camera, style, voice, or editing rhythm". No finer mechanics.
- Workflow: POST /v2/video_generation (content[]) -> task_id; GET /v2/query/video_generation/{task_id} every 10 s; on succeeded read content.url. Terminal failure: failed, cancelled.
- Regeneration: repeat all original content plus one `video_url` with `role=base_video`, task_type=regeneration (768P to 2K).
- Pricing: not stated on page (links to overview). Frame rate: not stated.

## 7. https://docs.comfy.org/tutorials/video/minimax/minimax-h3
- Fetched: YES.
- What it is: ComfyUI tutorial hub for H3 (open weights, Comfy-Org/MiniMax-H3 on HF).
- STRUCTURE: Key features; Choosing a template workflow (T2V, I2V, R2V, Multiframe Reference, Fun ControlNet Union, Prompt guide, FastH3); Commercial licensing.
- Open weights: about 1 MP (768 short edge), 24 fps, up to ~15 s. 2K needs an upscale pass in Comfy.
- Reference video: says references can lock "character, style, motion, camera move, or voice"; does not say identity vs motion-only.
- ControlNet: Fun ControlNet Union supports Canny, Depth, HED, MLSD, Pose control videos, plus video inpainting with mask. Normal NOT listed. Union 2.0 needs ComfyUI 0.38.0+.
- Version minimums: 0.30.0+ (T2V/I2V/R2V), 0.34.0+ (Multiframe), 0.35.0+ (Fun ControlNet, sparse attention), 0.36.0+ (FastH3).
- Licence: commercial use of local outputs needs a MiniMax commercial licence bought through Comfy ("only official reseller"). Comfy Cloud outputs include commercial rights.
- VRAM, quantization, input counts: not stated.

## 8. https://comfy.org/minimax-h3/
- Fetched: YES.
- What it is: Comfy marketing landing page (plans, Q&A).
- STRUCTURE: Hero; Choose a plan; Q&A; Up to 2K with sound; One engine; License H3 for commercial work; Testimonials.
- Key facts: "Up to 2K", "5 to 15s per generation" (note 5 s vs 4 s elsewhere). Takes text, image, audio. One example: character held consistent from a single reference image (number of images not stated). Reference video: not stated. Conditions on input audio.
- Pricing (credits, not per second): Standard $20 = 4,200 credits; Creator $35 = 7,400; Pro $100 = 21,100; Team $665 = 147,700. Per-generation credit cost for H3: NOT stated. Page's "~380 five-second videos" estimate is for Wan 2.2 I2V, not H3.
- Runs on Comfy Cloud; no local VRAM info.

## 9. https://huggingface.co/javawock7618/comfy-MiniMax-H3-workflows
- Fetched: YES.
- What it is: third-party community repo (author javawock7618, not MiniMax; 159 likes). INT8 ComfyUI workflows: FLF/I2V, R2V, Bridge, Face Refine, TTS. Includes an experimental "Veda R2VA Preview" and Veda Sparse Attention (needs Veda-on-ComfyUI node).
- STRUCTURE: Collection title; Workflows; Features; Workflow Details; Compatibility; Required Custom Nodes; Required Models.
- Models: base Comfy-Org/MiniMax-H3 INT8 variant; R2V reference LoRA minimax_h3_ref_lora_rank_256_bf16.safetensors (size not stated); Fun ControlNet Union minimax_h3_fun_controlnet_union_pruned_bf16.safetensors or int8_convrot variant (OpenPose, Canny, Depth); Lightx2v Turbo LoRA.
- Hardware: no VRAM figures; INT8 "suits limited VRAM".
- Licence: not stated. Caveats: speed/quality depends on GPU and sampler; compatibility "should not be assumed".

---

## How H3 accepts a Blender blockout (exact input fields and limits)
Sources: items 2, 3, 4, 6. This is UNVERIFIED for our blockout use: no official source says a blockout or 3D render is an accepted input.

API (platform, item 6):
- Put the blockout mp4 as a `content[]` item of type `video_url` with `role: reference_video`. Use a URL (request body <= 64 MB; URL recommended).
- Clip: H.264 or H.265, <= 50 MB, 2-15 s, total of all reference videos <= 15 s, <= 3 videos. Dimensions each 256-5760 px, aspect 2:5 to 5:2.
- Character identity images: `reference_image` items, <= 9 images, JPG/PNG/WEBP/HEIC, <= 30 MB each. (Exact role string for images was NOT in the fetched text; UNVERIFIED.)
- Total references <= 12. Prompt <= 7000 characters.
- Output 768P or 2K; 4-15 s integers; ratio "common or adaptive" (ref-to-video requires a ratio; full list not stated).

Diffusers (item 4), if run locally:
- `references=[MiniMaxH3ImageReference.from_file(...), MiniMaxH3VideoReference.from_file(blockout.mp4)]`, order matters (it sets labels and rotary clock).
- VideoReference takes `frames`, `fps` (default 24; set it to the blockout's real fps or it is resampled wrong), optional `audio` (omit for a silent blockout, which then conditions on motion alone).
- `num_frames` required for ref2va; snapped to 17n+5; 5-15 s.

Prompt rules that matter for a blockout (item 9 ref guide, via raw ref-en.txt):
- `<Video N>` is "reserved for whole-video relationships": editing, continuation, structure such as camera movement, cuts, rhythm.
- Visible people, objects, scenes go under `<Subject N>`; `<Video N>` "does not replace subject labels".
- A video giving only camera movement, cuts or rhythm falls under "reference generation".
- So the blockout's job is camera/layout/timing. Character look must come from `<Picture N>` / `<Subject N>` images.
- Reference labels: `<Subject N>`, `<Picture N>`, `<Video N>`, `<Audio N>`; numbering is per category.

Control options (not the same as video refs):
- ComfyUI only: Fun ControlNet Union with Depth (and Pose, Canny, HED, MLSD) control videos. Normal NOT listed. Diffusers and API list no control input. So a Blender depth pass has an official path only in ComfyUI (UNVERIFIED that it works for H3 on our machine).

---

## Extra cost/time/hardware for our system (local vs Colab vs API)
- API price per second: NOT STATED on any official page. Comfy credit plans only ($20 = 4,200 credits). Credit cost per H3 second: NOT STATED.
- Comfy Cloud: pay-as-you-go or subscription credits; commercial rights included on Cloud outputs.
- Local weights (Diffusers, item 4): transformer 61.7 GB + text conditioner 62.1 GB, both BF16 (about 124 GB on disk/RAM before quantization). Our D: drive has only a few GB free per memory; plan for a large download.
- Local GPU tiers as claimed by Diffusers: 80 GB card with auto offload; 24-32 GB with int8 + streamed offload (~75 GB host RAM); 12-16 GB with small canvas. These are the maintainers' claims, not benchmarks.
- Our Colab note (memory): G4 session. Whether G4 VRAM and host RAM meet the 24-32 GB / ~75 GB host RAM tier is UNVERIFIED here.
- Speed: no generation time stated. Diffusers says 960x544 is about 2.3x faster per step than 1344x768. Default steps 50.
- Licence: community licence; form needed for USA/EU/UK/KR users; commercial local outputs need a Comfy licence (Comfy page). Check before publishing reels.

## Doubts / not verified
- Whether a video reference transfers only motion/camera or also look/identity: the guide says `<Video N>` is for whole-video structure; the README example shows subject re-animated while camera kept. Not a rule stated by MiniMax.
- Whether a Blender blockout is an accepted or useful input at all: no official text covers 3D blockouts.
- H3-Max: no evidence found. Ignore the name.
- Duration floor: 4 s (API, HF card) vs 5 s (Diffusers, Comfy page). Use >= 5 s.
- 2K: hosted only per open-source notes; open weights give 768 short edge.
- Licence of the MiniMax H3 weights: community licence, not fully read (only link summarised).
- Prompt guides: the VIDEO_PROMPT_WRITING_GUIDE_base_en.md and _ref_en.md filenames are NOT in the repo. The repo uses references/base-en.txt and ref-en.txt. base-en.txt was NOT FETCHED (the returned text was not the file). ref-en.txt was fetched; it describes "Full-Reference Mode" and never uses the word Ref2VA.
- Eight style-skill SKILL.md files: names only, NOT FETCHED.
- Comfy FunControlNet depth on H3: official tutorial only; not tested.
- Community INT8 repo (item 9): not MiniMax; licence not stated; LoRA "ref" file origin not verified.
- Our summary's claims were checked: 2K default (blog yes, but README says 768 default and 2K hosted); "H3-Max" (not found); "H3-Image" (image model, not video).
