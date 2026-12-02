# Redo batch, 2026-11-16

## What changed
- director/build_reel3_pilot.py: the full_plan loop body moved into plan_unit() (no behaviour change);
  new build_full_b() (rebuilds reel3_full_b only), build_full_c(), CLI flags --full-b and --full-c.
- director/test_reel3_pilot.py: one new test (full_c order, seeds, ids unique, no clash with batch a).
- reel3_full_a: NOT touched. md5 of all 8 files checked before and after the rebuild of b and c: identical.
- Fixed prompts 011_audio.txt, 015A_audio.txt and 013_audio.txt (only the central face speaks) are used by b and c.
- Old reel3_full_b backed up to the session scratchpad before the rebuild (nothing deleted in the repo).

## reel3_full_b (rebuilt, 10 rows, one take each)
SHOT-009, 010, 011 (AS, fixed prompt), 012A, 012B, 014 (AS), 015A (AS, fixed prompt), 015B, 016A (AS), 016B.
Files: 7. EMBED_MB 11.02. Folder 11.2 MB. Guard 20 MB respected.

## reel3_full_c (new, 9 rows, in order)
1. SHOT-013B: unit 013 take 2, seed 1152, mode AS, prompt 013_audio.txt (fixed)
2. SHOT-002  3. SHOT-003  4. SHOT-004  5. SHOT-005  6. SHOT-006B  7. SHOT-007  8. SHOT-008A  9. SHOT-008B
(first manifest seed each, mode none for all eight)
Files: 7. EMBED_MB 10.64. Folder 10.8 MB.
Ids do not collide with batch a (SHOT-013, 006A, 016C, 001) or with reel3_results clip names.

## Settings
sing8, 9:16, 768x1344, seeds per row as above, AS audio_guide = audio/<UNIT>.wav, refvideo video-only for mode none and AS.

## Checks
- pytest director/test_reel3_pilot.py + test_build_h3_batch*.py: 62 passed, 0 failed (baseline 61 + 1 new).
- Preflight C1-C7 (reel3_preflight.check_full): b 10/10 PASS on every check; c 9/9 PASS on every check.
- Decoded prompts: SHOT-013B, SHOT-011, SHOT-015A contain "Only <Subject 1>'s central face moves its lips; his two side faces keep their mouths closed and perfectly still".
  Picture numbering: start frame is Picture 1 (look plate), references follow as Pictures 2..n; subject definitions point to the shifted pictures.

## Not done
- No Colab, GPU, network or paid call. Nothing rendered.
