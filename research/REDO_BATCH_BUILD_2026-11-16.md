# REDO batch build, 2026-11-16 (reel3_redo_run)

Build only. No Colab, no GPU, no network, no paid call. The batch was not run (dry run only, no --go).

## What was built
- Builder: `director/build_reel3_pilot.py`, new `REDO` list, `redo_plan()`, `build_redo()`, `--redo` flag.
- Batch folder: `director/colab_batches/reel3_redo_run/` (8 files, embed 13.2 MB, limit 30 MB).
- Rows, in order (one take each, silent line on mode-none rows, AS with EN wav on AS rows):
  1. SHOT-015A (unit 015A, AS, plate start, seed 1171)
  2. SHOT-011 (unit 011, AS, plate start, seed 1121)
  3. SHOT-010 (unit 010, plate start, seed 1111)
  4. SHOT-002S (unit 002, seed 1012)
  5. SHOT-006S (unit 006B, plate start, seed 1062)
  6. SHOT-005S (unit 005, plate start, seed 1043)
  7. SHOT-012A (unit 012A, plate start, seed 1131)
  8. SHOT-012B (unit 012B, seed 1141)
  9. SHOT-014 (unit 014, AS, seed 1161)
  10. SHOT-015B (unit 015B, seed 1181)
  11. SHOT-016A (unit 016A, AS, seed 1191)
  12. SHOT-016B (unit 016B, seed 1201)
- SHOT-016S (016C start+end) dropped by owner order 2026-11-16 (tongue held in post by freezing the last frame).
- Row ids checked against `reel3_results` (all folders): no clip name collides with the 12 ids.

## Pack inputs
- Old refs kept in `reel3_pack/refs/_old_before_redo/`: SHEET_SHIVA_BODY_2K__final.png, SHEET_SHIVA_FACE_PROPS_native__final.png, LOOK_PLATE_006B/011/015A__final.png.
- `reel3_pack/refs` now holds the new Shiva sheets (2752x1536, copied from `reel3_masters/sheets_native_clean`, md5 matches the masters) and the new plates (1536x2752, from `gemini_return/fixed/look_plates`). The builder crops the plates to 768:1344 and embeds them at 768x1344 (checked).
- Reason for the manual refresh: `copy_refs` prefers an existing refs copy, so stale Shiva sheets would have been used silently.

## Checks
- Tests: `pytest test_reel3_pilot.py test_build_h3_batch*.py test_run_colab_batch*.py test_runner_safety.py`: 184 passed, 0 failed. New test `test_redo_plan_is_12_rows_in_owner_order` passes.
- Preflight C1-C7 (`reel3_preflight.check_full` on the redo batch): 12/12 rows PASS on all seven checks.
- Decoded rows: SHOT-006S start = LOOK_PLATE_006B (embedded 768x1344); SHOT-011 prompt has the central-face lips line; SHOT-010 prompt has the water-pot line. 015A plate also 768x1344.
- Dry run (owner order 2026-11-16, current; 14500 / 15500 dry run superseded): `python run_colab_batch.py reel3_redo_run --results "D:/aai work/anime_studio_merge/reel3_results/redo_run" --min-free-gb 2 --requirements "D:\aai work\kaggle_h3_test\wan2gp_src\requirements.txt" --gpu A100 --deadline-seconds 16500 --max-batch-seconds 17500 --owner-waives-canary --no-qa`. Printed: 12 shots, MAXBATCH 17500.0 s, DEADLINE 16500.0 s, "dry run printed" (see final section below). No CHECK or REFUSED line. No `--go`.
- Deadlines 16500 / 17500 s (was 10300 / 11000; earlier 14500 / 15500 superseded): from measured times, the first shot takes about 1400 s and the others 550-1300 s, so 10300 s was too tight for 12 shots (Codex HIGH finding 1).

## Era line (repair 2026-11-16, agent-repair3: shortened)
- Every REDO row (12 of 12, silent and AS alike) carries the era sentence once, flat in the prompt, immediately before ` overall_soundscape:`. Text is now the short positive phrase `Era: ancient Vedic-Puranic India, timeless and natural throughout.` (no object lists, no negatives, per advisor). `era_line()` raises if the anchor is not found exactly once and does not duplicate it.
- Row order changed (agent-repair3): 015A, 011, 010, 002S, 006S, 005S, 012A, 012B, 014, 015B, 016A, 016B. Seeds and modes unchanged per row.
- Previous folder (before this rebuild) copied to scratchpad `reel3_redo_run_prev`.
- 006B plate: `look_plates/LOOK_PLATE_006B__final.png` is embedded only in SHOT-006S (start frame). It is still the old plate; the owner session replaces it, then the batch needs one more rebuild. No other row embeds 006B.
- Tests after this change: 185 passed. Preflight C1-C7 12/12 PASS. Dry run exit 0 (DEADLINE 16500, MAXBATCH 17500).
- Applied only through `redo_plan()` (`era=True`); the final run and the other batches are unchanged.
- No check was relaxed: the AS rows still pass `check_audio_prompt` (soundscape = "Soft natural ambience only.", no forbidden words), C4 and C7 pass 12/12.
- Test: `test_redo_rows_carry_era_line_once_before_soundscape` (once per row, before overall_soundscape, one line, <= 7000 chars).
- Prompt file `gemini_return/fixed/prompts/015A_audio.txt` (medium shot with whole kneeling body) was picked up in the rebuild; the 015A row now says "85mm high-angle medium shot with his whole kneeling body in view".
- Decoded rows SHOT-015A, SHOT-002S, SHOT-010: era count 1, before overall_soundscape, no newline.
- Tests after repair: `pytest director/test_reel3_pilot.py director/test_build_h3_batch*.py director/test_run_colab_batch*.py director/test_runner_safety.py`: 185 passed.

## Open items and flags
- Row 010 rebuilt 2026-11-16 with the new no-crown plate (`look_plates/LOOK_PLATE_010__final.png`, 1536x2752; stale refs copy backed up in `reel3_pack/refs/_old_before_redo/LOOK_PLATE_010__final.png`) and the final `prompts/010.txt`. Checked: start = new plate, embed 768x1344, prompt has 'no crowns', 'monsoon', 'winter'. Batch rebuilt, C1-C7 12/12 PASS, dry run exit 0.
- Seed 1043 for 005 is the owner's value; it is not in the manifest seed list (1041, 1042).
- The run was asked with `--gpu A100`. CLAUDE.md and the memory say the proven GPU is the G4 and never an A100. Confirm the GPU before any `--go`.
- `--owner-waives-canary` was passed as ordered; it applies only to a `--go` run. The dry run notes that a 12-shot `--go` needs a canary proof unless waived.
- Not run: no `--go`, no Colab command, no touch of `reel3_final_run` or `reel3_results/final_run`.

## Final flags and dry run (owner order 2026-11-16, agent-repair2)
- Runner stops at the LOWER of --deadline-seconds and --max-batch-seconds, and its default cap is 10800 s, so both flags are passed: `--deadline-seconds 16500 --max-batch-seconds 17500`.
- Upper bound: first shot about 1400 s + 11 x 1300 s = 15700 s, plus margin to 16500 s / 17500 s.
- Dry run printed: `DEADLINE: 16500.0 s used`, `MAXBATCH: 17500.0 s cap`, `dry run printed`, exit 0. No `--go`, no Colab command executed.
- Preflight C1-C7 on all 12 rows: 12/12 PASS on all seven checks (re-run after the rebuild).
- SHOT-015A decoded prompt: `close-up` occurs 0 times. Era sentence occurs 1 time. Central-face lips line present ("Only <Subject 1>'s central face moves its lips; his two side faces keep their mouths closed and perfectly still.").
- Tests after rebuild: 185 passed, 0 failed.
- Previous batch folder copied (nothing deleted) to the scratchpad folder `reel3_redo_run_backup_before_2026-11-16`.
- Open: the dry run passed `--gpu A100`. The memory says the proven GPU is G4. Confirm GPU before any `--go`.

## 006B crown plate rebuild (coordinator, agent-repair3)
- New plate `gemini_return/fixed/look_plates/LOOK_PLATE_006B__final.png` (1536x2752, sha256 0bfc228e...) copied into `reel3_pack/refs/LOOK_PLATE_006B__final.png`. Stale copy backed up to `reel3_pack/refs/_old_before_redo/LOOK_PLATE_006B__final_before_crown.png`.
- Batch rebuilt (`--redo`), previous build copied to scratchpad `reel3_redo_run_prev2`.
- SHOT-006S start frame: the batch blob contains the new plate, cropped and embedded at 768x1344 (jpg sha256 a3f816dd...); the old plate is not in the batch.
- Tests 185 passed. Preflight C1-C7 12/12 PASS. Dry run exit 0 (DEADLINE 16500, MAXBATCH 17500). No --go.
- Rows embedding 006B plate: SHOT-006S only.
- Still open: `--gpu A100` in the dry run (memory says the proven GPU is G4).
