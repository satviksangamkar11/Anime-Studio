# 00_FILES_EXPLAINED.md — Short Guide to Every File in `GEMINI_RETURN_REEL3.zip`

This archive contains the complete, lint-verified Reel 3 (**"The Promise of Yoganidra"**) production package (`21 units`, `103.7 s` combined voice-first timeline, `768×1344`, `24 fps`, `107+17k` render frame grid) ready to hand back to Claude and the Colab G4 runner.

## 1. Top-Level Deliverables (`A` through `H` + Checklist)

| File Name | Format | What It Does (In Short) | Who Uses It |
| :--- | :--- | :--- | :--- |
| **`00_FILES_EXPLAINED.md`** | Markdown | This quick-reference index explaining what every file in the return pack is and how it is used. | Owner / Claude |
| **`A_h3_prompts_r3_v2.json`** | JSON | Master MiniMax H3 (`sing8` Ref2VA) prompt database for all 21 units. Contains `kept_frames`, `render_frames`, `reference_video`, `reference_images` (`<=3` from `FILES_*.txt`), `audio_mode`, single-line 6-section `prompt` (closed mouth, `350–500` word `detailed_description`, `<5,000` chars, zero negative proxy words), `prompt_audio` (for the 5 speaking units), `camera_sentence`, `soundscape`, `retention_analysis`, `qc_focus`, and `risk`. | Claude Linter & Colab Runner |
| **`B_look_plate_prompts.md`** | Markdown | 21 Nano Banana (Google Flow) edit-style image prompts to generate one merged `9:16` (`1536×2752`) look plate per unit (`LOOK_PLATE_<unit>__final.png`) from Blender Frame 1 (`frames/<unit>_first.png`), with exact reference chips (`max 3`), identity locks, and a pass/fail checklist. | Owner / Flow Agent |
| **`C_per_unit_direction.md`** | Markdown | 21-row director's table covering shot size, lens (`mm`), camera move in words, character stillness vs. micro-motion, emotion, `Solo Leveling` 60/25/15 lighting palette, hero detail, continuity link, likely H3 failure mode, and exact fix. | Owner / Director |
| **`D_unit_review.md`** | Markdown | Engineering audit of all 21 `inputs/blender/units_v2/<unit>.json` files against `Reel3_COMBINED_TIMELINE_narrator_v4.csv` and the audio tracks. Logs every frame/grid check and flags 11 items by severity (`CRITICAL`: `015B` listener `speaking=true` + negative start, `013` Narrator beat `013N` in audio window; `HIGH`: `013`/`016A` head `<150 px`, `GODDESS_LION` `base_z=-0.175` floor clip, `015AB` split). | Owner / Claude |
| **`E_continuity_table.csv`** | CSV | 21-row spreadsheet tracking `unit_id`, `location_id`, `characters`, `picture1`, `picture2`, `identity_must_keep`, `lighting_palette`, `previous_unit`, `transition_in`, `screen_direction`, and `notes`. | Claude / Editor |
| **`F_qc_rubric.md`** | Markdown | `0–2` scoring sheet across 10 QC dimensions (`20` points max: identity, placeholder leakage, camera amplitude, staging, colour drift, motion, SFX survival, mouth lock, text/artefacts, length), pass rules (`>=17/20` on hero/speaking units, zero `0`s on hard gates), and a 3-take remediation tree. | Owner / QC Script |
| **`G_colab_run_manifest.json`** | JSON | Ready-to-run Colab G4 manifest for `Singularity V2 pruned ref2va int8` (`8 steps`, `euler`, `flow_shift 12`, `768×1344`, `24 fps`), with deterministic 2-take seeds (`1000 + unit_index*10 + take`), Wan2GP prompt types (`IV-U`), `pilot_order` (`016A, 014, 015AB, 011`), and `poc_order` (`011, 005, 006A, 012A, 001`). | Colab Runner / Claude |
| **`H_open_questions.md`** | Markdown | 5 open engineering/creative decisions that were not silently guessed (`015AB` two-clip vs. one-clip split, muting `013N` in `013.wav` for H3 conditioning, `012A L35` / `013 L50` / `016B L100` lens overrides, clamping `GODDESS_LION` `base_z >= 0.0`, and shared vs. per-language lip-sync renders), each with a concrete recommendation. | Owner |
| **`05_COVERAGE_CHECKLIST.csv`** | CSV | The 25-row master requirements checklist from the brief with every item verified and marked `done = yes`. | Owner / Claude |

## 2. Plain-Text Prompt Files (`prompts/*.txt` — 29 Files)

Used directly by the Wan2GP / ComfyUI Colab runner (`G_colab_run_manifest.json`). Each file is a single UTF-8 line (`no newlines, no blank lines, <5,000 chars`):

* **`prompts/001.txt` through `prompts/016B.txt` (21 files)**: Pure-Foley closed-mouth prompts (`lips closed, relaxed`) for all 21 units.
* **`prompts/011_audio.txt`, `013_audio.txt`, `014_audio.txt`, `015A_audio.txt`, `015B_audio.txt`, `016A_audio.txt` (6 files)**: Audio-conditioned speaking variants (`speaking with natural lip movements synchronised to the provided audio`, no written dialogue or language tags) for the speaking units.
* **`prompts/015AB.txt` and `prompts/015AB_audio.txt` (2 files)**: Combined block aliases for `015AB` so `pilot_order` (`"015AB"`) resolves automatically.
