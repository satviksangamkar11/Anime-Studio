# Blender blockout -> MiniMax H3 (route C) and third-party H3 sources
Date: 2026-11-13. Research only: WebFetch, no paid/API/model calls, no logins, no downloads.
Fetched 8/10. NOT FETCHED: link 3 (Runway help, HTTP 403) and link 4 (Medium hyperai, HTTP 403).
Legend: UNVERIFIED = not stated on a fetched page. NOT FOUND = fetched page does not say it.

---

## 1. https://ai-muninn.com/en/blog/blender-blocking-h3-ref2va-rtx5090
Fetched: YES. Real content: a how-to blog post (Part 9 of a "MiniMax-H3 on RTX 5090" series), published and updated 2026-10-12. Author: UNVERIFIED (none named). Claims one test run per shot, no seed sweep.

STRUCTURE (page outline)
1. TLDR card, cover image, short embedded video
2. Motivation (text prompts give weak control; compares to Higgsfield Blender plugin, untested)
3. How it works: blockout sets motion/camera, photos set identity
4. Step 1: have Claude write the Blender script
5. Step 2: two visually distinct reference images
6. Step 3: wire MiniMaxH3ReferenceToVideo in ComfyUI
7. Step 4: map each subject to a photo and a stand-in (prompt)
8. Step 5: render and check positions
9. Medium-shot section (faces readable)
10. What the blockout controls and does not
11. Deep dive: models, sampler, scene, frame count, prompt sections

KEY STEPS AND NUMBERS (as stated)
- Blender render: run on a separate Linux box on CPU, `blender -b -t 4`. Render engine: UNVERIFIED. Blender render time: UNVERIFIED.
- Resolution 864x480, 24 fps, 124 frames (= 17x7+5, the 17k+5 grid; max length 15 s per page).
- Camera: 44 mm lens, slow push-in of 0.3 m over the shot.
- Proxies: tall red capsule (2.4 m) walks left to right, passes in front of a short blue box (1.6 m) that stays put with a small turn; asymmetric arch of three boxes at left rear (called "grey" in the prompt). Colours given for capsule and box; no material settings given. Prompt forbids "grey models" and "clay shading" in output.
- Export: Blender writes PNG sequence `blocking/frames/frame_%04d.png`; ffmpeg libx264, yuv420p, 24 fps -> `previs.mp4`.
- Pass to H3: LoadVideo(previs.mp4) -> GetVideoComponents.images -> ref_videos.ref_video_0.
- Identity images: two LoadImage nodes -> ref_images.ref_image_0 and ref_image_1. Photos made with Qwen-Image 2.1 at 768x1024, full body, front view, clean background (real photos also acceptable per page).
- Other wiring: vae = minimax_h3_video_vae_fp16; audio_vae = minimax_h3_audio_vae_fp32; width 864, height 480, length 124; ref_image_size matched.
- Model: minimax_h3_ref2va_pruned_nvfp4.safetensors; text encoder qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors; sampler res_multistep, scheduler simple, 14 steps, denoise 1, seed 2026101201; Spectrum blend_weight 0.5, degree 4, window_size 2.0, warmup_steps 5.
- Prompt: maps each subject to a photo and a stand-in. Line quoted: "The colored primitives are spatial guides only and must be replaced completely by the two realistic people." Page sections: subject_definitions, summary, retention_analysis, detailed_description, overall_soundscape (quiet alley, no dialogue), non_diegetic_music (N/A). Must explicitly forbid showing stand-ins.
- GPU: one RTX 5090. VRAM: UNVERIFIED.
- Generation time: 89.9 s wide (124 frames, 864x480, about 5.2 s of video); 81.7 s medium. Cover alt text: "about 1.5 min per 5-second clip."

WHAT BLOCKOUT CONTROLS (page wording)
- Blockout sets motion and camera path (subject positions over time). Photos set identity.

FAILURE MODES (page)
- Faces in wide shot: head crops 48-69 px, blurry. Medium shot raised to 135-156 px; needed a separate blockout, not a crop of the wide.
- Both people drifted toward frame centre; height gap shrank (man stayed shorter).
- Small in-place turn of the man not followed.
- Frame mismatch: 120-frame blockout gave 107 usable frames (trim + 17k+5 alignment); last frames had no blocking.
- Proxy leakage: model sees every blockout frame; prompt must forbid proxies.
- Sample size tiny: 1 run per shot; left/right order checked on only 5 frames.

---

## 2. https://design.minimax.io/
Fetched: YES. Real content: MiniMax Design, a desktop "AI creative studio" marketing/download page (macOS and Windows). Not a model spec.
STRUCTURE: nav (Tools, Pricing, Tutorial); hero + downloads; five-step workflow (Idea Intake, Canvas Flow, Skills & Plugins, Local-First Asset Center, Review Loop); seven showcase projects; production steps; six capability areas; skill ecosystem; use cases; community; comparison; footer.
NUMBERS: none for H3. H3 / H3-Max / H3-Image: NOT FOUND (only a footer "H3 Open" link, no text). Reference video control: NOT FOUND. Resolution, fps, duration, prices: NOT FOUND.
Relevance: low. It is a different product (Design), not the H3 API.

## 3. https://help.runwayml.com/hc/en-us/articles/54046029551379-Creating-with-Minimax-H3
Fetched: NO. HTTP 403 Forbidden. Nothing read. Content: NOT FETCHED.

## 4. https://medium.com/@hyperai/minimax-h3-image-complete-guide-94f07b67274a
Fetched: NO. HTTP 403 Forbidden. Nothing read. Content: NOT FETCHED.

## 5. https://evolink.ai/blog/minimax-h3-max-vs-minimax-h3
Fetched: YES. Real content: EvoLink comparison article (Sept 2026) on H3 Max vs H3 routing.
STRUCTURE: summary; decision table; what H3 Max changes; when Max is better (ad variants, ecommerce, social); when H3 is better (2K, references, 4-second shots, open weights); routing; cost per accepted clip; rollout; mistakes; policy; FAQ; sources.
NUMBERS
- Resolution: Max 480p or 768p; H3 768p or 2K.
- Duration: Max 5-15 s; H3 4-15 s (integers 4-15).
- Reference inputs: Max = text, first frame, last frame, first+last only (no image_urls/video_urls/audio_urls on EvoLink routes). H3 reference route = up to 9 images, 3 videos, 3 audio, 12 files total.
- Motion control: no dedicated parameter for either; motion described in prompt. Dedicated feature: NOT FOUND.
- Ratios: six fixed for text-to-video; image-to-video follows input frame.
- Prices per second / credits: NOT FOUND (both bill "per output second"; live rates on model pages).
- FPS: NOT FOUND.

## 6. https://evolink.ai/blog/hailuo-3-api-guide
Fetched: YES. Real content: EvoLink API tutorial for MiniMax H3 (Hailuo 3), dated 2026-07-31.
STRUCTURE: what H3 does; features vs Hailuo 2.3; API at a glance; keys; mode choice; cURL quick start; async/callbacks; text, image, reference examples; limits; uploads; TS and Python code; parameter cheat sheet; errors; pricing; checklist; use cases; FAQ.
ENDPOINTS: POST https://api.evolink.ai/v1/videos/generations ; GET /v1/tasks/{task_id} ; upload POST https://files-api.evolink.ai/api/v1/files/upload/stream (file_url, expires 72 h). Bearer auth.
MODEL IDs: minimax-h3-text-to-video, minimax-h3-image-to-video, minimax-h3-reference-to-video.
PARAMETERS: prompt (required); quality must be "2k" ("do not send 768p"); duration integer; aspect_ratio adaptive, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 (not for image-to-video); image_start / image_end (i2v); image_urls up to 9, video_urls up to 3, audio_urls up to 3 (reference only); callback_url.
REFERENCE LIMITS: images JPG/PNG/WEBP/HEIC/HEIF up to 30 MB, 256-5760 px per side, aspect 0.4-2.5. Videos MP4/MOV H.264/H.265, up to 50 MB each, each clip 2-15 s, combined 15 s max, 256-5760 px, 23.976-60 fps. Audio WAV/MP3 up to 15 MB, 2-15 s, combined 15 s. Max 12 files; at least one image or video; body under 64 MB; no base64, no mm_file://.
DURATION CONFLICT (page itself): "4-15 s" in one section vs "integers from 5 through 15; default 5" in another. Verify in API reference.
RESOLUTION: 2K only via API.
FPS: output fps NOT configurable (page says so). Input reference video 23.976-60 fps.
PRICING: NOT FOUND (points to pricing page; longer duration costs more; reference video duration billable).

## 7. https://evolink.ai/blog/minimax-h3-image-reference-editing-guide
Fetched: YES. Real content: EvoLink tutorial for H3 Image (dated 2026-11-10): text-to-image and reference editing.
STRUCTURE: intro; capability table; multiple references; 4K canvas presets; reviewing expanded prompt; several candidates; production workflows; Standard vs Highspeed; access and cost; FAQ.
NUMBERS: 1-16 input images for editing; each 128-8192 px per side, aspect up to 4:1; 64 MiB per file and per request; JPG/PNG/WEBP/HEIC/HEIF. Presets 1K/2K/4K (4K ~ 4096x4096 area; e.g. 16:9 = 5472x3072). Custom area 655,360 to 20,000,000 px. Output JPG (default), PNG, WEBP. Prompt limit 32,000 chars but only ~first 4,096 tokens used when enhancement off. Enhancement always on for editing. No masked local edits. Prices: NOT FOUND.
Workflow: give each reference a role (product, person, scene, style); text states what stays and what changes; check output against references.

## 8. https://dxbuilder.io/minimax-h3/guide
Fetched: YES. Real content: DX Builder guide comparing H3, Highspeed, Lite, Max, with credit prices.
STRUCTURE: overview; model comparison table; modes (t2v, first/last frame, reference-to-video); prompt tips; 3 examples; credit calculator; FAQ; links.
NUMBERS
- Duration: H3, Highspeed, Lite 4-15 s; Max 5-15 s.
- Resolution: H3 768p and 2K; Highspeed, Lite, Max 480p and 768p. Page says 768p is not 1080p.
- Reference inputs: 9 images, 3 videos, 3 audio; each video/audio 2-15 s, 15 s combined max per type. First/last frame cannot be combined with references in one request.
- CREDITS PER SECOND (768p / 2K): H3 13 / 21; Highspeed 7 / 10; Lite 4 / 7; Max 8 / 13.
- Reference costs: reference video billed at 13 credits/s in the H3 calculator example; reference images 0-5 cost 0 credits, images 6-9 cost 7 credits each; reference audio no input charge; final price uses measured file duration. Presets and MVP are separately priced.
- Payment claims (page's own): credits never expire, failed generations auto-refunded, no subscription required. Not verified.
- Camera vs look: NOT an explicit claim. Page says video refs guide "movement, atmosphere and sound"; camera moves are written in the text prompt. References do not guarantee identity, lettering or sync.
- 3D blockout: NOT FOUND. FPS: NOT FOUND.
- Dollar value of a credit: NOT FOUND.

## 9. https://hailuoai.video/zh-Intl/tools/minimax-h3
Fetched: YES, first 100,000 of 241,377 characters only (rest not read). Real content: Hailuo AI product/marketing page for MiniMax H3 (5-15 s clips, native stereo sound, editing).
STRUCTURE: nav; hero; blind-test ranking claims (Artificial Analysis Video Arena); six feature blocks; example gallery; price comparison vs Seedance 2.5; 4-step workflow; footer (not read).
CLAIMS: up to 12 reference files (9 images, 3 videos, 3 audio); "character, motion, camera, and voice reference" listed as features (so motion and camera reference is claimed here); editing: replace, add, remove, relight, revoice; 24 fps; up to 1440p / 2K; aspect 21:9, 16:9, 4:3, 1:1, 3:4, 9:16; duration 5-15 s in hero, while a screenshot alt text says "4s-15s".
PRICES (page estimate, not an official rate): H3 at 2K about USD 0.073-0.120 per second, depending on plan ("estimated by Hailuo AI"); 5-second clip with no video input about USD 0.37-0.60; with video input: no figure. Seedance 2.5 720p about USD 0.223/s (1.12 per 5 s); 480p about 0.099/s (0.50 per 5 s). Claim: H3 46-67% cheaper than Seedance 2.5 720p. Credits: NOT FOUND.
Note: 2K/1440p and the USD values conflict with DX Builder credits; do not mix sources.

## 10. https://www.mage.space/en/models/minimax-h3-image/prompting-guide
Fetched: YES. Real content: Mage prompting guide for MiniMax H3 Image (an image model, not video).
STRUCTURE: quick start (5 rules, template, 4 starters); advanced (structure, text in images, references, edits, multi-image, LoRA, settings); common mistakes; FAQ; related.
RULES: one full English description; state placement of each element; exact text in double quotes; for edits list what stays, then what changes; no negative prompts (not supported); size via aspect/resolution settings; Prompt Enhance off and fixed seed while refining.
REFERENCES: numbered uploads (@image1 or "image 1"); saved Characters/References by @handle, numbered after uploads; one role per image; a Character/uploaded person keeps the face, a text description gives only a lookalike.
PRICES: 300 free Gems for new accounts; per-generation Gem cost and plan prices NOT FOUND.

---

## A concrete Blender-to-H3 pipeline as described (ai-muninn, UNVERIFIED on our hardware)
1. Write the blockout scene in Blender 5.x (the page does not name the render engine; EEVEE/Cycles UNVERIFIED). Set 864x480, 24 fps, 124 frames (17x7+5 grid). Max 15 s = 360 frames.
2. Use a 44 mm camera, slow 0.3 m push-in. Subjects are proxies: red capsule 2.4 m (subject 1), blue box 1.6 m (subject 2), grey 3-box arch at rear as set piece. Material settings not given; keep flat colours.
3. Render PNG sequence to blocking/frames/frame_%04d.png (page: `blender -b -t 4` on CPU).
4. Encode with ffmpeg libx264, yuv420p, 24 fps -> previs.mp4.
5. Make two distinct full-body front-view identity images (page: Qwen-Image 2.1, 768x1024, clean background; real photos allowed).
6. Pass previs.mp4 as ref_videos.ref_video_0; photos as ref_images.ref_image_0/1 (ComfyUI wiring as above). Set width 864, height 480, length 124, matched ref_image_size.
7. Prompt: map subject 1 to photo 1 following the red capsule, subject 2 to photo 2 following the blue box; state the primitives are spatial guides only and must be replaced completely; forbid grey models and clay shading; give sound and a no-music line.
8. Sampler: res_multistep / simple, 14 steps, denoise 1, Spectrum settings as above; fixed seed.
9. Check left/right order and occlusion on frames; if faces are under ~150 px, use a medium blockout, not a crop.
10. Generation time 81.7-89.9 s for 5.2 s on one RTX 5090 (page).

Hosted-API equivalent (EvoLink, from link 6): model minimax-h3-reference-to-video, quality "2k", aspect_ratio given, image_urls (up to 9), video_urls = the previs MP4 (2-15 s, 256-5760 px, 23.976-60 fps, under 50 MB), duration integer. Whether a rendered previs is allowed as video_urls and how it is billed is UNVERIFIED beyond the reference-video billing lines in link 8.

---

## What WE would add (proposal, not verified)
Steps:
1. Shot list from our reel script (existing); pick camera and proxy layout per shot. Who: Opus medium plans, Haiku medium writes the .py (owner rule). Time: ~15 min per shot (estimate).
2. Blender blockout script (python, bpy) that writes the PNG sequence + camera. Who: Haiku medium. Time: ~20 min one-off, then ~2 min per shot to run (estimate).
3. Render blockout PNGs to frames on the machine with Blender 5.2.3 LTS portable (D:\tools\blender). Local CPU render time UNVERIFIED. Disk: frames + mp4 must go to D: or Drive (owner rule: heavy files on Drive).
4. ffmpeg encode to previs.mp4 (24 fps, yuv420p).
5. Identity images: reuse our Flow character images (2K, saved per owner rule). Note: Mage page says a text-only description gives a lookalike, so use the uploaded image as the identity source.
6. H3 Ref2VA run: NOT on the local GPU (ai-muninn used a 5090; we have not verified our GPU). Options: (a) our Colab run, which is blocked by the no-Colab-calls rule for now; (b) EvoLink API (paid, owner must approve); (c) MiniMax direct (UNVERIFIED access). Each needs owner permission.
7. Review: frame checks (order, occlusion, face size), then a second pass if it fails (owner rule: review again after fixes).
8. Watermark/keyframe/mux steps unchanged from current pipeline.

Time per shot (estimate, not measured): blockout 2-5 min after script exists; H3 generation ~1.5 min per 5 s on 5090 (page), other GPUs UNVERIFIED; review 5-10 min; total ~10-20 min per 5 s shot excluding first-time setup.

---

## Extra cost vs our current flow
- Flow images: blockout route needs identity images (already produced in Flow). Extra Flow usage: NOT QUANTIFIED.
- Colab units: H3 Ref2VA ~1.5 min per 5 s on a 5090; on our Colab GPU UNVERIFIED. Colab units per clip: UNVERIFIED. Colab calls are currently stopped by owner rule.
- API credits (if EvoLink or DX Builder): H3 at 768p 13 cr/s, 2K 21 cr/s (DX Builder). Reference video billed 13 cr/s; reference images 6-9 cost 7 cr each. A 5 s 2K clip with one previs video (5 s) estimated at about 5x21 + 5x13 = 170 credits (own arithmetic from page numbers; credit-to-USD NOT FOUND). Hailuo page suggests about USD 0.37-0.60 for a 5 s clip without video input; with video input no figure.
- Time: see per-shot estimate above.
- Disk: previs PNG sequence (124 frames at 864x480) plus mp4 is small (order of tens of MB; UNVERIFIED). Blender portable is already installed (D:\tools\blender). C: is nearly full, so keep work on D: or Drive.

---

## Doubts / not verified
- Links 3 and 4 NOT FETCHED (HTTP 403). Runway and Medium claims unknown.
- Ai-muninn is a single blog post with one run per shot, 5 sampled frames for order checks, author unnamed. Results are not reproducible from the page alone.
- Ai-muninn uses ComfyUI nodes (MiniMaxH3ReferenceToVideo) and a local 5090. Our route would be different; node names and model files are UNVERIFIED for any other host.
- Blender render engine, materials and VRAM: UNVERIFIED on ai-muninn.
- Conflicts across sources: duration minimum (4 s vs 5 s, EvoLink and Hailuo); resolution (DX Builder says H3 has 768p and 2K; EvoLink says 2K only via API; Hailuo says up to 1440p/2K); price basis (credits on DX Builder vs USD on Hailuo, no shared unit).
- Camera vs look: ai-muninn says blockout controls motion and camera. Hailuo lists camera reference as a feature. DX Builder says references guide movement, atmosphere and sound, not camera explicitly. No source measures how strongly a previs video controls camera vs look.
- Prices for H3-Image: NOT FOUND on all sources. H3 Max / H3 2K USD prices: Hailuo estimate only.
- Hailuo page: only 100,000 of 241,377 characters read.
- Design.minimax.io is a product page, not an H3 spec.
- No source confirms that ref_videos accepts a Blender-rendered previs of proxies on any API other than ComfyUI. Sources are vendor and third-party blogs; treat as marketing-adjacent until tested in one run.
