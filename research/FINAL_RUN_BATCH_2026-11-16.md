# Final run batch reel3_final_run (built 2026-11-16, build only, nothing run)

Folder: D:/aai work/anime_studio_merge/director/colab_batches/reel3_final_run
Builder: `python build_reel3_pilot.py --final-run` (function build_final_run, rows from final_plan)

## Rows, in run order (21)
1. SHOT-013B  unit 013, seed 1152, AS (013_audio.txt, EN wav) - canary row
2. SHOT-006R  unit 006A redo, seed 1052, mode none
3. SHOT-016R  unit 016C redo, seed 1231, start+end frames (both cropped to render aspect)
4. SHOT-002, SHOT-003, SHOT-004, SHOT-005, SHOT-006B, SHOT-007, SHOT-008A, SHOT-008B (first seed each)
5. SHOT-009, SHOT-010, SHOT-011 (AS), SHOT-012A, SHOT-012B, SHOT-014 (AS), SHOT-015A (AS), SHOT-015B, SHOT-016A (AS), SHOT-016B

Not included: 001 (finished), 013A/013B manifest do_not_render (013B enters only as row 1).

Count note: the brief says 22 rows, but its list sums to 21 (1 + 2 redo + 8 + 10). No row was added. Owner to confirm.

## Silent line
Mode-none rows (006R, 016R, 002-008B, 009, 010, 012A, 012B, 015B, 016B) get
"No speech, no voices, no singing, no murmuring or crowd chatter."
inserted before " non_diegetic_music:" in build_reel3_pilot.silence_line (SILENT_LINE). Applied only with silent=True (final run); older batches are untouched.

## Embed and upload
- embed_mb_total 21.47 MB (guard MAX_EMBED_MB raised 20 -> 30 in run_kaggle.py)
- upload parts: 9 blob parts (upload_00..upload_08; eight of 3 MB + one 0.16 MB) plus upload_wheel.py
- run.py 3.9 KB

## Preflight C1-C7 (reel3_preflight.check_full, batch reel3_final_run)
21/21 rows PASS on all seven checks. C4 now also requires the silent line on every silent row.

## Sample rows (decoded from the batch blob)
- SHOT-013B: AS, audio_prompt_type AS, no silent line (correct), start frame plate LOOK_PLATE_013 embedded 768x1344 JPEG, 3 refs + start = 4 pictures, highest Picture 4.
- SHOT-006R: none, silent line present, start LOOK_PLATE_006A embedded 768x1344, 3 refs + start = 4 pictures = highest Picture 4.
- SHOT-016R: none, silent line present, start FRAME_016C_START and end FRAME_016C_END embedded 768x1344 (pack copies 1536x2688 and 768x1344, both render aspect), 2 refs + start + end = 4 pictures = highest Picture 4.

## Tests
pytest test_reel3_pilot.py test_build_h3_batch*.py test_run_colab_batch*.py test_runner_safety.py: 180 passed, 0 failed (includes 2 new tests: silence line placement, final plan 21 rows and silent-only-on-mode-none).

## Runner command (NOT run; needs owner go)
Dry (prints only, no --go):
python run_colab_batch.py reel3_final_run --results "D:/aai work/anime_studio_merge/reel3_results/reel3_final_run" --min-free-gb 2 --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 19250 --max-batch-seconds 20000 --gpu G4

Go (owner decisions needed first):
- 21 shots need --canary-proof <proof of a one-shot canary> or --owner-waives-canary (owner order, logged). The brief's "first clip is watched" is not a proof by itself.
- post-fetch QA: --qa-plan + --routes + --pack, or owner-only --no-qa.
Add --go --gpu G4 to start. Deadline math: 1400 + 21 x 850 = 19250 s.

## Open items
- 22 vs 21 rows (see above).
- canary/QA flags for --go (above).
- The --requirements path is the one used by earlier reel2 runs; confirm it is the pinned Wan2GP file for this run.
