# Repo audit: Anime-Studio (branch merge-v4-universal-2026-11-07), 2026-12-03

Repo: github.com/satviksangamkar11/Anime-Studio (PUBLIC). Working copy: `D:/aai work/anime_studio_merge`.
Other worktrees: `anime_studio` (v4-architecture, 43 local edits, nothing unpushed), `anime_studio_universal` (universal-v1.1, clean). Only the merge branch is audited here.

## 1. BLOCKER: the unpushed commit cannot be pushed
- `4cf6248 Freeze H3 system D2 before Narasimha render` is the only commit not on GitHub.
- It adds 1,617 files = 1.34 GB, of which 1.3 GB is media: 523 mp3, 110 wav, 9 zip
  (research/ace_studio music parts 35 MB each, `research/REEL3_MUSIC_REPLAN_PACK_2026-11-17.zip` 142 MB,
  voice_research / voice_system audio, reel3_results media, `GEMINI_PACK_REEL3_2026-11-15.zip`).
- GitHub refuses any file over 100 MB, and a 1.3 GB public repo is unusable.
- FIX: undo that commit with `git reset --soft origin/merge-v4-universal-2026-11-07` (files stay on disk),
  add `*.wav *.mp3 *.zip *.mp4` to `.gitignore`, then recommit code and notes only.
  Media stays on the PC / Google Drive (owner rule: heavy files go to Drive).

## 2. Secrets and privacy
- No real API keys tracked. Hits are only the `xi-api-key` header name and fake `nvapi-SECRET` test values in `ui/test_ui.py`.
- Owner email appears in 2 tracked files: `HANDOFF_2026-11-05_2345.md` (already on GitHub) and
  `research/SEQ_REVIEW_NEMOTRON_ULTRA_SLICES_2026-11-09.md`. FIX: replace with "owner".
  (Removing it from old GitHub history needs a history rewrite; not proposed.)

## 3. Important code that was never committed (gitignored by `director/colab_batches/`)
Hand-written builders, loop scripts and runbooks for every recent reel:
- `narasimha_v1/`: build_run_a.py (shared by all later builders), build_narasimha.py, build_final8.py, build_rest7.py, build_redraw4.py, add_one_take.py, clean_watermarks.py, loop_*.sh, drive_copy_runa.sh, START_HERE.md, COLAB_RUNBOOK.md, PACK_REPORT.md, shots_finish.json
- `lost_child_v14/`: build_lost_child.py, loop_par_*.sh, requirements_f4cfc12.txt
- `kaal_bhairava_c/`: build_kaal_c.py, loop_*.sh, drive_copy.sh, PROMPT_PART_C_v3-v5.txt, review notes
- `ssv_*` folders: launch_ssv.py, shot_specs.json
- FIX: keep the folders where they are (running loops use these paths), change `.gitignore`
  so these source files are tracked while generated batches (run.py, upload_*.py with embedded pictures, settings_*.json) stay ignored.
  `*_backup.py` copies stay ignored.

## 4. Dead code: 32 scripts no other file names
- research/ (21): `_run_*_reviews.py`, `_review_*.py`, `_opus_*_once.py`, `_final_text_check.py`, `_nwr3_case_tmp.py`, `_fit_tmp/*`, `_run_render_nv.py`, `tools_cents.py`, `tools_keycheck.py`, reel3 `burn_captions_reel3.py`
- blender_kit/: `brahma_presence.py`, `contact_sheet_013_split.py`, `measure_split.py`
- voice_system/: `make_unit_audio.py`, `run_reel3_voice_v6.py`, `reels/reel3/v44_lines_source_wps44.py`
- flow/reel3_lookplates/: `_recv.py`, `lama_plates.py`
- reel3_pack/: `r16_all_in.py`, `r17_all_in.py`; reel3_results/own_last/`det2.py`
- FIX: move to `archive/` (tracked, out of the way) rather than delete: one-off runners, but they record how reviews were done.

## 5. Old one-off folders and root clutter
- One-off reel 3 packs: `reel3_pack/`, `reel3_results/`, `reel3_pilot_clips/`, `reel3_masters/`, `gemini_pack_reel3/`, `gemini_return/`, `GEMINI_PACK_REEL3_ALL_IN_ONE_2026-11-15.md`
- Root notes out of date: `HANDOFF_2026-11-05.md`, `HANDOFF_2026-11-05_2345.md`, `HANDOFF_2026-11-07.md`, `HANDOFF_2026-11-10.md`, `HANDOFF_2026-11-15_REEL3.md`, `MASTER_PROMPT_v2.1_CHANGES.md`, `STATUS.md` (11-07), `OPEN_QUESTIONS.md` (11-07), `reel2_voice_new_check.json`
- Empty file `x` (delete). Log files `ui_8765.*.log` are already ignored.
- FIX: move reel 3 folders to `archive/reel3/`, handoffs to `docs/handoffs/`, delete `x`.
  Keep at root: README.md, CLAUDE.md, blot.md, MISTAKES_AND_LESSONS.md, PROJECT_LOG.md, CHECKLIST_ARCHITECTURE_2026-11-07.md.

## 6. Uncommitted edits
12 modified files in `director/` (h3_director, build_h3_batch, h3_preflight, run_colab_batch + their tests) and new `director/verify_ic8_batch.py`.
FIX: run the director tests, then commit.

## 7. After cleanup
- README: short map of the folders.
- Run tests, commit in small steps, push the branch. Nothing is merged into `main` without the owner.

## Already done 12-03 (disk full on D:)
Deleted 59 generated, already-rendered batch folders (621 MB) from `director/colab_batches/` and 3 duplicate clips (106 MB). List: `anime_studio/research/deleted_colab_batches_2026-12-03.txt`.

## Done 2026-12-03
- Unpushed commit 4cf6248 (1.34 GB media) undone; files kept on disk. New `.gitignore`: media (wav/mp3/zip/mp4) and generated Colab batches (run.py, upload_*.py, settings_*.json, render_manifest.json) ignored; batch builder sources tracked (e.g. `narasimha_v1/build_run_a.py`, `lost_child_v14/build_lost_child.py`); third-party clones `research/ace_studio/docs_full/repos/` and `research/sample_index_reel_libs_r3.json` ignored.
- 40 dead scripts moved to `archive/dead_scripts/` (kept in place: `research/_run_uifinal_reviews.py`, `research/tools_cents.py`). `reel3_pilot_clips/`, `gemini_pack_reel3/`, `GEMINI_PACK_REEL3_*` moved to `archive/reel3/`.
- Moved back: `reel3_pack/`, `reel3_results/`, `reel3_masters/`, `gemini_return/` stay at root, because `director/build_reel3_pilot.py` and its tests read them.
- Old root notes moved to `docs/handoffs/`. Owner email removed from 2 files. README has a folder map.
- Checker pass: no live code (py/sh/js/html/json) references any archived file; no media or generated batch files tracked; largest tracked file 2.47 MB; no submodules; secret scan clean (only fake test tokens in `ui/test_ui.py`); owner email 0 hits.
- Found: the stray `x/stories/kaliya_mardan/h3_story.json` was still tracked and was re-created on every ui test run (test_ui.py parametrize called `cases()` with `studio=Path("x")` at collection). Fixed: ids now come from `server.COMMANDS`; `x/` removed from git.
- Tests: director 2740 passed, 1 xfailed; tools+ui 668 passed, 11 skipped (after the fix: ui 571 passed, 11 skipped).
- Commits: 039229e (cleanup), then the checker commit on top (folder map, x/ fix, this section).
- Open: nothing merged into `main` (owner decides); ignored media still only on disk / Drive.
