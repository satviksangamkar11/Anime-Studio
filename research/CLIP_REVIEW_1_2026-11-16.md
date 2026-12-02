# Clip review 1 (read-only), 2026-11-16

Scope: 5 clips, 768x1344, 24 fps. No edits to code, prompts or clips. No Colab calls.
Method: ffprobe; contact sheets every 12 frames (0.5 s); full-size frames; spec read from gemini_return/fixed/prompts and blender_kit/units_v2; Whisper small (CPU int8) on 16 kHz mono audio; RMS per 0.5 s for the audio timing.
Limits: I could not listen to the audio. Whisper timestamps are coarse, so timings come from the RMS profile. Lip movement of the central Brahma face was checked only at 0.5 s steps.

## Probe

| Clip | Video | Frames | Video length | Audio | Spec length (prompt/units_v2) |
|---|---|---|---|---|---|
| SHOT-001 (unit 001) | 768x1344 24/1 | 141 | 5.875 s | aac 2ch 5.975 s | 5.66 s kept (136 frames) |
| SHOT-013B | 768x1344 24/1 | 141 | 5.875 s | aac 1ch 5.856 s | 5.60 s (013_audio) / 5.875 s (units_v2 013B) |
| SHOT-006R | 768x1344 24/1 | 107 | 4.458 s | aac 2ch 4.558 s | 4.18 s (101 frames) |
| SHOT-016R | 768x1344 24/1 | 141 | 5.875 s | aac 2ch 5.975 s | 5.875 s (141 frames) |
| SHOT-002 | 768x1344 24/1 | 124 | 5.167 s | aac 2ch 5.267 s | 4.60 s (111 frames) |

## Speech and audio

- SHOT-001: Whisper "Thank you for watching!" nsp 0.57 = hallucination, not speech. RMS -17 to -20 dB at 4.5-5.5 s (wind), -28 dB spike at 2.5 s.
- SHOT-013B: "Vishnumaya I bow for the world's welfare." nsp 0.24 = real line. RMS: digital silence 0-3.0 s, speech 3.0-5.0 s, tail to 5.5 s. Line placement matches the 3.0-5.0 s brief.
- SHOT-006R (silent unit): Whisper "年轻活" (lang zh 0.89) nsp 0.27, so below the 0.5 hallucination cut. RMS is continuous: -18 to -25 dB from 0 to 2.5 s, -26 to -29 dB from 3.0 to 4.5 s. Digital silence is not present.
- SHOT-016R (silent unit): "Thank you for watching!" nsp 0.61 = hallucination. RMS -17 to -24 dB at 0-3.0 s, -10 to -14 dB at 3.5-5.0 s (roar).
- SHOT-002 (silent unit): " You" nsp 0.49 over 0-2 s, just under the 0.5 cut. RMS -13 dB at 0-0.5 s, falling to -40 dB by 5.0 s. Likely noise, but not clean.

## Per clip

### SHOT-001 (unit 001): MINOR
- Frost snap is late. Spec: frost on the petal at 1.40 s. Frames 30-41 (1.25-1.7 s) show a plain pink petal. Frost is first seen between about 2.0 and 2.5 s (sheet frame 48 pink, frame 60 frosted).
- Audio ends abruptly. Wind is still at -11 dB RMS in the last 0.5 s (5.5-5.97 s) with no tail.
- Seen OK: Kamadeva (crown, bow, garland, navy dhoti) and Rati (high bun, ochre sari, jhumka) in the right places. Gold and pink petal and frost fragments at the end. No duplicated limbs or faces seen at 0.5 s steps.
- Not checked: full-size frames 1 and 3 (extracted, not viewed).

### SHOT-013B: REDO
- Wrong version or missing changes. blender_kit/units_v2/013B.json (owner split 2026-11-16) asks for a worm's-eye reveal at 24 mm, Yoganidra growing from 1.0 to 3.5 (done by frame 100) and a roar at frames 70-95. The clip shows none of these: Yoganidra is the same size at frame 0 and frame 140, the lion mouth stays closed through the 0.5 s sheet, and the camera is not low. The clip matches the older 013 audio prompt instead. Owner to confirm which version to render.
- Speech passes: the English line is present at 3.0-5.0 s, and the central face opens its mouth at about 4.5 s (sheet). Side faces: not verified at full detail.
- Passes: Brahma kneeling, two arms with palms joined at 0 s and 3.0 s, three crowned faces, no duplicated limbs seen. Yoganidra has four arms, bare white eyes, lion, sword and lotus.
- Duration: clip 5.875 s; 013_audio spec says 5.60 s.

### SHOT-006R (unit 006A redo, silent): REDO
- Not silent. Continuous audio at -18 to -29 dB RMS across the whole clip, plus a non-English Whisper fragment (nsp 0.27). Silent clips must have no speech or murmur. Likely the sages' murmur or a noise bed. Remake silent, or remove the audio track.
- Picture passes: Brahma seated on the lotus, four arms (blue lotus upper-left, scroll upper-right, mala and kamandalu lower), three visible faces, no crown issue. Daksha standing lower-right: bronze skin, grey topknot, beard, saffron, bare head, no crown. Sages in the midground with lips closed (not checked at full detail).
- Duration: clip 4.458 s; spec 4.18 s (101 frames). Ending: Daksha's head inclines slightly at frame 106 (lighter than the spec's 2-4 s beat, not clearly visible at 0.5 s).

### SHOT-016R (unit 016C redo, start and end frames, silent): MINOR
- Roar and extra arrival early. Lion mouth is already open at 3.5 s (spec 4.00-5.40 s, with the roar sound at 4.20 s). RMS roar starts at 3.5 s. Tiny Brahma is visible at lower-left by 2.0 s (spec 2.40 s).
- Passes: start is four arms, bare head, white pupilless eyes, lion calm. Growth to five faces, crown, many arms, mandala, lightning and the columns vanishing at about 3.5 s. Final frame (frame 140) matches the colossal end form with lion mouth closed and tiny Brahma lower-left. No speech (Whisper hallucination, nsp 0.61).
- Growth starts visibly by frame 24 (1.0 s), roughly as spec (1.20 s).

### SHOT-002 (unit 002, silent): REDO
- Framing drifts far beyond the spec. Spec: a 5% push-in and an end in "a slightly closer high-angle wide framing". Frame 0: Shiva about 17% of frame height. Frame 123: about 75%, a close-up with the shoulders filling the lower half. The change is continuous (no jump), but the amount is about four times the spec.
- Audio: loud bed at the start (-13 dB at 0-0.5 s), Whisper " You" nsp 0.49 over 0-2 s. Silent clip, so re-check by ear or remove the start bed.
- Duration: clip 5.167 s; spec 4.60 s (111 frames).
- Passes: slate-blue Shiva, eyes closed, third-eye mark, three ash stripes, crescent moon on topknot, green cobra, tiger skin, Kailash behind. No flicker or duplicated limbs seen at 0.5 s steps.

## Log lines
Appended to D:/aai work/anime_studio/PROJECT_LOG.md (one per clip): see the log.
