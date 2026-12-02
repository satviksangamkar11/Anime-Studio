

========== FILE: 00_README_START_HERE.md ==========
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


========== FILE: 01_MASTER_PROMPT_FOR_GEMINI.md ==========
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


========== FILE: 02_RULES_AND_LOCKS.md ==========
# Hard rules and locks for Reel 3 (everything Gemini must obey)

## A. Roles of each tool
- Blender (our generator, Workbench, Blender 5.2.3): a grey/clay REFERENCE VIDEO per unit = camera path, layout, staging, timing. Grid floor. 1-2 static plain colour capsules as stand-ins (Brahma orange, Yoganidra magenta, Shiva cyan, Daksha yellow, Kamadeva blue, Rati pink; lion = a box under the rider). NOTHING about identity, costume, face, arms, light or style is in Blender.
- Reference IMAGES (Flow-made sheets and environment plates, max 2-3 per unit, one job each, named in the prompt): identity, costume, environment, style. A merged "look plate" (character + environment still) is the preferred single image per unit.
- MiniMax H3 (Singularity V2 pruned int8 ref2va, Turbo LoRA 8 steps, euler, flow_shift 12, guidance 1, canvas 768x1344, 24 fps; route name "sing8"; run on Colab G4): the final picture and the sound effects.
- ElevenLabs: ALL voices (Narrator, Brahma, Yoganidra), EN and HI, already frozen. Laid in post. Never write spoken words into an H3 prompt (SL-04), never write a speaker id, a language tag or `<d>` tags.

## B. Video clip facts
- fps 24. Canvas 768x1344. Render length = 107+17k frames (107, 124, 141, 158, 175, 192). The kept length per unit is shorter than or equal to the render length; the rest is trimmed in the edit.
- ONE reference video per run (video-only mp4 for 16 units). A reference video must be 2-15 s. Up to 9 reference images, 12 media files in total.
- H3 overshoots camera moves (median 1.4x) and cannot tell camera motion from subject motion: every prompt must say the CAMERA makes the movement, and describe the path (direction, speed, height).
- Our camera moves are tiny (3-6 % push, 0.15 m truck/pedestal, a tilt up of the look-at). The prompt must name the move in words too.
- Do not use dolly zoom, orbit or truck beyond the given numbers.

## C. Prompt format (compiler rules, from h3/SPEC.md and the frozen audio plan)
- ONE single text block per unit, NO blank lines (a blank line is read by Wan2GP as a second request and kills the run). Max 7000 characters (LEN-01).
- Ref2VA six sections: subject_definitions, summary, retention_analysis (fully_preserved / partially_preserved / attribute_transfer / weak_reference), detailed_description (about 350-500 English words), overall_soundscape, non_diegetic_music (always "N/A").
- Order of the detailed description: visual direction, reference roles (name every input: Picture 1, Picture 2, Video 1), opening scene, action in playback order, ONE main camera behaviour, sound, ending.
- Roles sentence (every unit): "Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 (if used) defines the environment and style." The characters' own small movements (breathing, cloth, hair, bows) are described in the text and are not copied from the placeholders.
- Placeholder wording (POSITIVE only, the house rules avoid negations): "The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background." Do not write sentences that name the capsules, boxes or grid as things that appear; do not use "no", "never", "without" about proxies if the linter flags negatives (check `banned_negative_words_regex`); if a negation is unavoidable keep it to one short sentence.
- Sound: the soundscape starts with the fixed words "Sound effects only:" then one fixed sound-bed phrase per location (12 words or fewer, same casing every time) then the concrete effects (steps, cloth, wind, water, flame, impact). 1-4 English sentences. Every action sentence has a sound cue (SX-01).
- No on-screen text (TX-01) unless the owner asked: the on-screen labels "3,000 DIVINE YEARS" (unit 008A/008B) and "100 YEARS" (unit 010) are added in post, not generated.
- Style lock (mandatory prefix of every prompt): 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Use the exact `mandatory_prefix` found in `inputs/old_pack/h3_prompts_r3_v1.json` and improve nothing silently.
- Characters: Brahma has FOUR faces (three visible from the front), crowns, white beards, scroll in an upper hand and a blue lotus in the other upper hand. Yoganidra has EXACTLY FOUR arms, sword + blue lotus (the other two hands unspecified, no extra weapons), glossy collyrium-dark skin, white pupilless eyes + vertical golden third-eye mark, unbound hair, seated on a violet nebula-maned lion. Daksha: no crown, topknot, beard, ascetic dress. Shiva: closed eyes, matted hair, crescent moon, serpent, ash. Kamadeva/Rati: approved Reel 2 designs. Marichi and the rishis are background figures (not stand-ins in Blender).

## D. Audio and mouths
- 16 units are narrator-only or silent: the mouth stays closed ("lips closed, relaxed"): pure-Foley route, NO audio input to H3.
- 5 speaking units get an audio test in the Colab pilot: 011 (Brahma), 013 (Brahma bow line), 014 (Yoganidra), 015A+015B (Brahma, ONE sentence across two units, treated as one clip 015AB), 016A (Yoganidra). For these write TWO prompts: `prompt_closed` (lips closed, pure Foley) and `prompt_audio` (speaking with natural lip movements synchronised to the provided audio; do NOT write the words; do NOT name the language).
- Wan2GP Ref2VA audio modes (verified in the pinned source): A = standalone audio is a voice reference (the words come from the prompt); K = the reference video's own soundtrack is the voice reference; S = soundtrack kept (our audio is kept in the output and the model conditions on it); KS = reference-video soundtrack kept. Reference audio must be at least 2 s; audio references total at most 15 s. The pilot decides the mode; the manifest carries a `audio_mode` field per unit ("none", "S", "K").

## E. Timing and files
- The combined voice-first timeline in `inputs/timeline/` is the length of every unit (kept frames and render frames). Do not change lengths; if a prompt cannot fit a camera move or an action into the kept length say so in `D_unit_review.md`.
- Unit ids: 001, 002, 003, 004, 005, 006A, 006B, 007, 008A, 008B, 009, 010, 011, 012A, 012B, 013, 014, 015A, 015B, 016A, 016B (21 units). 013 is one unit containing two lines (013N narrator, 013B Brahma). 015A and 015B are separate Blender units but ONE voice block.
- Frame counts must be integers on the 107+17k grid for render lengths; never 120, 4n+1, or 125.

## F. Never
- Never edit or invent spoken lines, voice ids or timings. Never use Flow start/end keyframes (they morph and cannot be combined with a reference video). Never ask for a hand-written Blender script. Never output Windows sandbox paths: use relative paths exactly as in the manifest spec.


========== FILE: 03_WHAT_THE_FIRST_PACK_MISSED.md ==========
# What the first Gemini/Kimi Reel 3 pack got wrong or missed (do NOT repeat)
Source: our checks of pack_reel3_v442 and the session log of 2026-11-15.

1. WRONG ROLE FOR BLENDER. The pack built a 114 KB "2.5D cutout" Blender script that renders finished-looking shots from flat cut-out planes. Blender is now ONLY a clay reference video. No cutouts, no mouth sprites, no mattes, no textures, no lights.
2. WRONG BLENDER API. It used Blender 4.x calls (EEVEE_NEXT, scene.node_tree, action.fcurves, blend_method) on our Blender 5.2.3, and sandbox asset paths. It could not run without a rewrite.
3. BAD ASSETS. Tiny character crops (53x153 px figures cut from 1024-wide sheets), no alpha masks, Yoganidra mouth MID/OPEN art did not exist, 16 weak cutouts. Not needed any more: identity comes from full sheets and look plates.
4. FRAME COUNTS. gen_frames 120 is invalid (valid = 107+17k). The pack trimmed unit 011 to 86 frames though its slot was 108 (22 frames short in the whole reel). Units shorter than 4.46 s were still given 107-frame renders without a trim plan.
5. CAMERA NUMBERS WERE WRITTEN FOR FLAT PLANES. Figure planes were centred at Z=1.0, 24 mm lenses made faces about 40-60 px, 016B at 135 mm cut the head, two-person staging put both heroes at the same depth 0.44 m apart (001 had Kamadeva and Rati mirrored against the prompt text), 006A (truck, only 0.16 m = about 2 degrees) and 013 (look-at drifting) were weakly specified. Treat the pack camera numbers as STARTING values only.
6. TIMING BEFORE VOICES. Speech windows were set at up to 3.2 words per second before any voice existed. Real voices need 2.4-2.9 w/s for gods and about 2 w/s for the narrator on the Reel 2 model: the timeline was re-locked (voice-first), reel now about 103.7 s.
7. HOOK AND LINES. The hook in the pack text (v3 vs v4.4) was inconsistent; lines were cut to fit and lost meaning. Final lines are now frozen (v5.1): do not touch.
8. PROMPT HYGIENE. Blank lines inside prompts; negative phrasing; "Blender" / "capsule" words that can leak into the picture; mouth modes tied to missing art (LOCKED_CLOSED, PHONEME_ALIGNED, EYESWAP, TIMELAPSE as "Blender" modes). Eye swap (011), time-lapse (008B), seasons (010) and the Shiva memory (003) are PROMPT-ONLY effects now.
9. NO VOICE/AUDIO PLAN FOR H3. No audio-mode choice (A/K/S), the runner refused reference videos that carry audio, no handling of the one-sentence block 015A+015B, no 013N+013B pair, no per-unit audio window.
10. NO IDENTITY BUDGET. Brahma (4 faces) is in 10 units; Yoganidra must keep exactly 4 arms; environment plates contain no characters; no look plates were planned; max 2-3 reference images per unit with one job each was not enforced.
11. NO PILOT / POC / QC. No pilot plan, no five-unit proof of concept, no character board, no rubric for leakage of placeholder shapes, camera overshoot, identity drift, colour drift, mouth sync, SFX survival.
12. SCOPE DRIFT. The pack assumed Marathi in the finals; Marathi is parked (finals EN + HI).
13. PACK FILE FACTS. The prompts JSON had 21 units with Gemini-invented per-unit mouth modes and eye-swap/time-lapse generation modes; the score plan fixed 7 macro arcs and 20 seam bridges (the owner now wants 4 music cues by scene, not per cut; music is a separate later step: do not touch it here).

## Things that must be present this time
- A look-plate plan (merged character+environment still per unit) built from Blender frame 1.
- A prompt per unit that names Video 1 / Picture 1 / Picture 2 and says the camera makes the move.
- Two prompt variants for the 5 speaking units.
- A review of our unit JSONs against the timeline (frames, grid, speaking windows).
- A continuity table and a QC rubric.
- A run manifest per unit: reference video, images, audio file, mode, frames, seed policy (2-3 takes), settings.


========== FILE: 04_OUTPUT_SPEC.md ==========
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


========== FILE: inputs/INDEX.md ==========
# inputs/ index
- timeline/: COMBINED voice-first timeline (md/csv: per unit pack length, EN need, HI need, combined seconds, frames, render frames, longer-render flag, start) and the two per-language RELOCK timelines (json/md with the audio placement per line).
- lines/: reel3_final_lines_v5_1_EN_HI.csv (FROZEN spoken lines, unit/speaker/lang/line/window_s) and the word-maths report.
- blender/: units_v2/*.json (our Blender unit files for the new lengths; REVIEW them), BLENDER_SHOT_SPEC (what is in Blender), contact sheets when present.
- old_pack/: h3_prompts_r3_v1.json (first pack prompts: story content and style prefix; fix the problems of file 03), score_plan_r3_v1.json (pack timing and unit audio windows).
- bible/: story + character bible (V3 owner packet), environment list and plan, file lists of sheets and plates (FILES_*.txt), overview jpgs of sheets and plates, Yoganidra frozen master, Kamadeva owner sheet.
- rules/: H3 SPEC (compiler and linter locks), audio plan (frozen 2026-11-06, partly superseded: Reel 3 has 5 speaking units; voices are ElevenLabs), Blender/H3 plans, Mickmumpitz prompt template, Flow rules.
- audio/: README of the unit audio files for the 5 speaking units (the wav files themselves are made by us).

- research_blender_h3/: ALL our Blender + H3 research (11-13 and 11-15): video syntheses, previs how-others-do-it, tools survey, costs and steps, links report, the Mickmumpitz reverse engineering, Singularity V2 notes, Kdj9 analysis, plans v2-v5, and transcripts_v2/ (12 video transcripts).
- reference_repos/grawwww_ep08_8_camera_moves/: the GitHub repo "8 camera moves" (MIT): H3 prompts with and without previs, previs recipes (previs_params.json), the Blender previs script, shot list, metrics, and diy-previs/prompt.md (the prompt that makes an AI assistant write a Blender previs). REFERENCE ONLY (Blender 4.5; do not run; we use our own generator).
- first_gemini_pack/: the earlier Gemini direction (FIRST_PROMPT_FOR_GEMINI.md etc.) so you can see how the earlier prompt was written, and the 0.7 MB data pack.
- research_voice/: ElevenLabs models/pace research, human-delivery research, H3 voice and Hindi options (context only).
- LINKS_ALL.md: every link found (GitHub, YouTube, Hugging Face, ElevenLabs, others).


========== FILE: inputs/timeline/Reel3_COMBINED_TIMELINE_narrator_v4.md ==========
# Reel 3 COMBINED voice-first timeline (narrator = Reel 2 model v4, FROZEN by owner 2026-11-15)
One picture for EN and HI: each unit = max(EN need, HI need, pack length). Total 103.7 s (pack 90.0 s). Render grid = next valid 107+17k frames >= needed frames at 24 fps.

| unit | pack s | EN need s | HI need s | combined s | frames | render frames | pack gen frames | longer render? | start s |
|---|---|---|---|---|---|---|---|---|---|
| 001 | 5.0 | 5.362 | 5.66 | 5.66 | 136 | 141 | 124 | YES | 0.0 |
| 002 | 4.0 | 4.6 | 4.076 | 4.6 | 111 | 124 | 107 | YES | 5.66 |
| 003 | 5.5 | 5.5 | 5.5 | 5.5 | 132 | 141 | 141 |  | 10.26 |
| 004 | 5.5 | 7.82 | 5.9 | 7.82 | 188 | 192 | 141 | YES | 15.76 |
| 005 | 5.5 | 6.006 | 6.617 | 6.617 | 159 | 175 | 141 | YES | 23.58 |
| 006A | 3.0 | 4.1 | 4.18 | 4.18 | 101 | 107 | 107 |  | 30.197 |
| 006B | 4.0 | 4.0 | 4.0 | 4.0 | 96 | 107 | 107 |  | 34.377 |
| 007 | 3.5 | 4.2 | 4.12 | 4.2 | 101 | 107 | 107 |  | 38.377 |
| 008A | 3.25 | 4.189 | 4.02 | 4.189 | 101 | 107 | 107 |  | 42.577 |
| 008B | 3.25 | 4.54 | 4.22 | 4.54 | 109 | 124 | 107 | YES | 46.766 |
| 009 | 3.5 | 4.68 | 4.12 | 4.68 | 113 | 124 | 107 | YES | 51.306 |
| 010 | 5.5 | 5.5 | 5.5 | 5.5 | 132 | 141 | 141 |  | 55.986 |
| 011 | 4.5 | 4.5 | 4.5 | 4.5 | 108 | 124 | 107 | YES | 61.486 |
| 012A | 4.0 | 6.395 | 6.04 | 6.395 | 154 | 158 | 107 | YES | 65.986 |
| 012B | 4.0 | 5.22 | 4.934 | 5.22 | 126 | 141 | 107 | YES | 72.381 |
| 013 | 5.5 | 5.5 | 5.602 | 5.602 | 135 | 141 | 141 |  | 77.601 |
| 014 | 5.5 | 5.5 | 5.5 | 5.5 | 132 | 141 | 141 |  | 83.203 |
| 015AB | 6.5 | 6.5 | 6.5 | 6.5 | 156 | 158 | 107 | YES | 88.703 |
| 016A | 5.0 | 5.0 | 5.0 | 5.0 | 120 | 124 | 124 |  | 95.203 |
| 016B | 3.5 | 3.5 | 3.5 | 3.5 | 84 | 107 | 107 |  | 100.203 |


========== FILE: inputs/lines/reel3_final_lines_v5_1_EN_HI.csv ==========
﻿unit,speaker,lang,line,window_s
001,Narrator,EN,Kamadeva and Rati reunite. Who could persuade Shiva to marry?,4.0
002,Narrator,EN,"Shiva wanted no wife, staying deep in meditation.",3.2
003,Narrator,EN,Shiva once rebuked Brahma for desiring a woman; Brahma remembered.,4.5
004,Narrator,EN,"Even Kamadeva might fail. Brahma worried: without Shiva's marriage, how could creation continue?",4.6
005,Narrator,EN,"Brahma remembered Yoganidra, Vishnumaya, whose beauty could enchant Shiva.",4.6
006A,Narrator,EN,Brahma addressed Daksha before Marichi and sages.,2.5
006B,Brahma,EN,"Daksha, worship her.",3.5
007,Narrator,EN,Daksha agreed. He began worshipping the Goddess.,2.9
008A,Narrator,EN,"On the Milky Ocean's northern shore, Daksha meditated.",2.8
008B,Narrator,EN,His heart held Ambika through three thousand divine years.,3.0
009,Narrator,EN,"Meanwhile, Brahma went near the sacred mountain, Mandara.",2.9
010,Narrator,EN,"Single-mindedly, Brahma praised Yoganidra for a hundred years.",3.8
011,Brahma,EN,"Mother of worlds, Universal, Eternal One, be gracious!",3.3
012A,Narrator,EN,"Yoganidra appeared—tall, beautiful, shining like glossy dark kajal.",3.4
012B,Narrator,EN,"Four-armed, she rode her lion, bearing sword and blue lotus.",3.5
013N,Narrator,EN,"Brahma bowed, praising her again.",2.0
013B,Brahma,EN,"Vishnumaya, I bow for the world's welfare!",2.8
014,Yoganidra,EN,"Brahma, why praise me? Tell your wish; your task will succeed.",4.6
015A,Brahma,EN,"Shiva, alone, wants no wife. Enchant him",3.0
015B,Brahma,EN,so he chooses marriage for the world's welfare.,2.6
016A,Yoganidra,EN,I shall become Daksha's daughter and enchant Shiva to marry me.,4.3
016B,Narrator,EN,Will Shiva accept her?,1.7
001,Narrator,HI,कामदेव और रति फिर मिले। शिव को विवाह हेतु कौन मनाएगा?,4.0
002,Narrator,HI,शिव विवाह नहीं चाहते थे; वे ध्यानमग्न थे।,3.2
003,Narrator,HI,ब्रह्मा को याद आया: स्त्री की चाह पर शिव ने फटकारा था।,4.5
004,Narrator,HI,"कामदेव भी हार सकते थे। शिव का विवाह न हो, तो सृष्टि कैसे चलेगी?",4.6
005,Narrator,HI,"ब्रह्मा को योगनिद्रा—विष्णुमाया—याद आईं, जो शिव को मोहित कर सकती थीं।",4.6
006A,Narrator,HI,मरीचि-सहित ऋषि-सभा में ब्रह्मा दक्ष से बोले।,2.5
006B,Brahma,HI,"दक्ष, उनकी आराधना करो।",3.5
007,Narrator,HI,दक्ष मान गए; देवी की आराधना करने लगे।,2.9
008A,Narrator,HI,क्षीरसागर के उत्तरी तट पर दक्ष ने तप किया।,2.8
008B,Narrator,HI,तीन हज़ार दिव्य वर्ष दक्ष अम्बिका-ध्यान में रहे।,3.0
009,Narrator,HI,"उधर, ब्रह्मा पवित्र मन्दर पर्वत के पास गए।",2.9
010,Narrator,HI,एकाग्र मन से ब्रह्मा ने सौ वर्ष योगनिद्रा की स्तुति की।,3.8
011,Brahma,HI,"हे जगत-जननी, कृपा करें!",3.3
012A,Narrator,HI,"तब योगनिद्रा प्रकट हुईं—ऊँची, सुंदर, काजल-सी दमकती हुईं।",3.4
012B,Narrator,HI,सिंह पर विराजी चतुर्भुजा देवी खड्ग और नीलकमल थामे थीं।,3.5
013N,Narrator,HI,ब्रह्मा ने झुककर फिर स्तुति की।,2.0
013B,Brahma,HI,"हे विष्णुमाया, लोकहितार्थ नमन!",2.8
014,Yoganidra,HI,"ब्रह्मा, स्तुति क्यों की? इच्छा कहिए, कार्य सिद्ध होगा।",4.6
015A,Brahma,HI,शिव विवाह नहीं चाहते; उन्हें मोहित कीजिए।,3.0
015B,Brahma,HI,ताकि वे लोकहित में विवाह करें।,2.6
016A,Yoganidra,HI,दक्ष-पुत्री बनूँगी; शिव को मोहित कर वरूँगी।,4.3
016B,Narrator,HI,क्या शिव उन्हें अपनाएँगे?,1.7


========== FILE: inputs/blender/BLENDER_SHOT_SPEC_REEL3_2026-11-15.md ==========
# Reel 3: exactly what goes into Blender (2026-11-15, rev 2). Part of PLAN v5. DRAFT for owner.
WHICH SCRIPT: the shot list is the v4.4.2 PACK (pack_reel3_v442: h3_prompts_r3_v1.json + build_reel3_blender_25d_bl5.py), 21 units. Neither it nor the older v3 owner packet (16 shots, has Shiva intercuts in 004 and 015 that the pack does not carry) is approved as final yet. All camera numbers below are the pack's own (cam_start/cam_end, target_start/target_end, lens_mm, trim_frames). They are STARTING VALUES: the pack wrote them for flat cut-out planes (registry scale_h, 1.5-2.6 m, subject at the origin, camera sensor 36 mm, look-at at y=0 except 006A and 013 at y 0.5/0.2) and its own 016A test found the hero too small and had to re-frame it. So we reuse the authored angles and moves, but frame 1 of every unit is confirmed on the contact sheet (gate A) before it is trusted. Where this table says "placement" it is read from the pack prompt text and must be confirmed by overlay on the plate (gate A).

## 1. Blender holds ONLY these 5 things
1. A grey floor with a grid (so the camera move reads). No set, no sky, no props, no lights, no textures.
2. 1-2 plain colour-coded stand-ins (no faces, arms, costume): WHERE each person is, how big, standing / seated / bowing.
3. A camera on keyframes = the pack's cam_start -> cam_end, look-at target_start -> target_end, lens_mm, in metres (subject at the origin, camera about 3-4.3 m away, looking along +Y).
4. Timing: render length 107/124/141 frames at 24 fps, 768x1344; keyed over the KEPT frames (trim_frames), not over the render length; eased; hold where the pack says (011 lock at 84, 016B lock at 48).
5. Voice line muxed as the audio of the same mp4 (only if the pilot shows mode K works), for the 5 speaking units only.
NOT in Blender: identity, face, costume, 4 arms, third eye, lion detail, environment, mouth, light, colour grade, style, background characters (Marichi, sages, Shiva memory), time-lapse, season change, frost. All of that = sheets + look plate + prompt + H3.

## 2. Fixed library (made once)
Stand-ins: STAND (capsule + sphere head), SEATED (short wide capsule), BOW (capsule tilted 30 degrees), GODDESS_LION (tall capsule on a long low box), OTS_BLOB (one big capsule, back to camera, for 006B). Colours, same in every unit and named in every prompt: Brahma orange, Yoganidra magenta, Shiva cyan, Daksha yellow, Kamadeva blue, Rati pink. Mannequin variant = later A/B test.
Camera: ONE generic keyframed camera driven by the numbers in the table (no separate presets needed: push, tilt, truck, pedestal are all just different start/end/target values). Optional later: the 0.7x scale (see section 5).
Layout: ONE fixed mark set per LOCATION (7 locations: E0 garden, E1 Kailash, E2 Brahmaloka incl. close seat + look-up, E3 grove, E4 ocean, E5 Mandara incl. ledge + golden light, E6 stage incl. hold/side/close). Same marks => same eyelines, same screen direction and scale between cuts in a location. E6 holds 012A-016A. Marks are defined once per location in one small JSON (e.g. E6: Yoganidra at the origin facing the camera; Brahma at the right-front mark for 013/015A).

## 3. Per-unit content (generated from the pack; stand-in column and notes are mine, from the prompt text)
| unit | location | render / kept frames | stand-ins in Blender (placement from prompt) | shot size / angle | lens | camera numbers from the pack (metres) | speaks | notes |
|---|---|---|---|---|---|---|---|---|
| 001 | E0_GARDEN | 124 / 120 | Kamadeva blue STAND right; Rati pink STAND left; hands touch at centre | medium 2-shot, eye level | 50.0 mm | cam [0.0, -4.0, 1.15] -> [0.0, -3.8, 1.17]; target [0.0, 0.0, 1.1] -> [0.0, 0.0, 1.12]; push 0.20 m of 4.00 (5%); dz +0.02; look-at z 1.1->1.12 | no | recap |
| 002 | E1_KAILASH | 107 / 96 | Shiva cyan SEATED centre | wide, high angle (cam above target) | 24.0 mm | cam [0.0, -4.2, 1.65] -> [0.0, -3.99, 1.55]; target [0.0, 0.0, 0.9] -> [0.0, 0.0, 0.9]; push 0.21 m of 4.20 (5%); dz -0.10 | no | hard cut from E0; still |
| 003 | E2_BRAHMALOKA | 141 / 132 | Brahma orange STAND lower-left foreground | close-up, slightly down; Shiva memory = plate/prompt only | 85.0 mm | cam [-0.18, -3.6, 1.35] -> [-0.18, -3.42, 1.35]; target [-0.1, 0.0, 1.3] -> [-0.1, 0.0, 1.3]; push 0.18 m of 3.60 (5%) | no | target x -0.1 |
| 004 | E2_CLOSE_SEAT | 141 / 132 | Brahma orange STAND centre | medium-close, high angle | 35.0 mm | cam [0.0, -3.8, 1.75] -> [0.0, -3.61, 1.65]; target [0.0, 0.0, 1.15] -> [0.0, 0.0, 1.15]; push 0.19 m of 3.80 (5%); dz -0.10 | no | frost/arrow = prompt |
| 005 | E2_LOOK_UP | 141 / 132 | Brahma orange STAND seen from behind, faces up | wide, LOW angle; tilt up to the sky | 24.0 mm | cam [0.0, -4.0, 0.85] -> [0.0, -3.85, 0.95]; target [0.0, 0.0, 1.35] -> [0.0, 0.0, 2.2]; push 0.15 m of 4.00 (4%); dz +0.10; look-at z 1.35->2.2 | no | look-at z 1.35 -> 2.2 |
| 006A | E2_BRAHMALOKA | 107 / 72 | Brahma orange SEATED upper-left on a low block (dais); Daksha yellow STAND lower-right | wide-medium; slow truck | 35.0 mm | cam [-0.12, -4.1, 1.2] -> [0.04, -4.1, 1.2]; target [-0.05, 0.5, 1.15] -> [0.05, 0.5, 1.15]; dx +0.16; look-at xy (-0.05,0.5)->(0.05,0.5) | no | Marichi + 3 rishis NOT in Blender (plate/prompt) |
| 006B | E2_CLOSE_SEAT | 107 / 96 | Brahma orange big blob back-to-camera left foreground (OTS); Daksha yellow STAND centre-right | OTS medium close-up | 85.0 mm | cam [0.08, -3.5, 1.3] -> [0.08, -3.32, 1.3]; target [0.05, 0.0, 1.28] -> [0.05, 0.0, 1.28]; push 0.18 m of 3.50 (5%) | no | Marichi NOT in Blender |
| 007 | E3_SAGE_GROVE | 107 / 84 | Daksha yellow STAND centre foreground | low-angle medium (camera below eye line) | 50.0 mm | cam [0.0, -3.9, 1.0] -> [0.0, -3.7, 1.05]; target [0.0, 0.0, 1.2] -> [0.0, 0.0, 1.2]; push 0.20 m of 3.90 (5%); dz +0.05 | no | head bow = prompt action; sages NOT in Blender |
| 008A | E4_OCEAN_DAWN | 107 / 78 | Daksha yellow SEATED | wide, camera low | 24.0 mm | cam [0.15, -4.2, 1.4] -> [0.15, -3.99, 1.35]; target [0.1, 0.0, 0.85] -> [0.1, 0.0, 0.85]; push 0.21 m of 4.20 (5%); dz -0.05 | no | shore/waves = plate |
| 008B | E4_OCEAN_DAWN | 107 / 78 | Daksha yellow SEATED | close-up | 85.0 mm | cam [0.0, -3.4, 1.05] -> [0.0, -3.26, 1.05]; target [0.0, 0.0, 1.0] -> [0.0, 0.0, 1.0]; push 0.14 m of 3.40 (4%) | no | dawn/dusk/night = prompt + 3 plates |
| 009 | E5_MANDARA | 107 / 84 | Brahma orange STAND small, lower third | wide, pedestal up | 24.0 mm | cam [0.0, -4.2, 0.9] -> [0.0, -4.05, 1.05]; target [0.0, 0.0, 1.35] -> [0.0, 0.0, 1.45]; push 0.15 m of 4.20 (4%); dz +0.15; look-at z 1.35->1.45 | no | Mandara = plate |
| 010 | E5_LOW_LEDGE | 141 / 132 | Brahma orange SEATED | medium | 50.0 mm | cam [0.0, -3.9, 1.1] -> [0.0, -3.66, 1.12]; target [0.0, 0.0, 1.05] -> [0.0, 0.0, 1.08]; push 0.24 m of 3.90 (6%); dz +0.02; look-at z 1.05->1.08 | no | seasons = prompt/plates |
| 011 | E5_GOLDEN_LIGHT | 107 / 86 | Brahma orange SEATED | close-up; push to local frame 84 then LOCK | 85.0 mm | cam [0.0, -3.3, 1.25] -> [0.0, -3.17, 1.25]; target [0.0, 0.0, 1.2] -> [0.0, 0.0, 1.2]; push 0.13 m of 3.30 (4%) | YES | speaks |
| 012A | E6_STAGE | 107 / 96 | Yoganidra magenta GODDESS_LION full figure | wide, LOW camera, keep whole figure | 24.0 mm | cam [0.0, -4.3, 0.85] -> [0.0, -4.08, 0.95]; target [0.0, 0.0, 1.25] -> [0.0, 0.0, 1.3]; push 0.22 m of 4.30 (5%); dz +0.10; look-at z 1.25->1.3 | no | no hand crop |
| 012B | E6_STAGE_HOLD | 107 / 96 | Yoganidra magenta GODDESS_LION full figure | medium, eye level | 50.0 mm | cam [0.0, -3.7, 1.25] -> [0.0, -3.55, 1.25]; target [0.0, 0.0, 1.3] -> [0.0, 0.0, 1.3]; push 0.15 m of 3.70 (4%) | no | no tilt, no crop |
| 013 | E6_STAGE_SIDE | 141 / 132 | Yoganidra magenta GODDESS_LION upper-left background plane; Brahma orange BOW lower-right foreground | elevated two-plane medium-wide | 35.0 mm | cam [0.1, -4.0, 1.55] -> [0.15, -3.8, 1.48]; target [0.05, 0.5, 1.15] -> [0.15, 0.2, 1.1]; push 0.20 m of 4.00 (5%); dx +0.05; dz -0.07; look-at z 1.15->1.1; look-at xy (0.05,0.5)->(0.15,0.2) | YES | look-at drifts toward Brahma; bow = 1 rotation key or prompt |
| 014 | E6_STAGE_CLOSE | 141 / 132 | Yoganidra magenta GODDESS_LION, upper body | close-up | 85.0 mm | cam [0.04, -3.25, 1.48] -> [0.04, -3.09, 1.48]; target [0.0, 0.0, 1.55] -> [0.0, 0.0, 1.55]; push 0.16 m of 3.25 (5%) | YES | speaks |
| 015A | E6_STAGE_SIDE | 107 / 84 | Brahma orange BOW | close-up | 85.0 mm | cam [-0.06, -3.35, 1.45] -> [-0.06, -3.21, 1.45]; target [0.0, 0.0, 1.3] -> [0.0, 0.0, 1.3]; push 0.14 m of 3.35 (4%) | YES | speaks |
| 015B | E6_STAGE_CLOSE | 107 / 72 | Yoganidra magenta head/shoulders, looks down-left | close-up | 85.0 mm | cam [0.06, -3.05, 1.52] -> [0.06, -2.93, 1.52]; target [0.02, 0.0, 1.58] -> [0.02, 0.0, 1.58]; push 0.12 m of 3.05 (4%) | no | listener |
| 016A | E6_STAGE_HOLD | 124 / 120 | Yoganidra magenta GODDESS_LION | medium-wide, slightly low | 35.0 mm | cam [0.0, -3.95, 1.1] -> [0.0, -3.71, 1.15]; target [0.0, 0.0, 1.25] -> [0.0, 0.0, 1.28]; push 0.24 m of 3.95 (6%); dz +0.05; look-at z 1.25->1.28 | YES | speaks; PILOT |
| 016B | E1_LOW_HOLD | 107 / 84 | Shiva cyan SEATED | tight (135 mm); push 48 f then static | 135.0 mm | cam [0.0, -2.85, 1.38] -> [0.0, -2.76, 1.38]; target [0.0, 0.0, 1.38] -> [0.0, 0.0, 1.38]; push 0.09 m of 2.85 (3%) | no | last image |
Counts: 17 units have 1 stand-in, 4 units have 2 (001, 006A, 006B, 013), none has 3+. Moves in the pack are small: pushes 3-6% of the distance (0.1-0.25 m), 006A truck only 0.16 m (about 2 degrees), 009 pedestal 0.15 m, 005 tilt = look-at z 1.35 -> 2.2.
Pack inconsistency, settled by arithmetic: kept frames sum to 2138, 22 short of the 2160-frame score, and all 22 are in unit 011 (slot 4.5 s = 108 f, pack trim 86, gen_frames 107). With the eye swap dropped, 011 keeps 108 and renders 124.

## 3b. Framing check, computed (no render needed). Vertical frame height = 36 mm x camera distance / lens (portrait 768x1344, sensor 36 mm on the long side); subject = the first character plane's scale_h from registry_real.json (016A uses the pack's own 2.6 override). Head height is a rough 12% of the figure plane (seated planes: head is larger, so these are floors). Pass mark for a speaking/dialogue face: head >= 150 px.
| unit | subject | figure height m | lens | distance m | frame H x W (m) | figure / frame height | head px (est.) |
|---|---|---|---|---|---|---|---|
| 001 | KAMADEVA_FRONT | 1.95 | 50 | 4.00 | 2.88 x 1.65 | 68% | 109 |
| 002 | SHIVA_SEATED | 1.65 | 24 | 4.20 | 6.30 x 3.60 | 26% | 42 |
| 003 | BRAHMA_3Q_FRONT | 2.0 | 85 | 3.60 | 1.52 x 0.87 | 131% | 212 |
| 004 | BRAHMA_FRONT | 2.0 | 35 | 3.80 | 3.91 x 2.23 | 51% | 83 |
| 005 | BRAHMA_3Q_BACK | 2.0 | 24 | 4.00 | 6.00 x 3.43 | 33% | 54 |
| 006A | BRAHMA_SEATED | 1.65 | 35 | 4.10 | 4.22 x 2.41 | 39% | 63 |
| 006B | DAKSHA_FRONT | 1.95 | 85 | 3.50 | 1.48 x 0.85 | 132% | 212 |
| 007 | DAKSHA_FRONT | 1.95 | 50 | 3.90 | 2.81 x 1.60 | 69% | 112 |
| 008A | DAKSHA_SEATED | 1.5 | 24 | 4.20 | 6.30 x 3.60 | 24% | 38 |
| 008B | DAKSHA_SEATED | 1.5 | 85 | 3.40 | 1.44 x 0.82 | 104% | 168 |
| 009 | BRAHMA_3Q_FRONT | 2.0 | 24 | 4.20 | 6.30 x 3.60 | 32% | 51 |
| 010 | BRAHMA_SEATED | 1.65 | 50 | 3.90 | 2.81 x 1.60 | 59% | 95 |
| 011 | BRAHMA_SEATED | 1.65 | 85 | 3.30 | 1.40 x 0.80 | 118% | 190 |
| 012A | YOGANIDRA_LION_FULL | 2.35 | 24 | 4.30 | 6.45 x 3.69 | 36% | 59 |
| 012B | YOGANIDRA_LION_FULL | 2.35 | 50 | 3.70 | 2.66 x 1.52 | 88% | 142 |
| 013 | BRAHMA_BOWING | 1.95 | 35 | 4.00 | 4.11 x 2.35 | 47% | 76 |
| 014 | YOGANIDRA_LION_FULL | 2.35 | 85 | 3.25 | 1.38 x 0.79 | 171% | 275 |
| 015A | BRAHMA_BOWING | 1.95 | 85 | 3.35 | 1.42 x 0.81 | 137% | 222 |
| 015B | YOGANIDRA_LION_FULL | 2.35 | 85 | 3.05 | 1.29 x 0.74 | 182% | 293 |
| 016A | YOGANIDRA_LION_FULL | 2.6 | 35 | 3.95 | 4.06 x 2.32 | 64% | 103 |
| 016B | SHIVA_SEATED | 1.65 | 135 | 2.85 | 0.76 x 0.43 | 217% | 350 |
Reading: close-ups (003, 006B, 008B, 011, 014, 015A, 015B, 016B) are fine (head 170-350 px). Mid shots 001, 007, 010, 012B are 95-140 px (borderline). Wide units are small in frame and below the 150 px rule: 002 (26%), 005 (33%), 008A (24%), 009 (32%), 012A (36%, head about 59 px), also 004, 006A, 013 (47-51%, 63-83 px), 016A (64%, about 103 px, the PILOT unit). For speaking units 013 and 016A the face is small: the pilot must show H3 still reads Yoganidra's face at that size; if not, the pack's lens/distance change (e.g. 012A 24 mm -> 35 mm, 016A 35 -> 50 mm). Those are owner decisions about the pack's shot design, not Blender work.

## 4. Subject actions (static stand-in vs prompted action)
ALL stand-ins are STATIC in every Reel 3 unit (no rotation keys). The bows (007, 013, 015A) are written in the prompt; BOW is only a tilted pose. Rule: the prompt's reference sentence says "Video 1 defines camera, layout and staging; the characters' own small movements (breathing, bow, hair, cloth) are described in the text and are NOT copied from the placeholders" and "coloured capsules, boxes and grid lines must never appear". (One wording for all units; replaces the earlier "keep geometry unchanged" line for stand-ins.)

## 5. Camera amplitude
The pack's moves are already tiny. H3 overshoots a lot (median 1.4x, up to 3x) but a 3-5% push may also be too weak to read in a grey video. Pilot logs asked vs got; if too weak we scale the pack's moves UP for the reference clip, if overshoot is large we scale down. The 0.7x rule is not applied blindly.

## 6. Gates before any Colab (free, local)
A. CONTACT SHEET, order fixed: Blender frame 1 comes FIRST and the look plate (merged character + environment image, Flow) is composed FROM it (the Mickmumpitz way), so they match by construction. Render frame 1 and the last kept frame of all 21 units (Workbench, seconds each) into one sheet; owner approves layout, scale and camera. For the pilot unit 016A, additionally overlay the capsule frame on the cutout previs already rendered (016A reference video) to check the framing. No look plates exist yet, and env plates have no characters, so no other overlay is possible now.
B. The Blender script asserts, per unit: render frames in 107+17k, kept frames <= render frames, size 768x1344, stand-in head height in pixels (flag < 150 px: wide units 009, 012A, 005, 002, 008A are identity risks), camera numbers equal the pack.
C. Pack/Blender frame numbers agree (011 fixed).

## 7. Why this protects consistency
Nothing about a character lives in Blender. Same colours, same marks per location, same shapes, same prompt wording, same model/settings in every unit; the 21 camera paths are the pack's own numbers, not re-invented.

## 8. Pilot questions (not decided now)
Do capsules leak? Does the tilt (005) read with no sky? Does the 0.16 m truck (006A) read at all (Mae: truck failed)? Do the tiny pushes read? Does a lion box confuse the 4-arm silhouette (GODDESS_LION vs a plain tall capsule)? Mannequin vs capsule.


========== FILE: inputs/rules/H3_SPEC.md ==========
# h3/: H3 (MiniMax H3, Route C "sing8") compiler, linter, render gate, Gate D audio plan

Status 2026-11-07. Pre-render and planning only in this folder: no Flow, no Colab, no GPU, no ffmpeg run, no ElevenLabs
call, no network. The engine reads any story/episode JSON; no story is hardcoded and no live Flow chip name changes.
Python 3.14, stdlib + Pillow. Tests: `cd "D:\aai work\anime_studio"`, then `python -m pytest -q -p no:cacheprovider h3`.

## 1. Design (owner option A, final 2026-11-07)
- The video is rendered ONCE: one shared pure-Foley H3 render. H3 makes diegetic sound effects only (SFX/Foley), frame
  synced. The narrator's mouth stays closed in every shot. H3 carries no speech.
- Voices for en, hi and mr are ElevenLabs VO files added AFTER the render and after Step 9 QC. They are supplied by the
  owner as `audio/vo/<lang>/<shot_id>.wav`. The code never calls ElevenLabs.
- One final reel per selected language (`export/<reel>_<lang>.mp4`), all from the same video and the same SFX stem.
- Background music is off by default. Optional: one continuous licensed track from `audio/bgm_manifest.json`.
- Consistency of a voice across shots and reels: the bible `voice_map` (fixed voice id per character per language;
  `NARRATOR` for the off-screen narrator).
- OPTIONAL English H3 voice switch (`voice_engine.en = "h3"`), OFF by default. It is a second English render with
  H3's built-in voice. Only en can use it; hi and mr never use H3 speech. The details (anchors, speaker map, audio
  reference rules) belong to EV: see `h3/voice_engine.py` and `research/EN_H3_VOICE_CONSISTENCY_2026-11-07.md`.
  Turning it on adds a second H3 render and cost. The plan says so in a warning.

## 2. Story file (input JSON)
```
{ "registry": { "execution_profile": {...}, "style_lock": {...}, "characters": {id: {"short_disambiguator": str}},
                "voice_engine": {optional, see 8}, "voice_map": {optional, see 8} },
  "episodes": [ { "episode_id": "EP_01", "asset_root": "<dir with the picture paths>", "shots": [ <shot>, ... ],
                  "episode_plan": {optional} } ] }
```
Output languages (`output_languages`, a subset of en/hi/mr in priority order) are set by the writer on story.json;
the plan reads them from the story, else uses `["en"]`.

## 3. Execution profile
Profile files: `h3/profiles/sing8_864x1536.json`, `sing8_768x1344.json` (`registry.execution_profile`). A story may
override it.
- `model_sampling_av`: `video_shift` = `{"keyframe": 6.0, "ref2va": 12.0}` and `audio_shift` = 3.0. These are
  profile parameters: `h3/router.video_shift_for(profile, route)` picks 12.0 for Ref2VA and 6.0 for every other mode.
  Old `mode_to_video_shift_map` text is removed.
- `fps` 24, `aspect_ratio` "9:16", `base_resolution` [864,1536] (or [768,1344]); both divisible by 32.
- `valid_lattice_n_range` [6,20]; `max_total_prompt_chars` and the LEN-01 limit of 7000 characters.
- `style_lock`: `mandatory_prefix`, `banned_style_tokens`, optional `banned_negative_words_regex` (prose matches are warnings).

## 4. Shot row (V4 contract)
The full V4 row is in `research/H3_V4_CONTRACT_2026-11-07.md`. Columns: id, episode, route (one of the 5 modes),
lattice_n, pixel_frames, latent_slots, editorial_duration_sec, continuity_handoff, reference_anchors, hook_type,
is_opening_0_2s_hook, is_closing_hook, deliberate_flip_marker, per_second_directives, and
`audio_and_dialogue_track` = narration (+ `narration_by_lang`), dialogue, sfx_cues, performance_notes
(`narrator_mouth_closed: true`, `mouth_state` per second: "closed" or "open_non_verbal_breath").
The H3 linter and compiler still read the older shot layout (timing_and_lattice, fl2va_keyframes, sound_plan,
dialogue_and_lip_lock). The V4 row is accepted by the director validator; the H3 side of V4 is not converted yet
(see the GAP in section 11).

## 5. Routing: 5 modes (`h3/router.py`)
`route_shot(shot)` returns one of T2VA, I2VA, L2VA, FL2VA, Ref2VA:
- any audio reference -> Ref2VA (the only mode with documented audio refs);
- reference cards and no boundary pair -> Ref2VA;
- both boundary frames -> FL2VA; start only -> I2VA; end only -> L2VA; none -> T2VA.
`ref2va_limit_problems(shot)`: at most 9 image refs (RF-01) and 3 video refs (RF-02); 0 audio refs in pure-Foley mode (AU-01).

## 6. Prompt locks and lint codes (`h3/schema_and_linter.py`, `h3/compile_h3_sing8.py`)
The compiler refuses speech in the source (`refuse_speech_in_source`). The linter reports these codes:
- Speech (SL): SL-01 speaker id such as `(S1)`; SL-02 `[Language]` tag; SL-03 `<d>...</d>` wrapper; SL-04 speech in the source.
- Audio (AU-01): `<Audio N>` tags. Tags (TG-01): Flow chips (@CHAR-*, SHEET-*, ENV-*, STYLE-*) or bracket storyboard tags.
- Text (TX-01): unrequested on-screen text in double quotes.
- Length (LEN-01): prompt over 7000 characters.
- Mouth (MO-01): `narrator_mouth_closed` must be true and `mouth_state` must be present; the closed-lips lock sentence is always emitted.
- Sound (SX-01): every action sentence of the 7 stages needs a sound cue (`SX_MIN_STAGE_CUES = 7`); the soundscape is 1-4 English sentences.
- Refs (RF-*) and workflow (WF-*) codes as in section 5 and 9.
In pure-Foley mode the prompt carries no speaker id, no dialogue tag and no `<Audio N>`. `non_diegetic_music` is `N/A` on every shot.

## 7. Compiled prompt
One prompt per shot. FL2VA shots use the 4-part layout; Ref2VA shots use the 6-section layout
(`REF2VA_SECTIONS`: subject_definitions, summary, retention_analysis, detailed_description, overall_soundscape,
non_diegetic_music). Every free-text field goes through `sanitize_single_line` before it is built and before it is checked.
Dialogue and speech blocks are NOT part of the H3 prompt any more.

## 8. Voices and Gate D (`h3/voice_engine.py`, `h3/voice_manifest.py`, `h3/gate_d_audio.py`)
- `voice_engine` per language: default `{"en": "elevenlabs", "hi": "elevenlabs", "mr": "elevenlabs"}`. The only other
  allowed value is "h3" for en (section 1). Owner-set, stored in the registry.
- `voice_map`: `{"CHAR-x" | "NARRATOR": {"en": id, "hi": id, "mr": id}}`, checked by `voice_map_problems` (VM-*).
- Wav manifest (`h3/voice_manifest.py`): per language and shot: path `audio/vo/<lang>/<shot_id>.wav`, sha256, duration
  (stdlib wave), voice ids (narrator and speakers from voice_map), VO-fit result (wav <= editorial - 0.10 s,
  `VO_OVERFLOW_ERROR`), `VO_MISSING` when narration exists but the wav does not. A changed shot text makes its entry stale.
  CLI: `python -m h3.voice_manifest --vo-root <dir> --shots <json> --lang en,hi [--voice-map <json>] [--out <json>]`.
- Gate D (`plan_language_outputs`): one plan per language: VO stem, 3-stem mix (SFX, VO, optional BGM), `.ass` captions
  (6 words per card, font per language), mux with burned-in captions, `loudnorm` master at the pipeline loudness standard (core/core.json delivery.audio: -16 LUFS, loudnorm TP -1.3 dB, ceiling -1 dBTP).
  Dead-air, hook and closing checks run per language. Nothing runs ffmpeg; the plan is argv and text only.
- Post-AAC loudness check: `check_post_aac_loudness` on the exported mp4 (-16 +-0.5 LUFS, true peak <= -1 dBTP; read from core/core.json).
- Easy language: every spoken line and caption is easy English, Hindi or Marathi (`director/simple_language.py`).

## 9. Render, QC and fallback
- Asset manifest (`h3/asset_manifest.py`): each clip is keyed by five hashes: bible (whole registry), shot row,
  start frame, end frame, model id (`h3-singularity-v2`). A stale hash, a missing clip, an orphan clip, an unlogged
  model switch or an unresolved `placeholder: missing clip` blocks assembly.
- Resolution ladder (`render_plan`): pass 1 at 864x1536 (Seedance 1080x1920); pass 2 at 1440x2560 only for approved clips.
- Fallback ladder (`h3/fallback_policy.py`): failure 1 = regenerate with the Reference Anchors prefix; failure 2 =
  shorten to <= 6.0 s, split rows, re-run self_check; failure 3 = switch to Seedance 2.0 (logged in the manifest);
  failure 4 = human gate with `HUMAN_CHOICES`. Rung 4 never re-renders.
- Step 9 QC (`h3/step9_qc.py` `final_qc`): SFX alignment to sfx_cues (tolerance 0.25 s, a parameter), visual
  continuity, closing payoff, no storyboard labels on screen. It fails closed: a missing or failing measurer is a failed check.

## 10. Ordered pipeline plan (`h3/pipeline_contract.py`, `render_controller.plan_pipeline`)
`plan_pipeline(story, groups, out_root, *, languages=None, render_results=None, qc_measurers=None)` is a DRY RUN. It
never renders, calls no backend and writes no file. Steps in order, each with status `ready`, `blocked` or `pending`
and a list of reasons:
1. lint: linter, profile and paths. 2. route: route per shot, Ref2VA limits. 3. prompt: compile per shot.
4. manifest: hashes current, no missing or placeholder clips. 5. fallback: no shot waiting at the human gate.
6. render: successful render for every shot (pending until `render_results` is given). 7. step9_qc: final QC (runs after render).
8. gate_d: Gate D plan for every selected language. 9. assembly: ready only when steps 1-8 are all ready.
10. loudness: post-AAC check (pending until the mp4 exists; it never blocks assembly).
`build_plan(results)` and `assembly_allowed(steps)` are pure. The UI reads the list.

## 11. Known gaps (do not hide)
- No converter from a V4 pack (shot rows + bible) to an H3 story (registry + episodes). `flow/scripts/pack_to_spec.py`
  reads the legacy Flow pack and writes the Flow image spec. `h3/tests/test_pack_to_spec_contract.py` pins this.
- The H3 linter still reads the older dialogue and timing layout beside the V4 row. Converting the linter to the V4
  layout is open.
- Ref2VA reference_images node input is unverified against a real ComfyUI.
- Caption placement uses a character-width estimate, not libass measurement. The caption font files are not bundled.

## 12. Public API (fixed names)
- `h3/schema_and_linter.py`: `sanitize_single_line`, `lint_story(story)`, `lint_profile`, `resolve_keyframes`,
  `read_png_dimensions_on_disk`, `picture_path_problem`, `voice_mode`.
- `h3/router.py`: `route_shot`, `ref2va_limit_problems`, `ref2va_limits_ok`, `video_shift_for`, `workflow_mode`.
- `h3/compile_h3_sing8.py`: `compile_fl2va_prompt(shot, registry)`, `compile_comfyui_workflow(...)`, `compile_episode(...)`.
- `h3/assemble_reel.py`: `build_ffmpeg_assembly_plan`, `write_assembly_script`. Never runs ffmpeg.
- `h3/render_controller.py`: `prepare`, `plan_pipeline`, `main`, `register_backend`. The only backend is `none`.
- `h3/fallback_policy.py`: `next_action`, `record_attempt`, `load_history`. `h3/asset_manifest.py`: `blocking_problems`,
  `render_plan`, `load_manifest`. `h3/step9_qc.py`: `final_qc`.
- `h3/gate_d_audio.py`: `plan_language_outputs`, `vo_fit_check`, `check_post_aac_loudness`. `h3/voice_manifest.py`: `build_manifest`, `stale_entries`.

## 13. CLI and tools
- Controller: `python -m h3.render_controller --story-file STORY.json --scope shots --ids A,B` (also `--scope reel --episode EP`,
  `--scope all`), `--dry-run`, `--allow-partial`, `--second-pass`, `--out-dir`. Exit 0 clean; 1 blocked, bad scope or
  bad story; 2 refused usage; 3 execute gates passed, no backend started. Writes per episode: readiness.json and,
  when clean, prompt.txt, workflow.json, filter.txt, assemble.cmd. Every workflow carries `_unverified_node_classes: true`.
- E2E sample: `python -m h3.e2e_sample --offline` (built-in valid story, no model call). The live mode is separate and
  uses only the approved text model through the scheduler. The sample's shots carry explicit `narrator_mouth_closed: true`
  and per-second `mouth_state`.
- Voice manifest: `python -m h3.voice_manifest ...` (section 8).

## 14. Tests
`python -m pytest -q -p no:cacheprovider h3` (h3 suite). Tests are offline and use synthetic fixtures (`h3/tests/synth.py`).
New with this refresh: `test_render_controller_wiring.py`, `test_voice_manifest.py`, `test_pack_to_spec_contract.py`.


========== FILE: inputs/rules/REVERSE_ENGINEER_MICKMUMPITZ_1080_2026-11-15.md ==========
# Reverse engineering Mickmumpitz "This new AI Render Engine is amazing!" (Q2oVBVQNQ_U, 1080p, 2026-08-12)
Source file: videos_1080/Q2oVBVQNQ_U_mickmumpitz_1080.mp4 (1920x1080, 24 fps, 92 MB). Frames read at 1080p (workflow chapters 01:55-08:35). The free workflow file itself is on Patreon (post 166463119) and is NOT in hand; everything below is read from the screen. Not yet read: example scenes (09:06-13:10) frame by frame.

## 1. Workflow layout (ComfyUI, 6 groups)
1 LOAD MINIMAX H3 MODELS, 2 SPEED, 3 SETTINGS, 4 INPUT, 5 RENDER, 6 OUTPUT.

## 2. Models (names shown in the Missing-Models panel and loader nodes)
- Diffusion: minimax_h3_ref2va_pruned_int8_convrot.safetensors (about 21 GB, "diffusion_models"); weight_dtype default.
- Text encoder: qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors (CLIP loader, type minimax).
- VAEs: minimax_h3_video_vae_fp16.safetensors and minimax_h3_audio_vae_fp32.safetensors.
- Speed LoRA: minimax_h3_turbo_v4_step600_ema_pruned_comfyui.safetensors (620 MB, strength 1.0): "lets you render in 8 steps instead of 20".
- Custom node pack to install: ComfyUI-VideoHelperSuite (video loader).
- A lighter pruned build is also offered for old GPUs (about 12 GB).

## 3. Speed group
LoRA (above) -> MiniMax H3 Sigma Shift (shift_video 12.0, shift_audio 5.0, BETA) -> EasyCache (reuse_threshold 0.20, start_percent 0.15, end_percent 0.95). Bypass all (Ctrl+B) and use 20 steps for maximum quality.

## 4. Settings group
steps 8 (20 without the LoRA); seed 11111, control after generate FIXED. Sampler: SamplerCustomAdvanced + RandomNoise, BasicScheduler scheduler "simple", denoise 1.00, KSamplerSelect "res_multistep". Preview during sampling shows a blurry low-res image (progressive); makes sampling a bit slower.
Resolution: nothing to set. Canvas is read from the CLAY VIDEO's aspect ratio (not what you type; a wrong size gives a zoom that cuts edges, no letterbox). H3's internal rule: short edge 768, capped at 768x1344, rounded to 32. Table on screen: 1920x1080 -> 1344x768; 1080x1920 -> 768x1344 (our 9:16); 2048x2048 -> 768x768; 3840x1600 -> 1568x640. Feed a sane pass size (1920x1080 plenty): the loader reads native resolution first, a 4K pass wastes RAM.

## 5. Input group
- CLAY VIDEO (VHS Load Video): force_rate 24, custom_width/height 0, frame_load_cap 0, skip 0, select_every_nth 1. Example clay: pink/brown articulated MANNEQUINS on a plain light-grey gradient, 1920x1080, 24 fps, frames 1-169 in Blender (MPEG-4 container).
- Length node: "length -> 17k+5 grid" = max(5, a - ((a-5) % 17)). Length is read from the clay video and rounded DOWN to the grid: 90, 107, 124, 141, 158, 175, 192, 209, 226, 243 ... 362. Rounding down so the reference covers the whole clip; the tail beyond the grid is dropped, so trim the pass to a grid value first. Clay pass MUST be 24 fps (30 fps gets squeezed in time and motion won't match).
- LOOK PLATE 1/2 (reference images, ref_image_0..3): "The look plate is a still, NOT a frame from the clay video. It shows what the material should look like, not how the scene is built." His demo used a crude flat childlike drawing (blue sky, green hill, pink dress) as a look plate and the model re-rendered the mannequins in that style (Pixar-like characters in an Italian alley).
- AUDIO node (default OFF): when ON it feeds ref_video_audio_0, i.e. it HANGS OFF THE FIRST REFERENCE VIDEO. "A voice only carries over that way. As a standalone ref_audio it does not. The input exists, it just does nothing for speech." Make the clip about as long as the recording (much longer: the model repeats the line to fill the silence). Speech start scatters with the SEED, not the prompt (same line started at 1.3, 2.0, 3.0 s): render dialogue on two seeds and pick. You can also use the clay video's own sound track and skip this node.
- MiniMax H3 Reference to Video node inputs: clip, vae, audio_vae, ref_image_0..3, ref_video_0, ref_video_1, ref_video_audio_0, ref_video_audio_1, ref_audio_0. Author's rule: load only ONE reference video.

## 6. Prompt template (verbatim structure, from the PROMPT box)
"<Video 1> is an untextured grey clay render from Blender, it defines layout, staging and animation.
Follow the composition, subject positions and timing of <Video 1> exactly, frame by frame. Keep the geometry, layout and animation unchanged and give them material, colour and lighting from the description below.
[scene + subject description, e.g.: Two athletes leaping across a sunlit concrete courtyard. The athlete on the left is a man in a grey tank top ... The athlete on the right is a woman in a blue running top ... Dust puffing on landing, hard midday light, photorealistic sports photography.]
Timeline:
[0s-6.58s] <what each subject does, continuously, for the whole clip>.
The camera move comes entirely from <Video 1>. Match its path, speed, height and framing exactly, frame for frame. One continuous take.
Audio: <sounds, present for the whole clip>.
Keep the geometry, layout and animation of <Video 1> unchanged. Render every frame fully. No on-screen text."
(Timeline ends at the clip length, e.g. 6.58 s for 158 frames.) He recommends having an LLM write/adapt this from the template.

## 7. Output group
Save Video, filename prefix video/MICKMUMPITZ_H3_COMPARE; side-by-side compare (clay left, render right) at the clay video's size; sound included.

## 8. Blender side (from the video, 03:50-04:30)
Render engine Workbench, Lighting/Color = MatCap (clay), optional Cavity and Outlines; Output: 1920x1080, 100%, 24 fps, Media Type Video, MPEG-4 container, saved as video directly. Optional extra "outline pass": MatCap -> Flat, colour black, outlines white (gives H3 more freedom to fill in between; helps when markers like low-poly spheres would leak). Frame range e.g. 1-169 (grid value).

## 9. What this changes for Reel 3 (corrections to PLAN_v4)
1. DIALOGUE NEEDS A VIDEO. Voice lines do not work as a standalone audio input; the audio must ride on Video 1 (ref_video_audio_0). So T1 dialogue shots still need a Blender clay clip (static/slow camera is fine) with our ElevenLabs line muxed into it as its audio track, about as long as the line; render on 2 seeds (speech start varies). The mouth-state art is still not needed.
2. Stand-ins are plain MANNEQUINS, not boxes: use a simple posable humanoid clay figure in Blender (a mannequin/rig). Boxes are the leaky option (Kdj9); the mannequin is the clean option (Mickmumpitz). Test both.
3. Our 9:16 canvas = 768x1344 (render the Blender pass at 1080x1920 or 768x1344; short edge 768). 
4. Look plate = a STILL that shows the target look (our Solo-Leveling style frame / merged character+environment image), not a Blender frame.
5. Lengths: 90, 107, 124, 141, 158, 175, 192 frames ... trim the clay pass to one of them; 24 fps only.
6. One reference video only per run. 
7. Run settings to copy: Turbo LoRA v4, 8 steps, seed fixed, res_multistep/simple, sigma shift 12/5, EasyCache 0.20/0.15/0.95; 20 steps without speed-ups for finals.
8. Model: his workflow loads the ORIGINAL H3 ref2va pruned int8 convrot (about 21 GB). Singularity V2 pruned (Abiray, 21.0 GB) is a drop-in candidate; compare both in the pilot.


========== FILE: inputs/rules/FLOW_RULES.md ==========
# Flow (Google Flow / Nano Banana) rules learned on Reel 3 (use when writing look-plate prompts)
- Flow image system: Nano Banana, 2 images per generation; character sheets and environment plates are already FINAL (watermark-free); do not regenerate them.
- Merged look plate = one 9:16 image per unit (character + environment), generated from Blender frame 1 (the stand-in positions) with 2-3 reference chips, one job each. Edit-style prompt ('place the character from chip 1 at the position of the placeholder, in the environment of chip 2, same painted style') works better than a fresh image.
- A and B frames of a shot are NOT two options; but start/end keyframes are no longer used (they morph). Only the look plate is used.
- Never ask for one open and one closed eye. Rework prompts: one reference chip, exact change list.
- Flow re-labels tile ids after reload: identify tiles by title/position/look, never by id tail. Never run two agents in one Flow project. Avoid the three-dots menu (mis-clicks).
- Export: 2K download, then the watermark tool (LaMa-first); check the result at full size. Images are opened at full size before approval.
- Image size: environments 1536x2752 (9:16); sheets 1376x768 native (Shiva 2752x1536); Yoganidra master 1536x2752.


========== FILE: inputs/bible/REEL3_SCRIPT_V3_OWNER_PACKET_2026-11-14.md ==========
# ANIME STUDIO REEL 3: The Promise of Yoganidra (OWNER PACKET v3, saved verbatim-in-substance 2026-11-14)
Status: owner-supplied consolidated script + character bible; replaces earlier V6/V7 dialogue and my v2. NOT yet approved by owner as final; gates below. Style direction in the packet = hyperrealistic 3D; owner has since said (11-14) he does not like the style and wants a Demon Slayer / Jujutsu Kaisen style look (see prompts file/chat).
Rules: (1) audience must understand without Reels 1-2; (2) every important action has an understandable reason; (3) Kalika Purana gives events/attributes, cinematic details are artistic decisions. Source correction: Brahma's thought in Ch.4 verses 2-7 = Shiva's rebuke, Kamadeva might not enchant him, concern for continuation of creation (do not replace with "Shiva needs a partner to make the world happy").
Target 90 s, 16 shots, EN/HI/MR.

## PART A: FINAL TRILINGUAL SCRIPT
### ACT 1 - THE PROBLEM
**SHOT 001 KAMADEVA AND RATI** 00:00-00:05 (5 s) Narrator. Source: previous episode; KP 4.9-12.
EN: Last time, Brahma softened Kamadeva's curse. Kamadeva, the god of love, was reunited with his bride, Rati.
HI: पिछली बार, ब्रह्मा जी ने कामदेव का शाप हल्का किया था। प्रेम के देवता कामदेव अपनी वधू रति से फिर मिल गए थे।
MR: मागच्या भागात, ब्रह्मदेवांनी कामदेवाचा शाप सौम्य केला होता. प्रेमदेव कामदेव त्याची वधू रती हिच्याशी पुन्हा एकत्र आला होता.
Direction: brief warm continuity shot, Kamadeva with Rati (approved references); do not dwell on the recap.

**SHOT 002 SHIVA'S SOLITUDE** 00:05-00:09 (4 s) Narrator. KP 4.3-4.
EN: But Shiva wanted no wife. He remained alone, absorbed in deep meditation.
HI: लेकिन शिव जी विवाह नहीं करना चाहते थे। वे अकेले, गहरे ध्यान में लीन रहते थे।
MR: पण शिवांना विवाह करायचा नव्हता. ते एकटेच गाढ ध्यानात मग्न असत.
Direction: hard transition from warm garden to cold Himalayan environment; Shiva motionless.

**SHOT 003 BRAHMA REMEMBERS** 00:09-00:14.5 (5.5 s) Narrator. KP 4.1-2.
EN: Shiva had once rebuked Brahma for desiring a beautiful woman. Brahma remembered those words.
HI: एक बार, एक सुंदर स्त्री की इच्छा करने पर शिव जी ने ब्रह्मा जी को फटकारा था। ब्रह्मा जी को वे शब्द याद थे।
MR: एका सुंदर स्त्रीची इच्छा केल्याबद्दल शिवांनी एकदा ब्रह्मदेवांना फटकारलं होतं. ते शब्द ब्रह्मदेवांना आठवत होते.
Direction: close-up Brahma; brief visual memory of Shiva's stern expression; do not recreate the whole earlier incident.

**SHOT 004 THE PROBLEM** 00:14.5-00:20 (5.5 s) Narrator. KP 4.4-7.
EN: Even Kamadeva might not enchant Shiva. Brahma worried: if Shiva never took a wife, how could creation continue?
HI: कामदेव भी शिव जी को मोहित नहीं कर पाएँगे। ब्रह्मा जी चिंतित थे—यदि शिव विवाह न करें, तो सृष्टि कैसे आगे बढ़ेगी?
MR: कामदेवही शिवांना मोहित करू शकणार नाहीत. ब्रह्मदेवांना चिंता होती—शिवांनी विवाह केला नाही, तर सृष्टी पुढे कशी चालेल?
Direction: start on Brahma's concerned expression; brief cut to Shiva meditating; return to Brahma.

**SHOT 005 YOGANIDRA** 00:20-00:25.5 (5.5 s) Narrator. KP 5.2-4.
EN: Brahma thought of Vishnumaya, the great Goddess Yoganidra, Mother of the World. He believed she could enchant Shiva in a beautiful form.
HI: तब ब्रह्मा जी को विष्णुमाया, महान देवी योगनिद्रा और जगत की जननी याद आईं। उन्हें विश्वास था कि देवी सुंदर रूप धारण करके शिव जी को मोहित कर सकती थीं।
MR: तेव्हा ब्रह्मदेवांना विष्णुमाया, महान देवी योगनिद्रा, जगताची जननी आठवली. ती सुंदर रूप धारण करून शिवांना मोहित करू शकते, असा त्यांना विश्वास होता.
Direction: Brahma looks to the cosmic sky; do not show the full goddess yet; subtle suggestion only.

### ACT 2 - THE INVOCATION
**SHOT 006 BRAHMA'S INSTRUCTION TO DAKSHA** 00:25.5-00:32.5 (7 s) Narrator + Brahma. KP 5.1-5.
EN Narrator: Brahma spoke to Daksha, with Marichi and the other sages present.
EN Brahma: Daksha, worship this Goddess. May she be born as your daughter and become Shiva's wife.
HI सूत्रधार: ब्रह्मा जी ने दक्ष और महर्षि मरीचि सहित अन्य ऋषियों से बात की।
HI ब्रह्मा: दक्ष, इस देवी की आराधना करो। वे तुम्हारी पुत्री बनकर जन्म लें और शिव जी की पत्नी बनें।
MR सूत्रधार: ब्रह्मदेवांनी दक्ष आणि महर्षी मरीचिसह इतर ऋषींशी संवाद साधला.
MR ब्रह्मदेव: दक्षा, या देवीची आराधना कर. तिने तुझी कन्या म्हणून जन्म घ्यावा आणि शिवांची पत्नी व्हावी.
Direction: Brahma addresses Daksha in front of Marichi and the sages; give Daksha a clear reaction shot.

**SHOT 007 DAKSHA AGREES** 00:32.5-00:36 (3.5 s) Narrator. KP 5.6-9.
EN: Daksha agreed. Encouraged by the sages, he began worshipping the great Goddess.
HI: दक्ष ने सहमति दी। ऋषियों के प्रोत्साहन से उन्होंने महामाया की आराधना शुरू की।
MR: दक्षाने होकार दिला. ऋषींच्या प्रोत्साहनाने त्याने महामायेची आराधना सुरू केली.
Direction: Daksha accepts; transition into the penance sequence.

**SHOT 008 DAKSHA'S PENANCE** 00:36-00:42.5 (6.5 s) Narrator. KP 5.9-12. On-screen label: 3,000 DIVINE YEARS.
EN: At the northern shore of the Ocean of Milk, Daksha held Ambika in his heart and performed penance to see her face-to-face for three thousand divine years.
HI: क्षीरसागर के उत्तरी तट पर दक्ष ने माता अम्बिका को हृदय में धारण करके, उनके साक्षात दर्शन के लिए तीन हज़ार दिव्य वर्षों तक तप किया।
MR: क्षीरसागराच्या उत्तरेकडील तीरावर दक्षाने अंबिकेला हृदयात धारण करून तिच्या प्रत्यक्ष दर्शनासाठी तीन हजार दिव्य वर्षे तप केले.
Direction: pearlescent white Ocean of Milk; Daksha stays in penance as the environment changes with time.

**SHOT 009 BRAHMA GOES TO MANDARA** 00:42.5-00:46 (3.5 s) Narrator. KP 5.13.
EN: After Daksha set out for penance, Brahma went near sacred Mount Mandara.
HI: दक्ष के तप के लिए प्रस्थान करने के बाद, ब्रह्मा जी पवित्र मंदर पर्वत के पास गए।
MR: दक्ष तपश्चर्येसाठी निघाल्यानंतर, ब्रह्मदेव पवित्र मंदर पर्वताजवळ गेले.
Direction: distinct geographic transition; Mandara dominates the background; Brahma NEAR the mountain, not on the summit.

**SHOT 010 ONE HUNDRED YEARS OF PRAISE** 00:46-00:51.5 (5.5 s) Narrator. KP 5.14. On-screen label: 100 YEARS.
EN: With one-pointed concentration, Brahma praised Yoganidra for one hundred years.
HI: ब्रह्मा जी ने एकाग्र मन से योगनिद्रा देवी की सौ वर्षों तक स्तुति की।
MR: ब्रह्मदेवांनी एकाग्र मनाने योगनिद्रा देवीची शंभर वर्षे स्तुती केली.
Direction: Brahma in unwavering worship; slow camera push; environmental time passage.

**SHOT 011 THE FIRST STOTRA** 00:51.5-00:56 (4.5 s) Brahma. KP 5.50 (concluding verse of first Stotra; excerpt, not a separately named mantra).
Sanskrit: प्रसीद सर्वजगतां जननी स्त्रीस्वरूपिणी । विश्वरूपिणि विश्वेशे प्रसीद त्वं सनातनि ॥
EN: O Mother of all worlds, O Goddess whose form is the universe, be gracious, O Eternal One!
HI: हे समस्त जगत की जननी! हे विश्वरूपा देवी! हे सनातनी, कृपा करें!
MR: हे सर्व जगताची जननी! हे विश्वरूपिणी देवी! हे सनातनी, कृपा कर!
Direction: close-up Brahma finishing his long hymn; golden light gathers in the surroundings.

**SHOT 012 YOGANIDRA MANIFESTS** 00:56-01:04 (8 s) Narrator. KP 5.51-52. MAIN VISUAL HIGHLIGHT.
EN: Then Yoganidra appeared before Brahma. Tall and beautiful, she shone like glossy dark kajal. She had four arms, held a sword and a blue lotus, and sat upon a lion, her hair unbound.
HI: तब योगनिद्रा देवी ब्रह्मा जी के सामने प्रकट हुईं। वे ऊँची और सुंदर थीं। उनकी कांति चमकते काजल जैसी थी। उनकी चार भुजाएँ थीं। हाथों में खड्ग और नीलकमल थे। वे खुले बालों के साथ सिंह पर विराजमान थीं।
MR: तेव्हा योगनिद्रा देवी ब्रह्मदेवांसमोर प्रकट झाली. ती उंच आणि सुंदर होती. तिची कांती चमकदार काजळासारखी होती. तिला चार भुजा होत्या. हातांत खड्ग आणि निळे कमळ होते. मोकळ्या केसांसह ती सिंहावर विराजमान होती.
Direction: first show the complete goddess and lion; give time to register four arms; show sword and blue lotus; show unbound hair and face; preserve the full silhouette. Do NOT add unverified objects to her other two hands.

### ACT 3 - THE REQUEST AND PROMISE
**SHOT 013 THE SECOND PRAISE** 01:04-01:09.5 (5.5 s) Narrator + Brahma. KP 5.53-59 (short adapted excerpt of the second Stotra).
EN Narrator: Brahma bowed before her and praised her once again.
EN Brahma: O Vishnumaya, source of all worlds, I bow to you for the welfare of all.
HI सूत्रधार: ब्रह्मा जी ने उनके सामने सिर झुकाया और एक बार फिर उनकी स्तुति की।
HI ब्रह्मा: हे विष्णुमाया, समस्त जगत के स्रोत, संसार के कल्याण के लिए आपको प्रणाम।
MR सूत्रधार: ब्रह्मदेवांनी तिच्यासमोर नतमस्तक होऊन पुन्हा एकदा तिची स्तुती केली.
MR ब्रह्मदेव: हे विष्णुमाये, सर्व जगताच्या मूळ शक्ती, विश्वाच्या कल्याणासाठी तुला वंदन.
Direction: Brahma bows respectfully; the goddess remains seated on the lion.

**SHOT 014 THE GODDESS ASKS** 01:09.5-01:15 (5.5 s) Yoganidra. KP 5.60-62.
EN: Brahma, why have you praised me? Tell me your wish. Now that I stand before you, your task can be accomplished.
HI: ब्रह्मा जी, आपने मेरी स्तुति क्यों की? अपनी इच्छा बताइए। अब जब मैं आपके सामने प्रकट हो चुकी हूँ, आपका कार्य अवश्य सिद्ध होगा।
MR: ब्रह्मदेवा, तू माझी स्तुती का केलीस? तुझी इच्छा सांग. आता मी तुझ्यासमोर प्रकट झाले आहे, तुझं कार्य नक्की सिद्ध होईल.
Direction: calm dignified close-up; deep resonant voice like a thundercloud, not frightening.

**SHOT 015 BRAHMA'S REQUEST** 01:15-01:21.5 (6.5 s) Brahma. KP 5.63-70.
EN: Shiva lives alone and desires no wife. Enchant him, so that he himself wishes to take a wife. I ask this for the welfare of the world.
HI: शिव जी अकेले रहते हैं और पत्नी नहीं चाहते। कृपया उन्हें मोहित कीजिए, ताकि वे स्वयं विवाह करना चाहें। मैं यह संसार के कल्याण के लिए माँगता हूँ।
MR: शिव एकटे राहतात आणि त्यांना पत्नी नको आहे. कृपया त्यांना मोहित कर, जेणेकरून त्यांनाच विवाहाची इच्छा होईल. मी ही विनंती जगाच्या कल्याणासाठी करतो.
Direction: earnest; brief intercut match-shot of Shiva still meditating; return to Brahma and Yoganidra.

**SHOT 016 THE PROMISE** 01:21.5-01:30 (8.5 s) Yoganidra + Narrator. KP Ch.6 verses 1-8.
EN Yoganidra: I shall be born from Daksha's wife as his daughter. I shall enchant Shiva, so that he himself takes me as his wife.
EN Narrator: Will Shiva accept her?
HI योगनिद्रा: मैं दक्ष की पत्नी से उनकी पुत्री बनकर जन्म लूँगी। मैं शिव जी को मोहित करूँगी, ताकि वे स्वयं मुझे अपनी पत्नी बनाएँ।
HI सूत्रधार: क्या शिव जी उन्हें स्वीकार करेंगे?
MR योगनिद्रा: मी दक्षाच्या पत्नीच्या पोटी त्यांची कन्या म्हणून जन्म घेईन. मी शिवांना मोहित करीन, जेणेकरून ते स्वतः मला आपली पत्नी म्हणून स्वीकारतील.
MR सूत्रधार: शिव त्यांचा स्वीकार करतील का?
Direction: hold on Yoganidra as she promises; cut to Shiva in deep meditation. NO invented golden spark entering Shiva's third eye. End on his unchanged meditative expression. END REEL 3.

## PART B: CHARACTER BIBLE
Six principal characters + one named sage + background sages + off-screen references. KEY RULE: Yoganidra = Vishnumaya = Mahamaya = Mother of the World: ONE goddess, not separate characters.
1. KAMADEVA (Madana/Manmatha/Manobhava): recap only; flower-arrow association; with Rati; his possible inability to enchant Shiva sets the problem. Design: keep approved Reel 2 master; sugarcane bow = traditional convention (not source).
2. RATI: Kamadeva's companion/bride; keep approved Reel 2 face, clothing, jewellery; do not redesign.
3. SHIVA: foremost yogi, detached, wants no wife, does not tolerate mention of women in the relevant description; stillness is the obstacle. Design: established reference (sacred ash, matted hair, crescent moon, serpent, rudraksha, ascetic attire = traditional conventions). Performance: no unnecessary movement; closed eyes essential.
4. BRAHMA: Creator, Grandfather of Worlds; remembers the rebuke, worries about creation, identifies Yoganidra, instructs Daksha, performs 100-year Stotra, requests and receives the promise. Four faces (explicit in the manifestation passage). Design: four integrated faces, unified anatomy, dignified mature look; white beard, crowns, silk, jewellery, lotus-seat styling = iconography choices, not in the Stotra. Performance: concern, contemplation, devotion, reverence, hope; avoid excessive facial acting.
5. DAKSHA: addressed by Brahma, agrees, holds the Goddess in his heart, penance for Ambika's darshan on the northern shore of the Ocean of Milk for 3,000 divine years; his daughter = Shiva's future wife. Design: mature dignified sage-like figure, simple ascetic garments in penance, NO royal crown, do not introduce him as a king.
6. YOGANIDRA / VISHNUMAYA (hero): KP 5.52 exact appearance: glossy collyrium-like dark appearance; beautiful; tall/exalted; four arms; seated on a lion; sword; blue lotus; unbound hair. Design lock: these are canonical. Position of the two remaining hands, costume, crown, jewellery, lion species are NOT settled by the verse: separately approved visual choices.
Supporting: Marichi (background named sage, encourages), other sages (background group, no dialogue), Daksha's wife (mentioned only, not shown), Vishnu, Lakshmi, Sandhya, Savitri, Uma (mentioned only; no visual assets needed).

## PART C: MASTER REFERENCE RULES (lock before shot generation)
KAMADEVA_V1, RATI_V1 (reuse Reel 2 approved); SHIVA_V1 (same face, ash, hair, markings, serpent, ascetic clothing); BRAHMA_V1 (four-face structure, beard, proportions, clothing); DAKSHA_V1 (same face, beard, hair, ascetic garments across assembly and penance); YOGANIDRA_V1 (exactly four arms, sword, blue lotus, glossy collyrium-like complexion, lion, unbound hair); MARICHI_V1 (optional); SAGES_GROUP_V1 (consistent supporting group, no competing foreground faces).
Yoganidra mandatory visual QC (manual before approving her master): exactly four arms; one sword; one blue lotus; no additional weapons; no invented trident or discus; glossy collyrium-like dark appearance; tall beautiful form; unbound hair; seated on a lion; both unspecified hands handled with an explicitly approved artistic design.
Global style lock (packet's version, owner now wants it changed): hyperrealistic cinematic 3D CGI, realistic anatomy, natural skin textures, physically convincing lighting, detailed fabric/metal/hair/jewellery, natural expressions, coherent lighting and colour continuity, realistic camera depth; NOT 2D cel shading or cartoon faces; anime influence stays in composition, pacing, emotional pauses, staging, reaction cuts, transitions.

## PART D: SOURCE AND STORY LOCK (Kalika Purana references)
Shiva rebukes Brahma 4.1-2; Shiva's detachment and Kamadeva's difficulty 4.3-4; concern about creation 4.5-7; Yoganidra/Vishnumaya 5.2-5; Daksha instructed 5.5-8; Daksha's penance and purpose 5.9-12; 3,000 divine years 5.11; Brahma near Mandara 5.13; 100 years of praise 5.14; first Stotra 5.15-50; first manifestation 5.51-52; Brahma's second praise 5.53-59; Yoganidra speaks 5.60-62; Brahma's request 5.63-70; Yoganidra's promise 6.1-8.
Source qualification: accessible online transcriptions give the Sanskrit; their English renderings are AI-generated, not published scholarly translations. Script uses the Sanskrit sequence and accessible translations; final canon freeze must compare with the owner's approved Marathi ovi edition and the printed critical edition.
Final decision: 90 s ceiling; final voice manifests decide the precise edit; do not accelerate Hindi/Marathi to fit English timing. Next approval = (1) read the full trilingual story without images and check relationships are understandable; (2) approve all character master references, especially Yoganidra's four-arm anatomy and the two unspecified hands; (3) approve shot compositions and continuity before generating remaining keyframes. DO NOT start rendering until those three gates are cleared.


========== FILE: inputs/bible/REEL3_ENVIRONMENT_PLAN_V2_2026-11-14.md ==========
# Reel 3 environment plan v2 (2026-11-14): replaces REEL3_BACKGROUNDS_LIST_2026-11-14.md

## Why v1 failed
- Every plate was the same thing: dark cave/void + violet flames + one palette. It read as a generic dark-fantasy dungeon, not Brahmaloka, Kailash, the Ocean of Milk or Mandara.
- Solo Leveling does NOT use one colour. Its rule (bible 10.1): colour temperature follows the story (cold 3500-4000 K = curse/penance/solitude; warm 5500 K gold = boon/resolution), two opposing forces get separate colour bands, and ~60% dark cool neutrals / 25% midtones / 10-15% emissive accent.
- Solo Leveling environments are SPECIFIC places with huge scale, one clear architectural idea, a few big shapes, vertical framing, floor-level camera, soft-painted depth planes. Not noise and not ten glowing props.

## Look rules for ALL plates (Solo Leveling grammar)
1. Four planes: far BG soft/hazy (value drop-off, 10-22% fog), midground 2-tone cel, foreground silhouette frame (dark rocks, pillars, branches), one emissive accent.
2. Base desaturated 15-32%; ONE emissive accent colour per plate, 85-100% saturation; shadows cool indigo, never grey; highlights warm gold or cyan.
3. Big simple shapes, bold ink contour on structures, hard 2-tone shading, no stone/foliage noise in the central 40% (that is where the character will be composited).
4. Low camera, 15-28 degree upward pitch where a deity or sacred mountain appears; huge scale vs a tiny human.
5. Black floor 3-6 IRE tinted indigo, never pure black. Vignette. No characters, no text.
6. Each plate gets an empty, readable CENTRAL ZONE for the character.

## The places (what each one really is) and their colour logic
| ID | Place | Shots | Story temperature | Accent |
|---|---|---|---|---|
| E0 | Kamadeva's pleasure garden at golden hour (recap) | 1 | WARM 5500 K gold (love, reunion) | rose-pink + gold |
| E1 | Shiva on Kailash: bare snow summit at night | 2, 4, 15, 16 | COLD 3500 K (solitude), total stillness | cyan-white moon, one crescent |
| E2 | Brahmaloka: Brahma's lotus seat above an ocean of clouds | 3, 4, 5 | gold-on-indigo (creation, thought) | warm gold |
| E3 | Rishi assembly: high sacred grove, yajna fire, kusha mats | 6, 7 | two bands: warm fire vs indigo dusk | fire orange |
| E4 | Northern shore of the Ocean of Milk: milk-white calm sea | 8 (3 time variants) | cold pearl to warm dawn over time | pearl white + dawn gold |
| E5 | Mount Mandara: colossal mountain rising from forest + sea; Brahma's hermit ledge at its foot | 9, 10, 11 (3 variants) | cold night to golden light gathering | gold gathering |
| E6 | Cosmic manifestation stage for Yoganidra | 12, 13, 14, 15, 16 | gold light vs her glossy dark form | gold + one violet-blue |

## Per-plate design briefs (these become the prompts)
**E0 garden (shot 1, warm).** Walled royal pleasure garden at golden hour: blossoming ashoka and mango trees, a lotus pond with a carved stone bench, drifting pink petals, a carved moon-gate arch framing the far distance. Warm gold light from the low sun, soft rose haze, dark indigo foreground foliage as silhouette frame. Empty centre. The warmest plate on purpose: shot 2 hard-cuts from this to E1's cold.
**E1 Kailash (cold, still).** One enormous snow summit under a huge star field, thin crescent moon, long cold cyan rim light on the ridge, windless: flat calm clouds below, NO storm. A single flat black rock ledge in the centre. Vast negative space and absolute stillness. Cyan/indigo only, a trace of warm gold on the highest peak. (v1 had a stormy sky: wrong for a motionless yogi.)
**E2 Brahmaloka.** A floating plateau of white-gold stone above a sea of clouds, huge golden-white lotus seat on a pedestal in the centre-low, tall slender pillars of soft golden light rising into an indigo cosmos with faint Vedic geometric rings far above, one swan-white mist. Gold on deep indigo. Reads as a divine realm, not a cave. Brahma is the only figure that will be added.
**E3 sage assembly.** Hill-top sacred grove at dusk: ancient banyan trunks framing both sides, flat stone platform with kusha-grass mats in a half circle, a central yajna fire pit (agnikunda) with orange flame and rising sparks, thin smoke, hanging leaf garlands, temple-style stone steps. Warm orange fire against cool indigo twilight. Replaces v1's gothic basalt hall with violet braziers.
**E4 Ocean of Milk, north shore (3 variants of ONE layout).** Gently sloping pale sand shore with ancient twisted trees on the left, a still milk-white luminous sea to the horizon with a low rolling mist, a faint distant mountain line. Variant A dusk (blue-pearl), B deep night (moon + cyan shimmer on milk), C dawn (gold on the milk). Same camera and layout so a time-lapse dissolve works for 3,000 years. Water is MILK: opaque pearlescent white, not glassy sea.
**E5 Mount Mandara (3 variants of ONE layout).** Colossal mountain of layered cliffs with dense forest at its base and mist, rising from a calm dark sea, seen from a low hermit ledge in the foreground (empty flat rock for Brahma). Variant A night cold, B deep-time (snow on the ledge, stars wheeling), C golden light gathering around the summit and ledge (shot 11). Mandara must dominate the frame.
**E6 manifestation stage.** Brahma stands on a reflective dark floor (still water over black stone) in a space of colossal vertical columns of gold light, a vast cosmos behind with giant concentric gold mandala rings and a huge dark disc (her kajal-dark form). Low camera, 1:10-1:15 scale. Gold light vs deep indigo vs one violet-blue accent. Kept very clean so Yoganidra + lion silhouette stays unbroken.

## How to generate (changes from v1)
- Prompts name the SPECIFIC place, its time of day, its single accent colour and an empty centre; never a generic style paragraph.
- Always forbid: dungeon, castle, gothic hall, repeated violet flames, storm clouds (except where stated), figures, text.
- Plate sizes: Nano Banana 2.1 x2, 16:9. Pick the better of 2 per plate.
- E4 and E5: lock plate A first, then generate B and C as edits of A that change only time/light (same layout).
- Check each at FULL size with the 4 plane rule and the central-40% rule before accepting; main inspects.
- Budget: E0-E3, E6 = 5 plates x 1-2 submits; E4, E5 = 3 variants each = ~6-8 submits. Cap 14 submits total.
- Shot 1 garden is back in scope (reverses v1).

## Order
E1 (Kailash, easiest to judge) -> E2 -> E6 -> E3 -> E4 -> E5 -> E0.

## ADDENDUM (main, 2026-11-14 late): what the animation level means for the backgrounds
Read from REEL3_PLAN_2026-11-13 + BLENDER_STEP_COST notes + H3 guide references.
- Delivery is 9:16 (1080x1920). The plates made so far are 16:9: they were drawn too wide. Every plate must be redone/recomposed as 9:16 (H3 reference rule: aspect kept).
- Animation level = Flow keyframes (A start, B end = an EDIT of A) -> MiniMax H3 reference-to-video clip with slow camera push, parallax and atmosphere (mist, fire, water shimmer, star drift). It is NOT frame-by-frame animation. So the BACKGROUND carries the scene; characters are placed into it by the keyframe; the environment plate is the LAST reference image of each H3 call.
- Consistency problem: 16 shots hit 7 places from different camera positions. One plate per place is not enough, and a fresh generation per shot will change the place. Fix = a SET PACK per place: one 9:16 MASTER, then every other angle/time is an EDIT of the master (one chip, only the camera or light changes), the same method that already worked for the Ocean and Mandara time variants.
- Each plate keeps animatable layers (mist bands, fire, shimmer, stars) and an empty character zone in the lower-middle third (9:16 leaves headroom above).

### Set packs (angles are edits of the 9:16 master)
| Place | Master | Angles / variants (shots) |
|---|---|---|
| E0 Garden | warm golden hour, Indian arches + jharokha + ashoka (not Chinese moon gate) | S1 medium |
| E1 Kailash | cold summit, empty ledge | wide (S2), close on ledge (S4, S15), low hold (S16) |
| E2 Brahmaloka | lotus seat on cloud sea | close seat, shallow DOF (S3), look-up to cosmic sky (S5) |
| E3 Grove | fire pit + banyan frame | wide assembly (S6), reverse medium for Daksha (S7) |
| E4 Ocean north shore | milk-white sea, gentle waves, NO rune stone | dusk, night, dawn (S8) + one closer shore angle |
| E5 Mandara | mountain dominant | wide (S9), low hermit ledge (S10), gold light (S11) |
| E6 Stage | gold columns + dark disc | low wide (S12), side medium (S13), close blurred (S14), hold (S16) |

### Phases (so credits are not burnt blind)
1. Phase 1: 7 masters at 9:16, each built from the approved 16:9 plate as one chip ("same place, recomposed vertical") + fixes (Ocean waves/no rune stone, garden Indian). About 8-10 submits. Main reviews at full size. STOP for owner.
2. Phase 2: angle/time variants as edits of the approved masters, about 16-20 submits, one agent per Flow project.
3. Later: character placement keyframes (A/B) reuse these as plates; one pilot shot (Yoganidra on lion) before the batch.


========== FILE: inputs/bible/FILES_sheets.txt ==========
SHEET_BRAHMA_BODY_native__final.png
SHEET_BRAHMA_HEAD_EXPR_native__final.png
SHEET_BRAHMA_HEAD_PROPS_native__final.png
SHEET_DAKSHA_BODY_native__final.png
SHEET_DAKSHA_FACE_PROPS_native__final.png
SHEET_MARICHI_BODY_native__final.png
SHEET_MARICHI_FACE_PROPS_native__final.png
SHEET_RATI_BODY_native__final.png
SHEET_RATI_FACE_PROPS_native__final.png
SHEET_SAGES_GROUP_native__final.png
SHEET_SHIVA_BODY_2K__final.png
SHEET_SHIVA_FACE_PROPS_native__final.png
YOGANIDRA_MASTER_FROZEN_v2__final.png (1536x2752, in yoganidra_clean)
KAMADEVA_FROZEN_owner_sheet_2026-11-14.jpg
SHEET_SHIVA_BODY_2K__final.png (Shiva body 2752x1536)


========== FILE: inputs/bible/FILES_env.txt ==========
ENV_E0_GARDEN_9x16_2K__final.png
ENV_E1_KAILASH_9x16_2K__final.png
ENV_E1_KAILASH_CLOSE_LEDGE_9x16_2K__final.png
ENV_E1_KAILASH_LOW_HOLD_9x16_2K__final.png
ENV_E2_BRAHMALOKA_9x16_2K__final.png
ENV_E2_BRAHMALOKA_CLOSE_SEAT_9x16_2K__final.png
ENV_E2_BRAHMALOKA_LOOKUP_9x16_2K__final.png
ENV_E3_GROVE_9x16_2K__final.png
ENV_E3_GROVE_REVERSE_9x16_2K__final.png
ENV_E4_OCEAN_CLOSE_SHORE_9x16_2K__final.png
ENV_E4_OCEAN_DAWN_9x16_2K__final.png
ENV_E4_OCEAN_DUSK_9x16_2K__final.png
ENV_E4_OCEAN_OF_MILK_NIGHT_9x16_2K__final.png
ENV_E5_MANDARA_GOLDEN_9x16_2K__final.png
ENV_E5_MANDARA_LOW_LEDGE_9x16_2K__final.png
ENV_E5_MANDARA_MASTER_FLATTOP_9x16_2K__final.png
ENV_E6_STAGE_9x16_2K__final.png
ENV_E6_STAGE_CLOSE_9x16_2K__final.png
ENV_E6_STAGE_HOLD_9x16_2K__final.png
ENV_E6_STAGE_SIDE_9x16_2K__final.png


========== FILE: inputs/reference_repos/grawwww_ep08_8_camera_moves/README.md ==========
# 8 camera moves, 8 worlds: does a grey Blender plan make an AI video model move the camera the way you ask?

Material for the EP08 cold open of the Grawwww Studio channel.

- Video: https://youtu.be/psEtMEct_SA

## What the video tested

Eight classic camera moves (push-in, tilt, orbit, pull-out, truck, pedestal, dolly zoom, crane up), each in its own world. For every move we made the same shot twice with MiniMax H3, same still, same seed:

1. **With previs**: a grey Blender plan of the move is given to the model as the camera reference.
2. **Words only**: the same prompt, no video reference.

Then we measured, with optical flow, how closely the camera path of each take follows the planned path.

## Result

- **5 of 8** moves followed the plan with the previs (push-in, tilt, orbit, pull-out, crane up).
- **4 of 8** followed it with words only (push-in, tilt, pull-out, crane up).
- Truck and pedestal: neither take followed. Dolly zoom: neither passed its own rule.
- H3 usually moves more than planned: median WHOLE CAMERA PATH amplitude 1.41x the plan.

The criteria were written before any number was computed (see `_criteria` in `metrics/h3_metrics_night.json`). Full table: [`metrics/metrics_table.md`](metrics/metrics_table.md) and `.csv`.

## Layout

| Folder | What |
|---|---|
| `moves/NN-<move>/` | per move: previs recipe (`previs_params.json`), H3 prompt with previs, words-only prompt, seed, short README |
| `previs-tools/` | `pv_render.py` (Blender script that builds the grey plan from a params file), `run_previs.sh` (renders it), `layered_dollyzoom.py` (the dolly-zoom layered fallback) |
| `metrics/` | the measurement scripts and the results |
| `SHOTLIST.md` | the eight shots: move, world and what happens. |
| `diy-previs/` | a one-file Blender script that makes any of the 8 moves from a plain prompt, for you to try |

## Reproduce

1. **Grey plan.** Install Blender 4.5. Put one `previs_params.json` as `params.json` in a folder and run `blender -b --factory-startup --python previs-tools/pv_render.py` from that folder. It writes numbered PNG frames into `out/`; `previs-tools/run_previs.sh` shows how we ran it (in a container) and encoded the MP4 with ffmpeg. The moves are camera keyframes in the params (distance, angle, height, lens, target).
2. **Depth (Wan stage only, not part of the measurement).** Depth Anything V2 and Wan 2.2 Fun were used for the final edit; their workflows are not in this repo.
3. **H3.** Give MiniMax H3 your first frame as `<Picture 1>` and the grey plan as `<Video 1>`, paste `prompt_with_previs.txt`; for the control paste `prompt_words_only.txt` with no video. Seed in `seed.txt`, 1152x648, 124 frames, 24 fps. The H3 workflow graph is not included; any H3 runner that takes a first frame, a reference video and a seed will do.
4. **Measure.** Lay the files out as `previs/wN/beauty_24fps.mp4` (the grey plans) and `h3/night/wNp.mp4` / `wNw.mp4` (previs and words-only takes), then `python3 metrics/measure_h3_tests.py --night` (needs OpenCV and NumPy) and `python3 metrics/summarize_night.py`. Raw H3 takes are not in this repo.

## Tools

Blender 4.5, MiniMax H3, Depth Anything V2, Wan 2.2 Fun, one RTX 4090.

## Not here

The grey-plan videos (render them from `previs_params.json`), the H3 workflow graph, model weights, the raw H3 and Wan videos, stills, logos and any third-party reference footage.

## Licence

MIT for our code, prompts and numbers (see `LICENSE`; `NOTICE.md` says what that covers and what is not here). Not affiliated with MiniMax, Blender or the Wan team. No model weights are included.


========== FILE: inputs/reference_repos/grawwww_ep08_8_camera_moves/SHOTLIST.md ==========
# Shot list: eight camera moves, eight worlds

All characters are AI-generated and fictional. One take per move and per arm, MiniMax H3 (int8 build), same still, same seed (777001 for the production takes), 1152x648 final, 24 fps, 124 frames per H3 take.

| Shot | Move and world | What happens |
|---|---|---|
| w1 | push-in · samurai in night rain | Push-in: a samurai kneels in night rain before a temple gate; the camera pushes in to his hat brim as he lifts his head and his eyes appear. |
| w2 | tilt · jungle colossus | Tilt: from an explorer at the foot of mossy jungle steps, the camera tilts up to reveal a colossal carved stone face above the canopy. |
| w3 | orbit · car under neon rain | Orbit: a gloss black 1970s coupe in a wet neon alley; the camera arcs ~30 deg along its flank, reflections sliding over the bodywork. |
| w4 | pull-out · cabin in a blizzard | Pull-out: a log cabin with one warm window in a blizzard at the end of blue hour; the camera pulls back until it is a small point in the valley. |
| w5 | truck · steam train in the highlands | Truck: a plain black steam train crosses a stone viaduct right to left, side-on; the camera trucks with it, a pine passing in front. |
| w6 | pedestal · rocket on the pad | Pedestal: a plain white rocket at rest on the pad at night; the camera rises straight up past the tower floors and hull bands. |
| w7 | dolly zoom · climber on a cliff | Dolly zoom: a climber on a granite ledge; she stays the same size while the spires behind her swell (vertigo). |
| w8 | crane-up · desert caravan | Crane-up: low on a dune at golden hour; the camera rises as the dune sea opens around a six-camel caravan. |

The grey plan for each move is in `moves/NN-<move>/previs_params.json`; render it with `previs-tools/pv_render.py` in Blender 4.5.


========== FILE: inputs/reference_repos/grawwww_ep08_8_camera_moves/diy-previs/prompt.md ==========
Write a Blender Python script: a grey floor, a capsule standing in the middle, a camera that does a slow push-in from 6 m to 2 m in 5 seconds at 24 fps, 1280x720, render to an MP4 with the Workbench engine.

Follow-up (second message, same chat):

Make it so one variable at the top picks the camera move: push-in, pull-out, orbit, pedestal, tilt, truck, crane or dolly zoom. Keep each move to a few lines.


========== FILE: inputs/reference_repos/grawwww_ep08_8_camera_moves/moves/01-push-in/prompt_with_previs.txt ==========
subject_definitions:
<Subject 1> is the lone samurai in <Picture 1>: a weathered man of about forty with short dark stubble, a wide woven straw hat, a faded indigo hakama and a dark kimono soaked through, a katana in a black scabbard across his knees under both hands; he keeps this face, hat and clothes the whole time.
<Picture 1> is the first frame of [Shot 1].
<Video 1> is the source video for the camera path, the timing and the framing only; its grey shapes are placeholders for the real things in <Picture 1>; the kneeling block with the flat disc is <Subject 1> and his hat.

summary:
[keyframe completion + reference generation] A 5-second samurai film shot: a slow push-in on <Subject 1> kneeling in night rain before a temple gate, following <Video 1>.

retention_analysis:
<Subject 1>: fully_preserved - shape, colours and details as in <Picture 1>.
<Picture 1>: fully_preserved - the opening frame.
<Video 1>: fully_preserved - the camera path, the timing and the framing.

detailed_description:
Live-action, real-life speed, a real 35 mm film photograph look with fine grain and natural texture; one fixed light from <Picture 1> the whole time and the light does not change.
[Shot 1] From <Picture 1>: night, heavy rain. <Subject 1> kneels on dark wet stone flagstones in front of a closed wooden temple gate, left of centre, head bowed so the brim of his straw hat hides his eyes. One paper lantern hangs high behind him and backlights the falling rain into thousands of bright silver streaks against blue-black darkness; a warm amber rim of light runs along his hat and shoulders, cold blue fill from the left. The wet stone has a dull sheen and the rain falls straight down into the dark.
From the first frame to 5 seconds the camera pushes in slowly and steadily towards <Subject 1>, from a medium shot of the kneeling man to his chest and hat, the brim filling the upper part of the frame. At 1.5 seconds he slowly lifts his head a little, and under the brim his eyes appear and look straight ahead, calm and hard. He holds that look to the end. The push is continuous and eased. It happens once and does not repeat.
Rain keeps falling the whole time and drips in thin streams from the brim of his hat; his hands rest still on the scabbard; mist drifts in the gate's timbers. Deep shadows, low-key night photography, the face lit only by the lantern's rim and the soft blue fill.

overall_soundscape:
Heavy rain on stone and on the straw hat, water dripping from the gate's eaves, a distant roll of thunder.

non_diegetic_music:
N/A


========== FILE: inputs/reference_repos/grawwww_ep08_8_camera_moves/moves/01-push-in/prompt_words_only.txt ==========
subject_definitions:
<Subject 1> is the lone samurai in <Picture 1>: a weathered man of about forty with short dark stubble, a wide woven straw hat, a faded indigo hakama and a dark kimono soaked through, a katana in a black scabbard across his knees under both hands; he keeps this face, hat and clothes the whole time.
<Picture 1> is the first frame of [Shot 1].

summary:
[keyframe completion] A 5-second samurai film shot: a slow push-in on <Subject 1> kneeling in night rain before a temple gate.

retention_analysis:
<Subject 1>: fully_preserved - shape, colours and details as in <Picture 1>.
<Picture 1>: fully_preserved - the opening frame.

detailed_description:
Live-action, real-life speed, a real 35 mm film photograph look with fine grain and natural texture; one fixed light from <Picture 1> the whole time and the light does not change.
[Shot 1] From <Picture 1>: night, heavy rain. <Subject 1> kneels on dark wet stone flagstones in front of a closed wooden temple gate, left of centre, head bowed so the brim of his straw hat hides his eyes. One paper lantern hangs high behind him and backlights the falling rain into thousands of bright silver streaks against blue-black darkness; a warm amber rim of light runs along his hat and shoulders, cold blue fill from the left. The wet stone has a dull sheen and the rain falls straight down into the dark.
From the first frame to 5 seconds the camera pushes in slowly and steadily towards <Subject 1>, from a medium shot of the kneeling man to his chest and hat, the brim filling the upper part of the frame. At 1.5 seconds he slowly lifts his head a little, and under the brim his eyes appear and look straight ahead, calm and hard. He holds that look to the end. The push is continuous and eased. It happens once and does not repeat.
Rain keeps falling the whole time and drips in thin streams from the brim of his hat; his hands rest still on the scabbard; mist drifts in the gate's timbers. Deep shadows, low-key night photography, the face lit only by the lantern's rim and the soft blue fill.

overall_soundscape:
Heavy rain on stone and on the straw hat, water dripping from the gate's eaves, a distant roll of thunder.

non_diegetic_music:
N/A


========== FILE: inputs/reference_repos/grawwww_ep08_8_camera_moves/moves/01-push-in/previs_params.json ==========
{
 "frames": 124,
 "fps": 24,
 "w": 1280,
 "h": 720,
 "samples": 8,
 "look": "clay",
 "time_offset": -0.25,
 "set": "stage",
 "set_params": {
  "world": {
   "rgb": [
    0.16,
    0.18,
    0.24
   ],
   "strength": 1.0
  },
  "sun": {
   "rot": [
    55,
    0,
    160
   ],
   "energy": 2.2
  },
  "ground": {
   "size": 60,
   "z": 0,
   "shade": 0.32
  },
  "blocks": [
   {
    "shape": "cyl",
    "x": 0,
    "y": -0.02,
    "z0": 1.16,
    "r": 0.5,
    "h": 0.07,
    "shade": 0.95
   },
   {
    "x": 0.35,
    "y": -0.3,
    "z0": 0.38,
    "w": 0.95,
    "d": 0.05,
    "h": 0.05,
    "shade": 0.12
   },
   {
    "x": -2.6,
    "y": 4.0,
    "z0": 0,
    "w": 0.6,
    "d": 0.6,
    "h": 6.5,
    "shade": 0.18
   },
   {
    "x": 2.6,
    "y": 4.0,
    "z0": 0,
    "w": 0.6,
    "d": 0.6,
    "h": 6.5,
    "shade": 0.18
   },
   {
    "x": 0,
    "y": 4.0,
    "z0": 6.2,
    "w": 7.0,
    "d": 0.8,
    "h": 0.5,
    "shade": 0.2
   },
   {
    "x": -1.15,
    "y": 4.2,
    "z0": 0,
    "w": 2.2,
    "d": 0.15,
    "h": 5.0,
    "shade": 0.12
   },
   {
    "x": 1.15,
    "y": 4.2,
    "z0": 0,
    "w": 2.2,
    "d": 0.15,
    "h": 5.0,
    "shade": 0.12
   },
   {
    "shape": "cyl",
    "x": 0.9,
    "y": 3.0,
    "z0": 4.2,
    "r": 0.25,
    "h": 0.45,
    "shade": 0.95
   },
   {
    "x": -6,
    "y": 2,
    "z0": 0,
    "w": 3,
    "d": 10,
    "h": 4,
    "shade": 0.35
   },
   {
    "x": 6,
    "y": 2,
    "z0": 0,
    "w": 3,
    "d": 10,
    "h": 4,
    "shade": 0.36
   },
   {
    "x": -4.5,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -4.5,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -4.5,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -4.5,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -4.5,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -4.5,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -4.5,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -4.5,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -4.5,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -4.5,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -3.6,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -3.6,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -3.6,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -3.6,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -3.6,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -3.6,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -3.6,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -3.6,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -3.6,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -3.6,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -2.7,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -2.7,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -2.7,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -2.7,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -2.7,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -2.7,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -2.7,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -2.7,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -2.7,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -2.7,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -1.8,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -1.8,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -1.8,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -1.8,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -1.8,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -1.8,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -1.8,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -1.8,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -1.8,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -1.8,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -0.9,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -0.9,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -0.9,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -0.9,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -0.9,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -0.9,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -0.9,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -0.9,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": -0.9,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": -0.9,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.0,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.0,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.0,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.0,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.0,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.0,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.0,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.0,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.0,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.0,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.9,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.9,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.9,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.9,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.9,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.9,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.9,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.9,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 0.9,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 0.9,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 1.8,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 1.8,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 1.8,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 1.8,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 1.8,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 1.8,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 1.8,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 1.8,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 1.8,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 1.8,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 2.7,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 2.7,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 2.7,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 2.7,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 2.7,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 2.7,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 2.7,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 2.7,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 2.7,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 2.7,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 3.6,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 3.6,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 3.6,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 3.6,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 3.6,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 3.6,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 3.6,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 3.6,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 3.6,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 3.6,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 4.5,
    "y": -5.9,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 4.5,
    "y": -5.0,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 4.5,
    "y": -4.1,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 4.5,
    "y": -3.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 4.5,
    "y": -2.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 4.5,
    "y": -1.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 4.5,
    "y": -0.5,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 4.5,
    "y": 0.4,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   },
   {
    "x": 4.5,
    "y": 1.3,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.3
   },
   {
    "x": 4.5,
    "y": 2.2,
    "z0": 0,
    "w": 0.86,
    "d": 0.86,
    "h": 0.02,
    "shade": 0.42
   }
  ]
 },
 "subjects": [
  {
   "subject": "rig",
   "role": "prop",
   "subject_params": {
    "id": "hero_s1",
    "parts": [
     {
      "id": "root",
      "loc": [
       0,
       0,
       0
      ],
      "shape": "empty"
     },
     {
      "depth": 0.55,
      "id": "p0",
      "item": "hero",
      "loc": [
       0,
       0,
       0.275
      ],
      "parent": "root",
      "r": 0.42,
      "shade": 0.7,
      "shape": "cyl"
     },
     {
      "id": "p1",
      "item": "hero",
      "loc": [
       0,
       0,
       0.76
      ],
      "parent": "root",
      "shade": 0.72,
      "shape": "box",
      "size": [
       0.62,
       0.32,
       0.42
      ]
     },
     {
      "depth": 0.22,
      "id": "p2",
      "item": "hero",
      "loc": [
       0,
       -0.02,
       1.08
      ],
      "parent": "root",
      "r": 0.13,
      "shade": 0.85,
      "shape": "cyl"
     }
    ]
   }
  }
 ],
 "props": [],
 "camera": {
  "keys": [
   {
    "d": 3.5,
    "a_deg": -8.0,
    "z": 1.1,
    "lens": 88.88888888888889,
    "tx": 0.0,
    "tz": 0.6,
    "tr": 0.33,
    "t": -0.25
   },
   {
    "d": 2.1,
    "a_deg": -8.0,
    "z": 1.12,
    "lens": 88.88888888888889,
    "tx": 0.0,
    "tz": 0.98,
    "tr": 0.1,
    "t": 4.875
   }
  ],
  "interp": "cubic",
  "clip_start": 0.05,
  "dof": {
   "focus": 3.5509012940378955,
   "fstop": 2.8,
   "follow": true
  }
 },
 "depth": {
  "near": 0.5,
  "far": 1500.0
 },
 "set_offset": {
  "x": 0.0,
  "y": 0.0,
  "z": 0.0
 }
}

========== FILE: inputs/LINKS_ALL.md ==========
# ALL LINKS found in our Blender / H3 research (collected 2026-11-15)
**Most important for Blender generation prompts:** https://github.com/grawwww-studio/ep08-8-camera-moves (prompts, Blender previs script, shot list, metrics; MIT; copy in inputs/reference_repos/) and its video https://youtu.be/psEtMEct_SA ; DIY prompt for an AI assistant: inputs/reference_repos/grawwww_ep08_8_camera_moves/diy-previs/prompt.md ; Blender MCP: https://github.com/ahujasid/blender-mcp ; the Kdj9 video used a Codex skill that builds the wire boxes (no repo link in its description); Mickmumpitz free ref-video workflow (Patreon, needs login): https://www.patreon.com/Mickmumpitz/posts/166463119


## GitHub (22)
- https://gist.github.com/safa-dayo/057bcf801828e149f0d9077b63b7aa6b
- https://github.com/KwaiVGI/ReCamMaster
- https://github.com/Larryvrh/ComfyUI-MiniMax-H3-Turbo
- https://github.com/MiniMax-AI/MiniMax-H3
- https://github.com/ahujasid/blender-mcp
- https://github.com/alibaba-damo-academy/Uni3C
- https://github.com/amao2001/ganloss-latent-space/tree/main/workflow/2026-09-02%20minmax%2Bsam3dbody%2Bblender
- https://github.com/bilibili/Index-anisora
- https://github.com/deepbeepmeep/Wan2GP
- https://github.com/deepbeepmeep/Wan2GP/blob/main/models/minimax_h3/minimax_h3_handler.py
- https://github.com/deepbeepmeep/Wan2GP/tree/bd1ff59
- https://github.com/deepbeepmeep/WanGP
- https://github.com/deepbeepmeep/WanGP/blob/main/README.md
- https://github.com/deepbeepmeep/WanGP/blob/main/docs/CHANGELOG.md
- https://github.com/deepbeepmeep/WanGP/commits/main
- https://github.com/djeada/blender-mcp-server
- https://github.com/grawwww-studio
- https://github.com/grawwww-studio/ep08-8-camera-moves
- https://github.com/satviksangamkar11/Anime-Studio
- https://github.com/yolain/ComfyUI-Easy-Media
- https://www.github.com/AIGODLIKE/ComfyUI-BlenderAI-node
- https://www.github.com/PLAN8VR/Depth_Map

## YouTube (13)
- https://www.youtube.com/watch?v=2UD9pUR5kdk
- https://www.youtube.com/watch?v=Kdj9EDKz8ic
- https://www.youtube.com/watch?v=NCdxWhHC3ok
- https://www.youtube.com/watch?v=OUuYKiX1mLQ
- https://www.youtube.com/watch?v=Q2oVBVQNQ_U
- https://www.youtube.com/watch?v=YXDc3E_bq3E
- https://www.youtube.com/watch?v=_x2NaJnl1_Q
- https://www.youtube.com/watch?v=d_wEd-fZcdg
- https://www.youtube.com/watch?v=iRG44lC6yeo
- https://www.youtube.com/watch?v=psEtMEct_SA
- https://www.youtube.com/watch?v=trigmv53ZuI
- https://youtu.be/Kdj9EDKz8ic
- https://youtu.be/psEtMEct_SA

## Hugging Face (10)
- https://huggingface.co/Abiray/MiniMax-H3-Pruned-GGUF
- https://huggingface.co/Comfy-Org/MiniMax-H3
- https://huggingface.co/MiniMaxAI/MiniMax-H3
- https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/LICENSE
- https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control-Camera
- https://huggingface.co/docs/diffusers/api/pipelines/minimax_h3
- https://huggingface.co/javawock7618/comfy-MiniMax-H3-workflows
- https://huggingface.co/pablodawson/MiniMax-H3-360-Orbit-LoRA
- https://huggingface.co/sekkit/Pika-H3-Flex-Turbo-LoRA

## ElevenLabs (7)
- https://elevenlabs.io/blog/v3-audiotags
- https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-can-i-add-pauses
- https://elevenlabs.io/docs/overview/capabilities/dubbing
- https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
- https://elevenlabs.io/docs/overview/models
- https://elevenlabs.io/docs/product/prompting/pauses
- https://www.webfuse.com/blog/what-is-new-in-elevenlabs-v3

## Other (107)
- https://acecloud.ai/blog/minimax-h3-gpu-requirements/
- https://ai-muninn.com/en/blog/blender-blocking-h3-ref2va-rtx5090
- https://ai-muninn.com/en/blog/solh3-two-stage-on-2080ti
- https://ai-muninn.com/zh-TW/blog/minimax-h3-on-modded-2080ti-22gb
- https://alphasignal.ai/news/abiray-shrinks-minimax-h3-singularity-v2-from-34-gb-to-12-5-gb
- https://alphasignal.ai/news/pika-drops-h3-flex-an-open-video-model-generating-audio-1-8x-faster
- https://api.evolink.ai/v1/videos/generations
- https://artlist.io/blog/new-eleven-labs-dubbing/
- https://arxiv.org/html/2405.17933v1
- https://arxiv.org/html/2503.11647v2
- https://arxiv.org/html/2508.10881v1
- https://arxiv.org/pdf/2412.09262
- https://bilto3.gumroad.com/l/minimax-h3-blender-camera
- https://blenderartists.org/t/blender-mcp-pro-100-tool-mcp-server-for-controlling-blender-from-ai-assistants/1633350
- https://blog.fal.ai/from-clay-3d-render-to-a-real-action-short-a-3d-to-ai-pipeline-with-total-control/
- https://bunnystudio.com/blog/?p=11959
- https://civitai.com/models/2222779/anime-style-wan-22-i2v
- https://civitai.com/models/2243780/switch-to-anime-style-wan-22-i2v
- https://civitai.com/models/3032822
- https://comfy.icu/node/JR_H3_HybridLoader
- https://comfy.org/minimax-h3/
- https://comfy.org/minimax/license.md
- https://comfy.org/workflows/46a303cbccf9-46a303cbccf9/
- https://comfyui-wiki.com/en/news/2026-08-12-scope-camera-control-wan2-2
- https://comfyui-wiki.com/en/news/2026-08-26-minimax-h3-pdd-acc-lora
- https://comfyui-wiki.com/en/news/2026-10-20-fasth3-omni
- https://comfyui-wiki.com/en/news/2026-10-22-h3-singularity-v2
- https://comfyui-wiki.com/en/news/2026-10-27-open-h3-regenerate-2k
- https://comfyui-wiki.com/en/news/2026-10-29-pika-h3-flex
- https://comfyui-wiki.com/en/news/2026-11-02-pika-h3-flex-turbo
- https://comfyui-wiki.com/es/news/2026-08-30-comfy-minimax-license
- https://comfyui-wiki.com/news/2026-08-11-minimax-h3-turbo-lightx2v-v1
- https://comfyui-wiki.com/zh/news/2026-09-07-h3-singularity
- https://curiousrefuge.com/blog/how-to-control-ai-videos-with-blender-and-claude
- https://deepdub.ai/glossary/beat
- https://design.minimax.io/
- https://docs.blender.org/manual/en/dev/addons/rigify/introduction.html
- https://docs.comfy.org/tutorials/video/minimax/minimax-h3
- https://docs.comfy.org/tutorials/video/minimax/minimax-h3-fastvideo.md
- https://docs.comfy.org/tutorials/video/pika/pika-h3-flex
- https://dxbuilder.io/minimax-h3/guide
- https://edgestudio.com/?p=2031
- https://enfolding.org/stotra-ornamented-speech/
- https://evolink.ai/blog/hailuo-3-api-guide
- https://evolink.ai/blog/minimax-h3-image-reference-editing-guide
- https://evolink.ai/blog/minimax-h3-max-vs-minimax-h3
- https://evolink.ai/cookbook/blender-to-video
- https://extensions.blender.org/add-ons/add-camera-rigs/
- https://extensions.blender.org/add-ons/mpfb/
- https://files-api.evolink.ai/api/v1/files/upload/stream
- https://fish.audio/app/m/a6515ab253ba42beabad19de09b7f9e0
- https://flick.art/blog/blender-ai-filmmaking
- https://gpuperhour.com/blog/google-colab-alternatives
- https://hailuoai.video/zh-Intl/tools/minimax-h3
- https://help.runwayml.com/hc/en-us/articles/33505227741587-Supported-Languages-in-Generative-Audio
- https://help.runwayml.com/hc/en-us/articles/54046029551379-Creating-with-Minimax-H3
- https://help.scenario.com/articles/9790083883-wan-2-2-the-essentials
- https://invideo.io/faq/using-your-phone-to-capture-camera-motion-vs-blender/
- https://kops.uni-konstanz.de/server/api/core/bitstreams/5096e772-4d17-4722-bd69-697dc28fa02b/content
- https://mccormickml.com/2024/04/23/colab-gpus-features-and-pricing/
- https://mcpservers.org/ru/servers/patrykiti/blender-ai-mcp
- https://medium.com/@hyperai/minimax-h3-image-complete-guide-94f07b67274a
- https://mickmumpitz.ai/posts/comfyui-getting-153738117?l=de-DE
- https://mindstudio.ai/blog/depth-maps-as-storyboards-ai-video-generation
- https://narrationbox.com/blog/scene-break-section-pause-conventions-ai-audiobooks
- https://opentext.ku.edu/amenglishpronunciation/chapter/intonation-and-prosody
- https://picsart.com/blog/?p=266745
- https://pinggy.io/blog/best_video_generation_ai_models/
- https://platform.minimax.io/docs/guides/models-intro
- https://platform.minimax.io/docs/guides/video-generation
- https://projects.blender.org/lab/blender_mcp
- https://pronounce.tv/blog/intonation-english-rising-falling-patterns
- https://pypi.org/project/blendmcp/1.4.0/
- https://runware.ai/minimax-h3
- https://studio.aifilms.ai/blog/latentsync-1-6-musetalk-1-5-open-source-lip-sync-dubbing
- https://superhivemarket.com/products/controlnet-posable-rig
- https://superhivemarket.com/products/humgen3d
- https://superhivemarket.com/products/playrig
- https://sync.so/blog/introducing-ai-dubbing-in-sync
- https://sync.so/blog/what-is-latentsync
- https://tesseract.academy/from-blender-to-ai-video-a-faster-creative-workflow/
- https://toyxyz.gumroad.com/l/ciojz
- https://vanceai.com/video-upscaler/video2x-review/
- https://watch.psychol.ucl.ac.uk/courses/pals0009/week8.php
- https://wavespeed.ai/blog/minimax-h3/pika-h3-flex-explained/
- https://www.besthub.dev/articles/how-to-use-blender-for-ai-video-previsualization-before-seedance-generation-adc9fec7c95c
- https://www.besthub.dev/articles/real-cugan-an-open-source-ai-super-resolution-model-for-anime-video-upscaling-f07cf940bf3d
- https://www.besthub.dev/articles/running-minimax-h3-on-96gb-rtx-pro-6000-via-gemini-pro-bcd6f38f505c
- https://www.blender.org/lab/mcp-server/
- https://www.docfilmacademy.com/blog/narration-style
- https://www.granthaalayahpublication.org/Arts-Journal/ShodhKosh/article/download/6607/7831/46873
- https://www.mage.space/en/models/minimax-h3-image/prompting-guide
- https://www.minimax.io/blog/minimax-h3
- https://www.nvidia.com/en-us/data-center/tesla-t4/
- https://www.outlookindia.com/art-entertainment/the-art-of-dubbing-and-creating-the-magic-of-the-original-in-hindi-cinema-magazine-249020
- https://www.patreon.com/Mickmumpitz/posts/166463119
- https://www.patreon.com/Mickmumpitz/posts/166464561
- https://www.pioneerdrama.com/Newsletter/Articles/Using_Pauses_in_Dialog.asp
- https://www.reddit.com/r/StableDiffusion/comments/1lcxng4/a_trick_for_dramatic_camera_control_in_vace
- https://www.respeecher.com/blog/how-to-make-ai-voice-sound-human
- https://www.runcomfy.com/comfyui-nodes/ComfyUI-MiniMaxH3-Context-Loop
- https://www.runcomfy.com/comfyui-workflows/blender-to-comfyui-ai-renderer-2-0-workflow-cinematic-video-output
- https://www.seedance.tv/blog/minimax-h3-blender-animation-to-realistic-video
- https://www.studiobinder.com/blog/narration-in-documentary/
- https://www.suchavoice.com/?p=16018
- https://www.suchavoice.com/?p=16739
- https://x.com/SD_Tutorial/status/2089389656689570115


========== FILE: inputs/first_gemini_pack/FIRST_PROMPT_FOR_GEMINI.md ==========
# TASK FOR GEMINI: analyse 32 proven AI-animation reels in full detail

You are a senior animation director, editor, sound designer and AI-video prompt engineer. I am building a pipeline that makes vertical (9:16) AI-animated mythology reels (Indian mythology, flat/cel anime look, 24 fps) in Hindi, English and Marathi. The 32 reels in `videos/` are other creators' real, working reels. I want to learn exactly how they were made so my system can do the same. Watch every video completely, with sound. Everything you say must come from what you see and hear: if you cannot tell, write "unknown". Do not invent. Give exact timestamps (seconds, one decimal) for every claim about time.

## What is in this zip
- `videos/<reel id>_360p.mp4`: the 32 reels (downscaled to 360p; audio is intact). The id is the Instagram reel code.
- `data/extracted_reels_master.json`: the post caption (batch 1 reels hold the creator's generation prompt in the caption), the source link, and the first analysis fields.
- `data/video_text_ocr_second_batch_nv.txt`: text printed ON the videos of batch 2 (reels 17-32 show their prompt on screen). It was read by an OCR model from higher-quality copies, so it is better than anything legible in the 360p files. Format: `## reel id`, then `### <second>s` blocks with `[confidence] text` lines. It has typos and repeated fragments from scrolling cards.
- `data/prompts_extracted.json`: our extraction of each creator's prompts (first-frame image prompt, video prompt, headings, time codes, camera/motion/light/style words). Check it against the source text and correct it.
- `data/measured/`: numbers I measured with ffmpeg/opencv/numpy (validated): loudness, tempo guess, hard cuts, motion speed, brightness/palette, letterbox. `MEASURE_SUMMARY.md` is the roll-up. Use them as hints and DISAGREE with them where your own viewing says they are wrong (cut counts, tempo and subject speed are the least reliable).
- `analyses/`: earlier model analyses of each reel (they over-praise and miscount cuts: treat as weak hints only).
- `our_system/CURRENT_SYSTEM.md`: how my pipeline works today and the numbers I want to calibrate.

Batch 1 = reels 1-16 (prompt in the caption). Batch 2 = reels 17-32 (prompt on screen). Some reels legitimately have no hook: do not force one.

## PART A: one record per reel (do all 32, in order; keep each reel under about 700 words but dense)
For each reel give:
1. Identity: subject, world, art style (flat cel / painterly / 3D / mixed), what is generated vs composited/edited afterwards, aspect and any letterbox bars, true duration, apparent fps, likely tool/model if you can tell from artefacts (and why).
2. Shot-by-shot timeline: a table with start s, end s, length, framing (extreme wide ... extreme close), camera move (static, push-in, pull-out, pan, tilt, orbit, handheld shake, whip), what the subject does, what changes in the frame, and the cut/transition type into the next shot (hard cut, match cut, dissolve, whip, morph, none). State the total number of cuts and whether it is one continuous take. If a continuous take is longer than ~10 s say how it could have been made (single generation, chained clips, extended).
3. Motion and animation craft: animation timing (ones/twos/threes), holds, speed ramps, anticipation/follow-through, impact frames, smear, secondary motion (cloth, hair, sparks, snow), camera shake and when, parallax/depth layers, how fast the main subject moves (rough frame-heights per second) and how long any pose change or turn takes in seconds.
4. Look: palette (6 named colours), light direction, rim light, glow/bloom, fog/particles/weather, how colour or brightness changes over time.
5. Characters: design constants, identity drift between shots, how many move at once, entrances/exits, facing direction changes, any lip movement or speech (does the mouth move? is there a voice?).
6. Text and graphics on screen: every caption/title/watermark with time range, language, style, animation.
7. SOUND, in detail (this matters a lot): music genre, instruments, rough tempo, key mood; whether cuts or impacts land on the beat (list at least 5 cut times with the beat relation); every sound effect you can hear with its second (whoosh, impact, rumble, roar, wind...), layering, silence/ma moments, voice-over or dialogue (language, delivery, level against the music), loudness character (quiet/loud, compressed or dynamic), and how the audio changes at the peak. Say which sounds look like they were generated by the video model itself versus added in editing.
8. Structure: hook (or "no hook"), build, peak (exact second), payoff, ending, loop or call-to-action; every retention trick you can name.
9. The creator's prompt versus the result: quote the creator's prompt(s) (corrected from `data/`), then a table `phrase | where it shows up (seconds) | followed exactly / partly / ignored / unverifiable`. Then: what the video shows that the prompt did not ask for, and what the prompt asked for that is missing.
10. Mistakes and artefacts you can see (flicker, drift, melted hands, warped text, physics errors) with seconds.
11. Three things worth stealing, each with the evidence second.

## PART B: across all 32
1. A table of measured facts per reel (length, cuts, avg shot length, camera movement, loudness impression, tempo, speech yes/no, letterbox) and the medians. Reconcile with `data/measured/`: list every disagreement and who is right.
2. Prompt anatomy across creators: how first-frame image prompts and video prompts are written (headings, order, length in words, time codes, stated aspect/duration/fps, vocabulary for camera, motion physics, light, style, negatives). Frequency counts (n of 32).
3. The 15 most important patterns that separate the best reels from the rest, each with evidence reels and seconds. Rank the 32 reels by overall craft and say why (top 5 and bottom 5).
4. Pacing and cutting: how often they cut, how long shots hold, how they build intensity without cutting, whether cuts follow the music or the picture, how continuous long shots are made.
5. Sound design playbook: the typical layering, level relationships (voice vs music vs effects), use of silence, how impacts are sold with sound.
6. Five reusable prompt recipes (a first-frame image prompt skeleton and a time-coded video prompt skeleton with placeholders), each taken from the best examples, with the source reel numbers.
7. Failure modes of AI video you can see across the set and the workaround each creator seems to use.

## PART C: answer my specific questions (answer each in 3-8 sentences with evidence)
Q1. My reel 1 is 72.8 s with 10 shots (a hard cut about every 7 s). The proven reels are mostly 15-30 s with 0-3 cuts. What length and cut structure should reel 2 use, and what do the best reels do instead of cutting?
Q2. My shot length range is 4.5-14.4 s per generated clip. How do the long continuous shots in these reels get made and how do they avoid drift?
Q3. My blocking limits are guesses: walk speed cap 0.5 frame-heights/s, slow 0.25; pose change at least 1.0 s; a 90-degree turn at least 1.0 s and a 180-degree turn at least 2.0 s; at most 3 moving characters. What do these reels actually show (give measured-looking values)?
Q4. I snap cuts to the music beat (+-0.5 frame). Do these reels cut on the beat? If not, what do they sync instead (impacts, accents, bass hits)?
Q5. My video prompts are 25-40 words per clip. The creators' prompts are around 300+ words. What does the extra length contain and does it matter? Which parts of a long prompt visibly change the output?
Q6. Delivery loudness: I chose -14 LUFS integrated, true peak -1 dBTP. Do the soundtracks agree? What is the typical loudness range and how are voice and music balanced?
Q7. Hooks: which reels have a clear hook in the first 2 s, which have none, and does it look like a disadvantage?
Q8. Camera: how much camera movement versus subject movement is there? Which camera moves are most common, and how are they described in prompts?
Q9. Text on screen: how much, where, for how long? Is there any caption convention I should copy (my captions are max 6 words, Devanagari for Hindi/Marathi)?
Q10. What single change to my system would most improve the result, and what are the three cheapest experiments to test your recommendations?

## Output format
Write the answer in Markdown in this order: `# PART A` (32 records), `# PART B`, `# PART C`. Then add ONE JSON block at the end with an array of 32 objects: {reel_id, duration_s, cuts_count, continuous_take (bool), avg_shot_s, camera_moves[], bpm_estimate, cuts_on_beat_share, has_voice, has_hook, peak_second, image_prompt_words, video_prompt_words, time_coded_prompt (bool), top_three_steals[]}. If the answer is too long for one reply, continue in further replies in the same order and say "continued" at the end of each part; do not summarise away detail. Be concrete, numeric and time-coded; no praise, no filler.


========== FILE: 05_COVERAGE_CHECKLIST.csv ==========
﻿deliverable,requirement,file,done
A,"21 H3 prompts, one block each, no blank lines, <=7000 chars",h3_prompts_r3_v2.json + prompts/*.txt,
A,"six sections per prompt (subject_definitions, summary, retention_analysis, detailed_description, overall_soundscape, non_diegetic_music=N/A)",,
A,"every prompt names Video 1, Picture 1, Picture 2 (if used) and states the roles",,
A,"every prompt has ONE camera sentence (direction, speed, height) that says the camera makes the move",,
A,"soundscape starts 'Sound effects only:' + one fixed sound bed per location (<=12 words, reused exactly)",,
A,"positive wording, no speaker id, no language tag, no <d>, no written dialogue, no on-screen text",,
A,characters exact: Brahma 4 faces/crowns/beard/scroll+lotus; Yoganidra 4 arms/sword+blue lotus/third eye/lion; Daksha no crown; Shiva closed eyes,,
A,"prompt-only effects described in words: 003 Shiva memory, 008B time-lapse, 010 seasons, 011 eye glow",,
A,two prompts for the 5 speaking units (closed + audio); audio variant has no written words and no language name,,
A,015A and 015B as two halves of one continuous action; 013 as one unit with two beats,,
A,"longer-render units (001,002,004,005,008B,009,011,012A,012B,015AB) actions fill the full kept length",,
B,21 look-plate Flow prompts built from Blender frame 1 positions,B_look_plate_prompts.md,
B,"reference chips per unit (max 3, one job each) using real file names",FILES_sheets.txt / FILES_env.txt,
B,"pass/fail checklist per plate (4 faces, 4 arms, crowns, third eye, lion, no capsule)",,
C,"per-unit direction table (shot size/lens, camera in words, stillness, emotion, light, hero detail, continuity, risk)",C_per_unit_direction.md,
D,"review of all 21 units_v2 JSON vs timeline (frames, grid, positions, head px, audio window)",D_unit_review.md,
D,explicit per-unit OK/mismatch list with severity and a summary count,,
E,continuity table with all columns,E_continuity_table.csv,
F,"QC rubric 0-2 per aspect, pass rule, fail actions, max 3 takes",F_qc_rubric.md,
G,"Colab run manifest JSON with pilot order and POC order, seeds, settings, audio modes",G_colab_run_manifest.json,
G,prompts/<unit>.txt files match the manifest; video_prompt_type IV-U; audio letters correct,,
H,open questions with recommendations,H_open_questions.md,
ALL,"no lengths changed, no lines changed, no sandbox paths, no keys",,
ALL,self-checks of 04_OUTPUT_SPEC.md run and reported,,
ALL,top-5 pilot risks list at the end,,


========== FILE: inputs/blender/units_v2/ALL_21_UNITS.json (our Blender unit files; REVIEW, do not rewrite) ==========
[{"id": "001", "render_frames": 141, "kept_frames": 136, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -4.0, 1.15], "cam_end": [0.0, -3.8, 1.17], "target_start": [0.0, 0.0, 1.1], "target_end": [0.0, 0.0, 1.12], "lens": 50.0, "lock_frame": null, "standins": [{"name": "Kamadeva", "colour": "#0040FF", "shape": "STAND", "x": 0.45, "y": 0.0, "height": 1.95, "base_z": 0.025}, {"name": "Rati", "colour": "#FF80C0", "shape": "STAND", "x": -0.45, "y": 0.0, "height": 1.85, "base_z": 0.075}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": true, "head_px_est": 109.2, "face_risk": true, "label": "001", "reel_start_s": 0.0, "kept_s": 5.6667, "speaking": false, "audio_window_s": null}, {"id": "002", "render_frames": 124, "kept_frames": 111, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -4.2, 1.65], "cam_end": [0.0, -3.99, 1.55], "target_start": [0.0, 0.0, 0.9], "target_end": [0.0, 0.0, 0.9], "lens": 24.0, "lock_frame": null, "standins": [{"name": "Shiva", "colour": "#00FFFF", "shape": "SEATED", "x": 0.0, "y": 0.0, "height": 1.65, "base_z": 0.175}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 42.2, "face_risk": true, "label": "002", "reel_start_s": 5.66, "kept_s": 4.625, "speaking": false, "audio_window_s": null}, {"id": "003", "render_frames": 141, "kept_frames": 132, "fps": 24, "size": [768, 1344], "cam_start": [-0.18, -3.6, 1.35], "cam_end": [-0.18, -3.42, 1.35], "target_start": [-0.1, 0.0, 1.3], "target_end": [-0.1, 0.0, 1.3], "lens": 85.0, "lock_frame": null, "standins": [{"name": "Brahma", "colour": "#FF8000", "shape": "STAND", "x": 0.0, "y": 0.0, "height": 2.0, "base_z": 0.0}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 211.6, "face_risk": false, "label": "003", "reel_start_s": 10.26, "kept_s": 5.5, "speaking": false, "audio_window_s": null}, {"id": "004", "render_frames": 192, "kept_frames": 188, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -3.8, 1.75], "cam_end": [0.0, -3.61, 1.65], "target_start": [0.0, 0.0, 1.15], "target_end": [0.0, 0.0, 1.15], "lens": 35.0, "lock_frame": null, "standins": [{"name": "Brahma", "colour": "#FF8000", "shape": "STAND", "x": 0.0, "y": 0.0, "height": 2.0, "base_z": 0.0}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 82.5, "face_risk": true, "label": "004", "reel_start_s": 15.76, "kept_s": 7.8333, "speaking": false, "audio_window_s": null}, {"id": "005", "render_frames": 175, "kept_frames": 159, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -4.0, 0.85], "cam_end": [0.0, -3.85, 0.95], "target_start": [0.0, 0.0, 1.35], "target_end": [0.0, 0.0, 2.2], "lens": 24.0, "lock_frame": null, "standins": [{"name": "Brahma", "colour": "#FF8000", "shape": "STAND", "x": 0.0, "y": 0.0, "height": 2.0, "base_z": 0.0}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 53.8, "face_risk": true, "label": "005", "reel_start_s": 23.58, "kept_s": 6.625, "speaking": false, "audio_window_s": null}, {"id": "006A", "render_frames": 107, "kept_frames": 101, "fps": 24, "size": [768, 1344], "cam_start": [-0.12, -4.1, 1.2], "cam_end": [0.04, -4.1, 1.2], "target_start": [-0.05, 0.5, 1.15], "target_end": [0.05, 0.5, 1.15], "lens": 35.0, "lock_frame": null, "standins": [{"name": "Brahma", "colour": "#FF8000", "shape": "SEATED", "x": -0.5, "y": 0.0, "height": 1.65, "base_z": 0.35}, {"name": "Daksha", "colour": "#FFFF00", "shape": "STAND", "x": 0.5, "y": 0.0, "height": 1.95, "base_z": 0.025}], "dais": {"x": -0.5, "y": 0.0, "w": 1.2, "d": 1.2, "h": 0.35}, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": true, "head_px_est": 63.1, "face_risk": true, "label": "006A", "reel_start_s": 30.197, "kept_s": 4.2083, "speaking": false, "audio_window_s": null}, {"id": "006B", "render_frames": 107, "kept_frames": 96, "fps": 24, "size": [768, 1344], "cam_start": [0.08, -3.5, 1.3], "cam_end": [0.08, -3.32, 1.3], "target_start": [0.05, 0.0, 1.28], "target_end": [0.05, 0.0, 1.28], "lens": 85.0, "lock_frame": null, "standins": [{"name": "Brahma", "colour": "#FF8000", "shape": "OTS_BLOB", "x": -0.5, "y": -1.2, "height": 1.95, "base_z": 0.025}, {"name": "Daksha", "colour": "#FFFF00", "shape": "STAND", "x": 0.15, "y": 0.0, "height": 2.0, "base_z": 0.0}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": true, "head_px_est": 212.2, "face_risk": false, "label": "006B", "reel_start_s": 34.377, "kept_s": 4.0, "speaking": false, "audio_window_s": null}, {"id": "007", "render_frames": 107, "kept_frames": 101, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -3.9, 1.0], "cam_end": [0.0, -3.7, 1.05], "target_start": [0.0, 0.0, 1.2], "target_end": [0.0, 0.0, 1.2], "lens": 50.0, "lock_frame": null, "standins": [{"name": "Daksha", "colour": "#FFFF00", "shape": "STAND", "x": 0.0, "y": 0.0, "height": 1.95, "base_z": 0.025}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 112.0, "face_risk": true, "label": "007", "reel_start_s": 38.377, "kept_s": 4.2083, "speaking": false, "audio_window_s": null}, {"id": "008A", "render_frames": 107, "kept_frames": 101, "fps": 24, "size": [768, 1344], "cam_start": [0.15, -4.2, 1.4], "cam_end": [0.15, -3.99, 1.35], "target_start": [0.1, 0.0, 0.85], "target_end": [0.1, 0.0, 0.85], "lens": 24.0, "lock_frame": null, "standins": [{"name": "Daksha", "colour": "#FFFF00", "shape": "SEATED", "x": 0.0, "y": 0.0, "height": 1.5, "base_z": 0.25}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 38.4, "face_risk": true, "label": "008A", "reel_start_s": 42.577, "kept_s": 4.2083, "speaking": false, "audio_window_s": null}, {"id": "008B", "render_frames": 124, "kept_frames": 109, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -3.4, 1.05], "cam_end": [0.0, -3.26, 1.05], "target_start": [0.0, 0.0, 1.0], "target_end": [0.0, 0.0, 1.0], "lens": 85.0, "lock_frame": null, "standins": [{"name": "Daksha", "colour": "#FFFF00", "shape": "SEATED", "x": 0.0, "y": 0.0, "height": 1.5, "base_z": 0.25}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 168.0, "face_risk": false, "label": "008B", "reel_start_s": 46.766, "kept_s": 4.5417, "speaking": false, "audio_window_s": null}, {"id": "009", "render_frames": 124, "kept_frames": 113, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -4.2, 0.9], "cam_end": [0.0, -4.05, 1.05], "target_start": [0.0, 0.0, 1.35], "target_end": [0.0, 0.0, 1.45], "lens": 24.0, "lock_frame": null, "standins": [{"name": "Brahma", "colour": "#FF8000", "shape": "STAND", "x": 0.0, "y": 0.0, "height": 2.0, "base_z": 0.0}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 51.2, "face_risk": true, "label": "009", "reel_start_s": 51.306, "kept_s": 4.7083, "speaking": false, "audio_window_s": null}, {"id": "010", "render_frames": 141, "kept_frames": 132, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -3.9, 1.1], "cam_end": [0.0, -3.66, 1.12], "target_start": [0.0, 0.0, 1.05], "target_end": [0.0, 0.0, 1.08], "lens": 50.0, "lock_frame": null, "standins": [{"name": "Brahma", "colour": "#FF8000", "shape": "SEATED", "x": 0.0, "y": 0.0, "height": 1.65, "base_z": 0.175}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 94.8, "face_risk": true, "label": "010", "reel_start_s": 55.986, "kept_s": 5.5, "speaking": false, "audio_window_s": null}, {"id": "011", "render_frames": 124, "kept_frames": 108, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -3.3, 1.25], "cam_end": [0.0, -3.17, 1.25], "target_start": [0.0, 0.0, 1.2], "target_end": [0.0, 0.0, 1.2], "lens": 85.0, "lock_frame": 84, "standins": [{"name": "Brahma", "colour": "#FF8000", "shape": "SEATED", "x": 0.0, "y": 0.0, "height": 1.65, "base_z": 0.175}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 190.4, "face_risk": false, "label": "011", "reel_start_s": 61.486, "kept_s": 4.5, "speaking": true, "audio_window_s": {"en": [[0.1996, 2.5681]], "hi": [[0.1996, 2.1037]]}}, {"id": "012A", "render_frames": 158, "kept_frames": 154, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -4.3, 0.85], "cam_end": [0.0, -4.08, 0.95], "target_start": [0.0, 0.0, 1.25], "target_end": [0.0, 0.0, 1.3], "lens": 24.0, "lock_frame": null, "standins": [{"name": "Yoganidra", "colour": "#FF00FF", "shape": "GODDESS_LION", "x": 0.0, "y": 0.0, "height": 2.35, "base_z": -0.175}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 58.8, "face_risk": true, "label": "012A", "reel_start_s": 65.986, "kept_s": 6.4167, "speaking": false, "audio_window_s": null}, {"id": "012B", "render_frames": 141, "kept_frames": 126, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -3.7, 1.25], "cam_end": [0.0, -3.55, 1.25], "target_start": [0.0, 0.0, 1.3], "target_end": [0.0, 0.0, 1.3], "lens": 50.0, "lock_frame": null, "standins": [{"name": "Yoganidra", "colour": "#FF00FF", "shape": "GODDESS_LION", "x": 0.0, "y": 0.0, "height": 2.35, "base_z": -0.175}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 142.3, "face_risk": true, "label": "012B", "reel_start_s": 72.381, "kept_s": 5.25, "speaking": false, "audio_window_s": null}, {"id": "013", "render_frames": 141, "kept_frames": 135, "fps": 24, "size": [768, 1344], "cam_start": [0.1, -4.0, 1.55], "cam_end": [0.15, -3.8, 1.48], "target_start": [0.05, 0.5, 1.15], "target_end": [0.15, 0.2, 1.1], "lens": 35.0, "lock_frame": null, "standins": [{"name": "Yoganidra", "colour": "#FF00FF", "shape": "GODDESS_LION", "x": -0.4, "y": 0.8, "height": 1.95, "base_z": 0.025}, {"name": "Brahma", "colour": "#FF8000", "shape": "BOW", "x": 0.5, "y": -0.3, "height": 1.95, "base_z": 0.025}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": true, "head_px_est": 76.4, "face_risk": true, "label": "013", "reel_start_s": 77.601, "kept_s": 5.625, "speaking": true, "audio_window_s": {"en": [[0.1999, 2.7085], [3.0085, 5.1448]], "hi": [[0.1995, 2.6795], [2.9795, 5.3015]]}}, {"id": "014", "render_frames": 141, "kept_frames": 132, "fps": 24, "size": [768, 1344], "cam_start": [0.04, -3.25, 1.48], "cam_end": [0.04, -3.09, 1.48], "target_start": [0.0, 0.0, 1.55], "target_end": [0.0, 0.0, 1.55], "lens": 85.0, "lock_frame": null, "standins": [{"name": "Yoganidra", "colour": "#FF00FF", "shape": "GODDESS_LION", "x": 0.0, "y": 0.0, "height": 2.35, "base_z": -0.175}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 275.3, "face_risk": false, "label": "014", "reel_start_s": 83.203, "kept_s": 5.5, "speaking": true, "audio_window_s": {"en": [[0.3999, 4.6259]], "hi": [[0.3995, 3.6968]]}}, {"id": "015A", "render_frames": 107, "kept_frames": 84, "fps": 24, "size": [768, 1344], "cam_start": [-0.06, -3.35, 1.45], "cam_end": [-0.06, -3.21, 1.45], "target_start": [0.0, 0.0, 1.3], "target_end": [0.0, 0.0, 1.3], "lens": 85.0, "lock_frame": null, "standins": [{"name": "Brahma", "colour": "#FF8000", "shape": "BOW", "x": 0.0, "y": 0.0, "height": 1.95, "base_z": 0.025}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 221.7, "face_risk": false, "label": "015AB", "reel_start_s": 88.703, "kept_s": 3.5, "speaking": true, "audio_window_s": {"en": [[0.1999, 2.7505]], "hi": [[0.1995, 2.9752]]}}, {"id": "015B", "render_frames": 107, "kept_frames": 72, "fps": 24, "size": [768, 1344], "cam_start": [0.06, -3.05, 1.52], "cam_end": [0.06, -2.93, 1.52], "target_start": [0.02, 0.0, 1.58], "target_end": [0.02, 0.0, 1.58], "lens": 85.0, "lock_frame": null, "standins": [{"name": "Yoganidra", "colour": "#FF00FF", "shape": "GODDESS_LION", "x": 0.0, "y": 0.0, "height": 2.35, "base_z": -0.175}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 293.4, "face_risk": false, "label": "015AB", "reel_start_s": 92.203, "kept_s": 3.0, "speaking": true, "audio_window_s": {"en": [[-0.6495, 2.2727]], "hi": [[-0.4248, 1.9472]]}}, {"id": "016A", "render_frames": 124, "kept_frames": 120, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -3.95, 1.1], "cam_end": [0.0, -3.71, 1.15], "target_start": [0.0, 0.0, 1.25], "target_end": [0.0, 0.0, 1.28], "lens": 35.0, "lock_frame": null, "standins": [{"name": "Yoganidra", "colour": "#FF00FF", "shape": "GODDESS_LION", "x": 0.0, "y": 0.0, "height": 2.6, "base_z": 0.2}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 103.2, "face_risk": true, "label": "016A", "reel_start_s": 95.203, "kept_s": 5.0, "speaking": true, "audio_window_s": {"en": [[0.2999, 3.8758]], "hi": [[0.2995, 3.3181]]}}, {"id": "016B", "render_frames": 107, "kept_frames": 84, "fps": 24, "size": [768, 1344], "cam_start": [0.0, -2.85, 1.38], "cam_end": [0.0, -2.76, 1.38], "target_start": [0.0, 0.0, 1.38], "target_end": [0.0, 0.0, 1.38], "lens": 135.0, "lock_frame": 48, "standins": [{"name": "Shiva", "colour": "#00FFFF", "shape": "SEATED", "x": 0.0, "y": 0.0, "height": 1.65, "base_z": 0.175}], "dais": null, "prompt_note": "Video 1 defines camera, layout and staging only; coloured capsules, boxes, grid and floor lines must never appear; the characters' own movement is described in the text.", "newly_staged": false, "head_px_est": 350.1, "face_risk": false, "label": "016B", "reel_start_s": 100.203, "kept_s": 3.5, "speaking": false, "audio_window_s": null}]

========== FILE: inputs/old_pack/h3_prompts_r3_v1.json (first pack prompts, fix their problems) ==========
{"version": "r3_v4.4.2", "repository_target": "stories/kalika_puran_bhag1/pack_reel3_v442/h3_prompts_r3_v1.json", "mode": "Pure-SFX MiniMax-H3 (zero <d> speech tags; non_diegetic_music: N/A)", "poc_units": ["001", "006B", "008B", "011", "016A"], "units": [{"unit_id": "001", "shot_id": "SHOT 001", "poc_unit": true, "gen_mode": "I2VA", "gen_frames": 124, "local_frames": [0, 120], "global_frames": [0, 120], "global_time_s": [0.0, 5.0], "speech_window_s": [0.4, 4.4], "speech_local_frames": [10, 106], "bound_assets": {"environment": "ENV_E0_GARDEN", "midground": ["ENV_E1_CLOSE_LEDGE"], "characters": ["CHAR_KAMADEVA_FRONT", "CHAR_RATI_3Q_FRONT"], "faces": ["FACE_RATI_JOYFUL"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a medium two-shot begins from <Picture 1> inside a warm sunset palace garden with stone arches and flowering trees (ENV_E0_GARDEN). On the right stands a muscular golden-amber-skinned young god with a jagged dark-iron spiked crown, bare chest with a dark floral garland, and navy dhoti holding a vine-and-flower bow in his left hand (CHAR_KAMADEVA_FRONT); on the left stands his bride, a bronze-skinned young goddess with a high black hair bun, gold maang-tikka, two gold hairpins on the right, and an ochre-gold silk sari (CHAR_RATI_3Q_FRONT) with a warm joyful expression (FACE_RATI_JOYFUL), holding his hand at center frame while a pink flower petal floats in the close foreground. Their mouths remain completely closed throughout the shot. The camera pushes in with small amplitude at slow speed as translucent blue frost snaps across the floating foreground petal at 0.80 seconds with a crisp crystalline ice crackle, revealing an icy mountain reflection (ENV_E1_CLOSE_LEDGE) on the petal's surface, and a sudden chill wind sweeps from right to left at 3.50 seconds, rustling their silk garments and scattering fine frost crystals across the lens.", "overall_soundscape": "A soft silk rustle opens the sunset garden scene, followed by a sharp crystalline frost crackle on the foreground petal at 0.80 seconds and a rising cold mountain wind gust in the final second.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a medium two-shot begins from <Picture 1> inside a warm sunset palace garden with stone arches and flowering trees (ENV_E0_GARDEN). On the right stands a muscular golden-amber-skinned young god with a jagged dark-iron spiked crown, bare chest with a dark floral garland, and navy dhoti holding a vine-and-flower bow in his left hand (CHAR_KAMADEVA_FRONT); on the left stands his bride, a bronze-skinned young goddess with a high black hair bun, gold maang-tikka, two gold hairpins on the right, and an ochre-gold silk sari (CHAR_RATI_3Q_FRONT) with a warm joyful expression (FACE_RATI_JOYFUL), holding his hand at center frame while a pink flower petal floats in the close foreground. Their mouths remain completely closed throughout the shot. The camera pushes in with small amplitude at slow speed as translucent blue frost snaps across the floating foreground petal at 0.80 seconds with a crisp crystalline ice crackle, revealing an icy mountain reflection (ENV_E1_CLOSE_LEDGE) on the petal's surface, and a sudden chill wind sweeps from right to left at 3.50 seconds, rustling their silk garments and scattering fine frost crystals across the lens.\noverall_soundscape: A soft silk rustle opens the sunset garden scene, followed by a sharp crystalline frost crackle on the foreground petal at 0.80 seconds and a rising cold mountain wind gust in the final second.\nnon_diegetic_music: N/A"}, {"unit_id": "002", "shot_id": "SHOT 002", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 96], "global_frames": [120, 216], "global_time_s": [5.0, 9.0], "speech_window_s": [0.3, 3.5], "speech_local_frames": [7, 84], "bound_assets": {"environment": "ENV_E1_KAILASH", "midground": [], "characters": ["CHAR_SHIVA_SEATED"], "faces": ["FACE_SHIVA_CLOSED_MED"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a high-angle wide shot begins from <Picture 1> against a midnight snow-covered pyramid peak and cyan crescent moon (ENV_E1_KAILASH). At center midground atop a flat dark stone ledge sits a slate-blue-skinned ascetic god in lotus posture on a tiger-skin rug (CHAR_SHIVA_SEATED, FACE_SHIVA_CLOSED_MED), with three white ash stripes on his forehead and upper arms, a silver crescent moon on the left of his topknot, a glowing cyan stream of water arcing to the right, and a green cobra coiled around his neck. His eyes and mouth remain completely closed and his body stays motionless like carved stone throughout the shot. The camera pushes in with small amplitude at slow speed as fast wind-driven snow streaks whip across the foreground with a freezing gale whistle and cold blue mist drifts across the rock base.", "overall_soundscape": "A deep sub-bass ice rumble opens the shot, followed by a freezing high-altitude Himalayan wind howling steadily across the snow crags.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a high-angle wide shot begins from <Picture 1> against a midnight snow-covered pyramid peak and cyan crescent moon (ENV_E1_KAILASH). At center midground atop a flat dark stone ledge sits a slate-blue-skinned ascetic god in lotus posture on a tiger-skin rug (CHAR_SHIVA_SEATED, FACE_SHIVA_CLOSED_MED), with three white ash stripes on his forehead and upper arms, a silver crescent moon on the left of his topknot, a glowing cyan stream of water arcing to the right, and a green cobra coiled around his neck. His eyes and mouth remain completely closed and his body stays motionless like carved stone throughout the shot. The camera pushes in with small amplitude at slow speed as fast wind-driven snow streaks whip across the foreground with a freezing gale whistle and cold blue mist drifts across the rock base.\noverall_soundscape: A deep sub-bass ice rumble opens the shot, followed by a freezing high-altitude Himalayan wind howling steadily across the snow crags.\nnon_diegetic_music: N/A"}, {"unit_id": "003", "shot_id": "SHOT 003", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 141, "local_frames": [0, 132], "global_frames": [216, 348], "global_time_s": [9.0, 14.5], "speech_window_s": [0.4, 4.9], "speech_local_frames": [10, 118], "bound_assets": {"environment": "ENV_E2_BRAHMALOKA", "midground": ["CHAR_SHIVA_3Q_FRONT"], "characters": ["CHAR_BRAHMA_3Q_FRONT"], "faces": ["FACE_BRAHMA_REMORSE"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a close-up shot begins from <Picture 1> inside a vaulted celestial hall with vertical gold light-stripes (ENV_E2_BRAHMALOKA). In the lower-left foreground stands a four-headed golden-skinned elder god with three visible white-bearded faces, ornate golden kirita crowns, a cream-white dhoti and shawl draped across his chest, a rolled Vedic scroll in his upper-right hand, and a glowing blue lotus in his upper-left hand (CHAR_BRAHMA_3Q_FRONT, FACE_BRAHMA_REMORSE), while a translucent 35-percent-opacity smoky crimson-and-ash memory silhouette of Shiva's stern profile (CHAR_SHIVA_3Q_FRONT) floats in the upper-right dark background. Brahma's mouths remain completely closed throughout the shot. The camera pushes in with small amplitude at slow speed toward his central face as a low bronze bell tone echoes faintly, his brows furrow, and his eyelids lower in solemn recollection while fine ash motes drift upward in the background.", "overall_soundscape": "A low, reverberant bronze bell tone echoes once in the vast celestial hall, followed by a quiet atmospheric hum and a faint whisper of drifting ash.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a close-up shot begins from <Picture 1> inside a vaulted celestial hall with vertical gold light-stripes (ENV_E2_BRAHMALOKA). In the lower-left foreground stands a four-headed golden-skinned elder god with three visible white-bearded faces, ornate golden kirita crowns, a cream-white dhoti and shawl draped across his chest, a rolled Vedic scroll in his upper-right hand, and a glowing blue lotus in his upper-left hand (CHAR_BRAHMA_3Q_FRONT, FACE_BRAHMA_REMORSE), while a translucent 35-percent-opacity smoky crimson-and-ash memory silhouette of Shiva's stern profile (CHAR_SHIVA_3Q_FRONT) floats in the upper-right dark background. Brahma's mouths remain completely closed throughout the shot. The camera pushes in with small amplitude at slow speed toward his central face as a low bronze bell tone echoes faintly, his brows furrow, and his eyelids lower in solemn recollection while fine ash motes drift upward in the background.\noverall_soundscape: A low, reverberant bronze bell tone echoes once in the vast celestial hall, followed by a quiet atmospheric hum and a faint whisper of drifting ash.\nnon_diegetic_music: N/A"}, {"unit_id": "004", "shot_id": "SHOT 004", "poc_unit": false, "gen_mode": "FL2VA", "gen_frames": 141, "local_frames": [0, 132], "global_frames": [348, 480], "global_time_s": [14.5, 20.0], "speech_window_s": [0.4, 5.0], "speech_local_frames": [10, 120], "bound_assets": {"environment": "ENV_E2_CLOSE_SEAT", "midground": [], "characters": ["CHAR_BRAHMA_FRONT"], "faces": ["FACE_BRAHMA_WORRIED"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 5.88-second mark of the target video.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a high-angle medium close-up begins in the position and framing established by Picture 1 inside the vaulted celestial hall (ENV_E2_CLOSE_SEAT). A four-headed golden-skinned elder god with ornate golden kirita crowns, white beards, cream-white shawl, a rolled scroll in his upper-right hand, and a blue lotus in his upper-left hand (CHAR_BRAHMA_FRONT, FACE_BRAHMA_WORRIED) looks down with closed mouths at a symbolic holographic golden lotus and floral arrow hovering above his cupped lower hands. The camera pushes in with small amplitude at slow speed as pale blue frost spreads across the hovering floral arrow and golden lotus with a delicate crystalline crackle, dimming their warm golden light into cold cyan ice and casting cool blue under-lighting across his worried faces until settling into the fully frosted composition established by Picture 2 at the end of the shot.", "overall_soundscape": "A quiet cosmic hum underlies a delicate, spreading crystalline frost crackle that chills the air around the hovering lotus vision.", "non_diegetic_music": "N/A"}, "full_prompt_text": "How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 5.88-second mark of the target video.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a high-angle medium close-up begins in the position and framing established by Picture 1 inside the vaulted celestial hall (ENV_E2_CLOSE_SEAT). A four-headed golden-skinned elder god with ornate golden kirita crowns, white beards, cream-white shawl, a rolled scroll in his upper-right hand, and a blue lotus in his upper-left hand (CHAR_BRAHMA_FRONT, FACE_BRAHMA_WORRIED) looks down with closed mouths at a symbolic holographic golden lotus and floral arrow hovering above his cupped lower hands. The camera pushes in with small amplitude at slow speed as pale blue frost spreads across the hovering floral arrow and golden lotus with a delicate crystalline crackle, dimming their warm golden light into cold cyan ice and casting cool blue under-lighting across his worried faces until settling into the fully frosted composition established by Picture 2 at the end of the shot.\noverall_soundscape: A quiet cosmic hum underlies a delicate, spreading crystalline frost crackle that chills the air around the hovering lotus vision.\nnon_diegetic_music: N/A"}, {"unit_id": "005", "shot_id": "SHOT 005", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 141, "local_frames": [0, 132], "global_frames": [480, 612], "global_time_s": [20.0, 25.5], "speech_window_s": [0.4, 5.0], "speech_local_frames": [10, 120], "bound_assets": {"environment": "ENV_E2_LOOK_UP", "midground": [], "characters": ["CHAR_BRAHMA_3Q_BACK"], "faces": [], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a low-angle medium-wide shot begins from <Picture 1> looking up through tall golden-striped celestial arches (ENV_E2_LOOK_UP). In the lower third stands the four-headed golden-skinned elder god with ornate golden kirita crowns, white beards, and cream-white dhoti and shawl (CHAR_BRAHMA_3Q_BACK), holding a rolled scroll, blue lotus, rosary, and golden water-pot in his four hands while looking sharply upward with closed mouths. The camera tilts up with small amplitude at slow speed from his uplifted faces into the vast cosmic sky above the arches, where starry purple-black nebula clouds swirl with a soft celestial wind shimmer around a glowing cyan-blue lotus constellation made of starlight, with no goddess figure shown.", "overall_soundscape": "A soft celestial wind sweeps through the high vaulted arches, accompanied by a gentle crystalline starlight shimmer.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a low-angle medium-wide shot begins from <Picture 1> looking up through tall golden-striped celestial arches (ENV_E2_LOOK_UP). In the lower third stands the four-headed golden-skinned elder god with ornate golden kirita crowns, white beards, and cream-white dhoti and shawl (CHAR_BRAHMA_3Q_BACK), holding a rolled scroll, blue lotus, rosary, and golden water-pot in his four hands while looking sharply upward with closed mouths. The camera tilts up with small amplitude at slow speed from his uplifted faces into the vast cosmic sky above the arches, where starry purple-black nebula clouds swirl with a soft celestial wind shimmer around a glowing cyan-blue lotus constellation made of starlight, with no goddess figure shown.\noverall_soundscape: A soft celestial wind sweeps through the high vaulted arches, accompanied by a gentle crystalline starlight shimmer.\nnon_diegetic_music: N/A"}, {"unit_id": "006A", "shot_id": "SHOT 006", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 72], "global_frames": [612, 684], "global_time_s": [25.5, 28.5], "speech_window_s": [0.2, 2.7], "speech_local_frames": [5, 65], "bound_assets": {"environment": "ENV_E2_BRAHMALOKA", "midground": ["CHAR_MARICHI_3Q_FRONT", "CHAR_SAGES_GROUP"], "characters": ["CHAR_BRAHMA_SEATED", "CHAR_DAKSHA_3Q_FRONT"], "faces": ["FACE_BRAHMA_SERENE", "FACE_DAKSHA_RESOLUTE"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a wide-medium shot begins from <Picture 1> inside the vaulted celestial hall with a central glowing lotus dais (ENV_E2_BRAHMALOKA). At upper-left on the lotus dais sits the four-headed golden-skinned elder god with ornate golden crowns, white beards, and calm closed mouths (CHAR_BRAHMA_SEATED, FACE_BRAHMA_SERENE), holding a scroll and blue lotus in his upper hands and raising his lower hand in gesture with a soft cloth rustle; at lower-right stands a bronze-skinned ascetic patriarch with a tied grey-streaked topknot, full beard, and saffron-ochre ascetic dhoti and shawl with no crown (CHAR_DAKSHA_3Q_FRONT, FACE_DAKSHA_RESOLUTE), flanked in the midground by Sage Marichi (CHAR_MARICHI_3Q_FRONT) and three rishis (CHAR_SAGES_GROUP). All characters' mouths remain completely closed throughout the shot. The camera trucks right with small amplitude at slow speed as golden dust motes drift through vertical light beams.", "overall_soundscape": "A soft rustle of linen and silk robes echoes gently inside the vast, quiet celestial council hall.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a wide-medium shot begins from <Picture 1> inside the vaulted celestial hall with a central glowing lotus dais (ENV_E2_BRAHMALOKA). At upper-left on the lotus dais sits the four-headed golden-skinned elder god with ornate golden crowns, white beards, and calm closed mouths (CHAR_BRAHMA_SEATED, FACE_BRAHMA_SERENE), holding a scroll and blue lotus in his upper hands and raising his lower hand in gesture with a soft cloth rustle; at lower-right stands a bronze-skinned ascetic patriarch with a tied grey-streaked topknot, full beard, and saffron-ochre ascetic dhoti and shawl with no crown (CHAR_DAKSHA_3Q_FRONT, FACE_DAKSHA_RESOLUTE), flanked in the midground by Sage Marichi (CHAR_MARICHI_3Q_FRONT) and three rishis (CHAR_SAGES_GROUP). All characters' mouths remain completely closed throughout the shot. The camera trucks right with small amplitude at slow speed as golden dust motes drift through vertical light beams.\noverall_soundscape: A soft rustle of linen and silk robes echoes gently inside the vast, quiet celestial council hall.\nnon_diegetic_music: N/A"}, {"unit_id": "006B", "shot_id": "SHOT 006", "poc_unit": true, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 96], "global_frames": [684, 780], "global_time_s": [28.5, 32.5], "speech_window_s": [0.2, 3.7], "speech_local_frames": [5, 89], "bound_assets": {"environment": "ENV_E2_CLOSE_SEAT", "midground": ["CHAR_MARICHI_3Q_FRONT"], "characters": ["CHAR_DAKSHA_FRONT", "CHAR_BRAHMA_3Q_BACK"], "faces": ["FACE_DAKSHA_RESOLUTE"], "mouth_mode": "OTS_LISTENER_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, an over-the-shoulder medium close-up begins from <Picture 1> inside the golden-lit hall (ENV_E2_CLOSE_SEAT). In the left foreground bokeh is the blurred cream-shawled back and raised instructing hand of the elder god (CHAR_BRAHMA_3Q_BACK); in sharp focus at center-right is the dignified face of the bronze-skinned ascetic patriarch Daksha with a tied grey-streaked topknot, full beard, red-gold forehead tilak, rudraksha necklace, and saffron-ochre shawl with no crown (CHAR_DAKSHA_FRONT, FACE_DAKSHA_RESOLUTE), while Sage Marichi (CHAR_MARICHI_3Q_FRONT) stands in soft focus behind him. Daksha's mouth remains completely closed as he listens intently. The camera pushes in with small amplitude at slow speed toward Daksha's face as golden light from the foreground hand shimmers warmly across his cheekbones, his eyes widen slightly in solemn understanding, and his brow sets with firm resolve.", "overall_soundscape": "A warm, subtle golden aura hums gently in the quiet council chamber alongside a soft intake of breath.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, an over-the-shoulder medium close-up begins from <Picture 1> inside the golden-lit hall (ENV_E2_CLOSE_SEAT). In the left foreground bokeh is the blurred cream-shawled back and raised instructing hand of the elder god (CHAR_BRAHMA_3Q_BACK); in sharp focus at center-right is the dignified face of the bronze-skinned ascetic patriarch Daksha with a tied grey-streaked topknot, full beard, red-gold forehead tilak, rudraksha necklace, and saffron-ochre shawl with no crown (CHAR_DAKSHA_FRONT, FACE_DAKSHA_RESOLUTE), while Sage Marichi (CHAR_MARICHI_3Q_FRONT) stands in soft focus behind him. Daksha's mouth remains completely closed as he listens intently. The camera pushes in with small amplitude at slow speed toward Daksha's face as golden light from the foreground hand shimmers warmly across his cheekbones, his eyes widen slightly in solemn understanding, and his brow sets with firm resolve.\noverall_soundscape: A warm, subtle golden aura hums gently in the quiet council chamber alongside a soft intake of breath.\nnon_diegetic_music: N/A"}, {"unit_id": "007", "shot_id": "SHOT 007", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 84], "global_frames": [780, 864], "global_time_s": [32.5, 36.0], "speech_window_s": [0.3, 3.2], "speech_local_frames": [7, 77], "bound_assets": {"environment": "ENV_E3_SAGE_GROVE", "midground": ["CHAR_MARICHI_3Q_FRONT", "CHAR_SAGES_GROUP"], "characters": ["CHAR_DAKSHA_FRONT"], "faces": ["FACE_DAKSHA_MED_CLOSED"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a low-angle medium shot begins from <Picture 1> inside a twilight forest sage grove with a stone platform and a small sacred fire (ENV_E3_SAGE_GROVE). At center foreground stands the bronze-skinned ascetic patriarch Daksha in his saffron-ochre dhoti and shawl with no crown (CHAR_DAKSHA_FRONT, FACE_DAKSHA_MED_CLOSED), palms pressed together at his chest, while Sage Marichi (CHAR_MARICHI_3Q_FRONT) and the rishis (CHAR_SAGES_GROUP) stand in soft focus behind him with their right palms raised in blessing. All characters' mouths remain completely closed throughout the shot. The camera pushes in with small amplitude at slow speed as Daksha bows his head once with a soft linen rustle, and luminous pearlescent white mist rises across the lower foreground accompanied by a gentle wash of distant ocean air.", "overall_soundscape": "Soft linen robes rustle and the small sacred fire crackles gently as Daksha bows his head, followed by a rising breeze of distant ocean mist.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a low-angle medium shot begins from <Picture 1> inside a twilight forest sage grove with a stone platform and a small sacred fire (ENV_E3_SAGE_GROVE). At center foreground stands the bronze-skinned ascetic patriarch Daksha in his saffron-ochre dhoti and shawl with no crown (CHAR_DAKSHA_FRONT, FACE_DAKSHA_MED_CLOSED), palms pressed together at his chest, while Sage Marichi (CHAR_MARICHI_3Q_FRONT) and the rishis (CHAR_SAGES_GROUP) stand in soft focus behind him with their right palms raised in blessing. All characters' mouths remain completely closed throughout the shot. The camera pushes in with small amplitude at slow speed as Daksha bows his head once with a soft linen rustle, and luminous pearlescent white mist rises across the lower foreground accompanied by a gentle wash of distant ocean air.\noverall_soundscape: Soft linen robes rustle and the small sacred fire crackles gently as Daksha bows his head, followed by a rising breeze of distant ocean mist.\nnon_diegetic_music: N/A"}, {"unit_id": "008A", "shot_id": "SHOT 008", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 78], "global_frames": [864, 942], "global_time_s": [36.0, 39.25], "speech_window_s": [0.2, 3.0], "speech_local_frames": [5, 72], "bound_assets": {"environment": "ENV_E4_OCEAN_DAWN", "midground": ["ENV_E4_CLOSE_SHORE"], "characters": ["CHAR_DAKSHA_SEATED"], "faces": ["FACE_DAKSHA_MED_CLOSED"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a wide landscape shot begins from <Picture 1> at the northern shore of the pearlescent white Ocean of Milk at golden dawn with dark coastal trees on the left (ENV_E4_OCEAN_DAWN, ENV_E4_CLOSE_SHORE) and a gold text banner reading '3,000 DIVINE YEARS' near the top. On the shore at lower-right sits the bronze-skinned ascetic patriarch Daksha in his saffron-ochre dhoti with a golden water-pot beside him and no crown (CHAR_DAKSHA_SEATED, FACE_DAKSHA_MED_CLOSED), eyes and mouth completely closed in immovable lotus meditation. The camera pushes in with small amplitude at slow speed toward the meditating patriarch while creamy opalescent white waves roll gently onto the shore with a soft, rhythmic lapping sound.", "overall_soundscape": "Dense, opalescent waves lap gently and rhythmically against the shore beneath a calm dawn breeze.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a wide landscape shot begins from <Picture 1> at the northern shore of the pearlescent white Ocean of Milk at golden dawn with dark coastal trees on the left (ENV_E4_OCEAN_DAWN, ENV_E4_CLOSE_SHORE) and a gold text banner reading '3,000 DIVINE YEARS' near the top. On the shore at lower-right sits the bronze-skinned ascetic patriarch Daksha in his saffron-ochre dhoti with a golden water-pot beside him and no crown (CHAR_DAKSHA_SEATED, FACE_DAKSHA_MED_CLOSED), eyes and mouth completely closed in immovable lotus meditation. The camera pushes in with small amplitude at slow speed toward the meditating patriarch while creamy opalescent white waves roll gently onto the shore with a soft, rhythmic lapping sound.\noverall_soundscape: Dense, opalescent waves lap gently and rhythmically against the shore beneath a calm dawn breeze.\nnon_diegetic_music: N/A"}, {"unit_id": "008B", "shot_id": "SHOT 008", "poc_unit": true, "gen_mode": "I2VA_BLENDER_TIMELAPSE", "gen_frames": 107, "local_frames": [0, 78], "global_frames": [942, 1020], "global_time_s": [39.25, 42.5], "speech_window_s": [0.0, 3.0], "speech_local_frames": [0, 72], "bound_assets": {"environment": "ENV_E4_OCEAN_DAWN", "midground": ["ENV_E4_OCEAN_DUSK", "ENV_E4_OCEAN_NIGHT", "ENV_E4_CLOSE_SHORE"], "characters": ["CHAR_DAKSHA_SEATED"], "faces": ["FACE_DAKSHA_MED_CLOSED"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a medium close-up begins from <Picture 1> showing the bronze-skinned ascetic patriarch Daksha in his saffron-ochre shawl with no crown (CHAR_DAKSHA_SEATED, FACE_DAKSHA_MED_CLOSED), seated in motionless meditation beside the pearlescent white Ocean of Milk with a soft golden devotional glow at the center of his chest and a gold banner reading '3,000 DIVINE YEARS' above. His eyes and mouth remain completely closed and his body stays motionless throughout the shot. The camera pushes in with small amplitude at slow speed as the background sky and ocean shore cycle rapidly through golden dawn (ENV_E4_OCEAN_DAWN), violet dusk (ENV_E4_OCEAN_DUSK), and crescent-moonlit starry night (ENV_E4_OCEAN_NIGHT) across three recurring celestial passages accompanied by a soft celestial wind sweep.", "overall_soundscape": "Gentle ocean waves continue beneath a soft, recurring celestial wind sweep that marks the rapid passage of three thousand divine years.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a medium close-up begins from <Picture 1> showing the bronze-skinned ascetic patriarch Daksha in his saffron-ochre shawl with no crown (CHAR_DAKSHA_SEATED, FACE_DAKSHA_MED_CLOSED), seated in motionless meditation beside the pearlescent white Ocean of Milk with a soft golden devotional glow at the center of his chest and a gold banner reading '3,000 DIVINE YEARS' above. His eyes and mouth remain completely closed and his body stays motionless throughout the shot. The camera pushes in with small amplitude at slow speed as the background sky and ocean shore cycle rapidly through golden dawn (ENV_E4_OCEAN_DAWN), violet dusk (ENV_E4_OCEAN_DUSK), and crescent-moonlit starry night (ENV_E4_OCEAN_NIGHT) across three recurring celestial passages accompanied by a soft celestial wind sweep.\noverall_soundscape: Gentle ocean waves continue beneath a soft, recurring celestial wind sweep that marks the rapid passage of three thousand divine years.\nnon_diegetic_music: N/A"}, {"unit_id": "009", "shot_id": "SHOT 009", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 84], "global_frames": [1020, 1104], "global_time_s": [42.5, 46.0], "speech_window_s": [0.3, 3.2], "speech_local_frames": [7, 77], "bound_assets": {"environment": "ENV_E5_MANDARA", "midground": [], "characters": ["CHAR_BRAHMA_3Q_FRONT"], "faces": ["FACE_BRAHMA_SERENE"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a low-angle wide establishing shot begins from <Picture 1> in the misty valley foothills before the colossal dark twin crags of sacred Mount Mandara under a starry sky (ENV_E5_MANDARA). On the flat foreground rock ledge in the lower-left valley floor stands the four-headed golden-skinned elder god Brahma with ornate golden crowns, white beards, and cream-white dhoti and shawl (CHAR_BRAHMA_3Q_FRONT, FACE_BRAHMA_SERENE), holding a rolled scroll, blue lotus, rosary, and golden water-pot in his four hands while his mouths remain completely closed. The camera pedestals up with small amplitude at slow speed as cool mountain mist drifts across the valley floor between the foreground ledge and distant Mount Mandara.", "overall_soundscape": "A deep, resonant mountain valley wind blows steadily across the stone crags and misty foothills.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a low-angle wide establishing shot begins from <Picture 1> in the misty valley foothills before the colossal dark twin crags of sacred Mount Mandara under a starry sky (ENV_E5_MANDARA). On the flat foreground rock ledge in the lower-left valley floor stands the four-headed golden-skinned elder god Brahma with ornate golden crowns, white beards, and cream-white dhoti and shawl (CHAR_BRAHMA_3Q_FRONT, FACE_BRAHMA_SERENE), holding a rolled scroll, blue lotus, rosary, and golden water-pot in his four hands while his mouths remain completely closed. The camera pedestals up with small amplitude at slow speed as cool mountain mist drifts across the valley floor between the foreground ledge and distant Mount Mandara.\noverall_soundscape: A deep, resonant mountain valley wind blows steadily across the stone crags and misty foothills.\nnon_diegetic_music: N/A"}, {"unit_id": "010", "shot_id": "SHOT 010", "poc_unit": false, "gen_mode": "FL2VA", "gen_frames": 141, "local_frames": [0, 132], "global_frames": [1104, 1236], "global_time_s": [46.0, 51.5], "speech_window_s": [0.3, 4.1], "speech_local_frames": [7, 98], "bound_assets": {"environment": "ENV_E5_LOW_LEDGE", "midground": ["ENV_E5_GOLDEN_LIGHT"], "characters": ["CHAR_BRAHMA_SEATED"], "faces": ["FACE_BRAHMA_PRAY_CLOSED"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 5.88-second mark of the target video.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a medium shot begins in the position and framing established by Picture 1 on the foreground valley stone ledge before Mount Mandara (ENV_E5_LOW_LEDGE), with a gold banner reading '100 YEARS' near the top. The four-headed golden-skinned elder god Brahma with ornate golden crowns, white beards, and cream-white dhoti and shawl (CHAR_BRAHMA_SEATED, FACE_BRAHMA_PRAY_CLOSED) sits in lotus posture on a glowing lotus with his upper hands holding a scroll and blue lotus and his lower hands resting with a rosary, eyes and mouths completely closed. The camera pushes in with small amplitude at slow speed while Brahma remains completely still and the surrounding valley passes repeatedly through monsoon rain mist, falling autumn leaves, winter frost haze, and rising spring golden sparks until Mount Mandara and the sky erupt in radiant golden light as established by Picture 2 (ENV_E5_GOLDEN_LIGHT) at the end of the shot.", "overall_soundscape": "Seasonal mountain winds, rain mist, and rustling leaves sweep past in rapid time-lapse cycles, culminating in a warm golden resonance.", "non_diegetic_music": "N/A"}, "full_prompt_text": "How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 5.88-second mark of the target video.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a medium shot begins in the position and framing established by Picture 1 on the foreground valley stone ledge before Mount Mandara (ENV_E5_LOW_LEDGE), with a gold banner reading '100 YEARS' near the top. The four-headed golden-skinned elder god Brahma with ornate golden crowns, white beards, and cream-white dhoti and shawl (CHAR_BRAHMA_SEATED, FACE_BRAHMA_PRAY_CLOSED) sits in lotus posture on a glowing lotus with his upper hands holding a scroll and blue lotus and his lower hands resting with a rosary, eyes and mouths completely closed. The camera pushes in with small amplitude at slow speed while Brahma remains completely still and the surrounding valley passes repeatedly through monsoon rain mist, falling autumn leaves, winter frost haze, and rising spring golden sparks until Mount Mandara and the sky erupt in radiant golden light as established by Picture 2 (ENV_E5_GOLDEN_LIGHT) at the end of the shot.\noverall_soundscape: Seasonal mountain winds, rain mist, and rustling leaves sweep past in rapid time-lapse cycles, culminating in a warm golden resonance.\nnon_diegetic_music: N/A"}, {"unit_id": "011", "shot_id": "SHOT 011", "poc_unit": true, "gen_mode": "I2VA_BLENDER_EYESWAP", "gen_frames": 107, "local_frames": [0, 108], "global_frames": [1236, 1344], "global_time_s": [51.5, 56.0], "speech_window_s": [0.2, 3.5], "speech_local_frames": [5, 84], "bound_assets": {"environment": "ENV_E5_GOLDEN_LIGHT", "midground": [], "characters": ["CHAR_BRAHMA_SEATED"], "faces": ["FACE_BRAHMA_PRAY_CLOSED", "FACE_BRAHMA_GLOW_OPEN"], "mouth_mode": "PHONEME_ALIGNED_BRAHMA"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a close-up shot begins from <Picture 1> against the golden-lit sky of Mount Mandara (ENV_E5_GOLDEN_LIGHT), framing the four-headed golden-skinned elder god Brahma with ornate golden crowns, flowing white beards, cream-white shawl, upper hands holding a scroll and blue lotus at the frame edges, and lower palms pressed together in prayer before his chest (CHAR_BRAHMA_SEATED, FACE_BRAHMA_PRAY_CLOSED). The camera pushes in with small amplitude at slow speed across frames [0, 84) as golden light particles rise around his faces with a warm spiritual hum. At 3.50 seconds (local frame 84), the camera settles into a static shot as all wind stops and the rising golden particles suspend weightlessly in mid-air; over local frames [86, 108) (3.5833 to 4.5000 seconds), Brahma's eyes snap open glowing with radiant golden light (FACE_BRAHMA_GLOW_OPEN) with his mouth closed (MOUTH_BRAHMA_CLOSED) and hold motionless through the end of the shot.", "overall_soundscape": "A warm spiritual hum rises softly for the first 3.50 seconds, drops into 416.7 milliseconds of complete silence over local frames [86, 96), and concludes with a quiet 500.0-millisecond high crystalline shimmer over local frames [96, 108).", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a close-up shot begins from <Picture 1> against the golden-lit sky of Mount Mandara (ENV_E5_GOLDEN_LIGHT), framing the four-headed golden-skinned elder god Brahma with ornate golden crowns, flowing white beards, cream-white shawl, upper hands holding a scroll and blue lotus at the frame edges, and lower palms pressed together in prayer before his chest (CHAR_BRAHMA_SEATED, FACE_BRAHMA_PRAY_CLOSED). The camera pushes in with small amplitude at slow speed across frames [0, 84) as golden light particles rise around his faces with a warm spiritual hum. At 3.50 seconds (local frame 84), the camera settles into a static shot as all wind stops and the rising golden particles suspend weightlessly in mid-air; over local frames [86, 108) (3.5833 to 4.5000 seconds), Brahma's eyes snap open glowing with radiant golden light (FACE_BRAHMA_GLOW_OPEN) with his mouth closed (MOUTH_BRAHMA_CLOSED) and hold motionless through the end of the shot.\noverall_soundscape: A warm spiritual hum rises softly for the first 3.50 seconds, drops into 416.7 milliseconds of complete silence over local frames [86, 96), and concludes with a quiet 500.0-millisecond high crystalline shimmer over local frames [96, 108).\nnon_diegetic_music: N/A"}, {"unit_id": "012A", "shot_id": "SHOT 012", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 96], "global_frames": [1344, 1440], "global_time_s": [56.0, 60.0], "speech_window_s": [0.3, 3.7], "speech_local_frames": [7, 89], "bound_assets": {"environment": "ENV_E6_STAGE", "midground": ["ENV_E5_GOLDEN_LIGHT"], "characters": ["CHAR_YOGANIDRA_LION_FULL"], "faces": [], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a low-angle full-body hero shot begins from <Picture 1> inside the supernatural obsidian manifestation mandala with vertical golden light-slits and a circular black-eclipse oculus unfolding within the golden glow of Mount Mandara (ENV_E6_STAGE over ENV_E5_GOLDEN_LIGHT). A tall, glossy kajal-black-skinned four-armed goddess with luminous white pupilless eyes, a glowing vertical third-eye mark on her forehead, voluminous unbound dark hair, and a starry purple-indigo nebula silk sari sits regally side-saddle upon a massive deep-violet lion whose mane glows with bioluminescent cyan-and-violet stardust (CHAR_YOGANIDRA_LION_FULL). Her upper-right hand grips a flaming crimson-magenta curved sword, her upper-left hand holds a glowing cyan-blue lotus, her lower-right hand is raised in an open-palm Abhaya gesture, and her lower-left hand is lowered in an open-palm Varada gesture, while her lips remain completely closed (MOUTH_YOGANIDRA_CLOSED). The camera pushes in with small amplitude at slow speed as a deep cosmic resonance and a low, calm lion breath echo, and her unbound hair and starry sari billow gently in slow motion.", "overall_soundscape": "A deep, velvet cosmic resonance opens the shot, accompanied by a low, calm lion breath and the soft billow of silk in a celestial breeze.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a low-angle full-body hero shot begins from <Picture 1> inside the supernatural obsidian manifestation mandala with vertical golden light-slits and a circular black-eclipse oculus unfolding within the golden glow of Mount Mandara (ENV_E6_STAGE over ENV_E5_GOLDEN_LIGHT). A tall, glossy kajal-black-skinned four-armed goddess with luminous white pupilless eyes, a glowing vertical third-eye mark on her forehead, voluminous unbound dark hair, and a starry purple-indigo nebula silk sari sits regally side-saddle upon a massive deep-violet lion whose mane glows with bioluminescent cyan-and-violet stardust (CHAR_YOGANIDRA_LION_FULL). Her upper-right hand grips a flaming crimson-magenta curved sword, her upper-left hand holds a glowing cyan-blue lotus, her lower-right hand is raised in an open-palm Abhaya gesture, and her lower-left hand is lowered in an open-palm Varada gesture, while her lips remain completely closed (MOUTH_YOGANIDRA_CLOSED). The camera pushes in with small amplitude at slow speed as a deep cosmic resonance and a low, calm lion breath echo, and her unbound hair and starry sari billow gently in slow motion.\noverall_soundscape: A deep, velvet cosmic resonance opens the shot, accompanied by a low, calm lion breath and the soft billow of silk in a celestial breeze.\nnon_diegetic_music: N/A"}, {"unit_id": "012B", "shot_id": "SHOT 012", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 96], "global_frames": [1440, 1536], "global_time_s": [60.0, 64.0], "speech_window_s": [0.2, 3.7], "speech_local_frames": [5, 89], "bound_assets": {"environment": "ENV_E6_STAGE_HOLD", "midground": [], "characters": ["CHAR_YOGANIDRA_LION_FULL"], "faces": [], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a medium-long portrait shot begins from <Picture 1> inside the supernatural obsidian stage (ENV_E6_STAGE_HOLD), framing the four-armed kajal-black-skinned goddess with luminous white pupilless eyes seated on her nebula-maned violet lion (CHAR_YOGANIDRA_LION_FULL) from the lion's head to the tip of her upper sword, keeping all four of her hands completely inside the frame throughout the shot while her lips remain closed (MOUTH_YOGANIDRA_CLOSED). The camera pushes in with small amplitude at slow speed without tilting or cropping any hand, as crimson-magenta flame energy flickers with a soft fire hum along the curved sword in her upper-right hand, cyan-blue light shimmers with a delicate chime on the blue lotus in her upper-left hand, her lower open-palm Abhaya and Varada hands stay steady, and her unbound dark hair sways gently.", "overall_soundscape": "A soft energy hum along the flaming sword blends with a delicate crystalline chime from the glowing blue lotus and gentle wind in her hair.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a medium-long portrait shot begins from <Picture 1> inside the supernatural obsidian stage (ENV_E6_STAGE_HOLD), framing the four-armed kajal-black-skinned goddess with luminous white pupilless eyes seated on her nebula-maned violet lion (CHAR_YOGANIDRA_LION_FULL) from the lion's head to the tip of her upper sword, keeping all four of her hands completely inside the frame throughout the shot while her lips remain closed (MOUTH_YOGANIDRA_CLOSED). The camera pushes in with small amplitude at slow speed without tilting or cropping any hand, as crimson-magenta flame energy flickers with a soft fire hum along the curved sword in her upper-right hand, cyan-blue light shimmers with a delicate chime on the blue lotus in her upper-left hand, her lower open-palm Abhaya and Varada hands stay steady, and her unbound dark hair sways gently.\noverall_soundscape: A soft energy hum along the flaming sword blends with a delicate crystalline chime from the glowing blue lotus and gentle wind in her hair.\nnon_diegetic_music: N/A"}, {"unit_id": "013", "shot_id": "SHOT 013", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 141, "local_frames": [0, 132], "global_frames": [1536, 1668], "global_time_s": [64.0, 69.5], "speech_window_s": [0.2, 5.0], "speech_local_frames": [5, 120], "bound_assets": {"environment": "ENV_E6_STAGE_SIDE", "midground": ["CHAR_YOGANIDRA_LION_FULL"], "characters": ["CHAR_BRAHMA_BOWING"], "faces": ["FACE_BRAHMA_PRAY_CLOSED"], "mouth_mode": "PHONEME_ALIGNED_BRAHMA_60_120"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, an elevated two-plane medium-wide shot begins from <Picture 1> along the side colonnade of the supernatural obsidian stage (ENV_E6_STAGE_SIDE). In the upper-left background plane sits the four-armed kajal-black-skinned goddess with luminous white pupilless eyes upon her nebula-maned violet lion (CHAR_YOGANIDRA_LION_FULL); in the lower-right foreground plane with an unobstructed view stands the four-headed golden-skinned elder god Brahma in his bowing pose (CHAR_BRAHMA_BOWING, FACE_BRAHMA_PRAY_CLOSED), with ornate golden crowns, white beards, and cream-white dhoti and shawl, holding a rolled scroll and blue lotus in his upper hands while his lower palms are pressed together in reverent pranama. The camera pushes in with small amplitude at slow speed toward the bowing elder god as he inclines his heads with a soft cloth rustle while glowing starlight motes drift down around him.", "overall_soundscape": "A soft rustle of silk and linen robes accompanies the elder god's bow over a quiet cosmic stage ambience.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, an elevated two-plane medium-wide shot begins from <Picture 1> along the side colonnade of the supernatural obsidian stage (ENV_E6_STAGE_SIDE). In the upper-left background plane sits the four-armed kajal-black-skinned goddess with luminous white pupilless eyes upon her nebula-maned violet lion (CHAR_YOGANIDRA_LION_FULL); in the lower-right foreground plane with an unobstructed view stands the four-headed golden-skinned elder god Brahma in his bowing pose (CHAR_BRAHMA_BOWING, FACE_BRAHMA_PRAY_CLOSED), with ornate golden crowns, white beards, and cream-white dhoti and shawl, holding a rolled scroll and blue lotus in his upper hands while his lower palms are pressed together in reverent pranama. The camera pushes in with small amplitude at slow speed toward the bowing elder god as he inclines his heads with a soft cloth rustle while glowing starlight motes drift down around him.\noverall_soundscape: A soft rustle of silk and linen robes accompanies the elder god's bow over a quiet cosmic stage ambience.\nnon_diegetic_music: N/A"}, {"unit_id": "014", "shot_id": "SHOT 014", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 141, "local_frames": [0, 132], "global_frames": [1668, 1800], "global_time_s": [69.5, 75.0], "speech_window_s": [0.4, 5.0], "speech_local_frames": [10, 120], "bound_assets": {"environment": "ENV_E6_STAGE_CLOSE", "midground": [], "characters": ["CHAR_YOGANIDRA_LION_FULL"], "faces": [], "mouth_mode": "PHONEME_ALIGNED_YOGANIDRA"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a low-angle medium close-up begins from <Picture 1> framing the kajal-black-skinned goddess from upper chest to crown in front of the circular black-and-gold eclipse oculus (ENV_E6_STAGE_CLOSE), positioned slightly right of center and looking down-left with luminous white pupilless eyes, a glowing vertical forehead third-eye mark, gold necklaces, starry purple silk sari, her lower-right open-palm Abhaya hand at bottom-left, and the glowing cyan-blue lotus at the right edge (CHAR_YOGANIDRA_LION_FULL). The camera pushes in with small amplitude at slow speed as a single concentric golden light ripple expands slowly inside the circular oculus halo behind her unbound dark hair accompanied by a soft, warm distant monsoon-cloud rumble.", "overall_soundscape": "A soft, warm, non-threatening distant raincloud rumble resonates gently beneath a quiet celestial breeze.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a low-angle medium close-up begins from <Picture 1> framing the kajal-black-skinned goddess from upper chest to crown in front of the circular black-and-gold eclipse oculus (ENV_E6_STAGE_CLOSE), positioned slightly right of center and looking down-left with luminous white pupilless eyes, a glowing vertical forehead third-eye mark, gold necklaces, starry purple silk sari, her lower-right open-palm Abhaya hand at bottom-left, and the glowing cyan-blue lotus at the right edge (CHAR_YOGANIDRA_LION_FULL). The camera pushes in with small amplitude at slow speed as a single concentric golden light ripple expands slowly inside the circular oculus halo behind her unbound dark hair accompanied by a soft, warm distant monsoon-cloud rumble.\noverall_soundscape: A soft, warm, non-threatening distant raincloud rumble resonates gently beneath a quiet celestial breeze.\nnon_diegetic_music: N/A"}, {"unit_id": "015A", "shot_id": "SHOT 015", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 84], "global_frames": [1800, 1884], "global_time_s": [75.0, 78.5], "speech_window_s": [0.2, 3.2], "speech_local_frames": [5, 77], "bound_assets": {"environment": "ENV_E6_STAGE_SIDE", "midground": [], "characters": ["CHAR_BRAHMA_BOWING"], "faces": ["FACE_BRAHMA_PRAY_CLOSED"], "mouth_mode": "PHONEME_ALIGNED_BRAHMA"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a high-angle medium close-up begins from <Picture 1> inside the obsidian colonnade (ENV_E6_STAGE_SIDE), framing the four-headed golden-skinned elder god Brahma with ornate golden crowns, white beards, and cream-white shawl (CHAR_BRAHMA_BOWING, FACE_BRAHMA_PRAY_CLOSED), holding a rolled scroll in his upper-right hand and a blue lotus in his upper-left hand while his lower two hands are pressed together near his chin, looking earnestly upward-right. The camera pushes in with small amplitude at slow speed as cyan and violet starlight from above shimmers softly across his upturned faces and golden crowns.", "overall_soundscape": "Quiet cosmic hall air and a soft rustle of pressed hands continue throughout the shot.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a high-angle medium close-up begins from <Picture 1> inside the obsidian colonnade (ENV_E6_STAGE_SIDE), framing the four-headed golden-skinned elder god Brahma with ornate golden crowns, white beards, and cream-white shawl (CHAR_BRAHMA_BOWING, FACE_BRAHMA_PRAY_CLOSED), holding a rolled scroll in his upper-right hand and a blue lotus in his upper-left hand while his lower two hands are pressed together near his chin, looking earnestly upward-right. The camera pushes in with small amplitude at slow speed as cyan and violet starlight from above shimmers softly across his upturned faces and golden crowns.\noverall_soundscape: Quiet cosmic hall air and a soft rustle of pressed hands continue throughout the shot.\nnon_diegetic_music: N/A"}, {"unit_id": "015B", "shot_id": "SHOT 015", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 72], "global_frames": [1884, 1956], "global_time_s": [78.5, 81.5], "speech_window_s": [0.2, 2.8], "speech_local_frames": [5, 67], "bound_assets": {"environment": "ENV_E6_STAGE_CLOSE", "midground": [], "characters": ["CHAR_YOGANIDRA_LION_FULL"], "faces": [], "mouth_mode": "OTS_LISTENER_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a close-up shot begins from <Picture 1> framing the kajal-black-skinned goddess's face with luminous white pupilless eyes and the glowing cyan-blue lotus held near her right shoulder before the circular eclipse oculus (ENV_E6_STAGE_CLOSE, CHAR_YOGANIDRA_LION_FULL), looking down-left with closed lips (MOUTH_YOGANIDRA_CLOSED). The camera pushes in with small amplitude at slow speed as the cyan-blue lotus brightens with rising sapphire light particles and a soft crystalline chime while her luminous white eyes and vertical forehead third-eye mark glow softly in solemn acceptance.", "overall_soundscape": "A soft crystalline shimmer rises from the glowing blue lotus over quiet cosmic air in the final second of the shot.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a close-up shot begins from <Picture 1> framing the kajal-black-skinned goddess's face with luminous white pupilless eyes and the glowing cyan-blue lotus held near her right shoulder before the circular eclipse oculus (ENV_E6_STAGE_CLOSE, CHAR_YOGANIDRA_LION_FULL), looking down-left with closed lips (MOUTH_YOGANIDRA_CLOSED). The camera pushes in with small amplitude at slow speed as the cyan-blue lotus brightens with rising sapphire light particles and a soft crystalline chime while her luminous white eyes and vertical forehead third-eye mark glow softly in solemn acceptance.\noverall_soundscape: A soft crystalline shimmer rises from the glowing blue lotus over quiet cosmic air in the final second of the shot.\nnon_diegetic_music: N/A"}, {"unit_id": "016A", "shot_id": "SHOT 016", "poc_unit": true, "gen_mode": "I2VA", "gen_frames": 124, "local_frames": [0, 120], "global_frames": [1956, 2076], "global_time_s": [81.5, 86.5], "speech_window_s": [0.3, 4.6], "speech_local_frames": [7, 110], "bound_assets": {"environment": "ENV_E6_STAGE_HOLD", "midground": [], "characters": ["CHAR_YOGANIDRA_LION_FULL"], "faces": [], "mouth_mode": "PHONEME_ALIGNED_YOGANIDRA"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, a low-angle medium-wide hero shot begins from <Picture 1> inside the supernatural obsidian stage (ENV_E6_STAGE_HOLD) showing the four-armed kajal-black-skinned goddess with luminous white pupilless eyes seated side-saddle upon her nebula-maned violet lion (CHAR_YOGANIDRA_LION_FULL), with all four arms clearly visible: upper-right hand gripping the flaming crimson-magenta sword, upper-left hand holding the glowing cyan-blue lotus, lower-right hand in upright open-palm Abhaya gesture, and lower-left hand in downward open-palm Varada gesture. The camera pushes in with small amplitude at slow speed as the cyan-blue lotus and her starry nebula sari flare brighter with radiant light and a warm cosmic hum while her unbound dark hair floats gently.", "overall_soundscape": "A warm, resonant cosmic hum and soft sapphire chime accompany the glowing lotus, ending with a sudden cold mountain wind breath in the final fraction of a second.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, a low-angle medium-wide hero shot begins from <Picture 1> inside the supernatural obsidian stage (ENV_E6_STAGE_HOLD) showing the four-armed kajal-black-skinned goddess with luminous white pupilless eyes seated side-saddle upon her nebula-maned violet lion (CHAR_YOGANIDRA_LION_FULL), with all four arms clearly visible: upper-right hand gripping the flaming crimson-magenta sword, upper-left hand holding the glowing cyan-blue lotus, lower-right hand in upright open-palm Abhaya gesture, and lower-left hand in downward open-palm Varada gesture. The camera pushes in with small amplitude at slow speed as the cyan-blue lotus and her starry nebula sari flare brighter with radiant light and a warm cosmic hum while her unbound dark hair floats gently.\noverall_soundscape: A warm, resonant cosmic hum and soft sapphire chime accompany the glowing lotus, ending with a sudden cold mountain wind breath in the final fraction of a second.\nnon_diegetic_music: N/A"}, {"unit_id": "016B", "shot_id": "SHOT 016", "poc_unit": false, "gen_mode": "I2VA", "gen_frames": 107, "local_frames": [0, 84], "global_frames": [2076, 2160], "global_time_s": [86.5, 90.0], "speech_window_s": [0.3, 2.0], "speech_local_frames": [7, 48], "bound_assets": {"environment": "ENV_E1_LOW_HOLD", "midground": [], "characters": ["CHAR_SHIVA_SEATED"], "faces": ["FACE_SHIVA_CLOSED_MED"], "mouth_mode": "LOCKED_CLOSED"}, "h3_payload": {"alignment_header": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.", "integrated_multimodal_description": "[Shot 1] 2D-animated, dark mythological anime style, an extreme close-up shot begins from <Picture 1> framing the slate-blue-skinned ascetic god's face (CHAR_SHIVA_SEATED, FACE_SHIVA_CLOSED_MED) against the freezing midnight snow peak (ENV_E1_LOW_HOLD), centering on his sealed eyelids, closed lips, three horizontal white vibhuti ash stripes on his forehead, and dormant vertical third-eye mark with no spark, while the silver crescent moon and dim 15-percent-luminance cyan water stream on his topknot remain softly out of focus in the upper background bokeh. The camera pushes in with small amplitude at slow speed across local frames [0, 48) and then holds a static shot over local frames [48, 84) (2.00 to 3.50 seconds) as fine snow crystals drift slowly across the foreground bokeh while his face remains completely motionless like frozen stone through the final frame.", "overall_soundscape": "A cold, desolate high-altitude Himalayan wind whispers softly across the snow peak before fading into silence at the end of the shot.", "non_diegetic_music": "N/A"}, "full_prompt_text": "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\nintegrated_multimodal_description: [Shot 1] 2D-animated, dark mythological anime style, an extreme close-up shot begins from <Picture 1> framing the slate-blue-skinned ascetic god's face (CHAR_SHIVA_SEATED, FACE_SHIVA_CLOSED_MED) against the freezing midnight snow peak (ENV_E1_LOW_HOLD), centering on his sealed eyelids, closed lips, three horizontal white vibhuti ash stripes on his forehead, and dormant vertical third-eye mark with no spark, while the silver crescent moon and dim 15-percent-luminance cyan water stream on his topknot remain softly out of focus in the upper background bokeh. The camera pushes in with small amplitude at slow speed across local frames [0, 48) and then holds a static shot over local frames [48, 84) (2.00 to 3.50 seconds) as fine snow crystals drift slowly across the foreground bokeh while his face remains completely motionless like frozen stone through the final frame.\noverall_soundscape: A cold, desolate high-altitude Himalayan wind whispers softly across the snow peak before fading into silence at the end of the shot.\nnon_diegetic_music: N/A"}]}