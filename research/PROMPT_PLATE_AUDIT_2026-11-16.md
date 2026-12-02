# Prompt vs start-plate audit, 2026-11-16 (read-only)

Scope: first frame described by prompt (opening scene, subject_definitions, who is where, pose, arm and face counts, props, set) vs the look plate PNG. Nothing edited, nothing run on Colab.

## Plated units

- 003 OK: Brahma centre, three faces, scroll upper-right, lotus upper-left; Shiva silhouette upper-right, as the prompt says.
- 004 CONFLICT: prompt says "high-angle medium close-up" and "lower two hands cupped together at chest height"; plate shows a full-figure eye-level standing shot with the cupped hands at waist level.
- 005 OK: rear three-quarter view, lotus and scroll upper hands, kamandalu and rosary lower hands, column set all match.
- 007 OK: Daksha centre foreground, topknot, bare head, palms joined; rishis midground behind with palms raised.
- 009 OK: Brahma standing on a lower-right valley ledge, four arms with the four props, Mount Mandara behind.
- 010 CONFLICT (props): prompt lists scroll, lotus, rosary and two interlaced lower hands only; plate shows a golden kamandalu water-pot held in the lap by a lower hand.
- 011 CONFLICT (framing): prompt says "tight 85mm close-up ... from chest"; plate is a knee-up medium shot with the rock summit and sky visible. Kneeling, three faces, two arms joined, golden sky: match.
- 012A OK: Yoganidra four arms with sword upper-right, lotus upper-left, Abhaya and Varada lower hands, lion, columns, reflective floor. Plate adds lightning, galaxy and an eclipse halo, which the prompt does not name (extra set, not a contradiction).
- 013 OK: Brahma kneeling lower-right, three faces, two arms joined, no objects; Yoganidra on lion upper-left, four arms, columns and reflective floor.
- 015A CONFLICT (multiple): prompt names Brahma only, "high-angle", gaze "upward-right toward Yoganidra"; plate shows Brahma at eye level looking forward, and a blurred Yoganidra on her lion in the upper-right background, a second character the prompt never places in this frame.

## Unplated units (prompt check, no plate)

- 008A OK: Daksha only, no crown mention, seated; mode none (speaking false). Silent line is added by build_reel3_pilot.py (lines 73, 267).
- 008B OK: Daksha only, eyes and lips closed; mode none. Silent line added by builder.
- 012B OK: Yoganidra, four arms named with their hands; mode none. Silent line added by builder.
- 014 OK: Yoganidra close-up (upper chest to crown), "crown" appears only for the oculus halo; mode AS (speaking true, audio windows present).
- 015B OK: Yoganidra tight close-up, single character; mode none. Silent line added by builder.
- 016A OK: Yoganidra four arms named; mode AS (speaking true, audio windows present).
- 016B OK: Shiva only, lips closed; mode none. Silent line added by builder.

Pattern (a) failure: speaking units with three-faced Brahma lack the phrase "only the central face moves its lips" in both the visual and audio prompts: 011, 011_audio, 013, 013_audio, 015A, 015A_audio, 015AB, 015AB_audio. Those are CONFLICT for pattern (a) (011 and 013 already rendered). 014 and 016A are Yoganidra single-face speakers and do not need the phrase.

## Verdicts

OK: 003, 005, 007, 009, 012A, 013 (opening scene only), 008A, 008B, 012B, 014, 015B, 016A, 016B
CONFLICT: 004 (framing, hands), 010 (kamandalu prop), 011 (framing), 015A (second character, gaze, angle), 011, 013, 015A (lips phrase missing in prompt)

TOTAL conflicts: 4 plate conflicts (004, 010, 011, 015A) + lips-phrase missing on 011, 013, 015A (013 is OK on the plate check, so it is a separate prompt fix)

Background (not in this list): 006B was the known conflict.
