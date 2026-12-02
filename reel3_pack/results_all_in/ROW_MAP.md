# reel3_all_in row map (12 rows, run order)

| # | row id | unit | mode | route | seed | frames | images (Picture 1..n) | prompt file | prompt chars |
|---|---|---|---|---|---|---|---|---|---|
| 1 | SHOT-T0-A-S1051 | 006A | none | sing8 | 1051 | 107 | SHEET_BRAHMA_BODY_native__final.png, ENV_E2_BRAHMALOKA_9x16_2K__final.png, SHEET_DAKSHA_BODY_native__final.png | 006A.txt | 4726 |
| 2 | SHOT-T0-A-S1191 | 016A | none | sing8 | 1191 | 124 | YOGANIDRA_MASTER_FROZEN_v2__final.png, ENV_E6_STAGE_HOLD_9x16_2K__final.png | 016A.txt | 4611 |
| 3 | SHOT-T0-B-S1191 | 016A | KS | sing8 | 1191 | 124 | YOGANIDRA_MASTER_FROZEN_v2__final.png, ENV_E6_STAGE_HOLD_9x16_2K__final.png | 016A_audio.txt | 4305 |
| 4 | SHOT-T0-C-S1191 | 016A | AS | sing8 | 1191 | 124 | YOGANIDRA_MASTER_FROZEN_v2__final.png, ENV_E6_STAGE_HOLD_9x16_2K__final.png | 016A_audio.txt | 4305 |
| 5 | SHOT-T0-B-S1141 | 014 | KS | sing8 | 1141 | 141 | YOGANIDRA_MASTER_FROZEN_v2__final.png, ENV_E6_STAGE_CLOSE_9x16_2K__final.png | 014_audio.txt | 4234 |
| 6 | SHOT-T0-C-S1141 | 014 | AS | sing8 | 1141 | 141 | YOGANIDRA_MASTER_FROZEN_v2__final.png, ENV_E6_STAGE_CLOSE_9x16_2K__final.png | 014_audio.txt | 4234 |
| 7 | SHOT-T0-FL-S1141 | 014 | AS | sing8 | 1141 | 141 | YOGANIDRA_MASTER_FROZEN_v2__final.png, ENV_E6_STAGE_CLOSE_9x16_2K__final.png | 014_audio_presetsound.txt | 4231 |
| 8 | SHOT-T0-B-S1151 | 013 | KS | sing8 | 1151 | 141 | SHEET_BRAHMA_BODY_native__final.png, ENV_E6_STAGE_SIDE_9x16_2K__final.png, YOGANIDRA_MASTER_FROZEN_v2__final.png | 013_audio.txt | 4723 |
| 9 | SHOT-T0-C-S1151 | 013 | AS | sing8 | 1151 | 141 | SHEET_BRAHMA_BODY_native__final.png, ENV_E6_STAGE_SIDE_9x16_2K__final.png, YOGANIDRA_MASTER_FROZEN_v2__final.png | 013_audio.txt | 4723 |
| 10 | SHOT-T0-A-S1001 | 001 | none | sing8 | 1001 | 141 | KAMADEVA_FROZEN_owner_sheet_2026-11-14.jpg, ENV_E0_GARDEN_9x16_2K__final.png, SHEET_RATI_BODY_native__final.png | 001.txt | 5119 |
| 11 | SHOT-T0-REF-S1051 | 006A | none | sing8 | 1051 | 107 | CROP_BRAHMA_SEATED.png, ENV_E2_BRAHMALOKA_9x16_2K__final.png, CROP_DAKSHA_FRONT.png | 006A.txt | 4562 |
| 12 | SHOT-T0-D-S1001 | 001 | none | pika6 | 1001 | 141 | KAMADEVA_FROZEN_owner_sheet_2026-11-14.jpg, ENV_E0_GARDEN_9x16_2K__final.png, SHEET_RATI_BODY_native__final.png | 001.txt | 5119 |

Notes

- Row 12 (SHOT-T0-D-S1001) = 001 pika6 vs row 10 (SHOT-T0-A-S1001, sing8): same refs, refvideo, prompt and seed; only the route differs.
- Row 11 (SHOT-T0-REF-S1051) tests sheet clutter vs single pose, not resolution (crops come from the 1376 px sheets).
