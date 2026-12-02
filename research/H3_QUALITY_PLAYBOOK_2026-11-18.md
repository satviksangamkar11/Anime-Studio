# H3 quality playbook: cinematic quality per clip (2026-11-18)

Goal (owner 2026-11-18): few clips, best GENERATION quality (not just a bigger output size). First user: Shiva Summons Vasuki (flow_outputs/shiva_summons_vasuki).
Sources: our research (research/MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13, H3_GUIDE_HF_RULES / H3_GUIDE_COMFY 2026-11-12, REEL4_LESSONS_FROM_REEL3_2026-11-16, PLAN_LOW_VRAM_QUALITY_2026-11-05, WAN2GP_SOFT_END_TRACE_2026-11-11, director/h3_director.py, HANDOFF_2026-11-15_REEL3) plus a web check on 2026-11-18 (links at the end). [3P] = third-party claim, not tested by us.

## 1. What we did before (Reel 1-3): all speed settings
- Pika H3 Flex 6-step LoRA (pika6) or the Singularity v2 + Pika Turbo 8-step LoRA (sing8), on the PRUNED INT8 model, 768x1344, CFG 1, shift 12, some runs with EasyCache.
- Our own plan of 2026-11-05 says the Pika 6-step costs "slightly softer faces". Caching with few-step LoRAs causes eye/finger drift.
- So none of our clips so far shows H3's full quality.

## 2. Quality settings (no speed shortcuts)
| Setting | Quality choice | Why / source |
|---|---|---|
| Model | Ref2VA, least-compressed file that fits the GPU (bf16 if it fits on A100 80 GB, else non-pruned INT8 convrot); never the pruned file, never NVFP4 | pruning/int8 = small loss (our 11-05 plan); NVFP4 broke faces [3P ai-muninn] |
| Speed LoRA | NONE (no Pika 6-step, no Turbo 4/8, no PDD Acc LoRA) | turbo = draft quality [3P seedance] |
| Cache | NONE (no EasyCache, no Spectrum) | drift with cache (our 11-05 plan) |
| Steps | 30 (default 20; 50 only as a same-seed A/B on an approved 30-step take) | [3P seedance]: 30 helps fingers, water, fabric, dense texture; 50 is marginal |
| Sampler / scheduler | res_multistep / simple | ComfyUI baseline [3P] |
| Guidance | CFG 1, one phase | H3 is guidance-distilled; higher CFG = hard edges, unstable motion [3P] |
| Shift | video 12, audio 3 | baseline [3P], same as ours |
| Size | 768x1344 (9:16 on the 32 grid); frames on the 17k+5 grid: 107 = 4.46 s, 124 = 5.17 s | official / our Reel 3 lesson 2 |
| Seed | fixed per clip; log it | repeatable A/B |

Wan2GP note: our runner (h3_director.py) only allows pika6/sing4/sing8, so a no-LoRA 30-step route must be added before a run. The CLI forces input strength to 1.0, so soft end frames don't work (WAN2GP_SOFT_END_TRACE).

## 3. Resolution vs prompt-following (new, community)
- HF discussion #65 (Aug 2026, community, no official reply): at 768p prompt adherence got worse (ignored camera angles, shifted placement, DUPLICATED subjects); 352-576p followed the shot plan; 576p best for one tester. More steps helped detail, not composition.
- We saw a duplicated Daksha in Reel 3 (lesson 26), which we blamed on a plate/prompt mismatch. It may be partly this.
- For our clips (1-2 subjects, clean anchors) start at 768x1344. If a subject duplicates or the camera is ignored, drop to 576x1024 and refine (section 4).

## 4. Optional second stage: Open-H3-Regenerate-2K (released 2026-10-27)
- NVlabs Sana team; one refiner LoRA on frozen H3; redraws a 384-768p draft to 1080p/2K/4K in 3 Euler steps (sigmas 0.909, 0.857, 0.667, 0), CFG off. Team claims it beats MiniMax's paid 2K stage (87% blind preference); not independent.
- RTX 5090 test [3P ai-muninn]: about 32 GB VRAM, about 133 s per 5 s clip (3 steps) or 81 s (1 step from sigma 0.667). Adds eyelashes, jewellery and fabric detail, BUT it redraws: the face got slimmer, ornaments changed, a hand changed pose, and small text broke. 1 step from 0.667 stayed closest to the draft.
- No Wan2GP support found; the community ComfyUI conversions (father558 r128, DrakenZA, Kijai r384) are unofficial. The official code needs about 150 GB on one card.
- Use: only after the draft is approved, at 1 step from 0.667; keep the plain draft (or a plain upscale) for Shiva's face if identity drifts. Check full-size frames after.

## 5. Prompt rules that raise quality (official guide + our lessons)
1. Fix the anchors first: clean start/end frames with no blur bands or borders (they get stretched or cropped into the clip), the same grade in every frame, staging that matches the prompt word for word (lesson 26). More steps cannot fix bad anchors [3P seedance].
2. Ref mode six sections: subject_definitions, summary, retention_analysis, detailed_description (350-500 words), overall_soundscape, non_diegetic_music.
3. Open with the style: "cinematic 3D CG" (Singularity V2 also says naming the style helps).
4. One subject line each: Shiva (REF_SHIVA + KF01), Vasuki, environment, trident as a prop. Start frame = `<Picture N>` "the shot begins from"; end frame = "the shot ends on <Picture N>".
5. State counts and hands visibly: "one head, one hood"; "the trident in his left hand, his right hand empty". No ban lists; say what should be there instead.
6. Camera in official words: "the camera pushes in with small amplitude at slow speed". One continuous shot per clip; no cut phrases unless we want a cut.
7. Speech: (S1) Shiva `<d>Vāsuki!</d>` once in clip 2. Silent clips: "No speech, no voices, no singing, no murmuring" in the soundscape (lesson 8).
8. Water, splashes, lightning: describe what is visible (onset, development, result). 30 steps is the setting that helps water [3P].
9. Era line: ancient Vedic-Puranic temple only, no domes or Mughal arches (lesson 29).

## 6. Paid alternatives (owner decides; not used yet)
- Official MiniMax API (model MiniMax-H3): includes the hosted Context-IR and H3-Regenerate-2K stages that are not in the open weights. Reported price 0.8 yuan per second at 2K (launch reports, July 2026); 14 s is about 11 yuan.
- fal "MiniMax H3 Max" (post-trained by fal): up to 1080p, $0.16/s at 1080p, image-to-video with first+last frame; reference-to-video was "coming later" on the page. Paid; ask first.
- Singularity V2 (community fine-tune, INT8): better action, prompt-following and CG style per its page; no settings given. Our sing8 route used it with a turbo LoRA.

## 7. Per-clip check after render
Full-size frames of every clip (not thumbnails); width/height/frames/audio length; whisper for invented speech; trident hand; Vasuki head count; no cut or morph; the model's audio ends abruptly at the clip end, so plan a fade (lesson 13).

## Web sources (2026-11-18)
- https://huggingface.co/MiniMaxAI/MiniMax-H3/discussions/65
- https://www.seedance.tv/blog/minimax-h3-30-vs-50-steps
- https://www.seedance.tv/blog/best-minimax-h3-settings
- https://comfyui-wiki.com/en/news/2026-10-27-open-h3-regenerate-2k
- https://ai-muninn.com/en/blog/open-h3-regenerate-2k-rtx5090
- https://comfyui-wiki.com/news/2026-08-26-minimax-h3-pdd-acc-lora
- https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- https://fal.ai/minimax-h3-max
- https://www.minimax.io/blog/minimax-h3

## 8. Owner questions 2026-11-18: 1080p and Blender (conclusions)
### 1080p
- Open H3 renders 768 px on the short side (HF card). A native 1088x1920 render is outside the default, much slower (about 30 min vs 4 min per clip in HF #65) and follows the prompt worse. Not chosen.
- CHOSEN route: draft 768x1344 (30 steps, no speed LoRA) -> Open-H3-Regenerate-2K to 1440x2560 -> downscale to 1080x1920 (ffmpeg lanczos). Target 2K, not 1080p, in the refiner: its 1080p option drifted more in the RTX 5090 test (lip colour faded, smile lost).
- Refiner strength: 1 step from sigma 0.667 for Shiva close-ups (closest to the draft); official 3 steps only for wide water/creature shots. Any shot where Shiva's face changes: use a plain upscale of the draft instead.
- Cost/risk: needs ComfyUI on Colab (Wan2GP has no refiner support), a community LoRA conversion (father558 r128 or Kijai r384) and about 32 GB VRAM (A100 OK). New path: test on ONE clip first, ask owner before the run.
- Paid fallback: MiniMax API (official 2K stage) or fal H3 Max 1080p.
### Blender reference video: NOT needed for this film
Why Reel 3 used it (HANDOFF_2026-11-15_REEL3 s.9, 12e): (1) Flow VIDEO keyframe runs morphed; (2) camera/motion for units with only a start plate; (3) the ElevenLabs voice only reaches H3 as the reference video's soundtrack (audio mode AS). The pilot never ran a with/without A/B, so its camera benefit is unproven.
This film: every clip has an H3 start frame (and clip 2/3 an end frame), the camera moves are simple (dolly back, push in, tilt up) and in the official camera words, the one line "Vāsuki!" is made by H3's own voice, and a clay cobra proxy rising from water would be crude and could leak into the picture. The Flow morphing problem was Flow's video model, not H3 (H3 start+end frames passed in 016C).
Bring Blender back only if: (a) the owner wants an ElevenLabs "Vāsuki!" (needs a ref video for AS mode, or a director patch for Wan2GP's standalone voice mode A), or (b) the test render of clip 2 ignores the push-in/tilt-up; then a camera-only clay clip for that clip.

## 9. Owner questions 2026-11-18 (2): character sheets, more measures, ComfyUI vs us
### CORRECTION to sections 4 and 8
Wan2GP DOES support the 2K refiner. Our pinned Wan2GP (bd1ff59, 2026-11-04) has "Open-H3 Regenerate 2K Phase 2" for FL2VA only (handler text, line 271). The Wan2GP changelog (github.com/deepbeepmeep/Wan2GP) adds:
- v19.292 (2026-11-12): "H3 Regenerate 2K IC" for Ref2VA, up to 2560x1440 in 3 extra steps; it replaces the earlier Regenerate, which could invent features.
- v20.00 (2026-11-12): Smart Inputs Chunker, 15 s of H3 at 1080p in 8 GB VRAM.
- v19.25 (2026-11-08): TaoMate-FVSR face refiner (up to 5 faces; mouth movement can change).
So no ComfyUI switch is needed for 1080p: update the Wan2GP pin to >= v20.00 and use Ref2VA + Regenerate 2K IC to 1440x2560, then lanczos down to 1080x1920. The pin change must re-run director tests + one test clip (our settings key set and checks were built on bd1ff59).

### Character sheets: YES, 2 characters
Evidence: T0 (2026-11-06) face crop + full-body front crop per character, no labels, held identity; Reel 3 pilot: a full sheet and single-pose crops gave the same result; the sheet clause "(a character look reference sheet; its labels and text never appear in the video)" worked; the ref limit is 9 images.
| Character | Images | Have? |
|---|---|---|
| Shiva | 1 face close-up; 2 full body FRONT, trident in LEFT hand; 3 full body BACK (clips 2-3 show his back: hair, tiger skin, trident side) | 1 = KF01 crop OK; 2 = REF_SHIVA_FULLBODY (daylight grade, OK); 3 = MISSING |
| Vasuki | 1 head + open hood, front; 2 full body side, ONE head, risen from water | 1 = KF05 crop (centre, no bands); 2 = MISSING (REF_VASUKI has horn spikes) |
Per clip: start frame + (end frame) + Shiva 2-3 + Vasuki 2 = at most 7 images (limit 9). Rules: no text/labels on crops, same stormy grade, 2K, no watermark sparkle (LaMa if from Flow).
Environment: carried by the start frames; no separate sheet needed.

### More measures (in order)
1. Wan2GP pin -> >= v20.00 (Regenerate 2K IC Ref2VA, chunker); re-test director.
2. Quality route in h3_director.py: no speed LoRA, 30 steps, res_multistep, CFG 1, shift 12/3, fixed seed (today it only allows pika6/sing4/sing8).
3. Clean anchors (section 5.1) + staging = prompt word for word.
4. Prompts in the six-section format with the sheet clause, hand/head counts, era line, every start-frame object's fate, no-speech line in silent clips.
5. ONE test clip first (clip 2: hardest: speech + water + creature + camera), full-size frame check, whisper, then the rest.
6. Face refiner only if Shiva's face is soft, never on the speaking clip (mouth can change).
7. Plan audio fade at clip ends; music separately.

### ComfyUI features we do NOT have (Wan2GP bd1ff59 source check, W3_wan2gp_capabilities 2026-11-05)
Motion Speed Dials, D-RoPE, SolVAE, Molmo2 encoder, chroma sampling, colour correction, SelfLift node, LCM sampler. Speed-only: Spectrum, sol-attn tuning. None is needed for quality here: colour correction can be done in post; motion dials/D-RoPE are community nodes with no tested gain for H3 quality. Everything quality-relevant (res_multistep, two phases + learned latent upscaler, Regenerate 2K, ControlNet-Union control video, face refiner, custom sigmas) exists in Wan2GP.

## 10. How to build the character references (owner question 2026-11-18)
### Decision: SEPARATE images, one angle per image (not one multi-panel sheet)
Reasons, strongest first:
1. Wan2GP gives EVERY reference image the same pixel budget as the output frame, keeping its aspect (pipeline.py `_prepare_image_reference`, lines 619-631; budget = W x H x image_refs_relative_size/100). At 768x1344 that is about 1 MP per image. A 3-panel sheet squeezes each angle into about a third of that, so the face loses detail. Separate images keep the full budget per angle.
2. The official ref guide shows one subject defined from several pictures ("<Subject 2> is the fluffy white Samoyed in <Picture 2>, <Picture 3>, and <Picture 4>") and says to state what each asset provides. It never mentions sheets, turnarounds or grids.
3. Sheets carry labels and panel borders: text can leak (we needed the "labels never appear" clause in Reel 3).
4. Our tests: T0 (2026-11-06) separate face + front crops held identity; Reel 3 pilot rows 1 vs 11: sheet and single-pose crops gave the same result. So separate images lose nothing and gain detail.
5. Community: a multi-angle set (front, side, full body, details) held character + accessories well [3P minimaxh3.org]; fewer, cleaner refs beat many conflicting ones [3P]. No source has tested sheet vs separate.
Cost: each extra image adds tokens, so it renders a bit slower. Accepted for quality.

### The set (5 images, 9:16 portrait, 2K)
| # | Image | Must show |
|---|---|---|
| S1 | Shiva face, front, head and shoulders | third-eye mark, three ash lines, crescent moon, jata, gold hoops, rudraksha; neutral face, eyes open, mouth closed; face about 60% of the frame height |
| S2 | Shiva full body front | head to feet with a small margin; trident in LEFT hand, tips not cropped; right hand empty, relaxed; tiger-skin dhoti; arms a little away from the body |
| S3 | Shiva full body back | same pose from behind; jata length and shape, tiger-skin back, trident in his LEFT hand (frame-left from the back) |
| V1 | Vasuki head + spread hood, front | ONE head, smooth cobra head (no crest spikes, no horns), eyes visible, mouth CLOSED, gold markings on obsidian scales |
| V2 | Vasuki full body, side | upright cobra pose, one head, one hood, one continuous body and tail, scale pattern along the body |

### Build rules
- Make S2 first as the MASTER; make S1 and S3 as EDITS of S2 (same face, costume, trident), V2 as an edit of V1. Never generate angles separately (our plate rule: edits of one frozen image).
- Background: plain neutral mid-grey, no lake, temple or sky, so the environment comes only from the start frames. (Wan2GP: keep backgrounds only when the scene is part of what the reference should give.) Wan2GP background removal stays OFF because the background is already plain.
- Light: soft, even, neutral, true colours (ash-blue skin, gold, tiger-skin); no rim glow, no coloured cast, no glow on face or eyes. The stormy grade comes from the start frames and the prompt.
- No text, labels, borders, blur bands or watermark sparkle (LaMa if made in Flow). Check each at full size.
- Same style as the start frames: cinematic 3D CG, realistic skin and wet scales.

### In the prompt
Picture order: start frame <Picture 1>, end frame <Picture 2> (if any), then S1, S2, S3, V1, V2 (numbers shift when a frame is added: check per clip). Write what each picture gives:
"<Subject 1> is Lord Shiva: face and head ornaments from <Picture 3>, front costume and the trident in his left hand from <Picture 4>, back view of hair and tiger-skin from <Picture 5>."
"<Subject 2> is Vasuki, one colossal Indian king cobra with one head and one hood: head and hood from <Picture 6>, body and scale pattern from <Picture 7>."
Retention: both fully_preserved. Clip 1 (no Vasuki) sends only S1-S3. Trident = Subject 3, defined from <Picture 4>, no extra image.
Test option (only if the face is soft): image_refs_relative_size 150 for the face image (detail up, slower).

## 11. FINAL SETTINGS (verified from Wan2GP main profiles, 2026-11-18)
Wan2GP preset `profiles/minimax_h3_ref2va_presets/H3 Regenerate 2K IC HyperFlow 2 Phases.json` = phase 1 HyperFlow 8-step speed LoRA, phase 2 `open_h3_regenerate_2k_ic_lora_bf16` + `minimax_h3_lms_v1.0_r64`, 8+3 steps, switch 0.834942, phase-2 sigmas 0.834942, 0.696852, 0.468753, euler, CFG 1, shift 12.
Our quality version (drop the speed LoRA, full phase 1):
```
model: minimax_h3_ref2va (non-pruned; bf16 if VRAM allows, else int8)   Wan2GP >= v20.00
activated_loras: open_h3_regenerate_2k_ic_lora_bf16, minimax_h3_lms_v1.0_r64
loras_multipliers: "0;1 0;1"          (phase 2 only)
guidance_phases: 2
num_inference_steps: 30   (phase 1, vanilla H3)
num_inference_steps2: 3   (phase 2 refiner)
switch_threshold: 0.834942
custom_sigmas: "; 0.834942, 0.696852, 0.468753"
sample_solver: euler (preset)   guidance_scale: 1   flow_shift: 12   skip_steps_cache_type: ""
resolution: 1440x2560 target (phase 1 runs at half size, about 704x1280) -> ffmpeg lanczos to 1080x1920
video_length: 107 (4.46 s) or 124 (5.17 s); seed fixed and logged
```
UNVERIFIED: the IC refiner after a 30-step vanilla phase 1 (the presets pair it with 6/8-step HyperFlow). Phase 2 is a separate refiner, so it should work; the test clip proves it. res_multistep for phase 1 is an optional A/B, not the default.

## 12. Zip prompts: NOT usable as they are
The zip (04_PRODUCTION_PLAN/GOOGLE_FLOW_PROMPTS_COPY_READY.md) has Flow prompts for the OLD 4-clip, 18 s, daylight plan. The owner's storyboard is 3 clips, 14 s, stormy. They also lack H3's six sections, <Subject N>/<Picture N> labels, the speaker tag and <d> dialogue, per-picture roles, the retention lines and 350-500 word descriptions. Reusable parts: the continuity rules (trident left hand, one head, no neck snake), the camera/lens ideas, and the action beats. New H3 prompts must be written (by main session, Opus) after the owner's images arrive, then reviewed.
