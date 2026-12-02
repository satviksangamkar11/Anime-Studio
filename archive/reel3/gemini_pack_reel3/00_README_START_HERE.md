# Reel 3 GEMINI PACK (2026-11-15). Read this first.

## What this pack is
A complete brief for Gemini to produce the TEXT and DATA files for Reel 3 ("The Promise of Yoganidra"): H3 video prompts, look-plate prompts, per-unit direction, a review of our Blender unit files, a continuity table, a QC rubric and a Colab run manifest. Everything Gemini returns is checked by scripts and by a person before use.

## What the owner will do with it
1. Paste `01_MASTER_PROMPT_FOR_GEMINI.md` into Gemini (a long-context model, Pro or Deep Think), then attach / paste the files in `inputs/` (list in the master prompt).
2. Gemini returns the files named in `04_OUTPUT_SPEC.md` (as one zip or as separate code blocks, each with its exact file name).
3. Give the returned files back to Claude. Claude runs the checkers, matches the audio, builds the Colab run folder.

## Who does what (important)
- Blender unit files (`inputs/blender/units_v2/*.json`) and the reference clips are made by OUR tested generator (deterministic, exact frame maths). Gemini does NOT rewrite them. Gemini REVIEWS them (file `D_unit_review.md`) and reports mismatches. Reason: the first Gemini pack produced a 114 KB Blender script that did not run on our Blender 5.2.3 and had frame-count mistakes (see `03_WHAT_THE_FIRST_PACK_MISSED.md`).
- Gemini writes: prompts, look-plate prompts, direction, continuity, QC, manifest.
- Voices are already made (ElevenLabs, frozen). Gemini never writes or changes spoken lines.

## Files in this pack
- `01_MASTER_PROMPT_FOR_GEMINI.md`: the prompt to paste first.
- `02_RULES_AND_LOCKS.md`: every hard rule (H3 prompt locks, frames, canvas, audio modes, wording).
- `03_WHAT_THE_FIRST_PACK_MISSED.md`: mistakes of the first Gemini/Kimi pack, so they are not repeated.
- `04_OUTPUT_SPEC.md`: exact deliverables, file names and schemas.
- `05_COVERAGE_CHECKLIST.csv`: every item that must be covered (tick before returning).
- `inputs/`: all data (timeline, lines, unit JSON, bible, rules, old prompts, spec).

## Ground facts in one place
- Reel 3 = 21 units, one picture for English and Hindi (finals EN + HI; Marathi parked). Combined voice-first timeline = about 103.7 s (pack was 90.0 s). 24 fps, 768x1344 (9:16), render lengths 107+17k frames.
- Blender = reference video ONLY (camera, layout, timing, staging). Identity, faces, costume, 4 arms, third eye, lion, environment, light, style all come from reference IMAGES + the prompt. Blender stand-ins are plain colour capsules.
- Final picture = MiniMax H3 reference-to-video (Singularity V2 pruned, 8-step turbo, euler), run on Colab G4. Voices = ElevenLabs, laid in post; only 5 units show a speaking mouth (011, 013, 014, 015A, 015B and 016A region: see unit table).
- No secrets are in this pack. Do not ask for keys.

## Added 2026-11-15 (later): reference material
`inputs/` now also holds ALL Blender/H3 research and transcripts, the public GitHub repo of the camera-moves video (prompts, Blender previs script, shot list, MIT licence; reference only), the earlier Gemini direction, voice/H3 research for context, and `LINKS_ALL.md` with every link.
