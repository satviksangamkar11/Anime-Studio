# Blender blockout / previs for AI video: how others do it (2026-11-13)

FALLBACK COPY. Target D:\aai work\anime_studio_merge\research\ failed with ENOSPC (D: has 0 bytes free). Copy it to the research folder once space is freed.

Scope: 3D blockouts and previs for AI video models (MiniMax H3, Wan/VACE, Seedance, Veo, Kling). Who writes the scene, time, failure modes. Research only: WebSearch + WebFetch.

Legend: FETCHED = page read. SEARCH = snippet only. UNVERIFIED = not in a fetched page, or vendor claim without evidence.

## Sources

| # | Source | Status | What they build | Tools | Who writes scene | Time / hardware (as reported) | Results / failures |
|---|---|---|---|---|---|---|---|
| 1 | https://ai-muninn.com/en/blog/blender-blocking-h3-ref2va-rtx5090 | FETCHED | Grey proxies (red capsule, blue box, box-built arch) fed to MiniMax H3 Ref2VA as ref_videos; 2 photos as ref_images | Blender headless (Linux CPU), ffmpeg, ComfyUI MiniMaxH3ReferenceToVideo, Qwen-Image 2.1 for ref photos | LLM (Claude) writes Blender Python from a shot description | Gen only: wide 89.9 s, medium 81.7 s; 864x480, 124 frames (~5.2 s), 14 steps, one RTX 5090. Blender no GPU | No identity swap (wide). Left/right order correct. Occlusion followed. Distances softened, subjects drift to centre. Wide-shot faces blurry (heads ~48-69 px); medium (~135-156 px) readable. No proxy leakage seen, prompt still forbids proxies. 120 blockout frames gave 107 usable. One run each |
| 2 | https://blog.fal.ai/from-clay-3d-render-to-a-real-action-short-a-3d-to-ai-pipeline-with-total-control/ | FETCHED | 10 s film, 12 shots, no characters | Blender via Blender MCP, fal keyframes, LTX 2.3 + 3DREAL LoRA, ffmpeg, Mirelo SFX, Suno | LLM (Claude) builds and animates scene via MCP. No hand modelling | Not stated | 20-40 keyframe candidates per shot; 132 takes, 0 failed jobs. Failures: close-ups recomposed; 16:9 refs overrode 2.39:1; missing car fixed by moving Blender camera; API refusals on close-ups; ffmpeg without -nostdin corrupted 3 frames. Multi-character NOT tested |
| 3 | https://www.besthub.dev/articles/how-to-use-blender-for-ai-video-previsualization-before-seedance-generation-adc9fec7c95c | FETCHED | Previs MP4 -> restyled first frames -> Seedance 2.0 | Blender 4.2+, MCP connector, Claude Code or Codex, GPT Image 2 | AI agent writes bpy script; runs, screenshots, revises | "Roughly two hours" for usable scene from scratch (as reported) | Rough model good for layout, timing, camera. Failures: mechanical dance; backflips unnatural; skirts/hands in pose extraction. One scene 20-40% of weekly quota on $100 plan (as reported) |
| 4 | https://curiousrefuge.com/blog/how-to-control-ai-videos-with-blender-and-claude | FETCHED | Animatic from prompt template | Official Blender MCP add-on, Claude Desktop, Magnific, Seedance 2.5 (10 s, 16:9, 480p draft) | Claude via MCP (script role not stated) | No time or hardware | Good camera angles, cuts, positions. Some "video-game-like" motion. Failures: wrist twist, sliding, bottle interaction; Seedance copies bad motion (tell it proxies are placeholders); small text in refs breaks generation |
| 5 | https://www.runcomfy.com/comfyui-workflows/blender-to-comfyui-ai-renderer-2-0-workflow-cinematic-video-output | FETCHED | Blender depth/canny/OpenPose passes -> Wan VACE | ComfyUI, Wan 2.1 VACE 14B, Depth Anything 3 | Not stated | Not stated | Vendor page, no benchmark. Frame count 4n+1; strong refs can fight prompts; match aspect and fps; re-check first/last 10 frames after setting changes |
| 6 | https://mindstudio.ai/blog/depth-maps-as-storyboards-ai-video-generation | FETCHED | Per-shot depth pass as storyboard panel | Blender Compositor, Render Layers | Not stated | Not stated | Depth weight ~0.5-0.75 start; 0.9+ hurts coherence. Failures: JPEG edge artifacts; inconsistent near/far; halos; background pops; depth suppresses prompt. Kling and Wan 2.1 "varying" depth support; Veo 2 same caveat; Seedance not mentioned |
| 7 | https://tesseract.academy/from-blender-to-ai-video-a-faster-creative-workflow/ | FETCHED, WEAK | Returned text describes Dreamina/Seedance 2.5 white-model blockout (mapping unclear) | Blender or Maya; Dreamina | Creator | Not specified | Claims fewer "AI look" issues; no evidence. UNVERIFIED |
| 8 | https://flick.art/blog/blender-ai-filmmaking | SEARCH | Blockout restyled with Wan 2.2 VACE | Blender, Wan 2.2 VACE | Not seen | Not seen | Vendor claim (UNVERIFIED) |
| 9 | https://invideo.io/faq/using-your-phone-to-capture-camera-motion-vs-blender/ | SEARCH | Phone camera motion vs Blender proxy rigs | Vendor FAQ | Not seen | Not seen | Claims phone clip better camera moves (UNVERIFIED) |
| 10 | https://www.reddit.com/r/StableDiffusion/comments/1lcxng4/a_trick_for_dramatic_camera_control_in_vace | BLOCKED | VACE camera control, ref image + guide video | Wan VACE | Not seen | Not seen | Reddit blocked; mirror DNS failed. Snippet: Wan weak on Z-depth (UNVERIFIED) |
| 11 | https://blenderartists.org/t/blender-mcp-pro-100-tool-mcp-server-for-controlling-blender-from-ai-assistants/1633350 | SEARCH | Blender MCP Pro, 100+ tools | MCP | LLM via MCP | Not seen | Tool, not workflow report |
| 12 | https://mcpservers.org/ru/servers/patrykiti/blender-ai-mcp | SEARCH | blender-ai-mcp: stable tool API | MCP | LLM via tools | Not seen | Claim only (UNVERIFIED) |
| 13 | https://picsart.com/blog/?p=266745 | SEARCH | Claude grey-box -> Seedance 2.5 | Blender MCP, Seedance | Claude | Not seen | Vendor (UNVERIFIED) |
| 14 | https://evolink.ai/cookbook/blender-to-video | SEARCH | Blender render as ref-to-video for Seedance | Seedance | Not seen | Not seen | Vendor (UNVERIFIED) |

Fetched: 6 good (rows 1-6), row 7 weak. Search-only: 7. Reddit blocked. Only row 1 covers H3 specifically.

## Common workflow

1. Describe shot (characters, camera, timing) in text to an LLM.
2. LLM writes Blender Python (or drives Blender via MCP): grey proxies, camera path, simple actions; distinct colour/shape per subject.
3. Render PNG frames headless or GUI; ffmpeg to MP4. Blender is CPU; GPU only for the video model.
4. Optional: depth/pose/edge passes for VACE/ControlNet paths.
5. Blockout = motion/camera reference; real or generated photos = identity refs.
6. Pick best of several takes; medium shots for faces.

## Who codes what

- LLM writes the scene in rows 1, 3; row 2 via MCP. Human writes prompt template and reviews.
- Hand-built blockouts appear only in vendor sources (rows 7, 8). UNVERIFIED.
- No fetched source covers a full multi-character story pipeline. Row 1 is the only multi-character case (2 subjects, one shot type).

## Time per shot (as reported)

- Gen only, H3 Ref2VA, RTX 5090, 5.2 s: 82-90 s (row 1, one run each).
- Blender render: not reported.
- Scene from scratch via LLM script: "roughly two hours" (row 3, as reported).
- Whole production per shot: not reported by any fetched source.

## What makes it hard

- Proxy leakage: none in row 1, still forbid in prompt.
- Face size: heads ~50-70 px blur; use medium shots (row 1).
- Position drift toward centre, softened distances, missed small turns (row 1).
- Frame mismatch: 120 in, 107 usable (row 1). Use 4n+1 (row 5).
- Mechanical scripted motion; models copy bad proxy motion (rows 3, 4).
- Aspect: 16:9 refs overrode 2.39:1 (row 2).
- Depth weight 0.9+ hurts coherence; JPEG edge artifacts (row 6).
- ffmpeg without -nostdin corrupts frames (row 2).
- Cost: 20-40% of weekly plan quota per scene (row 3, as reported).

## Recommendation for us

- Option A (recommended): small Blender bpy script, LLM-written from a shot spec, run headless. Matches row 1, repeatable, fits frozen builder + JSON presets. One script per story, parameters in JSON.
- Option B: hand-built blockout only as fallback. Slow, not reproducible; no time data.
- Option C: MCP interactive control. Good for exploring; hard to diff. Debugging only.
- Rules: distinct colour per subject; medium shots for faces; forbid proxies in prompt; 4n+1 frames; match aspect and fps; depth weight ~0.5-0.75.
- Test first: one 2-character medium shot and one wide shot (as row 1) before a full reel.

## Owner questions

1. May an LLM write the Blender script (we review and run it), given the "no hand-written code by Claude" rule? Or a coder agent?
2. Are grey stand-ins with colour per character acceptable, given proxy-leakage risk?
3. Must heads stay above ~135 px in wide shots, forcing medium shots for faces?
4. Accept 4n+1 frame counts (e.g. 121) so blockout and output match?
5. Identity refs: real photos or generated (Qwen-Image 2.1)? Rights and consent for real people?
6. Run Blender CPU-only on a separate machine, or locally (D: is full now)?

## Limits

- 7 sources fetched; rest snippets. Reddit blocked. No fetched source tested Seedance, Kling or Veo with multi-character blockouts.
- Vendor pages promotional; claims UNVERIFIED.
- Row 1 = one author, one run per test. Numbers are a starting point, not a benchmark.
