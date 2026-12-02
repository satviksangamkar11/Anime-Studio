# Blender -> MiniMax H3 research: 4 YouTube videos (2026-11-13)

Scope: captions/transcript text only. No video downloaded, no paid/API/model calls, no login.
Method: yt-dlp subtitle download returned HTTP 429. Fallback: youtube_transcript_api (English track, all 4 = auto-generated "en" captions). Transcripts saved in `D:\aai work\anime_studio_merge\research\blender_h3\transcripts\`. Auto-captions garble names (e.g. "Verome", "Cance", "FL toVA"/"REF toVA", "comot", "Blackeye"); names below are from context and are UNVERIFIED.
Owner's start offsets (518 s, 596 s) were not used; each full transcript was read.
Every claim below is the speaker's claim unless marked "shown". Nothing was run or reproduced.

## Video 1: OUuYKiX1mLQ
- Title: "MiniMax Design: The Ultimate AI 3D & Video Workflow (Astra)". Channel: Smart Poly. Length 622 s (10:22). Upload 2026-09-30 (yt-dlp).
- Outline:
  - 0:00 Intro: MiniMax Design (MMD) = canvas workspace; connects to Blender and Unreal.
  - 0:86 Install MMD desktop app, sign in, new project.
  - ~2:30 Connectors tab -> Blender connector. Auto-install, or manual add-on file (Blender Preferences > Add-ons). Restart may be needed until status = connected.
  - ~4:30 Plan the scene in MMD canvas (3D director stage, "one-click 3D model") - pre-vis only.
  - ~5:10 Prompt to "Astra" (MMD's in-app agent) to build an airport blockout in Blender: terminal, runway, control tower, aircraft, gates, roads, props, background.
  - ~6:50 Speaker checks camera framing and plane positions by hand, then renders the blockout.
  - ~7:35 Render added to canvas. H3 (or "H3 Max") with "Omni reference" + prompt "transform this 3D airport blockout into a photorealistic cinematic aerial shot ... golden hour ... preserve the original camera angle, the layout, the positions".
  - ~8:37 Result shown (wait skipped by the speaker). Speaker claims camera angle, runway direction, control tower kept; adds materials, lighting, reflections.
  - ~9:50 Closing: sponsor-style claim "92% off official GPT pricing" for Astra inside MMD.
- Workflow steps: install MMD -> connect Blender connector -> prompt Astra -> adjust camera by hand -> render still/blockout -> add to canvas -> H3 with Omni reference + prompt -> result.
- Numbers: none shown. No resolution, fps, duration, frame count, steps, CFG, render time, generation time. "Skip ahead" over the H3 wait.
- Hardware/VRAM: none stated (MMD = cloud service, per the video's framing).
- How blockout is passed to H3: as a RENDER added to the canvas, used as "reference" with Omni reference. Speaker says "reference video" in one place and "render" in another, so whether the input was a still image or a video clip is NOT clear.
- Problems/warnings: blockout objects look basic (accepted); planes may merge into buildings (checked by hand); "none of this needs to be perfect". Unreal connector deferred to a future video.
- Shown vs claimed: shown = blockout viewport and the final H3 still/clip. Claimed = H3 follows the blockout closely. Only one example, no repeat test, no measured adherence.

## Video 2: d_wEd-fZcdg
- Title: "How To Use MiniMax H3 in ComfyUI: Best FREE AI Video Model of 2026!" Channel: MDMZ. Length 570 s (9:30). Upload 2026-08-08.
- Outline:
  - 0:00 Demo clip (15 s, native stereo audio claimed).
  - 0:50 Install ComfyUI from comfy.org. Templates: search "MiniMax H3". Templates labelled API = the only route to 2K, and they are paid. Local templates = free.
  - ~2:00 Model files from Hugging Face: download every file in two folders. FLF2V models = text-to-video and image-to-video. REF2V models = reference-to-video.
  - ~2:50 Model sizes (speaker's hardware notes): BF16 ~66 GB (skip unless big studio); BF16 pruned (>32 GB VRAM + decent RAM); INT8 "middle ground" (speaker uses it on a 32 GB card, expects fine above 24 GB); pruned INT8 for ~12 GB (RTX 3060 with offloading); FP8 for RTX 40/50 series.
  - ~3:20 Text-to-video: aspect ratio, megapixel value (size reference node), duration up to 15 s, output 24 fps, timestamps in prompt for multi-shot.
  - ~5:00 Image-to-video: one image as the first frame; prompt can start from the image or add timed cuts.
  - ~6:00 Reference-to-video (the key node): 2 image nodes by default; add more with double-click search "load image / load video / load audio". Max 12 media inputs total ("not yet"). Prompt refers to inputs by order ("picture one", "picture two"); same for video and audio.
  - ~7:30 Examples: comic frames -> animated sequence; green screen swap for an environment plus costume swap from reference images; object replacement (soda can, see-through can as reference to test liquid physics).
- Workflow steps: ComfyUI install -> template search -> download models into the right folders -> pick aspect/megapixel -> timestamped prompt -> pick diffusion model -> run.
- Numbers shown/claimed: 15 s max; 24 fps; generation time shown on screen but NOT given in the transcript; "start low res then upscale" advice.
- Hardware/VRAM: see model-size list above (24 GB+ comfortable; 12 GB only with offload; 66 GB full model).
- How blockout would be passed: a load-video node is accepted as a reference-to-video input (feature claim). No blockout example in this video.
- Problems/warnings: "not flawless" - a tiger-like creature drifted into a regular tiger within ~2 s despite "preserve exact look". Speaker: "not a perfect model". No GGUF yet (said to help later).
- Shown vs claimed: shown = ComfyUI node UI and examples. Claimed = "free", "open source", "best open-source video model".

## Video 3: 267y00jaOUc
- Title: "ComfyUI MiniMax H3: Best Video Generation Workflows (Ep29)". Channel: pixaroma. Length 2134 s (35:34). Upload 2026-08-06. Longest source; most numbers.
- Outline (timestamps approx):
  - 0:00-1:20 Comedy intro (no technical content).
  - 1:20-2:10 Update ComfyUI Easy Install and the Pixaroma node pack. MiniMax nodes need a current ComfyUI.
  - 1:50-3:15 SageAttention via Easy Install add-ons .bat (Windows + Nvidia; 30/40/50 series fine, 20 series had issues). Launcher .bat carries the sage args, so no sage nodes are needed.
  - 3:15-5:30 Workflow folder (ComfyUI/user/default/workflows), workflow manager (Alt+W), help buttons.
  - 5:30-7:00 Model list: H3 T2V/FLF2V model and REF model, with quantizations. Speaker recommends pruned INT8 for ALL cards (others slower, little quality gain).
  - 6:55-9:30 LICENSE: speaker reads that EU, UK, Korea and USA are excluded from the license. Applied via form (organisation/revenue questions); speaker is a one-person company; approved by email. Speaker's reading: he is not a lawyer.
  - 9:01 Model placement: diffusion_models/H3 folder; Qwen text encoder ("32B") in text_encoders; two VAEs (audio support) in VAE folder.
  - 10:00 Workflow steps (3 user steps): size (multiples of 32), duration (custom list, formula node), long prompt from the speaker's custom ChatGPT GPT with formula text files.
  - 14:00 Sampler: KSampler 20 steps, CFG 1 (no negative prompt), sampler res_multistep, scheduler simple (beta also suggested).
  - 14:25 Error fix: disable "dynamic VRAM" (bat argument) - re-enabled via add-ons tools .bat. Speaker says dynamic VRAM must be ON for this workflow.
  - 15:15-16:30 Timing tests, 5 s T2V, 10 runs at increasing resolution: ~3 min at a low res; ~10 min at full HD (5 s). Later: 15 s at "this resolution" = 13 min (about 1 min per second of video). Each extra 5 s roughly doubles time.
  - 16:00 Bug-hunter tests on 16 GB VRAM (Discord volunteers). EasyCache: faster but worse quality (speaker prefers quality). Sage args ~ same speed as sage nodes.
  - 21:25 First-frame-to-video: image into First Frame input; "longest side" node (multiples of 32, keep ratio). Prompt made from a screenshot via the ChatGPT GPT. 5 s run ~1 min 30 s (resolution not stated in transcript).
  - 22:01 First + last frame: 4 s bunny transition (two images).
  - 23:04 Last-frame-only: first frame left empty, model invents the start.
  - 23:51 Reference-to-video (separate REF model): 2-image and 3-image workflows. Speaker: up to 9 images, or 3 short clips of 5-15 s; "three-image one took forever" (speaker unsure if bug). Also up to 3 audio files, 12 files total in one run (conflicts with video 2's "12 media inputs" wording - see Doubts).
  - 26:13 Audio: "singing" and "speaking" workflows using REF model + audio + image. Audio window is cut to the duration by a custom "H3 audio sync" node (speaker: "Claude figured it out", not understood by him). Some seeds gave faint lines, usually mid-screen.
  - 29:21 Speaking workflow: audio capped at 15 s; warning or stop if longer; silence or loop if shorter.
  - 30:20 Image generation with H3: batch of 5 frames, takes frame index 0. Full HD ~45 s, low res ~17 s but low quality. Length 1 gives an error.
  - 31:20 Edit workflow (~1 min): hair colour changed; quality loss; may change other things (text colour) depending on seed.
  - 32:20 Showcase clips (not analysed in detail).
- Workflow steps: update Easy Install + nodes + ComfyUI -> sage bat -> download models (license form first) -> place models -> pick size/duration -> prompt via GPT formula -> sampler 20/1 -> run. For blockout use: reference workflow (REF model) with load-video input.
- Numbers: 20 steps; CFG 1; res_multistep; simple; 24 fps (from video 2); 15 s max; multiples of 32; text encoder Qwen 32B; full HD 5 s ~10 min; 15 s ~13 min at the speaker's chosen resolution; 5 s I2V ~1.5 min.
- Hardware/VRAM: speaker's own card NOT stated in transcript ("buying more VRAM" is a joke). 8 GB VRAM reported to work with enough system RAM + dynamic VRAM (people tested). 16 GB = bug-hunter tests. 30/40/50-series Nvidia for sage. 20-series had issues.
- How blockout would be passed: REF model accepts images + video clips + audio. A blockout render (video) would go in as a reference clip; character photos as images. Matches the owner's concept but NOT tested in this video with 3D renders.
- Problems/warnings: license territories (EU/UK/KR/US excluded per speaker) - MUST verify from the real license; sage not on 20-series; dynamic VRAM toggle; faint-line artefacts; image gen = low quality at low res; edit can change extra things; audio sync node is custom and not understood by its author; 3-image run was very slow.
- Shown vs claimed: shown = node graph, UI, generated clips. Claimed = times above (screen-recorded with speaker's rig).

## Video 4: P4JWzbs_2DI
- Title: "AI Modeled This Entire Temple - MiniMax Design (GPT Astra 6) in Blender & Unreal Engine 5.8". Channel: CIVAR. Length 378 s (6:18). Upload 2026-09-28.
- Outline:
  - 0:00 Teaser (temple in UE).
  - 0:37 MMD Skill & Connector tab -> Blender -> install connector; chose Blender 5.2 (install location auto-detected).
  - 0:51 MMD assistant makes reference images (asks count, aspect ratio). Then asks for a Blender-only building prompt (no environment).
  - 1:44 Type "/blender workflow" (built-in skill) + pasted prompt. Agent builds in Blender live; first structure ~10 min; render returned to the MMD canvas.
  - 2:32 Extend to a 3-floor temple + torii gate + surrounding wall, in one go.
  - 2:44 Gate exported to UE 5.8. Materials from Quixel Bridge. Roof UVs wrong; fixed in UE Modeling mode (speaker: "not perfectly clean").
  - 3:00 Blender trick: select objects with same material and link them.
  - 4:00 Rough environment: stairs, rocks, boulders (Quixel), Ultra Dynamic Sky, landscape, Dash plugin scatter with masks, A-pose character for scale.
  - 5:00 Retarget animations to two characters; camera plugin in Sequencer; katana constrained to the hand; DLSS 5 claimed.
- Workflow: MMD connector -> reference images -> /blender prompt -> agent builds in Blender -> extend -> export -> UE clean-up -> scene dressing -> Sequencer.
- Numbers: first structure ~10 min. No poly counts, texture sizes, UE settings, or H3 render settings. No video generation in this video.
- Hardware: none stated (UE 5.8 used; GPU not named). DLSS 5 claimed.
- How blockout would be passed: not used for video; this is model-building only (geometry to UE). Relevant as evidence that the MMD Blender connector can produce a multi-object scene in ~10-15 min (speaker's claim).
- Problems/warnings: UVs wrong on generated models; "not a perfect clean-up"; goal was speed.
- Shown vs claimed: shown = UE scene and Blender viewport. Claimed = "holds up really well", "AI-assisted pipeline".

## What our Blender step would need (inputs, outputs, settings)
Inputs (from the videos, not from our tests):
- Proxy geometry + camera path + flat-colour materials in Blender 5.2 (video 4 used Blender 5.2 with the MMD connector; our portable is 5.2.3 LTS at D:\tools\blender).
- Character reference images (photos/renders) go in as IMAGES (video 2/3 REF model: image inputs; order-based prompt references "picture one/two").
- Blockout render as a VIDEO clip (REF model accepts load-video; video 3 says clips 5-15 s). Still-frame blockouts are the MMD route (video 1); not our route.
Outputs:
- A blockout clip at H3 size (multiples of 32, longest side set by node; example sizes in video 3 not given numerically). Frame rate 24 fps (video 2). Duration 5-15 s (H3 max 15 s). Derived frame count = duration x 24 (e.g. 15 s = 360 frames; derived, not from the videos).
- A rendered PNG/MP4 per shot; keep the same name/ID chain as the film format rules.
Settings to copy from the videos (for the H3 side): KSampler 20 steps, CFG 1 (no negative), res_multistep sampler, simple scheduler; dynamic VRAM ON; Sage via launcher .bat (30/40/50 series); pruned INT8 model.
Settings NOT given in the videos: Blender render engine, resolution, samples, camera focal length, render time. Must be measured by us.

## Extra cost / time / hardware for our system
- GPU/VRAM (speaker claims): BF16 pruned needs >32 GB; INT8 fine above 24 GB; pruned INT8 on 12 GB with offload; 8 GB reported to work with enough system RAM and dynamic VRAM; 16 GB tested by bug hunters.
- H3 time (speaker claims, local ComfyUI): 5 s ~3 min (low res) to ~10 min (full HD); 15 s ~13 min (speaker's res); about 1 min per second of video at that res; 5 s I2V ~1.5 min; image at full HD ~45 s.
- Blender step time: NOT given in any video.
- Colab units: NOT mentioned in any of the 4 videos.
- Paid items named: API-labelled H3 templates (paid, needed for 2K per video 2); RunComfy hosted GPU (paid, named in video 2, not priced); MMD/Astra (sponsor says "92% off GPT pricing", not priced); H3 license application (speaker says commercial terms in EU/UK/KR/US; check the real license before any commercial use).

## Doubts / not verified
- Auto-generated captions only (not creator-checked). Names garbled; model tags (e.g. "FLF2V", "REF2V", "INT8 comot") inferred.
- Video 2 says "fully open source"; video 3 says the license excludes EU/UK/KR/US and needs an application. Conflict: open source vs licence terms. Read the actual licence file.
- Input count conflict: video 2 says 12 media inputs max total; video 3 says 9 images + 3 clips, or 3 audio + 12 files combined.
- Video 1: is the blockout input a still render or a video? Speaker uses both words. H3 model name "H3 or H3 Max" unclear.
- Video 1 H3 result is a single run; no test of adherence over time or with character identity.
- Video 3 timing: 10 min full HD at 5 s vs 13 min for 15 s "this resolution" - resolutions not stated for every run.
- Speaker's hardware for video 2 and 3 not named in the transcripts beyond "32 GB card" (video 2 personal) and "16 GB" (video 3 bug hunters).
- No video showed a 3D blockout feeding H3 with measured adherence except video 1 (one example).
- Sponsor claims ("92% off", "free", "DLSS 5", "best open-source model") are unverified.
- Not checked: whether MMD/Astra is available in our region, MMD pricing, the H3 license text, or any output quality.
- Frames: H3 output 24 fps (video 2) - not checked against the actual model.
