# Reel 3 pilot: settings cross-check (2026-11-15)
Compared: decoded settings of director/colab_batches/reel3_pilot_016A (sing8) vs (a) T0 arm C (director/t0_pack/_review_settings.json, Singularity V2 pruned + Pika Turbo 8-step, ran on G4 2026-11-05), (b) Reel 2 batches (all pika6), (c) Wan2GP handler defaults + shipped presets (bd1ff59), (d) handler docs for audio.

| setting | Reel 3 pilot | evidence | status |
|---|---|---|---|
| model_type | minimax_h3_singularity_v2_pruned | arm C T0 | match |
| LoRA | Pika-Labs Turbo 8step_hd_ref2va, multiplier 1.0 (only adapter) | arm C; HF URL answers 200 (checked 2026-11-15) | match |
| sampler / steps | euler / 8 | arm C | match |
| flow_shift / guidance / phases / sigmas / skip cache | 12 / 1 / 1 / "" / "" | arm C, handler defaults | match |
| resolution | 768x1344 | arm C, Reel 2 | match |
| video_length | 124 (013 and 001: 141; 006A: 107) on the 107+17k grid | handler, units_v2 | match |
| sliding_window_size | 362 | handler default | match |
| image_refs_relative_size / remove_background_images_ref | 100 / 0 | handler Ref2VA defaults | match |
| custom_settings.audio_refinement | none | director default, Reel 2 | match |
| audio shift | not a setting (fixed 3.0 in pipeline.py:1236); manifest field removed | t0_pack README | fixed |
| prompt_enhancer | not set (default off; shipped speech presets set "TI" on purpose, we do NOT want a rewrite) | Reel 2 runs without it | match to Reel 2 |
| video_prompt_type | IV-U (images + one reference video) | Reel 2 `reel2_new2` SHOT-02N used IV-U with the pika6 Ref2VA model and ran | PROVEN with pika6, NEW with Singularity |
| audio_prompt_type | "" for none; AS / KS for 013 (patch in progress) | handler docs lines 126, 892-905 | to verify in pilot3 |
| GPU | A100 (owner override; every earlier H3 run was G4) | runner allows A100 | NEW |

## The one real gap
Singularity V2 + Turbo 8-step has only run with images ("I") in T0, and the reference-video letters IV-U have only run with pika6. The combination sing8 + reference video has never run. Mitigation: canary clip first (cheapest unit, 006A, 107 frames), view it, continue only if it follows the clip; fallback = pika6 Ref2VA + IV-U (proven in reel2_new2).
