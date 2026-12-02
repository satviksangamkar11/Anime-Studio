# Narasimha reel: START HERE (made 2026-11-27 by main)

Everything below is built and checked. Only paid steps are left.

## Before you start (you)
- **Free disk space.** C: = 0 bytes free, D: = 1.6 GB. Clips land on D:, tests and tools break while C: is full. Free at least 5 GB on C: (e.g. empty %TEMP%, old caches). I was not allowed to delete files there.

## Step 1: canary, ONE draft shot (paid, about 750 s on G4, about 1.4 units)
Run from `D:\aai work\anime_studio_merge\director`:
```
python run_colab_batch.py narasimha_v1_canary --results "D:/aai work/flow_outputs/narasimha_d2/canary" --gpu G4 --min-free-gb 1 --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 2700 --no-qa --go
```
Watch the clip `SHOT-01-D1695494874`: sharpness is low on purpose (draft); judge motion, framing, acting, sheets kept.

## Step 2: the other 9 drafts in one batch (paid, about 2640 s, about 4.9 units), only after the canary looks right
The tool's canary proof must be a shot inside the same batch (run_colab_batch.py:606-623), and SHOT-01 is not in this batch (no double render). So this start uses `--owner-waives-canary`, the same way as the SSV v4 run on 11-18: your OK after watching the canary is the canary.
```
python run_colab_batch.py narasimha_v1_drafts --results "D:/aai work/flow_outputs/narasimha_d2/drafts" --gpu G4 --min-free-gb 1 --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 5400 --no-qa --owner-waives-canary --go
```

## Step 3: picks -> finals (I build this after your picks)
Tell me which drafts are good. I build the final batch (route ic8, phase 1 + 2K IC phase 2, 1440x2560, same seed) and give you one command.
Final cost estimate: about 2.6 units per shot (about 25.8 for all 10, one setup).

## Decisions I took (all logged)
- Size: README 768x1344 replaced. Finals 1440x2560 (ic8 default), drafts 704x1280 (phase-1 size).
- One draft seed per shot (not 2): half the draft cost; redraw only bad ones.
- Audio: H3 makes its own Foley (audio_mode none = "audio ON, Foley only").
- First frame S3/S7A/S8B: plate stays reference slot 1, no start field (Ref2VA has no start frame). Check frame 1 of those clips.
- Blank lines removed from prompts (Wan2GP reads a blank line as a second request). Words are unchanged (checked).
- Same sheet in several shot folders is embedded once (embed limit 30 MB). Picture order unchanged.
- Drive model cache on. GPU G4. Canary first (ONE SHOT FIRST rule).
- Fixed a builder bug: harden() refused the Drive-cache pip line (build_h3_batch.py).

## Not done / risks
- Not proven on a real run yet: the Drive-cache pip line, same-seed redraw for finals, real unit costs.
- Reviewer pass (Nemotron + Xing) on run.py not run: free, but the runner code is unchanged except the pip line.
