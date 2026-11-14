# Reel 2 watermark pass, 2026-11-12 (agent wm-reel2)

Input: `flow_outputs/anime_kalika_puran_bhag1/reel2/keyframes_2k/SHOT-00N__v01_A_2K.png` (1536x2752). Output: `.../reel2/keyframes_2k_clean/SHOT-00N__v01_A_2K_clean.png` + `corner_check_SHOT-00N.png` (before | after, 400x400 corner). Originals and Reel 1 untouched.
Interpreter: default `python` (Python 3.14, torch 2.12.1+cu126, CPU/CUDA auto), weights `anime_studio/flow/lama_weights/big-lama.pt`.

## Method
Proven LaMa-first system: `lama_inpaint.lama_blend` (LaMa from the ORIGINAL, 640 px window, feathered) with `remove_sparkle.stamp_mask`, dilate 10 (tool default `DILATE`).
`director/watermark_auto.py` was run first (all 5 reported "clean") but its detector (`find_stars`, THR 0.7) finds only 0-2 of the 2 stamps on these images
(SHOT-001: none; 003/004: only the small star at anchor score 0.50; 002: small only; 005: both). It therefore masks too little and its "clean" verdict is NOT reliable here.
Fix used (no new method): both stamps masked at the fixed Flow geometry that the tool's own detector measured on SHOT-002/005 (window coordinates, 300 px BOX: small star hh=24 at (161,161), big star hh=48 at (56,57)), then the same `lama_blend`. Throwaway script: scratchpad `wm_fixed.py <dilate> <shots>` (not a repo file).
Tool gap to report: detector misses low-contrast stamps on cream cloud / grey translucent marks; `watermark_auto` `sparkle_left == 0` can pass with a visible mark. Suggest a fixed-geometry fallback mask in `watermark_auto`.

## Per shot
| Shot | Tool | Mask (px) | Tries | Verdict | Max diff outside box |
|---|---|---|---|---|---|
| 001 | LaMa, fixed 2-stamp mask, dilate 10 | 8646 | 1 | OK (cloud, no ghost) | 0 |
| 002 | same | 8646 | 1 | OK (step edge continues cleanly) | 0 |
| 003 | same, dilate 10 | 8646 | 3 (10, 6, 14; 6 left ghost outlines, 14 smeared toes more; chose 10) | NEEDS_REVIEW: stamp sat on the toes/ankle, LaMa invents that detail (toes slightly softened) | 0 |
| 004 | same, dilate 14 | 10997 | 3 (10 left a dark blob at the step-stripe end, hybrid lama_on_clean worse, 6 ghost; 14 clean) | OK | 0 |
| 005 | same, dilate 14 | 10997 | 3 (10 and 6 left smudge/outline, 14 clean) | NEEDS_REVIEW: tiny toe-tip smudge under the big star area, owner glance advised | 0 |

Outside-box check: changed pixels lie in a 252-256 px corner box (y>=2496/2500, x>=1281/1285). Max abs difference outside that box = 0, also outside the whole 640 px LaMa window = 0, all five (original vs clean, numpy, same shape).
Hybrid `lama_on_clean` (alpha-clean + residue mask 4) tried on all 5 with fixed stamps: worse (dark fragments left), rejected.

## Tests
`pytest flow/scripts/test_remove_sparkle.py flow/scripts/test_lama_inpaint.py flow/scripts/test_tidy_final.py director/test_watermark_auto.py`: 35 passed, 1 warning (torch.jit.load deprecation on 3.14).
