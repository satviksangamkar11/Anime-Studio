# Narasimha v1 Colab runbook (status: BLOCKED at build, nothing run)

## Status
- Packages NOT built. Builder refuses both batches:
  `ValueError: SHOT-01: ref2va needs refs and subjects` (h3_director.py:474-475).
  shots_finish.json and drafts/draft_batch.json have no `subjects` field (checked: absent on all 10 finish shots).
  The subject text sits inside prompt_override only; the builder needs a `subjects` list (h3_director.py:141-153, format `<Subject k> is ... in <Picture N>`).
- Fix needed from the pack owner (not done here): add `subjects` to each shot in shots_finish.json and drafts/draft_batch.json.

## Packages (intended)
- drafts: `colab_batches/narasimha_v1_drafts` (route ic8 stage draft -> ic8draft via h3_director.py:458-461; 20 entries = 2 seeds x 10 shots).
- finals template: `colab_batches/narasimha_v1_finals_template` (route ic8, 10 shots, picks.json to add later).
- Build command (run from director):
  `python run_kaggle.py colab_batches/narasimha_v1/drafts/draft_batch.json "D:/aai work/anime_studio/research/narasimha_reel_render_ready_2026-11-27/unpacked/shots" narasimha_v1_drafts --style kaliya_mardan --target colab --mode batch --profile 5`
  (same with shots_finish.json and narasimha_v1_finals_template). run_kaggle.py:364-377.
- Style: kaliya_mardan is the only style file (style/ folder). Required by --style, but unused when prompt_override is set (h3_director.py:497). Owner to confirm.

## Owner commands (after build + subjects fix)
- Start drafts (batch mode, one WanGP queue, 10+ shots need a one-shot canary proof, run_colab_batch.py:~880 "REFUSED" canary check):
  `python run_colab_batch.py narasimha_v1_drafts --results <OUT> --go --gpu G4 --min-free-gb <N> --requirements <Wan2GP requirements.txt> --qa-plan <plan> --routes <routes.json> --pack <pack> --canary-proof <proof>`
  Dry run first (no --go): same command without `--go`. Prints commands and the cap lines (run_colab_batch.py:~895-905).
- --go refuses without --qa-plan or --no-qa (run_colab_batch.py:~925-930).
- Stop: batch mode has no stop command; the run stops itself and the session is stopped on every exit path (run_colab_batch.py:9-14 docstring). Only sequential mode has --stop (run_colab_batch.py:840 help).
- Fetch: batch mode fetches clips itself into --results (run_colab_batch.py:~955 batch()). No separate fetch command.
- Always check `colab sessions` and `colab usage` after the run.

## Per-command cap check
- Batch cap: MAX_BATCH_SECONDS = 3 h (run_colab_batch.py:77), overridable with --max-batch-seconds.
- Conflict to resolve: memory says 2700 s per command; build_h3_batch.py:84 harden cmd_limit=5400 (2026-11-18). Owner to confirm.
- Estimate (PACK_REPORT.md): drafts 9.773 units, finals 25.761 units (A100 6.73 units/h); finals exceed the cap as one command.

## Not set up
- Drive model cache (wan2gp_cache + CACHE_OK.json): not wired. run_kaggle.build has drive_cache=False default (run_kaggle.py:309) and no caller passes True (grep). Missing.
- picks.json to finish: plan_d2.py finish writes finish_batch.json; no path into run.py. Missing.

## Update (coordinator answers)
- Subjects: added per coordinator. SHOT-08B (file index 10, drafts seed 1259988599) still has NO subject line in the required form: its prompt starts "<Picture 1> is the first frame of [Shot 1]" with no "<Subject 1> is ... in <Picture 1>" (h3_director.py:141-153). BLOCKED on that shot until the owner gives the subject text.
- Cap: 5400 s per command (build_h3_batch.py:84 harden default; batch scales cmd_limit x shot count). 2700 s note stale.
- Style: style/kaliya_mardan.json is a placeholder (unused with prompt_override, h3_director.py:497).
- Drive cache: build needs drive_cache=True (run_kaggle.py:309), target colab. run_kaggle main does not expose the flag; the build must call build() directly.
- After picks (NOT built): picks.json -> plan_d2.py finish -> finish_batch.json -> run.py. Not wired.
- Dry run: makes URL HEAD requests (run_colab_batch.py:599), read-only.
- Disk: C: has 0 bytes free; D: has 1.6 GB. Temp set to D:\aai work\tmp_build.
