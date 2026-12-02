# Model cache on Google Drive: plan (2026-11-18)

Goal: stop downloading models and reinstalling pip on every Colab run.

## Where the time goes today (ssv_q30ic_v1 log)
- pip install of Wan2GP requirements: ~186 s on every run
- Model download from Hugging Face into /content/cache/ckpts on every run (tens of GB)
- Model load into GPU: needed every run and cannot be cached (the VM is new each time)

## Sizes (Wan2GP f4cfc12; from director/t0_pack/drive_cache_manifest.json)
| Item | GB | Routes |
|---|---|---|
| Qwen3-VL-32B text encoder (int8) | 24.9 | all |
| Video VAE + audio VAE + latent upscaler | 3.8 | all |
| Ref2VA non-pruned int8 (q30ic, best quality) | size to confirm | q30ic |
| IC Regenerate 2K LoRA + LMS LoRA | size to confirm | q30ic |
| Singularity v2 pruned int8 | 19.5 | sing4 / sing8 |
| Ref2VA pruned int8 | 19.6 | pika6 / old runs |
| FL2VA pruned int8 | 19.6 | pika6 FL |
| Pika 6-step LoRAs (x2) | 2.6 | pika6 |
| Pika Turbo 4-step / 8-step LoRAs | 7.2 | sing4 / sing8 |

- q30ic only (the current standard): ~55-65 GB
- every route (old + current): ~125-135 GB

## Route
The PC cannot hold it (D: 18.8 GB free, C: 11.1 GB, no Drive for Desktop installed).
Instead, Colab writes straight to Drive:
1. **First run (seed):** mount Drive, then download each manifest file into MyDrive/wan2gp_cache/{ckpts,loras} and check its sha256.
2. **Every later run:** mount Drive, copy the cache to /content once (1-2 min) or symlink it, and skip any file whose size and sha already match.
3. **pip:** save the built wheels to MyDrive/wan2gp_cache/wheels/<commit> once; later runs use `pip install --no-index --find-links`, which should cut ~186 s to about 30-60 s.
4. Clips also save to MyDrive/renders/<batch>/ as they finish (owner rule, 2026-11-12), and still download to the PC.

## Checklist
- [ ] Owner: Google Drive free space / plan size
- [ ] Confirm the non-pruned Ref2VA int8 and IC/LMS LoRA sizes; add them to the manifest
- [ ] Drive mount + cache step in run_kaggle.build (one shared place, so every batch gets it)
- [ ] Wheel cache keyed by Wan2GP commit
- [ ] Clips copy to Drive as they land
- [ ] Dry run, then one seed run (costs units; ask first)
