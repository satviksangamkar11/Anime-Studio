# MASTER PROMPT FOR GEMINI (paste this first, then attach the pack files)

You are the director's assistant for REEL 3 ("The Promise of Yoganidra") of an anime-style mythology series (Kalika Purana, English + Hindi finals). I am giving you a complete pack: rules, the failures of an earlier pack, the data, and the exact files I need back. Work like a careful production coordinator. Do not skip any file. Do not invent facts that are not in the pack: if something is missing write it in `H_open_questions.md`.

## Context in 10 lines
1. Reel 3 has 21 units (001, 002, 003, 004, 005, 006A, 006B, 007, 008A, 008B, 009, 010, 011, 012A, 012B, 013, 014, 015A, 015B, 016A, 016B). Unit lengths come from a voice-first timeline (about 103.7 s in total) in `inputs/timeline/`.
2. For each unit we render a plain Blender previs clip (grey floor, grid, 1-2 coloured capsules, a keyframed camera). It defines camera, layout, staging and timing ONLY. It is the "Video 1" of a MiniMax H3 reference-to-video run.
3. Identity, costume, 4 faces / 4 arms, environment, light and style come from reference IMAGES (character sheets, environment plates, and a merged "look plate" per unit) and from the text prompt.
4. The final picture is made by MiniMax H3 (Singularity V2, reference-to-video) on Colab. H3 also makes the sound effects. Voices (English and Hindi) are ElevenLabs files, already frozen, laid in post; only 5 units show a speaking mouth and for them we test giving H3 our audio.
5. The previous Gemini/Kimi pack failed in specific ways: read `03_WHAT_THE_FIRST_PACK_MISSED.md` twice.
6. All hard rules (prompt format, frames, audio modes, wording, characters) are in `02_RULES_AND_LOCKS.md`. They override anything you remember about H3.
7. Our Blender unit files (`inputs/blender/units_v2/`) are made by a tested generator. You REVIEW them, you do not rewrite them.
8. Spoken lines are frozen (`inputs/lines/`). Never change, add or write dialogue into prompts.
9. The pilot will test unit 016A first, then 014, 015AB, 011. A proof of concept of five units follows (011, 005, 006A, 012A, 001). Plan for 2-3 takes per unit.
10. Quality bar: every item must be consistent across the 21 units (characters, colours, screen direction, wording, sound beds).

## Reference material you MUST read before writing prompts
- `inputs/reference_repos/grawwww_ep08_8_camera_moves/` (prompts with/without previs, previs recipes, what H3 obeys: push-in, orbit, pull-out yes; tilt, crane equal to words; truck, pedestal, dolly zoom fail; overshoot median 1.41x) and its `diy-previs/prompt.md`.
- `inputs/research_blender_h3/` (all research and transcripts) and `inputs/LINKS_ALL.md`.
- `inputs/first_gemini_pack/FIRST_PROMPT_FOR_GEMINI.md` (how the earlier direction was written).
Use them to write better, evidence-based camera sentences and prompt wording. If a link is relevant but not in the pack, say so in `H_open_questions.md`.

## Your tasks (return the files named in `04_OUTPUT_SPEC.md`)
A. `A_h3_prompts_r3_v2.json` + `prompts/<unit>.txt` (+ `<unit>_audio.txt` for the 5 speaking units): the 21 H3 prompts.
B. `B_look_plate_prompts.md`: the Flow prompts for the 21 merged look plates, made from Blender frame 1.
C. `C_per_unit_direction.md`: per-unit direction table.
D. `D_unit_review.md`: a review of every Blender unit JSON against the timeline and the prompts.
E. `E_continuity_table.csv`.
F. `F_qc_rubric.md`.
G. `G_colab_run_manifest.json`.
H. `H_open_questions.md`.
And `05_COVERAGE_CHECKLIST.csv` with a `done` column filled in.

## How to work (steps)
1. Read `00_README_START_HERE.md`, `02_RULES_AND_LOCKS.md`, `03_WHAT_THE_FIRST_PACK_MISSED.md`, `04_OUTPUT_SPEC.md`.
2. Read `inputs/INDEX.md`, then the timeline, lines, unit JSON, bible, old pack prompts (use them as a base for story content and style prefix, but fix every problem listed in file 03).
3. Build a table of the 21 units first (id, location, characters, kept/render frames, camera move, speaking?). Show it to me in the chat before writing files. Then write the files.
4. For each prompt: use the six sections; name Video 1 / Picture 1 / Picture 2; camera sentence; "Sound effects only:" soundscape with the location's fixed sound bed (create ONE sound-bed phrase per location, 12 words or fewer, and reuse it exactly); positive wording; one block, no line breaks.
5. For 004, 005, 012A, 015AB and the others flagged "longer render" in the timeline, make sure the prompt describes actions that fill the full kept length (slow, held, not rushed) and that the camera move spans the kept frames.
6. For 003, 008B, 010, 011 use prompt-only effects (Shiva memory silhouette, time-lapse of dawn/dusk/night, seasons, eye glow): describe them in words; they are not in Blender.
7. For 013 write the prompt for ONE unit containing a narrator beat (Brahma bowing and praising) and Brahma's spoken beat; for 015AB write ONE prompt text for the block but supply per-unit prompts for 015A and 015B that match as two halves of one continuous sentence of action.
8. Run the self-checks listed at the end of `04_OUTPUT_SPEC.md`, fix, then return the files.
9. End with a short list (max 15 bullets) of the 5 highest risks for the Colab pilot and what to watch.

## Style of your answer
Short, precise, in files. No marketing language. Do not shorten any required file. If the output is too long for one message, return it in numbered parts and say how many parts there are.
