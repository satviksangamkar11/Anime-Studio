# Drive seed: commands (written, NOT run, 2026-11-18)

Nothing here has been run. Colab is not started. Running any line below spends units or touches a session; the owner decides when.

Files: `D:\aai work\anime_studio_merge\director\seed_run.py` (13.5 KB, built by `python seed_drive_cache.py`), manifest `drive_cache_manifest_all.json` (19 files, 143.95 GB).

## Checked from `colab --help` (CLI 0.7.5)
- `colab new` with no `--gpu` and no `--tpu` creates a CPU runtime.
- `colab drivemount [path]` mounts Drive; default path `/content/drive`; option `--session/-s`.
- `colab run` is a fresh-VM runner: do NOT use it for the seed (it releases the VM when done and does not keep the session).

## Commands (in order)
1. CPU session, named:
   `colab new --session seed-cache`
2. Mount Drive on it:
   `colab drivemount --session seed-cache /content/drive`
3. Upload the seed (check `colab upload --help` for the exact syntax first):
   `colab upload --session seed-cache "D:/aai work/anime_studio_merge/director/seed_run.py" /content/seed_run.py`
4. Optional, owner step only: HF token file `/content/.hf_token` (ask the owner first; the seed works without it for public files).
5. Run the seed (check `colab exec --help` first; the file is 13.5 KB, so no size problem):
   `colab exec --session seed-cache -f /content/seed_run.py`
   The seed prints one line per file (`skip` / `downloaded` / `failed ...`) and ends with `CACHE_OK` or `NOT COMPLETE`. It is resumable: rerun the same command after a failure.
6. When done, stop the CPU session and check:
   `colab stop --session seed-cache`
   `colab sessions`
   `colab usage`

## Before any of this
- Owner check: free Drive space must hold about 144 GB plus wheels (the plan says Drive space is not yet confirmed).
- Dry run first: `python seed_drive_cache.py --dry-run` (prints the plan, downloads nothing).
