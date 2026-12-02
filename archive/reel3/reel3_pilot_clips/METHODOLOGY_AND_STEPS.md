# How these 12 clips were made (methodology and steps), Reel 3 pilot, 2026-11-15

## The idea in one paragraph
Blender is used ONLY to make a plain grey "reference video" (camera move, where each character stands, timing; characters are coloured placeholder capsules). The AI video model (MiniMax H3, Singularity V2 fine-tune with the Pika Turbo 8-step LoRA) then paints the real picture: it takes our character sheets and environment plates as pictures, one text prompt, and the Blender clip as "Video 1", and makes a 768x1344, 24 fps clip. Our English voice (ElevenLabs) can be handed to the model as a "kept soundtrack" so the mouth follows it.

## Steps (what was done, in order)
1. Script and timing: 21 units; each unit's length was fixed from the real voice lengths (voice-first), render length on the model's grid (107 + 17k frames).
2. Voices: ElevenLabs voices (Brahma, Yoganidra, narrator) generated and frozen; the English voice of each speaking unit was cut to exactly the clip length (unit_audio).
3. Blender reference clip per unit (clips_v2): grey floor, coloured capsules, keyframed camera (slow push-in 3-6 %, lens 24-100 mm), checked frame by frame; floor-height and lens fixes applied (008B headroom, 012A/013/016B lenses).
4. Prompts per unit: one block of text in the model's six-section format (subject definitions, summary, retention, description, soundscape, music N/A); names Video 1 (camera/layout/timing) and Picture N (identity, environment); each sheet picture carries "(a character look reference sheet; its labels and text never appear in the video)"; speaking prompts say "speaking with natural lip movements synchronized" and never contain the spoken words.
5. Reference pictures: character sheets / the frozen Yoganidra master / environment plates (2K, watermark-cleaned; Kamadeva's sparkle removed on the run copy).
6. Reviews before spending: advisor (Fable) x3, Codex Luna (gpt-6-luna, high, read-only) x3, own decode of all 12 settings, preflight checks (frames, files, prompt format, settings), official docs read for the audio modes.
7. Render: Google Colab, one A100 session, Wan2GP pinned commit bd1ff59, command `wgp.py --process settings.json --profile 5`, rows run in order, each clip copied to the PC as soon as it ended; session stopped afterwards (16.65 compute units).
8. Checking: every clip viewed at full size; audio compared with our voice file (waveform correlation); mouth strips (face every ~0.4 s with the audio level).

## Fixed settings for all rows (except row 12)
Model Singularity V2 pruned (int8) + Pika Turbo 8-step LoRA (strength 1.0, only adapter), sampler euler, 8 steps, flow shift 12, CFG 1, one phase, 768x1344, 24 fps, reference video letters "IV-U" (images + one video), no start/end frame, no prompt enhancer. Row 12: older route = Ref2VA pruned + Pika Flex 6-step LoRA, pika_renoise sampler, 6 steps.

## Per-clip recipe
| # | model | LoRA | sampler | frames | seed | pictures (Picture 1,2,3) | Video 1 | audio mode | soundscape line |
|---|---|---|---|---|---|---|---|---|---|
| 01 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 107 f | 1051 | SHEET_BRAHMA_BODY, ENV_E2_BRAHMALOKA, SHEET_DAKSHA_BODY | 006A.mp4 | none | Sound effects only: Quiet celestial hall ambienc |
| 02 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 124 f | 1191 | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_HOLD | 016A.mp4 | none | Sound effects only: Deep cosmic manifestation st |
| 03 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 124 f | 1191 | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_HOLD | 016A_ks.mp4 (voice muxed in) | KS | Soft natural ambience only. |
| 04 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 124 f | 1191 | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_HOLD | 016A.mp4 | AS + audio__016A.wav | Soft natural ambience only. |
| 05 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 141 f | 1141 | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_CLOSE | 014_ks.mp4 (voice muxed in) | KS | Soft natural ambience only. |
| 06 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 141 f | 1141 | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_CLOSE | 014.mp4 | AS + audio__014.wav | Soft natural ambience only. |
| 07 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 141 f | 1141 | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_CLOSE | 014.mp4 | AS + audio__014.wav | The supplied soundtrack. |
| 08 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 141 f | 1151 | SHEET_BRAHMA_BODY, ENV_E6_STAGE_SIDE, YOGANIDRA_MASTER_FROZEN_v2 | 013_ks.mp4 (voice muxed in) | KS | Soft natural ambience only. |
| 09 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 141 f | 1151 | SHEET_BRAHMA_BODY, ENV_E6_STAGE_SIDE, YOGANIDRA_MASTER_FROZEN_v2 | 013.mp4 | AS + audio__013.wav | Soft natural ambience only. |
| 10 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 141 f | 1001 | KAMADEVA_FROZEN_owner_sheet_2026-11-14, ENV_E0_GARDEN, SHEET_RATI_BODY | 001.mp4 | none | Sound effects only: Warm golden garden air with  |
| 11 | singularity_v2_pruned | pika_h3_flex_turbo_8step_hd_ref2va | euler 8 steps, shift 12, cfg 1 | 107 f | 1051 | CROP_BRAHMA_SEATED, ENV_E2_BRAHMALOKA, CROP_DAKSHA_FRONT | 006A.mp4 | none | Sound effects only: Quiet celestial hall ambienc |
| 12 | ref2va_pruned | pika_h3_flex_ref2va_6step_v1_bf16 | pika_renoise 6 steps, shift 12, cfg 1 | 141 f | 1001 | KAMADEVA_FROZEN_owner_sheet_2026-11-14, ENV_E0_GARDEN, SHEET_RATI_BODY | 001.mp4 | none | Sound effects only: Warm golden garden air with  |

Audio modes: none = the model makes its own sound effects; KS = the voice is inside the reference clip and kept as the soundtrack; AS = our voice file kept as the soundtrack (audio_guide). Same seed inside every KS/AS pair, so only the mode differs. Row 7 = row 6 with the soundscape wording changed. Row 11 = row 1 with single-pose crops. Row 12 = row 10 on the older route.

## Why the rows were chosen
1 canary, 2 hardest unit + no-audio control, 3-4 voice modes, 5-6 close-up lip-sync test, 7 prompt wording question, 8-9 two characters speaking, 10 second two-character scene, 11 sheets vs crops, 12 route comparison.

## Where everything is
Clips: reel3_pilot_clips (numbered) and reel3_pack/results_all_in_run/clips. Prompts: gemini_return/fixed/prompts. Settings blob decoded: reel3_pack/results_all_in_run/DECODED_SETTINGS_all_in.json. Blender clips + unit files: blender_kit/clips_v2, units_v2. Batch: director/colab_batches/reel3_all_in. Findings: research/blender_h3/PILOT_RESULT_2026-11-15.md. Official audio-mode notes: research/blender_h3/H3_AUDIO_MODES_OFFICIAL_2026-11-15.md.
