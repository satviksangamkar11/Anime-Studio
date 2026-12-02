# NO-GO

The batch files (`run.py`, `launch_ssv.py`, `upload_*.py`, `SHA256SUMS`, `shot_specs.json`) are not in the working directory. This review covers only the text you pasted. Everything about the runner is **UNVERIFIED**.

## Blockers (fix before any paid start)

| # | Sev | Fault | Evidence | Fix |
|---|---|---|---|---|
| 1 | **HIGH** | Prompt is about 900 words. The guide allows 350–500. | `subject_definitions` alone is about 230 words; `detailed_description` is about 480. | Cut to 500 or fewer. Shorten each subject definition to one line of identity traits. Shorten retention lines to marker plus 5–8 words. Remove repeated hood and ring wording ("one circular splash ring" appears 4×). |
| 2 | **HIGH** | Second LoRA is not identified and may be a speed or distill LoRA, which would break "no speed LoRA". | `"minimax_h3_lms_v1.0_r64.safetensors"`, multiplier `0;1` | Confirm what `lms` is from the DeepBeepMeep model card. If it is speed or distill, remove it and set `loras_multipliers` to `"0;1"`. **UNVERIFIED** |
| 3 | **HIGH** | Automatic A100 fallback is a paid choice the owner has not accepted. It is also risky: Colab A100 is usually 40 GB, and 1440x2560 × 192 frames may OOM or crawl. | `G4 window 180 s, then A100 automatically` | Change it. When the G4 window expires, stop and report. Allow A100 only through an explicit opt-in flag, e.g. `--allow-a100`, that defaults to off. |
| 4 | **HIGH** | None of the runner guards can be checked. | Files not provided. | Show `run.py` and `launch_ssv.py`. Each of these must be confirmed: start proof within 180 s; per-clip copy to PC on landing; session stop at the end; no `--logtostderr`; prompt sent with no blank line; `run.py` fits inside 3 MB parts. **UNVERIFIED** |
| 5 | **MED** | `[Shot 1]` has no timestamp. | `[Shot 1] A worm's-eye shot…` | Change it to `[Shot 1] At 00:00.000, A worm's-eye shot…` |

## Faults to fix or accept explicitly

| # | Sev | Fault | Evidence | Fix |
|---|---|---|---|---|
| 6 | MED | Shot 1 conflicts with the P4 reference. P4 shows the hood spread, but the shot asks for it folded, so the model will likely open the hood early. | `hood folded flat against the neck` ×2 vs P4 hood spread | Accept the risk, or drop the "folded" requirement in Shot 1 and let the hood flare only in Shot 2 by leaving its state unstated in Shot 1. |
| 7 | MED | P6 S-curve pose may leak into Shot 3, which needs a single straight neck. | `body scales and gold belly from <Picture 6>`, Shot 3 `single straight neck` | Crop P6 to a scale and belly patch, or remove P6 (P4 and P5 cover the scales). The clause "in the pose the shot describes" helps but does not remove the risk. |
| 8 | MED | Manifest totals do not add up for a single-shot batch. | `"embed_mb_total": 8.893215` vs shot `"embed_mb": 6.669659` | Explain the extra 2.22 MB (a stale shot or a duplicate embed?), then regenerate the manifest and `SHA256SUMS`. |
| 9 | LOW | Shot 1's sound cue is weak (only "heavy crack"). | Shot 1 text | Add one sound phrase, e.g. "with a deep rushing roar of water". |
| 10 | LOW | Frame count may need to be 4n+1. | `"video_length": 192` | Check what H3 requires. If it is 4n+1, use 193. **UNVERIFIED** |
| 11 | LOW | Non-pruned model cannot be confirmed from `model_type`. | `"model_type": "minimax_h3_ref2va"` | Confirm the checkpoint file that `run.py` downloads. **UNVERIFIED** |

## Passes

- **Settings:** 30 + 3 steps, CFG 1, shift 12, no cache (`skip_steps_cache_type: ""`), 1440x2560, Regenerate 2K IC LoRA present and active only in phase 2, and `switch_threshold` equals the first custom sigma. All correct.
- **Prompt structure:** six sections present, one style sentence before `[Shot 1]`, no blank lines, retention markers present, Shot 2 and Shot 3 timestamps valid (2.292 s = 55 frames and 4.542 s = 109 frames at 24 fps, 8 s total).
- **Pictures:**
  - Crescent: own left, so viewer-right in front views and viewer-left in rear views. Matches P1 and P3.
  - Trishula: own left hand, viewer-left in the rear view. Matches P2 and P3.
  - Shore and temple: rocky shore matches P3; temple on the screen-left shore matches P7.

## Drive (item 6)

Not mounting Drive does not block the run, provided the per-clip copy to the PC is verified (item 4). Without that copy, stopping the session loses the clips. The roughly 60 GB download costs paid minutes on every session and needs free disk on the runtime (**UNVERIFIED**). Make sure the 180 s start proof measures GPU or session start, not completion of the download.

**To reach GO:** fix items 1–5, decide on items 6–8, then send me `run.py` and `launch_ssv.py` for the guard check.