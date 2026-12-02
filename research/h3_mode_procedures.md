# H3 mode-by-mode writing procedure + worked anime examples

Companion to `project-rules.md` (rule ids below point there). Read the rulebook first, then the part for your mode. Every example is in our runner's layout: single line breaks, no blank lines (A1). Examples marked TEMPLATE were not rendered; the N2 example rendered PERFECT (clips_v4/N2_take2_seed9121.mp4).

## 0. Steps for every mode (do them in order, write each result down)
1. Mode. No media = T2VA. A true first frame only = I2VA. First + last frame that are an exact edit of each other = FL2VA (D1). Last frame only = L2VA. Character/prop/set references, storyboard, reference video or audio = Ref2VA. Our pipeline default for story shots with designed characters is Ref2VA.
2. Settings first: duration (5-15 s, K1), aspect, resolution, fps 24. These live in the settings, not the prompt (K4).
3. Beat list (J1): one line per beat: who, what changes, what the audience must see, end state. One beat per shot (J2).
4. Shot plan table: shot no., start time, length (>= 1.5 s with action, E7; lengths add up to the clip, L1), shot size and angle (height, side, lens distance, J5), one camera move in official words (H2) or a continuous path of legs (L3), main action, secondary motion, end state, sound of the shot.
5. Staging sheet (F4): screen side and height of each subject per shot, axis side, which hand holds what, side of asymmetric marks, scale numbers (J9), counts (D4).
6. Continuity in: the previous clip's RENDERED last frame (F1) and the next clip's first frame (F2).
7. Write the prompt in the mode's format below.
8. Run M1-M12, then the checklist; then reviews (I1-I2) and the owner's go (I3).
9. After the render: all-frame sheet, cut scan at two thresholds, speech check (G1, G4, G5).

## 1. T2VA (text only)
Format: `integrated_multimodal_description:` / `overall_soundscape:` / `non_diegetic_music:` (base-en 2.2), no alignment line.
Procedure:
- [Shot 1] opens with the official style tag and the initial composition (base-en 4.1): "[Shot 1] 2D-animated, cel-shaded anime, ... a low wide shot frames ...". Put the identity lock and the cast line right after the style words (D3, C5), because T2VA has no subject_definitions.
- Define each character once at first appearance with 4-6 fixed look words (hair, costume colours, one prop, one mark) and a stable name; reuse the name, never re-describe differently (L9). Restate counts and side marks where shown (D4).
- Each later shot: "[Shot N] At MM:SS.mmm, the shot cuts to <size, angle> ...", then subjects + positions, then the timed action chain (first/then, "in the first half of the shot"), then the camera sentence, then the shot's sound.
- Every second written; last shot holds its state "to the last frame" (L1).
- Speech: give exact lines with (S1) + <d>[Language] ...</d>, or end overall_soundscape with "No speech, no voices, no singing." (L8).
- non_diegetic_music: instrumentation, tempo, dynamic change in 1-3 sentences, or N/A when the edit adds score (base-en 4.7).

Worked example T2VA (TEMPLATE, 10 s, 16:9, 4 shots: duel on a bridge):
```text
integrated_multimodal_description: [Shot 1] 2D-animated, cel-shaded anime with clean ink outlines and flat colour, at dusk on a long stone bridge over a misty gorge, lit by low orange sky light from screen-right. Kaito, a young swordsman with short spiky black hair, a white haori over a dark blue hakama and one katana, and Rena, a tall swordswoman with a long silver ponytail, a crimson coat and one curved sabre, are the only figures in the video, and each keeps the same face, hair and costume in every frame. A low wide shot from the bridge's left rail frames Kaito small at screen-left and Rena small at screen-right, ten paces apart, facing each other, both blades sheathed. The camera pushes in with small amplitude at slow speed. In the first half of the shot both drop into a low stance with one hand on the hilt; from then to the end of the shot they hold still while their coats move in the wind.
[Shot 2] At 00:02.500, the shot cuts to a tight close-up of Kaito's right hand on his katana hilt at screen-left. The camera holds a static shot. In the first half of the shot his thumb pushes the guard and two finger-widths of steel slide out of the scabbard with a soft metal click; the blade then stays half-drawn to the end of the shot.
[Shot 3] At 00:04.500, the shot cuts to a medium side shot at waist height from the left rail, Kaito on screen-left, Rena on screen-right. First both dash forward; then, at the centre of the frame in the first half of the shot, the katana and the sabre meet edge to edge with a bright spark on the set beside the blades and a sharp ringing clash; then both slide past each other and stop back to back, Kaito now at screen-right and Rena at screen-left, blades held low, to the end of the shot. The camera tracks right with large amplitude at fast speed during the dash, then holds.
[Shot 4] At 00:07.500, the shot cuts to a low wide shot from the same left rail, the gorge mist below. Kaito at screen-right and Rena at screen-left stand back to back two paces apart, both blades lowered. In the first half of the shot a single cut strand of Rena's silver hair drifts down past her shoulder; both stay still to the last frame. The camera pedestals up with small amplitude at slow speed.
overall_soundscape: Wind moves through the gorge and over the stone bridge throughout, with coats flapping, a soft scabbard click, fast footsteps on stone and one sharp steel clash with a short ringing tail. No speech, no voices, no singing.
non_diegetic_music: N/A
```
Why it is written this way: style + identity lock + cast line first (D3, C5); one beat per shot; each change timed "in the first half" (E2) with an end state (E1); the clash is a contact with its sound in the same shot (J4); spark placed on the set, not on faces (C2, J11); sides restated after the pass (F4, J8); every second covered, last shot holds to the last frame (L1); one camera sentence per shot in official words (H2); ban line (L8).

## 2. I2VA (first frame)
Format: line 1 exactly "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced." then the three fields (A1: next line, no blank line).
Procedure:
- [Shot 1] starts from the picture: "the <subject> shown in <Picture 1> remains ..., preserving appearance, clothing, position and the set" (base-en 3.1). Do not re-describe the picture at length; spend words on motion (vendor note on E05, VERIFIED E05).
- Structure: first-frame anchor -> action onset (timed) -> continuous development -> result/end state (base-en 3.1).
- Every action must be reachable from the picture's set; if it needs a new place, write the travel as the first timed beat or change the first frame (L4).
- Name the peak pose of the main action (L10).
- Open the first frame at full size and list its small attributes (gloves, jewellery, marks, prop colours, hands) before writing (F6). Any intended change gets a change lock: what changes, what stays, masking event or onset, end state, written on the existing object (C10, C11).
- More shots are allowed; each new shot must not need a design the picture does not show (B4, D2).

Worked example I2VA (TEMPLATE, 6 s, one shot: a fox spirit leaps from a shrine roof; Picture 1 shows it crouched on the roof ridge at screen-left, moon at screen-right):
```text
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.
integrated_multimodal_description: [Shot 1] 3D CG anime, night, the white three-tailed fox spirit shown in <Picture 1> remains crouched on the shrine roof ridge at screen-left, preserving its white fur, three tails, red ear tips, the roof tiles and the full moon at screen-right; it is the only figure in the video and keeps the same face, fur and three tails in every frame. In the first third of the shot it lowers its chest and its three tails rise behind it. Then it springs off the ridge toward screen-right and reaches full extension in midair in front of the moon, forelegs forward and three tails streaming behind, at the middle of the shot. Then it lands on the neighbouring roof at screen-right in the last third of the shot and stays crouched there to the last frame. The camera tracks right with large amplitude at fast speed, keeping the fox in the centre of the frame.
overall_soundscape: Night wind over the roofs, a tile clicks as the fox pushes off and a soft paw landing on tiles. No speech, no voices, no singing.
non_diegetic_music: N/A
```

## 3. FL2VA (first + last frame, exact-edit pair only)
Format: line 1 exactly "How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the S.SS-second mark of the target video." (S.SS = clip length, two decimals).
Procedure:
- Allowed only when Picture 2 is an exact edit of Picture 1 (same set, same design, small pose/prop/light change) (D1). Otherwise use I2VA or Ref2VA.
- One shot by default (base-en 3.2). The body supplies the PATH, not two picture descriptions: first-frame state -> timed intermediate states -> narrowing differences -> "settles into the pose, spacing and composition established by Picture 2 at the end of the shot".
- Spread the change across the duration with 2-3 timed intermediate states, or the model reaches Picture 2 early and freezes (L5). Short changes get short clips (5-6 s).

Worked example FL2VA (TEMPLATE, 5 s; Picture 2 = Picture 1 edited so the sage's eyes are open and his right palm is raised):
```text
How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 5.00-second mark of the target video.
integrated_multimodal_description: [Shot 1] 3D CG anime, a medium shot of the seated sage in the position and framing established by Picture 1, eyes closed, hands resting on his knees, incense smoke rising beside him on screen-left; he is the only figure in the video and keeps the same face, beard and saffron robe in every frame. The camera pushes in with small amplitude at slow speed. In the first third of the shot his eyelids lift and his eyes look straight ahead. In the middle of the shot his right hand leaves the knee and rises slowly, palm forward, to shoulder height. In the last third the hand stops, the smoke curls past the raised palm, and he settles into the pose, spacing and composition established by Picture 2 at the end of the shot.
overall_soundscape: A quiet stone hall with the faint crackle of an incense stick and the rustle of the robe sleeve. No speech, no voices, no singing.
non_diegetic_music: N/A
```

## 4. L2VA (last frame only)
Format: line 1 exactly "How the reference pictures align with the target video — <Picture 1> (from [Shot N]) aligns with the S.SS-second mark of the target video." (N = the last shot).
Procedure: plausible preceding state -> explicit action path -> gradual convergence in the final shot -> landing on <Picture 1> "at the end of the shot" (base-en 3.3). The opening state must use the same design and set as the picture (D2). Use it for hero landings and end poses that must match a designed final frame.

## 5. Ref2VA (references; our default for designed characters)
Format: `subject_definitions:` / `summary:` / `retention_analysis:` / `detailed_description:` / `overall_soundscape:` / `non_diegetic_music:` (ref-en 1), single line breaks.
Procedure:
- subject_definitions: one line per subject: "<Subject N> is <name> from <Picture a> and <Picture b>: <fixed look words> (<part> from <Picture a>, <part> from <Picture b>)". One job per reference (B7); say which parts are used and "not its pose" when the pose differs (B3); counts and side marks (D4, F4). Pictures used only to define subjects get no own line (B1).
- summary: "[reference generation] A <n>-shot <beat> of <s> seconds." + the beats with labels; no new labels (ref-en 3).
- retention_analysis: one line per label "<Subject N> (appears in [Shot a], [Shot b]): fully_preserved - <what is kept>"; use partially_preserved when only part is shown (ref-en 4.1).
- detailed_description: 1-2 style sentences before [Shot 1] with identity lock + cast line (ref-en 5.2, D3, C5); each shot: size/angle, labels at first appearance with features + position + action (B6), timed action chain, camera sentence, sound; era line at the end for period scenes (C7); 350-500 words (A3).
- overall_soundscape: ambience + physical sounds + ban line; non_diegetic_music: N/A when the edit adds score.

Worked example Ref2VA (PROVEN PERFECT: SSV N2 take 2, seed 9121, 8.1 s, 1440x2560; file render_inputs_v4/N2_RISE.txt). Read it verbatim from that file; what made it work:
- 4 subjects, each from named pictures with the part each picture gives; crescent side stated for front and rear views (F4); the trishula hand fixed (F4).
- Creature counts in the subject line, the retention line and the shots ("one head, two amber eyes, one mouth, one neck"; D4, J10).
- Shot 1 ordered chain "First ... then ... then ..." with the hood state at the end of the shot (J3, E5); Shot 2 starts from that state (hood flares, roar, jaws close, hood stays spread); Shot 3 gives the arm change "within the first second" (it landed at 2.3 s, E2, so later prompts use "in the first half") and "from then to the last frame ... hold still" (E1, L1).
- Hidden body in positive words: "the rest of the body stays hidden below the black water surface" (C1, J10).
- Scale in numbers "about ten times his height" and whole hood inside the frame edge (J9).
- Era line last (C7); soundscape with ambience only.

Worked example Ref2VA (TEMPLATE, 9 s, 9:16, 3 shots: two characters, dialogue, a creature). Pictures: 1 = heroine face sheet, 2 = heroine full body, 3 = guardian wolf full body side, 4 = forest shrine plate.
```text
subject_definitions:
<Subject 1> is Asha from <Picture 1> and <Picture 2>: a young woman with a long black braid over her right shoulder, dark brown eyes, a small red dot on her forehead, a green sari with a gold border and one bronze bell on her left wrist (face from <Picture 1>, full body and costume from <Picture 2>).
<Subject 2> is the guardian wolf from <Picture 3>: one grey-white wolf about three times her height with a single head, two pale blue eyes, a dark grey stripe down its back and a thick neck ruff (body, fur and markings from <Picture 3>, not its pose).
<Subject 3> is the forest shrine from <Picture 4>: a small carved stone shrine on screen-left under banyan roots, moss on the steps and hanging vines, morning mist between the trunks.
summary:
[reference generation] A three-shot meeting of 9 seconds. <Subject 1> steps into <Subject 3> and finds <Subject 2> lying beside the shrine; the wolf raises its head and she speaks to it; it lowers its head to her open hand.
retention_analysis:
<Subject 1> (appears in [Shot 1], [Shot 2], [Shot 3]): fully_preserved - the black braid over the right shoulder, the red forehead dot, the green sari with gold border and the bronze bell on the left wrist are retained.
<Subject 2> (appears in [Shot 1], [Shot 3]): fully_preserved - the single head, pale blue eyes, back stripe, neck ruff and size about three times her height are retained.
<Subject 3> (appears in [Shot 1], [Shot 3]): fully_preserved - the stone shrine on screen-left, banyan roots, mossy steps and mist are retained.
detailed_description:
The target video is 3D CG anime in a tall portrait frame, soft morning light falling through banyan leaves from screen-right with drifting mist. <Subject 1> and <Subject 2> are the only figures in the video, and each keeps the same face, hair, fur and markings in every frame.
[Shot 1] A low wide shot at knee height from screen-right frames <Subject 3>, the carved stone shrine under banyan roots on screen-left with mossy steps and hanging vines. <Subject 2>, the grey-white wolf with one head, pale blue eyes, a dark back stripe and a thick neck ruff, lies curled on the ground at screen-right in front of the shrine, eyes closed. <Subject 1>, the young woman with a long black braid over her right shoulder, a green sari with a gold border and one bronze bell on her left wrist, walks in from the lower-left edge in the first third of the shot and stops at screen-left, small beside the wolf, which is about three times her height; she stays still to the end of the shot. In the last third the wolf's eyes open. The camera pushes in with small amplitude at slow speed. Her bell gives one soft ring as she stops.
[Shot 2] At 00:03.000, the shot cuts to a medium close-up over the wolf's left shoulder toward <Subject 1> at screen-left, facing screen-right toward the wolf. The camera holds a static shot. In the first half of the shot she raises her right hand to her chest, open palm forward, and the young woman with a calm, low voice (S1) says: <d>[English] I came alone. I mean you no harm.</d> She closes her lips and holds the pose to the end of the shot.
[Shot 3] At 00:06.000, the shot cuts to a medium side shot from screen-right at her chest height: <Subject 1> on screen-left with her right hand held out, palm up, and the single head of <Subject 2> on screen-right. In the first half of the shot the wolf lowers its head until its muzzle rests in her open palm, its pale blue eyes half closed; both then stay still to the last frame while mist drifts past <Subject 3> behind them. The camera trucks left with small amplitude at slow speed, keeping her on screen-left and the wolf on screen-right. The wolf breathes out once through its nose against her palm.
overall_soundscape:
Birdsong and dripping water fill the misty forest throughout, with soft footsteps on moss, one small bell ring and the rustle of fur.
non_diegetic_music:
N/A
```
Notes: one speaker, one exact line with (S1) and <d> (base-en 4.4, L8), lips closed after the line; the wolf's breath has a nose source, no mouth opening (C3); "not its pose" on the creature picture (B3); sides kept across the over-the-shoulder cut (J8); labels used only in shots where retention lists them (B5).

## 6. Patterns for hard anime asks (pick the matching one)
- Complex fight move (one move, many phases): split by phase into 2-3 shots (wind-up close-up, contact medium, result wide), cut on the phase change (J2), contact sound in the contact shot (J4).
- Long camera path (fly-through, chase, reveal): ONE shot with ordered legs: "The camera dives toward ..., then tracks right with large amplitude at fast speed along ..., then pedestals up into a wide reveal of ..." (L3, J5). Give each leg a place and a part of the clip.
- Transformation of a power or object (VFX): an onset time, a process verb, the place on the set, the end state (C9, J11); never a design change of a character (C6).
- Big creature reveal: state what is hidden in positive words, counts per shot, scale number, whole head inside the frame edge (J9, J10, N2).
- Two-character dialogue: shot/reverse-shot from the same side of the axis, one line per shot, (S1)/(S2) stable, lips closed after each line (J8, L8, base-en 4.4).
- Dream/vision/portal change of place: a match transition in one shot (J16) instead of a cut.
- Copies (afterimages, clones, reflections): name them as copies of the same subject, with count and place (D6).
- Crowd: a number and a place, the main subject's side and size, crowd motion as a state (C5, E3).
