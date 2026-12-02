# H3 Universal Prompt Rulebook (strict)

Version 2026-11-19 v2 (reverse-engineered from 84 catalog examples + our own renders). Previous version: skill backup h3-prompt-writing_backup_2026-11-19.

Scope: the universal ANIME pipeline (every anime story, reel and episode made with MiniMax H3: stylised 3D CG and 2D anime characters, creatures, mythic settings, action, VFX). Rules are written per character, creature, prop and scene type, never per one story. Named clips (SSV = Shiva Summons Vasuki N1/N2/N3, Reel 1/2, SHOT-903) are only the evidence a rule came from.

How to use: (1) read this file, (2) read `mode-procedures.md` for the mode you are writing (T2VA, I2VA, FL2VA, L2VA, Ref2VA) and follow its steps and worked example, (3) write in the official format from `base-en.txt` / `ref-en.txt`, (4) run section M (hard-fail lint) and the checklist. A prompt that fails any M line is not rendered.

Precedence: official guides decide FORMAT (field names, order, labels, cut and camera phrasing). This rulebook decides CONTENT (what keeps a clip consistent, timed and free of repeat mistakes). Vendor catalog prompts are free-form user requests that MiniMax's hosted service rewrites before generation; never copy their free-form layout into our prompts (see L1).

Status tags (every rule carries one):
- PROVEN = seen in our own renders (clip named).
- STATED = written in an official doc or vendor guide (source named).
- VERIFIED = seen in the H3 catalog videos and checked by the main session against frames, ffmpeg scene scans or speech transcription (ids named).
- OBSERVED = seen by an agent, not yet checked against the file. Do not rely on it alone.
- TO VERIFY = plausible, untested. Test with one clip before a story depends on it.

Sources: anime_studio/MISTAKES_AND_LESSONS.md (sections 9, 12), clips_v4/N2_TAKE1_RESEARCH.md, render_inputs_v4 (N1_SUMMON, N2_RISE, N3_BOW; N2 take 2 seed 9121 = PERFECT), VERIFY_N2_TAKE2_v2, PROMPT_LINT_v1, SSV reviews 2026-11-19, research/h3_prompt_catalog (CATALOG.md, PATTERNS.md, SKILL_REVERSE_ENGINEERING_REPORT.md). Master copy: D:\aai work\anime_studio_merge\research\h3_project_rules.md (copied into the skill as references/project-rules.md).

## A. File layout (a broken layout wastes the whole render)
A1. PROVEN (C6 batch failure). Single line breaks only. No blank line anywhere, no trailing newline. Wan2GP reads a blank line as a second generation request (a whole batch failed in 10 s). This replaces the official "one blank line" between the alignment line and the fields (base-en 2.1) for our runner; keep the alignment line as line 1 and the fields on the next lines.
A2. STATED (ref-en 1). Six Ref2VA sections in the official order with the exact names (`subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music`); one line per label in `subject_definitions` and `retention_analysis`. Base modes use exactly `integrated_multimodal_description`, `overall_soundscape`, `non_diegetic_music` (base-en 2.2).
A3. STATED (ref-en 5.2). Ref2VA `detailed_description` 350-500 words for a generation task (count it; trims must never remove rule-required text). Base modes: no official count; use about 120-180 words per 5 s of video (PROVEN range of our clips) and never fewer words than needed to fill every second (L1).
A4. PROVEN. Builder guards stay on (blank line, picture count vs references sent, word count). Never bypass them.
A5. STATED (fal guide). Total prompt under 7,000 characters.

## B. References and labels
B1. STATED (ref-en 2.2). A picture that only defines a character, prop, scene or texture is cited inside its `<Subject N>` line, never in `summary` or `detailed_description`. A standalone `<Picture N>` exists only for a concrete frame anchor or storyboard.
B2. PROVEN (SSV N2/N3 renumbering). `<Picture N>` numbers follow the exact order the batch sends the files. If a picture is dropped for one clip, renumber that clip's prompt and the builder list together.
B3. PROVEN (N2 take 1 coil; N1 reviews). A reference that shows a pose invites that pose. Say which parts of each reference are used ("body scales and belly colour from <Picture 6>, not its pose") and match the action to the picture rather than fight it.
B4. PROVEN (SHOT-903). Each subject gets ONE design across all its references and all clips of a scene (hood, head, markings, costume, side of asymmetric marks). Check the reference set side by side before writing.
B5. STATED (ref-en 4, 5.3). Every `<Subject N>` listed for a shot in `retention_analysis` is named with its label in that shot of `detailed_description`, and nowhere else.
B6. STATED (ref-en 5.3). At a subject's first clear appearance, describe its referenced features, frame position and current action. Do not trim these to save words.
B7. VERIFIED (E01, F04, E34: 9 images mapped 1:1 to 8 creatures + 1 layout, every mapping held; F22 storyboard image). One job per reference, said once, in plain words: identity, costume, environment, layout, storyboard order. A reference with two jobs is split into two `<Subject N>` uses of the same picture with each job named.
B8. VERIFIED (E24/E25 composite showcase; PATTERNS main check). Do not judge a reference's effect from vendor showcase files that paste the reference beside the output.

## C. Positive wording and dangerous words
C1. PROVEN (N2 take 1 vs take 2). Write what IS shown. A negated noun ("no coil", "never mirrored", "no glow") can make the model draw it. Use positive locks ("the rest of the body stays below the water surface", "kept on that same side in every view"). Exceptions: the fixed ban line "No speech, no voices, no singing." in overall_soundscape, and the fixed cast line (C5).
C2. PROVEN (Reel 2 P1 glowing eyes; SSV SV7). No light, glow, shine, radiant, luminous or golden word in a sentence about a face, eyes or hands; put light on the set. Keep it out of the character definition sentence that describes the eyes too. (N2 PERFECT still had "glowing vertical third-eye mark" in its subject line and rendered fine; N1/N3 removed it. Use the safe form: the mark "as in <Picture 1>", no light word.)
C3. PROVEN (Reel 2 P2). No breath, exhale, sigh, voice or plea cue for a character whose mouth must stay closed; give the sound a non-mouth source (rain on scales) and state "jaws closed" / "lips closed" in the visual sentence.
C4. PROVEN (Q1 "serpents hiss" added two cobras). A sound sentence never names a drawable thing that is not already in the shot, and never carries a visual state.
C5. PROVEN (Q4 extra figures). State the cast with the clip's own labels: "<Subject 1> and <Subject 3> are the only figures in the video". For crowds, give a number and a place ("about twenty villagers stand behind the fence line").
C6. PROVEN (SHOT-903 morph) + VERIFIED (E21: "the A transforms into an apple" was executed literally). No transformation words for characters or creatures: "becomes", "turns into", "transforms", "morphs". The model obeys them. Use them only for an intended object or VFX change, never for a subject's design.
C7. PROVEN (owner era rule). Period scenes carry one era line naming the allowed architecture and objects (for Puranic stories: "Ancient Vedic-Puranic stone architecture only."). Never describe a natural shape with an architectural word (a water mound is never a "dome").
C8. STATED (base-en 4.7, SKILL tips). No abstract praise words ("cinematic", "beautiful", "epic", "stunning", "premium"); describe the visible thing. Exception: the official style tag at the start of [Shot 1] (base-en 4.1: "Cinematic, 2D-animated, ...").
C9. VERIFIED (E40: "the water becomes a miniature ocean" asked for 3-6 s was already an ocean at 0 s). A state change written as a result ("becomes X") can appear from frame 0. Write a change as a visible process with an onset and a time ("in the first half of the shot the surface begins to swirl, then rises into waves").

C10. VERIFIED (E11 costume swap: the original prompt said what swaps AND "glove colours remain unchanged", hid the swap behind a smoke cloud, and the render kept gloves, hats and wands while only the tailcoats swapped; the blind-test prompt missed the glove lock). Change lock for every intended change (costume swap, colour shift, damage, a power-up prop): (1) the exact list of what changes, (2) the exact list of what stays, down to small items (gloves, hats, jewellery, prop colours, which hand), (3) a masking event or an onset time (smoke, a flash on the set, a turn away), (4) the end state held to the end of the shot. A change with no stay-list spreads to neighbouring features.
C11. VERIFIED (E11: "the red curtain closes behind them, transitioning from deep red to deep blue" rendered as the same curtain closing and changing colour). A change of an existing object is written on that same object ("the red curtain closes and its colour deepens to dark blue"), never as a new object arriving ("a blue curtain drops"), which adds geometry.

## D. Anti-morph (owner rule: never again)
D1. PROVEN (Reel 1 SHOT-008, SHOT-903). No start/end frame anchors unless one is an exact edit of the other (same set, same pose family, same design). FL2VA is allowed only under that condition.
D2. PROVEN (SHOT-903 hood lost at 0.8 s). No reference may show a different design of the same subject.
D3. PROVEN (N1/N3 fix) + VERIFIED (E19, F22, E23 identity held through a long one-take, ten cuts and duplicate projections when an identity lock was written). One identity lock sentence in the style opening naming each subject's key features: "...each keeps the same face, head, hood and markings in every frame."
D4. PROVEN (N2 coil fix). Restate body-part and object counts wherever a subject is shown ("one head, one spread hood, one straight neck"; two arms; one prop in one hand).
D5. PROVEN (SV2). Accept a clip only after checking EVERY frame for drift (G1).
D6. VERIFIED (E23: "Multiple figures are only past-frame projections" kept one identity). If the story needs copies of a character (afterimages, clones, reflections), name them as copies of the same subject with their count and place; never as new figures.

## E. Timing, action load and state at cuts
E1. PROVEN (N2 take 2). Every state change has a time inside its shot, and the end-of-shot state is stated ("...and stays raised to the end of the shot").
E2. PROVEN (SV3: "within the first second" landed 2.3 s in). The model performs timed actions LATE. Use "in the first third/half of the shot"; never place a needed state just before a cut.
E3. PROVEN (N2 take 1: 5 actions in 2.3 s, hood opened early, cut 4 frames early). About 2-3 actions per 2-3 s shot; turn background facts into states ("one mound stands") instead of actions.
E4. PROVEN (N2 cuts +1 and -4 frames) + VERIFIED (F17, E34: timed slots landed within about 0.5 s). Requested cut and slot times are approximate (about +-0.5 s). The edit conforms cuts; never promise frame-exact cuts.
E5. PROVEN (N2 take 1 hood). Two shots must agree about every state at the cut (hood folded/open, arm raised/lowered, hand position, prop in which hand).
E6. PROVEN. No vague timing words: "early", "slowly" inside a 1-second window, "before the end", "suddenly" without a time.
E7. VERIFIED (E28: 11 one-second beats became 10 shots of about 1.4 s, in the right order; complex chain aim -> release -> arrow hits bird -> bird falls -> rider catches it held across cuts). Order is reliable; very short slots are stretched and merged. Never plan a shot shorter than 1.5 s for a needed action; 1 s shots only for inserts with no action.

## F. Continuity across clips of one scene
F1. PROVEN (SV6). Write the next clip from the RENDERED last frame of the previous clip, not from the previous prompt.
F2. PROVEN (N1 -> N2). The next clip's first frame decides how the earlier clip must end.
F3. PROVEN (SV4). A fix found in one clip is applied to all sister clips in the same step, with a diff.
F4. PROVEN (SSV staging). Keep a staging sheet per scene and copy it into every clip unchanged: where each character stands, screen sides, side of asymmetric marks, which hand holds each prop, landmark sides, camera side of the axis.
F5. PROVEN (Reel 2 P3). A clip the owner calls perfect is frozen: no edits to its prompt, cues or settings.
F6. VERIFIED (blind test T2/E11: gloves missed on a 256 px sheet, seen at full size). Before writing from a first frame, a rendered last frame or a reference, open it at full size and list the small attributes (gloves, jewellery, marks, prop colours, which hand holds what); each becomes a lock in the prompt (C10, D4).

## G. Checking a render
G1. PROVEN (SV2). Judge actions, cuts and drift from every frame (all-frame sheets), never from every 8th frame.
G2. PROVEN. Check the rendered first and last frame against the sister clips' prompts before writing or rendering them.
G3. PROVEN. Verify any reviewer claim against the file or picture before acting.
G4. VERIFIED (catalog check: E05 "cut to a cliff" was one continuous run; E29 "4 cuts" had 0; dark title cuts in E01/F02 were missed at scene threshold 0.3). Count cuts with ffmpeg scene detection at two thresholds (0.3 and 0.12) AND a 4-6 fps sheet around each candidate; a fast camera move is not a cut, and a dark fade can hide a cut.
G5. VERIFIED (ASR on 11 catalog clips). Check the audio for invented speech with a speech-to-text pass before accepting a no-dialogue clip.

## H. Camera and shot wording (official, base-en 4.2-4.3)
H1. STATED (base-en 4.2). Cuts: "[Shot N] At MM:SS.mmm, the shot cuts to ..."; [Shot 1] has no timestamp; times increase and sit inside the clip length.
H2. STATED (base-en 4.3) + PROVEN (SV5). Camera = motion type + amplitude + speed in natural English: "pushes in with small amplitude at slow speed", "holds a static shot". Allowed types only: zoom in/out, push in/pull out, pan left/right, truck left/right, tilt up/down, pedestal up/down, arc shot, tracking shot, static shot, shake slightly/strongly, POV, roll clockwise/counterclockwise. Never "pulls out slowly" or "slowly tilts".
H3. PROVEN (N2 shot 3, N3 shot 2). Two-shots keep one side of the 180-degree line; name the camera side once per shot.
H4. STATED (base-en 4.2). Use a cut when the viewpoint, scale, subject or time changes a lot; use camera motion when only distance or a slight angle changes.

## I. Reviews before any paid render
I1. PROVEN. Run the guide lint + builder, then at least two independent reviewers (one text model, one image model that sees the reference pictures and the joining frames).
I2. PROVEN. Image reviewers must give evidence (describe each picture, answer each check); a bare "no findings" is not accepted.
I3. PROVEN (owner). Ask the owner before any regeneration or paid run; quality is never traded for speed or cost.

## J. Complex anime scenes (action, camera, story, multi-subject)
J1. PROVEN (N2 3-shot reveal). Story first: write the beat list (who wants what, what changes, what the audience must see) before shots. Each shot serves one beat and ends on a clear state that the next shot picks up (E5, F1).
J2. PROVEN (E3; N2 take 2). One main action per shot, plus at most one secondary motion (camera or environment). Split a complex action into shots by its phases (wind-up, contact, result) and cut on the change of phase.
J3. PROVEN (N2 shot 1) + VERIFIED (F32: a five-step multi-subject path from a reference video kept every step and screen position; E28 hunting chain). Write a complex action as an ordered chain with explicit order words ("First ... then ... then"), body parts, direction and end pose.
J4. PROVEN for framing (N3 hand-on-brow); impact physics TO VERIFY. Contact and impact: name both contact points and the moment (hand on brow, blade on shield), state what holds still at contact, and give the sound of the contact in the same shot.
J5. PROVEN (N2 worm's-eye, frontal close-up, low wide) + VERIFIED (E29, E19, F29). One camera move per shot in official words (H2). A complex camera PATH is one continuous shot written as ordered waypoints (L3). For a complex angle give height, side and lens distance (worm's-eye at wave height; three-quarter rear from behind the right shoulder; top-down; extreme wide from high behind).
J6. STATED (base-en 4.2). Cut, not move, when viewpoint, scale or subject changes a lot (H4).
J7. TO VERIFY (E05 slow-motion leap with a fast camera sweep rendered clean). Fast action: say "fast speed" and "large amplitude" only for the one thing that must be fast; keep everything else static or slow, or the frame smears.
J8. PROVEN (N2 shot 3; axis H3) + VERIFIED (F12, F13, E03 shot/reverse-shot kept both identities over 4-6 cuts). Multi-subject blocking: give each subject a screen side and a height in every shot (screen-left low, screen-right towering), keep the 180-degree line, state who faces whom; in dialogue alternate over-the-shoulder shots from the same side.
J9. PROVEN (N2 shot 3). Scale in numbers ("about ten times his height"), the same across shots.
J10. PROVEN (coil fix). Creature anatomy: counts and what is hidden (one head, one hood, one neck; body below the surface) in every shot it appears; never let a reference pose contradict the action.
J11. VERIFIED (F44: hand-drawn marks multiplied as two people moved closer and changed colour at the kiss; E02/F07 drawn creatures on live hands). VFX can be keyed to an action moment. Place powers and energy on the set or beside the character with a time ("at the moment the palm opens, sparks ring the palm's edge"), never as light words on face, eyes or hands (C2), and never as a change of the character's design (D, C6). Anime power VFX on our characters remain TO VERIFY with one test clip.
J12. PROVEN (N2 shot 1 water collapse). Environment action (storm, waves, collapsing water) gets its own timed sentence, separate from character action.
J13. PROVEN (N1-N3 plan) + VERIFIED (E7). Plan about 2-3 s per shot and 3-4 shots per 8-11 s clip; a shot with a story-critical state needs room for the late-landing effect (E2).
J14. PROVEN (N2 -> N3). One beat may span a clip boundary; end the clip at a clear state (a held pose, a close-up) so the next clip starts from the rendered last frame.
J15. VERIFIED (F22: "face only in close-up; wide shots from the back or rear three-quarter" was obeyed in every wide shot). Framing-by-shot-size rules are followed. For identity safety show faces in medium-close or closer; show wide shots from behind or in silhouette when the face is not the beat. Benefit for identity is STATED (fal page), not measured.
J16. VERIFIED (F29 foam->dunes, E19 droplet->gallery). A match transition (one texture/shape continues into the next place) works inside one continuous shot when the prompt names the matching shapes and the moment. Use it for dream, vision and portal transitions instead of a cut.

## K. From the H3 example catalog (limits and cautions)
K1. STATED (fal guide). Clips 5-15 s at 24 fps, up to 2K; prompts up to 7,000 characters; Ref2VA up to 9 images, 3 video clips (2-15 s each) and 3 audio clips, 12 files total. SKILL.md says 4-15 s; a 4.09 s file exists (F27). Use 5 s as the safe minimum.
K2. VERIFIED (E29: 0 cuts at two thresholds). One continuous, fast, complex camera move (canyon city -> tunnel -> waterfall valley) holds in a single shot. See L3.
K3. STATED (fal guide) + VERIFIED (F17, E34, E28, E21 followed "0-2 s" style slots). Timecoded blocks also order beats; we keep the official "[Shot N] At MM:SS.mmm" format (base-en 4.2), which our renders proved, and put within-shot timing in words ("in the first half of the shot").
K4. VERIFIED (E39 asked 5 s, file 10.21 s; E37 asked 9:16, file 1088x720; metadata). Length and aspect follow the generation settings, not a sentence in the prompt. Set them in settings; check the file after each render.
K5. VERIFIED (B7 evidence). One role per reference kept each subject stable across cuts.
K6. VERIFIED (F06 invented credit names; F02 invented title cards; F18 invented "UNLEASH SPEED" and "ZOOMX CUSHIONING" from a prompt with no words; E14 exactly scripted "PRECISION ENGINEERED" rendered "PRECISION ENGINEERD"; E23 "TRNE"; E34 "TIDE BEHEMOWN"; F17 duplicated, misspelled menu items; E19 mirrored letters when the camera passed behind). Rendered text is unreliable and invented when not spelled out. Story clips carry no rendered text; titles and captions are added in the edit. If text is unavoidable (a sign in the world), quote it exactly (base-en 4.5) and keep it short.
K7. VERIFIED (E26 title/video mismatch, E20 split screen, E24/E25 composites). Vendor showcases can be composites or mislabelled; verify against frames before using a pattern.

## L. Model behaviour learned from the catalog (VERIFIED by the main session, 2026-11-19)
L1. VERIFIED (E01: a one-shot prompt ending "-> Hard cut" gave six extra shots and three invented title cards; F23: a two-sentence "character promo" gave about eight invented shots plus an invented monologue; F02, F06 invented text). Every second of the clip must be written. H3 fills an under-written duration with invented shots, text, speech and props. Rule: the shots' planned lengths add up to the clip length, and the last shot says what holds "to the last frame".
L2. VERIFIED (F17 game UI: five slots 0-2, 2-4, 4-7, 7-8.5, 8.5-10, 10-15 s each landed within about 0.5 s in one shot; E34 five card slots; E21 six slots). Order and approximate time of beats inside one shot are followed. Write within-shot beats in order with "first / then / in the last third" words.
L3. VERIFIED (E29 fly-through, E19 macro-to-poster one-take, F29 macro push into a desert, E05 run out of a forest to a cliff, F24 FPS advance: all 0 cuts at threshold 0.12). A long continuous camera path through changing places holds in ONE shot. Write it as ordered waypoints with the camera verb for each leg; say "one continuous shot" once in the style opening of a base-mode prompt or in the shot sentence.
L4. VERIFIED (E05 I2VA: the first frame was a forest; the asked-for cliff leap was reached by a continuous run that used about 5 of the 10 s). In I2VA, an action that needs a place not in the first frame costs a travel move and time. Either start from a frame already at the place, or write the travel as the first beat with its time.
L5. VERIFIED (F11 FL2VA: end frame reached by about 2 s and held still to 10 s; E07: only a dialogue-box change over 15 s). FL2VA with a short motion text interpolates fast and freezes on the last frame. Write timed intermediate states to spread the motion, and choose a duration that fits the motion (5-6 s for a small change).
L6. VERIFIED (E21). Transformation verbs are executed literally (C6).
L7. VERIFIED (E40, C9). A result-state sentence can be shown from frame 0; write processes with onsets.
L8. VERIFIED (ASR: speech invented in F12, F13, F22, F23, E03, F26, whose published prompts had no dialogue lines or only a premise; none in action/landscape clips E05, E26, E28, E29, E40). Character-centred drama or promo prompts get spoken lines, often in the language the setting implies (Chinese in wuxia/xianxia samples). Every prompt either gives exact dialogue with (Sx) and <d> tags or carries the ban line "No speech, no voices, no singing." Voice-over uses the official "says in an off-screen voiceover" + lips-closed sentence (base-en 4.4). (Caveat: the vendor pages may have dropped dialogue from the published copy.)
L9. VERIFIED (E28, F22, F12). Identity holds across many cuts when each character is defined once with costume and colour words and then referred to by the same label or name; it does not need repetition of the whole description in every shot, but counts and side marks (D4, F4) are repeated.
L10. STATED (fal and evolink page notes) + VERIFIED (E05 slow-motion leap, E19 one-take). Name the peak pose of an action ("at full extension in midair") so the model builds the timing around it.
L11. VERIFIED (vendor prompts are free-form; the official guides describe the rewritten form). The hosted service rewrites user prompts; our runner sends our text as is. Catalog behaviour is rewriter + model. Our prompts are always the full rewritten form (base-en/ref-en), never a free-form request.

## M. Hard-fail lint (run on every prompt; any "no" = fix before review)
M1. Layout: correct fields in order, no blank line, no trailing newline, alignment line first for keyframe modes (A1, A2).
M2. Length: Ref2VA detailed_description 350-500 words; base modes every second covered; under 7,000 characters (A3, A5, L1).
M3. Shots: [Shot 1] untimed; later shots "At MM:SS.mmm" increasing and inside the clip; planned lengths add up; no shot under 1.5 s with a needed action (H1, E7, L1).
M4. Camera: every shot has exactly one camera sentence in official type + amplitude + speed words, or a continuous path of official legs (H2, J5, L3).
M5. Action load: at most 2-3 actions per 2-3 s shot; every state change timed with room; end state stated; states agree at each cut (E1-E5).
M6. Subjects: identity lock in the style opening; counts restated; cast line; screen sides and axis; scale numbers kept (C5, D3, D4, F4, J8, J9).
M7. Words: no negated nouns except the ban and cast lines; no light words by faces/eyes/hands; no transform words for subjects; no result-only state changes; no praise words; no sound naming absent things; no mouth cues for closed mouths (C1-C9).
M8. Sound: overall_soundscape 1-4 sentences of ambience and physical sounds; dialogue only in the description with (Sx) and <d>; or the ban line; non_diegetic_music in instrumentation + tempo + dynamics or N/A (base-en 4.4-4.7, L8).
M9. References: picture order = send order; one job per reference; pose pictures match the action; one design per subject; labels used per shot (B1-B7, D2).
M10. Continuity: written from the previous clip's rendered last frame; staging sheet copied unchanged; sister clips updated; frozen clips untouched (F1-F5).
M11. Text: no rendered text in story clips; any sign text quoted exactly (K6).
M12. Era line present for period scenes (C7).
M13. Every intended change has a change lock: what changes, what stays (small items too), masking event or onset, end state; changes written on the existing object (C10, C11, F6).

## Checklist (tick all before a render)
- [ ] M1-M13 hard-fail lint passed
- [ ] A1-A5 layout, sections, length, builder passes
- [ ] B1-B8 picture citations, numbering, pose vs text, one design, labels per shot, first-appearance features, one job per reference
- [ ] C1-C11 positive wording, no glow by eyes, no mouth cues, sound never names absent things, cast line, no transform words, era line, no praise, processes not results, change locks, changes on the existing object
- [ ] D1-D6 no anchors (or exact-edit FL2VA only), consistent references, identity lock, counts, copies named as copies
- [ ] E1-E7 timed changes with room, end states, action load, cut agreement, no too-short shots
- [ ] F1-F6 written from rendered frames (opened at full size), sister clips updated, frozen clips untouched
- [ ] G1-G5 plan the all-frame, cut and speech checks for the render
- [ ] H1-H4 cut phrase, official camera wording, axis, cut vs move
- [ ] I1-I3 reviews with evidence, owner go
- [ ] J1-J16 beat list, one action per shot, ordered chains, contact points, camera paths, blocking, scale, anatomy, VFX keyed and off the face, environment timing, shot lengths, clip boundaries, framing by shot size, match transitions
- [ ] K1-K7 clip limits, settings over prompt lines, no rendered text, composites ignored
- [ ] L1-L11 every second written, beats ordered, continuous paths as waypoints, I2VA travel cost, FL2VA spread, speech decided, peak pose named, full rewritten form

## N. Beat-locked reels and mode limits (added 2026-11-21, Garuda Narasimha planning; evidence MISTAKES_AND_LESSONS sec 13)
N1. VERIFIED (code: director/build_h3_batch.py:222; Wan2GP f4cfc12 handler text). Ref2VA rows take references only, never a start/end frame; a storyboard <Picture N> guides a shot but does not pin its first frame. Exact openings = I2VA (S) or FL2VA (SE, exact-edit pairs, D1). The 2K IC refiner is Ref2VA-only; FL2VA has the older Regenerate 2K phase 2; I2VA has no refiner.
N2. PLANNED (reviewed by ChatGPT + DeepSeek, not yet rendered). Music-locked cuts shorter than 1.5 s: write each in-clip shot >= 1.5 s, group shots into clips by design phase (2-4 shots per clip), then retime each H3 segment separately in the edit to its exact beat length (frame = round(beat x 72/7) at 24 fps), speed-up <= 2x by frame selection. Fix integer source windows before the render; detect the real cut frames after it (G4) and retime from those.
N3. PROVEN (reviewer confusion 2026-11-21). Every contact sheet sent to a reviewer labels each cell with its role (START / END ref / SET ref) and id.
