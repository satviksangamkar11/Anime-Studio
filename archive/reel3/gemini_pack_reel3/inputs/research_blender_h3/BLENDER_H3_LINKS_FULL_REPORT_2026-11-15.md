# Blender + MiniMax H3: full sources report (2026-11-15)
Rule for Reel 3 and later anime fights: Blender renders a REFERENCE VIDEO; MiniMax H3 makes the final quality. No Flow start/end keyframes (they morph). Status: 016A reference video rendered; no Colab run yet.

## A. The 7 sources you linked (this session)
| # | Source | What it is | Key findings for us | Limits |
|---|---|---|---|---|
| 1 | Seedance blog page | Guide to reference-driven video prompts | Name every reference and its role ("Video 1 = untextured Blender render: layout, staging, animation"); refer to inputs in connected order (Picture 1, Picture 2, Video 1) | Written for Seedance, same principle as H3 |
| 2 | GitHub awesome-minimax-h3 | Community list of H3 workflows | Modes: Ref2VA (video controls motion), FL2VA (lock first/last frames), I2VA. 24 fps, length 17n+5 frames (107/124/141), up to 15 s, max 12 media inputs | A list, not tests |
| 3 | Layer AI "Max 3D to Video" | Hosted tool | Up to 15 s, 32 shots, 8 reference images, 480/768/1080p incl. 9:16; 6.34 Creative Units/s, min 31.7 per run | Paid; quality on our art untested |
| 4 | Comfy hub workflow | ComfyUI Ref2VA graph | Ref2VA models need about 12 GB VRAM or more even pruned | Our RTX 3050 has 6 GB: must run on Colab or Layer AI |
| 5 | YouTube Q2oVBVQNQ_U (Mickmumpitz) | Blender -> AI video workflow | Playblast is strong guidance, not mocap; name each reference and its role; add grid/detail to floors so camera moves read; ground plane + contact shadows; export numbered sequence + H.264 | Creator narration; frames not viewed |
| 6 | YouTube iRG44lC6yeo (Veteran AI) | H3 behaviour test | H3 cannot tell camera motion from character motion: say in the prompt when the CAMERA makes the movement | Narration only |
| 7 | YouTube d_wEd-fZcdg (MDMZ) | Tutorial | Same workflow; confirms playblast-as-guide, readable at small size | Narration only |
Not readable: the Instagram reel (needs login).

## B. The 8 videos from 2026-11-13 research (full detail in BLENDER_H3_VIDEOS_SYNTHESIS_2026-11-13.md and A/B/C files)
1. Camera path as reference is the most reliable transferable idea.
2. Look/identity comes from images; the blockout steers camera/motion/layout.
3. Flat grey previs gives a flat 2D result; textured previs keeps its 3D look.
4. Blockout shapes can leak into the output: keep props minimal, forbid proxies in the prompt.
5. H3 overshoots camera amplitude, median about 1.4x (orbit ~2x, crane ~3x): scale the previs move down (about 0.7x) and test.
6. Too many references confuse H3; 2 merged references worked better than 4.
7. Keep faces large (heads roughly 135-150 px or more).
8. Not covered anywhere: mythology characters (four-faced Brahma, multi-arm goddess), multi-character consistency, real cost on our GPU, any 60 s reel pipeline. So our pilot is the evidence.

## C. 016A reference video (what we made)
- 540x960, 24 fps, 120 frames; Yoganidra on lion on the E6 stage plate; slow push-in; full figure in frame; smooth camera.
- Weak: still cutout (camera motion only); mouth closed (open-mouth art missing); dark blobs near hair; dark hind legs blend into the floor; lower hands unclear at this size.
- Script: build_reel3_blender_25d_bl5.py (Blender 5.2.3 patched); change list in 016A_NOTES.txt. Original script untouched.
- Frames: 120 is not 17n+5; valid lengths are 107, 124, 141. Fix when rewriting (use 124).

## D. Rules to adopt (merged from A and B)
1. Mode Ref2VA for Blender-driven shots; FL2VA only where a first/last frame must be locked.
2. Prompt names every input: "Video 1 = Blender render, defines layout, camera and staging only; Picture 1 = Yoganidra sheet (identity); Picture 2 = environment plate."
3. Prompt states "motion is made by the camera" when only the camera moves; forbids grey boxes/proxy shapes appearing in the output.
4. Scale camera moves down and log amplitude. Avoid dolly zoom and truck until tested.
5. 24 fps, frames 17n+5, same aspect (9:16) for previs and output.
6. At most 2-3 reference images per shot, one job each.
7. Ground plane with grid/detail and contact shadows; medium shots for faces.
8. Pilot first: 016A, then 006B, compare with/without previs, then 5-unit POC, then the rest.

## E. Open decisions (owner)
1. Is the 016A reference video acceptable, and what changes?
2. Run on Colab or Layer AI? (No Colab until you say go.)
3. Then I rewrite the 016A H3 prompt in Ref2VA format (and later all 21).

## F. Honesty notes
- All claims from the videos are creator narration; frames were not viewed. Numbers (credits, scores) are the creators', unverified.
- Source 1-4 findings come from my reading of the pages this session; ask me to re-open any page if you want exact wording.
