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
