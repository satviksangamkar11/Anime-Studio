# SSV batch dry run, Shiva Summons Vasuki, route q30ic, 2026-11-18 (haiku-ssvbatch, rev 2)

No Colab session, no paid call, no git commit or push, no browser.

## Batch
Folder: director/colab_batches/ssv_q30ic_v1/ (run.py, upload_00..03.py, upload_wheel.py, render_manifest.json, shot_specs.json, SHA256SUMS, launch_ssv.py, launch_log.txt).
Builder: director/build_ssv_batch.py (new). It calls run_kaggle.build, h3_director.settings_for (route q30ic) and build_h3_batch helpers. build_h3_batch.main needs story, pack, routes and lock, so a flat spec builder is used.
Input folder: D:/aai work/flow_outputs/shiva_summons_vasuki/render_inputs_v1/. The six references were COPIED (originals kept) into render_inputs_v1/refs/, so the builder keeps their aspect ratio (no centre crop).

Render order: 1. SHOT-902 (SSV-C2), 2. SHOT-901 (SSV-C1), 3. SHOT-903 (SSV-C3). Ids are SHOT-NN style because check_shot_id rejects SSV-C2 (labels kept in shot_specs.json).

| shot | label | frames | seed | start | end | refs (picture order) |
|---|---|---|---|---|---|---|
| SHOT-902 | SSV-C2 | 124 | 4242 | F2_START | F3_END_START | refs/S1,S2,S3,V1,V2,V3 (pics 3-8) |
| SHOT-901 | SSV-C1 | 107 | 4141 | F1_START | none | refs/S1,S2,S3 (pics 2-4) |
| SHOT-903 | SSV-C3 | 124 | 4343 | F3_END_START | F4_END | refs/S1,S2,S3,V1,V2,V3 (pics 3-8) |

## Proofs (script in D:/aai work/tmp_pytest/ssv_proof.py, not in the repo; PROOF PASS)
Settings decoded from run.py; images from the split blobs; each embedded image compared byte-for-byte with the builder's JPEG of the input file.
- Settings, all 3 shots: model minimax_h3_ref2va; LoRAs exactly IC + LMS URLs; loras_multipliers "0;1 0;1"; guidance_phases 2; steps 30; steps2 3; euler; flow_shift 12; guidance 1; switch_threshold 0.834942; custom_sigmas "; 0.834942, 0.696852, 0.468753"; no step cache; resolution 1440x2560; video_length 124/107/124; seeds 4242/4141/4343. ALL CHECKS PASS.
- Image roles and order: SHOT-902 SE (start F2, end F3, refs S1,S2,S3,V1,V2,V3); SHOT-901 S (start F1, refs S1,S2,S3); SHOT-903 SE (start F3, end F4, refs S1,S2,S3,V1,V2,V3). image_refs order matches the spec. PASS.
- Prompt: equals its CLIP file (CRLF read as LF), no blank line, highest <Picture N> = 8 / 4 / 8 with 8 / 4 / 8 pictures supplied. PASS.

REFS ASPECT (source -> embedded; aspect equal within 1% for every ref):
- refs/S1_SHIVA_FACE.png 1536x2730 -> 1440x2560 (scaled down to the 2560 height, aspect kept, not cropped)
- refs/S2_SHIVA_FRONT.png 700x1460 -> 700x1460
- refs/S3_SHIVA_BACK.png 392x620 -> 392x620
- refs/V1_VASUKI_HOOD_F3.png 922x1528 -> 922x1528
- refs/V2_VASUKI_HEAD_SIDE.png 265x369 -> 265x369
- refs/V3_VASUKI_BODY_SIDE.png 340x492 -> 340x492
Start and end frames (not refs) are still centre-cropped to 9:16 and resized to 1440x2560 by jpeg_b64; F1, F2, F4 are 941 px wide (about 1.5x upscale), F3 1536x2730 is scaled down.

## Runner dry run (real runner, run_colab_batch.py): PASS, exit 0
Command:
  python director/run_colab_batch.py ssv_q30ic_v1 --results "D:/aai work/flow_outputs/shiva_summons_vasuki/clips" --min-free-gb 5 --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 10800 --no-qa
Output: usage / new -s ssv-q30ic-v1 --gpu G4 / exec upload parts / exec run.py (background) / ls /content (proof 180 s) / download FILES.txt / stop. CANARY: 3 shots, --go needs --canary-proof. MAXBATCH 10800 s (default). DEADLINE 10800 s used (owner --deadline-seconds). "dry run printed".
Earlier attempt with --min-free-gb 20 stopped at FAILED CHECK: disk free 18.8 GB (the guard works).

## Launch commands
- G4 (first): `python director/run_colab_batch.py ssv_q30ic_v1 --results "D:/aai work/flow_outputs/shiva_summons_vasuki/clips" --gpu G4 --min-free-gb 5 --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 10800 --no-qa --canary-proof <proof.json> --go`
  A 3-shot --go needs a one-shot canary proof, or the owner's --owner-waives-canary order.
- A100 fallback: same command with `--gpu A100`.
- Automatic fallback: `python director/colab_batches/ssv_q30ic_v1/launch_ssv.py --go` (dry run without --go prints the plan; ran OK, starts nothing).
  - G4 window: 180 s. If no session named ssv-q30ic-v1 with Hardware G4 is listed in `colab sessions` within 180 s, the G4 attempt is terminated, `colab stop -s ssv-q30ic-v1` runs, and A100 starts at once. No parallel G4 and A100.
  - Every attempt is logged to launch_ssv folder launch_log.txt; the finally block always runs `colab stop`.
  - Start it as a detached process (Start-Process), not from an open chat. Not run.
- The runner alone has only --gpu G4|A100, no automatic fallback. If `colab new` fails the runner raises and lists stray sessions.

## What --no-qa skips (run_colab_batch.py)
- Line 517: refuses --no-qa together with --qa-plan.
- Line 520: without --qa-plan the run is refused unless --no-qa is given (fail closed, G8).
- Line 533: record_fetched is passed the no_qa flag, so the render history records the clips as qa_skipped.
- Line 539-540: prints "POST-FETCH QA NOT RUN" and returns 0 after the download. Nothing else is checked.
- Line 542: the post-fetch QA (post_fetch_qa.run_from_files) is what --no-qa skips. The per-clip frame-count check in the download (fetch_ready / stop_decision) still runs; only the content QA is skipped.
- To run QA instead: pass `--qa-plan <plan.json> --routes <routes.json> --pack <blocking pack folder>` (lines 514-515 need routes and pack). This batch has no routes.json and no pack folder (the QA reads chain PNGs from the pack), so QA cannot run on it as built. For this batch --no-qa is the only option until such a plan exists; each clip still needs a visual review by the owner before use.

## Survival
- --deadline-seconds: yes (10800 s here).
- Stops the Colab session: yes, at the end and on errors (finally: colab stop; a kept session is printed when a fetch fails).
- Per-clip download: yes. fetch_ready polls every 60 s (CLIP_POLL_SECONDS) and copies each finished clip into --results as it lands.
- Local destination: D:/aai work/flow_outputs/shiva_summons_vasuki/clips/ (created). Runner logs and FILES.txt go there too; the launcher log is in the batch folder.

## Sizes
Embedded images 11.23 MB total (SHOT-902 6.07, SHOT-901 3.11, SHOT-903 6.32). Runner guard MAX_EMBED_MB = 30: OK.

## Tests
pytest test_h3_director.py, test_build_h3_batch.py, test_run_colab_batch.py, test_build_h3_batch_m24.py: 53 passed (earlier run; the rebuild did not change director code beyond build_ssv_batch.py, which has no test yet).

## Problems and open decisions
1. --min-free-gb 5 is my choice (D5 has no default). Confirm.
2. --no-qa is required for this batch (no QA plan or pack exists); owner review of each clip replaces it.
3. The launcher's G4 window was not run live. The 180 s window watches `colab sessions`; if `colab new` itself hangs longer, the launcher still stops the attempt at 180 s.
4. The q30ic IC refiner after 30-step phase 1 is unverified on a GPU (owner gate: one clip first).
5. Repo has unrelated staged changes; build_new_shots_batch.py is staged for deletion and was not restored.
6. The refs copies in render_inputs_v1/refs/ are new files in the input folder (originals kept).
