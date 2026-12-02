# FULL BATCH VERIFY 2026-11-16 (READ-ONLY)

Scope: director/colab_batches/reel3_full_a and reel3_full_b, built from gemini_return/fixed/G_colab_run_manifest_FIXED.json.
Method: independent decode of both batches (upload_NN.py base64 parts -> refs/audio/refvideo blob; run.py settings literal -> per-row settings). Script: scratchpad verify.py. No Colab, no GPU, no network, no edits to batch/prompt/manifest files.

VERDICT: PROBLEMS (one spec mismatch on 12 plate rows; one open owner conflict on 016C)

## 1. Coverage and order: PASS
- a = 12 rows, b = 10 rows, total 22. Order: 013, 006A, 016C, 001, 002, 003, 004, 005, 006B, 007, 008A, 008B | 009, 010, 011, 012A, 012B, 014, 015A, 015B, 016A, 016B.
- Missing: none. Duplicate: none. do_not_render 013A/013B: absent from both folders.
- render_manifest.json and run.py settings keys match row for row.

## 2. Per-row structure: PASS (with one note)
- Video frames: video_length == render_frames (source) == units_v2 == manifest frames for 22/22; all on the 107+17k grid; refvideo ffprobe frame count matches for 22/22.
- Ref files: 68/68 present in reel3_pack/refs and in the batch blob.
- Picture count == highest <Picture N> in prompt, 22/22. No <Picture 0>, no gaps, 22/22.
- No blank line, no CR/LF, prompt <= 7000 chars (max 5853, 016C).
- <Subject k> -> <Picture N> in range: 29/29.
- Note: the sheet clause "(a character look reference sheet ...)" also sits on the YOGANIDRA master pictures (012A, 012B, 014, 015B, 016A). This comes from the source prompts (each has it once), not a builder error, so not counted as a failure.

## 3. Plate units and 016C: PARTIAL
- 12 plate rows (003 004 005 006A 006B 007 009 010 011 012A 013 015A): start = LOOK_PLATE_<id>__final.jpg, image_prompt_type S, Picture 1 = start, shifted refs follow, sheet clause on the right picture. 12/12.
- FAIL: start file is NOT byte-identical to gemini_return/fixed/look_plates/LOOK_PLATE_<id>__final.png. It is a JPEG re-encode at 750x1344 (source PNG is 1536x2752, same aspect). 0/12 byte-identical.
- 016C: SE, start = FRAME_016C_START__FROZEN_2026-11-16.jpg, end = FRAME_016C_END_OWNER_v2__FROZEN_2026-11-16.jpg, plus 2 refs = 4 pictures. PASS.

## 4. Audio: PASS
- Mode AS with EN wav for 011 013 014 015A 016A (audio_prompt_type AS, audio_guide audio__<id>.wav): 5/5. Wav bytes identical to voice_system/unit_audio/en/<id>.wav, and duration matches frames/24 within 0.06 s.
- All other rows audio none, 015B none. Refvideo mp4 has no audio stream for 22/22.

## 5. Settings: PASS
- All 22 rows: minimax_h3_singularity_v2_pruned, Pika H3 Flex Turbo 8-step LoRA, euler, 8 steps, flow_shift 12, guidance 1, guidance_phases 1, 768x1344, loras_multipliers 1.0, seed = 1000+unit_index*10+1.
- settings_sha256 in render_manifest.json reproduces for all rows with json.dumps(sort_keys=True, indent=1).

## 6. Content sanity: PASS (016C flagged)
- 010: "Kshepana" + "lower hands" present.
- 011, 013, 015A: "kneel" and "two arms" present (3/3).
- 015B: "listens in silence", "lips closed", no speech verbs. PASS.
- 016C: no "wind" and no "bridge" in the final prompt. PASS for the prompt, but see open conflict below.

## 7. Folder sizes and files: PASS
- reel3_full_a 15,003,661 B (14.31 MB), largest upload_02.py 3,000,079 B; run.py 97,758 B.
- reel3_full_b 11,721,770 B (11.18 MB), largest upload_00.py 3,000,079 B; run.py 77,426 B.
- Parts are ~3.0 MB decimal (just over 3 MB), consistent with the ~3 MB split.

## PROBLEMS
1. Plate rows (12): start frame is a 750x1344 JPEG, not the byte-identical LOOK_PLATE PNG (1536x2752). Spec requires byte-identical. Builder uses the JPEG embedder on purpose (build_reel3_pilot.py docstring). Owner or builder must accept the JPEG downscale or the batch must be rebuilt with the PNG.
2. 016C: owner conflict still open. 016C_NOTES.md says the cold Himalayan wind bridge was not written and "the spec says the bridge moves to the end of 016C: conflict left for the owner". The prompt has no wind bridge, as the check expects. Owner must decide before render.

## Checker notes (not batch faults)
- Script mapped KAMADEVA .jpg to .png in one comparison, a false alarm; the batch matches the source.
