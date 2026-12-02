# Blender + MiniMax H3: what 8 research videos show (2026-11-13). Source: transcripts read by Haiku agents (raw files in scratchpad vid_research on C:). Frames NOT viewed: "demonstrated" = creator narration. Claims UNVERIFIED unless a number is given.

## The 8 videos
| # | ID | What it is | Blender role | Key result |
|---|---|---|---|---|
| 1 | NCdxWhHC3ok (JA, 12:55, Kamome Ashizawa, 2026-11-05) | Claude Code + Blender MCP previs for H3 fast, 5 tests (character, look, framing, speed, background) | motion retarget (SAM 3D Body), scene, camera, previs | grey previs keeps 2D anime look; textured previs keeps 3D look; keep subject large; shadows can read as extra limbs; slow capture 2x = 2x time; AI checker missed errors |
| 2 | trigmv53ZuI (3:46, Bilto, 2026-10-08) | "H3 follows a Blender camera", 3 tests | animated camera + simple geometry (8 s previs) | Blender camera is the reliable part; 4 references confused H3, 2 merged references worked; add a "do not copy" list |
| 3 | OUuYKiX1mLQ (10:22, Smart Poly / MiniMax Design) | airport blockout via MiniMax Design Astra + Blender connector | basic blockout rendered | one example, composition kept, photorealism CLAIMED not measured; input still vs clip unresolved |
| 4 | 2UD9pUR5kdk (JA, ~16:14) | MiniMax Design x Blender "moving storyboard" -> H3 mini-reference 768p | agent builds figure + 8 s camera move | about 3,000-5,000 credits per previs (creator estimate, garbled); only failure shown: hand clipping |
| 5 | _x2NaJnl1_Q (FA, ~15:02) | hand-built Blender road/car/camera -> white render -> ChatGPT background -> ComfyUI | 24 mm camera keyframes, linear path | simple scene 5 min; full city about 1 day (so generate backgrounds); video model not clearly named |
| 6 | Kdj9EDKz8ic (EN, 9:19) | Blender keyframed camera -> reference video -> H3 FP8 on 8 GB VRAM | camera keyframes; Codex skill builds boxes | 6 steps, 6 min 48 s for a 5 s clip; failures: box shapes in output, colour shift to flat look, too many objects bad, camera sometimes did not move |
| 7 | psEtMEct_SA (EN, 8:21, "Mae") | controlled test: grey previs vs words, 8 camera moves, same seed | grey floor/object/camera path | follow score with previs: push-in .92, crane .92, pull-out .89, tilt .86, orbit .85, truck -0.28; words only: push-in .77, pull-out .73, orbit .56; H3 overshoots on 6 of 8 moves, median 1.4x (orbit ~2x, crane ~3x) |
| 8 | YXDc3E_bq3E (8:52) | node timeline, one-take fight, Blender animatic | animatic as 2nd video | 5/3/2/10 takes per segment, 20 steps, 15-20 min per generation; choreography needs a dedicated tool; "no limits" claims unproven |

## What is consistent across videos
1. Blender camera path as reference video is the strongest transferable idea (videos 2, 5, 6, 7).
2. Identity/look comes from images, not the blockout; the blockout steers camera/motion/layout.
3. Grey/flat previs gives a flat 2D-looking result; a textured previs keeps its 3D look (video 1).
4. Blockout shapes can leak into the output (videos 6, 1); keep props minimal and tell the prompt the grey video is camera-only.
5. H3 overshoots camera amplitude; scale the previs path down and test (video 7).
6. Too many references or objects confuse H3 (videos 2, 6).
7. Subject must stay large (heads roughly 135+ px) for faces to survive (video 1 plus ai-muninn).

## What NO video covers
Realistic/hyper-real 3D quality measured; mythology characters (four-faced Brahma, multi-arm goddess); multi-character consistency across shots; depth/pose passes with H3 (only ComfyUI Fun ControlNet is official); real cost on our Colab GPU; any 60 s reel pipeline.

## Contradictions / doubts
More references worse (video 2) vs background reference helps (video 1). Realism claimed from a basic blockout (video 3) vs textured previs keeps the 3D look (video 1). "Reliable" (video 4) vs failures shown in video 6. "Followed" scoring in video 7 rewards direction, not distance. Credit numbers in video 4 are garbled. H3 naming differs across videos (fast, Max, community variants, FP8).

## Rules to adopt if we build the Blender step (draft)
- Previs = camera only: flat grey or one colour per character, few objects, no props; prompt: grey video is camera only, name the move in words, forbid proxies.
- Keep faces large: medium shots for dialogue/faces; wide shots only for establishing.
- Scale moves down (about 0.7x) and log amplitude, not only direction; avoid dolly zoom and truck until tested.
- Frames 4n+1, same aspect/fps for previs and output; low-res tests, then final.
- Max 2-3 reference images per shot, each with one job; background from an image model, not Blender.
- Run AI-written Blender scripts on a scratch file, never the open scene.
- Test pilot first: one medium 2-character shot and one wide shot, compare with and without previs.
