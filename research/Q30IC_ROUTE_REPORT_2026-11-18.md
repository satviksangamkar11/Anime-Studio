# q30ic route + Wan2GP pin move, 2026-11-18 (haiku-q30ic)

Code and tests only. No Colab, no paid calls, no git push, no commits, browser untouched.

## 1. Pin
- Old pin: bd1ff5903cbc18b46c3cce3b75bd140870b536a2 (bd1ff59, 2026-11-04).
- New pin: f4cfc1259215577be9a2ee280c41efbedfb4459a (f4cfc12, 2026-11-17, "v20"). It is the tip of origin/main and the newest commit that has both the IC preset and the IC LoRA handling.
- Preset file last changed in 9f30419 (2026-11-09). IC constants exist at 9f30419 and f4cfc12.
- Source checked out detached at D:/aai work/kaggle_h3_test/wan2gp_src.

## 2. Verification at f4cfc12 (file:line in wan2gp_src)
a. IC recognition: pipeline.py:883 uses `_selected_lora(..., H3_REGENERATE_IC_LORA, 2)`. constants.py:4 defines `H3_REGENERATE_IC_LORA = "open_h3_regenerate_2k_ic_lora_bf16.safetensors"`, a separate constant. `H3_REGENERATE_LORA` (constants.py:2, open_h3_regenerate_2k_lora.safetensors) is not the IC file. pipeline.py:1680 matches only the non-IC name, and only for silent audio, which is off (pipeline.py:57, `H3_REGENERATE_SILENT_AUDIO = False`). YES.
b. IC works with Ref2VA phase 2: pipeline.py:884-885 raises unless `reference_mode` and not `image_model`. The draft is kept as a reference video (pipeline.py:1669, 1695-1697). YES.
c. Keys: guidance_phases, num_inference_steps2, switch_threshold, custom_sigmas, loras_multipliers all exist (handler model_def at handler.py:939-943 and 1159-1172; validator handler.py:1327-1329). Per-phase syntax: handler.py:1159 "`1;0` means phase 1 only, `1;0.6` sets phase 2 to 0.6, `1` applies to both"; custom_sigmas split by ";" into phase slots (handler.py:1172). YES.
d. Vanilla phase 1 with IC phase 2: the HyperFlow step restriction only applies when a HyperFlow LoRA is active (pipeline.py:879-887; handler.py:1212-1214 is inside the `hyperflow` branch). Phase-2 steps check is skipped when custom_sigmas are set (handler.py:1329). YES, no guard blocks 30 phase-1 steps. Not run on a GPU (code check only).
e. Resolution: shared/resolutions.py:29 lists "1440x2560 (9:16)". Budget: handler resolution_budget "2048x2048" (ref2va model_def); 1440x2560 = 3,686,400 px, under 4,194,304. Two-phase budget at shared/resolutions.py:545-552, guard at shared/resolutions.py:520-533 (`validate_agent_resolution`). No separate VRAM guard was found in the handler. YES (budget guard only).
f. URLs in the preset (verified at f4cfc12, "H3 Regenerate 2K IC HyperFlow 2 Phases.json"): `https://huggingface.co/DeepBeepMeep/MiniMax-H3/resolve/main/loras/open_h3_regenerate_2k_ic_lora_bf16.safetensors` and `.../loras/minimax_h3_lms_v1.0_r64.safetensors`. Non-pruned Ref2VA model_type: `minimax_h3_ref2va` (handler.py:137, REF2VA_ARCHITECTURE). YES.

## 3. Route q30ic (director/h3_director.py)
- ROUTES adds "q30ic". Model `minimax_h3_ref2va`; activated_loras = [IC URL, LMS URL]; loras_multipliers "0;1 0;1"; guidance_phases 2; num_inference_steps 30; num_inference_steps2 3; switch_threshold 0.834942; custom_sigmas "; 0.834942, 0.696852, 0.468753"; sample_solver euler; guidance_scale 1; flow_shift 12; skip_steps_cache_type "". Seed from shot (default 42).
- Resolution: 1440x2560 added for 9:16 on q30ic only; default for q30ic is 1440x2560.
- Validator: check_q30ic() is called from check_combo() first. It requires the exact LoRA list and exact settings dict, so a speed LoRA (HyperFlow, Turbo, Pika), an extra LoRA, or any step cache is refused. Ref2VA only (route rule already in settings_for).
- Pika6, sing4 and sing8 code paths are unchanged.

## 4. Pin-trace test re-trace (director/test_wan2gp_pin_trace.py)
11 of 17 tests failed at the new pin because line numbers moved. I re-located each fact by its text and checked the behaviour still holds, then updated the expected line numbers. Facts still true at f4cfc12:
- H3 handler pops input_video_strength in fix_settings and update_default_settings (handler.py:1654, 1713).
- wgp.py forces strength to 1.0 when the model has no label (wgp.py:1536-1537, label check at wgp.py:956-962).
- The pipeline still softens the end when strength < 1 (pipeline.py:1069, 1112-1118), so the "bd1ff59 drops it" message in build_h3_batch.py is still true for the director's path. Its text now says f4cfc12.
Result: 17 passed.

## 5. Files changed
- director/run_kaggle.py (WAN2GP_COMMIT)
- director/h3_director.py (pin comment, ROUTES, Q30IC constants, route_preset, resolution_of, settings_for, check_q30ic, check_combo, docstring)
- director/test_h3_director.py (4 q30ic tests)
- director/test_wan2gp_pin_trace.py (PIN, re-traced line numbers)
- director/test_build_h3_batch_m24.py (pin)
- director/build_h3_batch.py (message text bd1ff59 -> f4cfc12, two places)
- director/test_e2e_blocking_lock.py (match text)
- research/Q30IC_ROUTE_REPORT_2026-11-18.md (this file)
Not changed on purpose: the colab_batches/* history folders; the director/t0_pack docs that describe past runs.

## 5b. Extra fix found by the full run
- director/build_new_shots_batch.py build(): it overwrote run_kaggle.png_b64 and run_kaggle.embedder and never restored them. Later tests in the same process (test_dry_run, test_pipeline, test_preflight) then got JPEG paths. Pre-existing bug, not from the q30ic edit. Fixed with save/restore in try/finally.

## 6. Test result
- Full director suite, one clean run after the fix: 2601 passed, 1 xfailed, 0 failed (339 s).

## 7. Problems
- Not run on a GPU or Wan2GP (code and offline tests only). The IC refiner after a 30-step vanilla phase 1 is UNVERIFIED until one test clip runs (owner gate).
- The first full runs were false failures: three runs overlapped, and C: is 99% full. Only the clean run counts.
