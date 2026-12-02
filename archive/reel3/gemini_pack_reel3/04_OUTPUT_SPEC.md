# Exact deliverables Gemini must return (file names and schemas)
Return ONE zip `GEMINI_RETURN_REEL3.zip` (or each file as a separate code block headed by its exact file name). UTF-8. No commentary outside the files except a final `H_open_questions.md`.

## A_h3_prompts_r3_v2.json
```
{ "version": 2, "route": "sing8", "fps": 24, "canvas": [768,1344],
  "units": [ {
    "unit_id": "004",                      // all 21 units in reel order
    "location_id": "E2_CLOSE_SEAT",        // from inputs/bible/environments
    "kept_frames": 132, "render_frames": 141,    // copy from the timeline, never change
    "characters": ["BRAHMA"],
    "reference_video": "clips_v2/004.mp4",
    "reference_images": [ {"slot":"Picture 1","file":"<sheet or look-plate file name>","job":"Brahma identity and costume"},
                          {"slot":"Picture 2","file":"<env plate file name>","job":"environment and style"} ],   // max 3, one job each
    "audio_mode": "none",                  // none | S | K  (K/S only for 011, 013, 014, 015A, 015B(=015AB), 016A)
    "audio_file": null,                    // or "unit_audio/en/011.wav" (EN) / "unit_audio/hi/011.wav" (HI)
    "prompt": "<ONE block, no blank lines, <= 7000 chars, six sections as in 02_RULES_AND_LOCKS.md>",
    "prompt_audio": null,                  // speaking units only: the audio variant (lips speaking in sync, words NOT written)
    "camera_sentence": "<the one sentence that says the camera makes the move: direction, speed, height>",
    "soundscape": "Sound effects only: <sound bed for the location> <effects>",
    "retention_analysis": { "fully_preserved": [...], "partially_preserved": [...], "attribute_transfer": [...], "weak_reference": [...] },
    "qc_focus": ["4 faces present", "capsule not visible", "..."],
    "risk": "low|medium|high", "risk_note": "<why>"
  } ] }
```
Rules: the JSON must parse; the prompt strings contain no line breaks at all (use spaces); every prompt names Video 1, Picture 1 (and Picture 2 if used) and states the camera sentence; `soundscape` is also repeated inside the prompt.

## B_look_plate_prompts.md
One section per unit (21): (1) the Flow image prompt that creates the merged look plate (character + environment, 9:16, painted anime style) FROM the Blender frame 1 (describe where the stand-in is: side, depth, size, height in frame, from `inputs/blender/units_v2/<unit>.json`), (2) the exact reference chips to attach (sheet file names from `inputs/bible/FILES_*.txt`; max 3), (3) what must not change (4 faces, 4 arms, third eye, crowns, lion), (4) a pass/fail checklist for the owner. Use Nano Banana prompts in plain language; the Flow rules are in `inputs/rules/FLOW_RULES.md`.

## C_per_unit_direction.md
One table row per unit: shot size and lens (from the unit JSON), camera move in words, the character's stillness / small motion, emotion, light and colour mood (from `inputs/bible`), the one hero detail that must read, continuity link to the previous unit, what H3 is likely to get wrong, how to fix it.

## D_unit_review.md  (REVIEW of OUR Blender unit files, do not rewrite them)
For every `inputs/blender/units_v2/<unit>.json`: check kept_frames / render_frames against `inputs/timeline/Reel3_COMBINED_TIMELINE_narrator_v4.csv`, that render_frames is on the 107+17k grid, that the stand-in positions match the prompt text of the old pack for that unit (screen side, depth), the camera numbers against shot size (flag heads under 150 px for speaking units), the speaking audio window fits inside the kept frames. List every mismatch as: unit, field, value found, value expected, severity. End with a summary count. If everything is consistent say so explicitly per unit.

## E_continuity_table.csv
Columns: unit_id,location_id,characters,picture1,picture2,identity_must_keep,lighting_palette,previous_unit,transition_in,screen_direction,notes.

## F_qc_rubric.md
A 0-2 score sheet per clip: identity (faces/arms/crowns), placeholder leakage (capsule, box, grid, floor lines), camera (asked vs got, amplitude ratio), staging (left/right, depth), colour/lighting drift, motion quality, SFX survival, mouth (closed or in sync), text/artefacts, length (does the kept part contain the move and the line). Pass rule per unit and per take; what to do on fail (change plate, change prompt wording, change seed; max 3 takes).

## G_colab_run_manifest.json
```
{ "version": 1, "model": "Singularity V2 pruned ref2va int8", "route": "sing8", "settings": {"steps": 8, "sampler": "euler", "flow_shift": 12, "guidance": 1, "fps": 24, "resolution": "768x1344"},
  "takes_per_unit": 2, "seed_policy": "seed = 1000 + unit_index*10 + take",
  "units": [ { "unit_id":"016A", "render_frames":124, "kept_frames":120, "reference_video":"clips_v2/016A.mp4",
               "images":["<file>","<file>"], "audio_mode":"none|S|K", "audio_file": null,
               "prompt_file":"prompts/016A.txt", "video_prompt_type":"IV-U", "audio_prompt_type":"" , "expected_clip":"out/016A_t1.mp4" } ],
  "pilot_order": ["016A","014","015AB","011"], "poc_order": ["011","005","006A","012A","001"] }
```
Also return `prompts/<unit>.txt` (one file per prompt, single block, UTF-8) for each unit (and `<unit>_audio.txt` for speaking units) so the runner reads plain text files. `video_prompt_type` and `audio_prompt_type` follow the Wan2GP letters (reference video "V-U" with image refs "I" = "IV-U"; audio none = ""). A = "A", K = "K", S = "S"/"AS" as listed in 02_RULES_AND_LOCKS.md.

## H_open_questions.md
Anything you could not decide, with a recommendation and the reason. Do not guess silently.

## Format checks Gemini must run on its own output before returning
- JSON parses; 21 units; unit ids in the order of the timeline; frames equal the timeline.
- No prompt has a newline, a blank line, more than 7000 characters, a speaker id, a language tag, or written dialogue.
- Every prompt contains "Video 1", "Picture 1", the camera sentence and "Sound effects only:".
- Every speaking unit has `prompt_audio`; no other unit has one.
- Reference images per unit <= 3; file names exist in `inputs/bible/FILES_*.txt`.
- Coverage checklist `05_COVERAGE_CHECKLIST.csv` fully ticked (add a column `done` = yes/no and return it).
