# Canary and render-aspect crop, 2026-11-16 (build only, no Colab, no GPU, no spend)

## 1. Crop fix (director/build_reel3_pilot.py), revised per coordinator decision
- Cause: look plates and 016C FRAME files are 1536x2752 (ratio 0.5581). jpeg_b64 scales refs/ pictures to the render height, so the plate embedded at 750 or 756 px wide and the model rendered 768x1376 clips.
- Decision (coordinator, 2026-11-16): crop to the RENDER aspect 768:1344 (4:7, 0.5714), never stretch.
- `crop_render_box(w, h)`: largest centred box of 4:7 (width a multiple of 4, height = width x 7/4).
  - 1536x2752 -> 1536x2688 (box 0,32,1536,2720; trims 32 px top and bottom)
  - 768x1376 (016C END) -> 768x1344 (box 0,16,768,1360)
- `crop_render(src, dst)` writes the crop; `is_render_aspect(path, tol=0.001)` checks the 0.1% tolerance.
- Applied to: look plate start frames (all plate rows, cropped from gemini_return/fixed) and 016C start/end frames (cropped from the ORIGINALS in reel3_masters/yoganidra_clean, not from the earlier refs copies, so no double crop). Written as copies in reel3_pack/refs with the same file names. Originals are not touched. Other refs (CROP_, sheets, ENV) are not cropped.
- Tests (director/test_reel3_pilot.py): crop box exactness; built-row start/end pictures within 0.1% of 768:1344 and embedded exactly 768x1344; gate over all 22 reel3_full_plan rows (14 start/end pictures: 12 plates + 016C start and end).

## 2. Rebuilt batches (reel3_full_a untouched)
- reel3_full_b: 10 rows (SHOT-009, 010, 011, 012A, 012B, 014, 015A, 015B, 016A, 016B), 11.2 MB folder, 11.09 MB embedded.
- reel3_full_c: 9 rows (SHOT-013B seed 1152 AS, then 002, 003, 004, 005, 006B, 007, 008A, 008B), 10.9 MB folder, 10.71 MB embedded.
- Preflight C1-C7: all rows PASS in both batches.
- Decoded embedded start frames (builder embedder), 3 samples:
  - reel3_full_b SHOT-009: pack 1536x2688, embedded 768x1344
  - reel3_full_b SHOT-010: pack 1536x2688, embedded 768x1344
  - reel3_full_c SHOT-013B: pack 1536x2688, embedded 768x1344

## 3. Canary batches (one-shot, see reason below)
- run_colab_batch.py `--write-canary-proof` accepts a ONE-shot batch only (`write_canary_proof` raises for any other count). `canary_problems` lets a multi-shot `--go` pass only with a proof whose shot is in the batch and whose settings_sha256 matches. A 2-row canary cannot produce its own proof, so two one-shot batches were built instead of reel3_canary_redo.
- reel3_canary_013B: SHOT-013B, seed 1152, mode AS, prompt_audio_file, audio/013.wav, start refs/LOOK_PLATE_013__final.png. Preflight C1-C7 PASS.
- reel3_canary_015A: SHOT-015A, seed 1171, mode AS, prompt_audio_file (prompts/015A_audio.txt), audio/015A.wav, start refs/LOOK_PLATE_015A__final.png. Preflight C1-C7 PASS.
- Both folders are in director/colab_batches/. The owner runs them one at a time, writes the proof with `--write-canary-proof --owner-ok` from the first, then runs the multi-row batch with `--canary-proof`.

## 4. Dead-man deadline behaviour (run_colab_batch.py batch())
- Default limit = `rs.deadman_seconds(0.75 * max frames, shots)` (3942 s for 12 rows), capped by `--max-batch-seconds` (default 10800).
- When the limit is reached it STOPS the session, it does not only warn: the wait loop kills the local `colab exec` (rc 124), fetches the finished clips, raises RunError, and the `finally` runs `colab stop -s <session>` unless the fetch failed (then the session is kept and the message says so).
- The clock starts after the script is confirmed started, so uploads are not counted.
- Flag: `--deadline-seconds N` replaces the estimate (still capped by `--max-batch-seconds`).
- Values from the measured times (first shot 1400 s including model load, later shots 600-850 s):
  - one-shot canary (reel3_canary_013B, reel3_canary_015A): `--deadline-seconds 1800`
  - 10-row reel3_full_b: 1400 + 9 x 850 = 8050 s worst case, so `--deadline-seconds 9000`
  - 9-row reel3_full_c: 1400 + 8 x 850 = 8200 s worst case, so `--deadline-seconds 9000`

## 5. Tests
- test_reel3_pilot.py (15), test_run_colab_batch.py, test_run_colab_batch_w11.py, test_build_h3_batch.py (+ ref2va, refvideo): 101 passed, 0 failed.

## Notes
- The row field `aspect` stays "9:16" (the model aspect of the existing SHOT-001 rows); only the start/end pictures changed to 768:1344.
- 016C (reel3_full_a) was not rebuilt; its start/end crop uses the same code path when that batch is next built.
- The 2-row reel3_canary_redo batch was not built (see section 3).
