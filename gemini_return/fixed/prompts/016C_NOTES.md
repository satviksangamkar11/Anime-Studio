# 016C notes (agent-016C, 2026-11-16)

## Files
- Prompt: gemini_return/fixed/prompts/016C.txt (one line, 5853 chars, no CR/LF, no trailing newline)
- Batch: director/colab_batches/reel3_016C_test (run.py, upload_00.py, upload_wheel.py, render_manifest.json; 2.3 MB, no GPU run)
- Pack copies: reel3_pack/refs/FRAME_016C_START__FROZEN_2026-11-16.png, reel3_pack/refs/FRAME_016C_END_OWNER_v2__FROZEN_2026-11-16.png (the master and Brahma sheet were already in refs/), reel3_pack/refvideo/016C.mp4 (copy of clips_v2/016C.mp4, video only)

## Settings (decoded from the batch blob and checked against expected_settings("sing8"): no mismatch)
- Model minimax_h3_singularity_v2_pruned, Pika Turbo 8-step LoRA, euler, 8 steps, shift 12, guidance 1
- video_length 141 (107+17*2, equals the 5.875 s reference clip), 768x1344
- Rows SHOT-T0-A-S1231 and SHOT-T0-A-S1232 (seeds 1231/1232; no manifest unit uses them)
- image_prompt_type SE (start = FRAME START, end = FRAME END owner v2), video_prompt_type IV-U, audio_prompt_type "" (mode none)
- refs (Pictures 1-4): START, END, YOGANIDRA_MASTER_FROZEN_v2__final.png, SHEET_BRAHMA_BODY_native__final.png (sheet clause after Picture 4)

## Decisions
- Start+end: director settings_for accepts start/end on ref2va (docstring "start/end frames still allowed"), so the anchored end is expressed through the row keys start/end added in a driver outside director code. build_reel3_pilot.build_row does not emit them. NOT tested in the Wan2GP handler (no run).
- Pictures 3 and 4 added (master + Brahma sheet), since the format allows them; Brahma appears only as a tiny devotee in the end frame, so his sheet is a reference for that shape only.
- Brahma arrival (not in the brief): tiny kneeling Brahma comes into view at lower left at 2.40-3.60 s during the pull-back/expansion. Wording is the agent's choice.
- Cold Himalayan wind bridge: not in the brief's soundscape for 016C, so not written. The spec says the bridge moves to the end of 016C: conflict left for the owner.
- Tongue: not mentioned in the prompt (owner: keep tongues out in the END frame, no smile).
- "Lips closed" lock not used globally; only lion mouth closed and "does not speak".
- Preflight-related: pack refs START/END are 752x1344 after jpeg_b64 refs scaling (aspect kept, not cropped).

## Checks run
- C1 frames 141 = clip 141 (768x1344, 24/1, video only): PASS
- C2 files in pack: PASS
- C3 4 refs = highest Picture 4: PASS
- C4 prompt (check_prompt, need_sfx): PASS
- C5 settings vs expected_settings("sing8") on decoded blob: PASS
- C6 video-only clip, mode none: PASS
- C7 sheet clause after Picture 4 only, no CROP: PASS
- derive_subjects: Subject 1 in Picture 1, Subject 2 in Picture 4
- Stock reel3_preflight.py (run()/all_in()): 12/0 PASS on the existing manifest and T0 rows, but it does NOT read 016C. Running it rewrote research/blender_h3/REEL3_PREFLIGHT_REPORT.md (shared file, now untracked and overwritten).

## Not done
- No Colab, no render, no paid call.
