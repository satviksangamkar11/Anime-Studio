# Clip review 2 (units 003, 004, 005, 006B), 2026-11-16

Read-only review. No code, prompt, clip or Colab changes. Frames in `reel3_results/frames_review/`.

## Method
- ffprobe: all four clips are 768x1344, 24 fps, yuv420p, and each has an audio stream.
- Frames: 0.5 s contact sheets (4 per row, 330 px) plus full-size start, middle and end frames. Frame-exact frames were pulled with `select=eq(n,...)`.
- Speech: faster-whisper `small`, int8, CPU, on the mono 16 kHz audio.

## Measured vs spec
| Unit | Frames / length | Spec (kept) | Note |
|---|---|---|---|
| 003 | 141 / 5.975 s | 132 / 5.50 s | 9 frames (0.4 s) longer than spec |
| 004 | 192 / 8.10 s | 188 / 7.82 s | 4 frames longer |
| 005 | 175 / 7.39 s | 159 / 6.62 s | 16 frames (0.7 s) longer |
| 006B | 107 / 4.56 s | 96 / 4.00 s | 11 frames (0.5 s) longer |

Audio: all four have an audio track that is not digital silence (mean -17.8 to -26.5 dB; max -2.4 to -11.3 dB). Whisper found no speech. Its only segments were low-confidence hallucinations (003: "You", no_speech_prob 0.54; 006B: "Thanks for watching!", no_speech_prob 0.60). 004 and 005 had no segments. The clips are not silent as the brief says. I did not identify what the audio is (bell, SFX or murmur) by ear, so it needs a listen before you accept "no murmur".

## 003 (Brahma, Shiva ghost)
- Brahma: three crowned bearded faces, scroll and blue lotus visible at 0.0 s and through the middle. Only two hands are visible in the frames, so the 4 arms in the spec cannot be confirmed.
- Shiva ghost: upper-right, translucent, present 0.0 to about 3.0 s. Fading by 3.5 s and gone by the end frame. This matches the 3.80 to 5.50 s dissolve in the spec.
- Push-in and close-up at the end: end frame is a tight close-up of the three faces, matching the Ending state.
- No flicker, melt or duplicated faces seen at 0.5 s steps.

Verdict: **MINOR**. Usable. Duration is 5.98 s against 5.50 s. Four arms are not visible in any sampled frame. Audio is present but not identified.

## 004 (lotus, frost)
- 0.0 s: Brahma standing full-length on a blue lotus, four arms (lotus, scroll, cupped hands), three faces. The spec opening is a high-angle medium close-up above the lotus, so the start is wider than the spec. The camera pushes in from about 0.5 s.
- Golden lotus projection above cupped palms from about 0.5 s.
- Frost on the arrow and lotus from about 2.5 to 3.0 s, fully rimed by about 5.5 to 6.0 s. The spec ramp is 2.2 to 5.4 s, so it runs a little late, but it is close.
- End (8.10 s): lotus and arrow encased in cyan rime, frost on the palms, faces cool-toned, Brahma gazing down. Matches the Ending state.
- No flicker, duplicated limbs or text seen.

Verdict: **MINOR**. Usable. Opening framing is wider than the spec (full figure, not high-angle medium close-up). Duration 8.10 s against 7.82 s. Frost ramp about 0.3 to 0.6 s later than spec.

## 005 (look up, lotus constellation)
- 0.0 s: Brahma full-length, rear three-quarter, four arms (lotus, scroll, kamandalu, rosary), in the golden columns. The spec opening is the lower third, so this framing does not match.
- 1.0 to 3.5 s: he lifts his heads and looks up; the camera tilts up into the starfield. Four arms and three crowns are visible at about 3.7 s.
- About 4.0 to 5.5 s: the blue lotus constellation forms in the sky above the arch.
- End (7.39 s): the lotus constellation sits above a gold arch. The top edge of the arch is a hard horizontal line, and the constellation panel above it is a separate dark shape. In the end frame there is a visible seam at the arch top, roughly 50% down the frame (about y 670 of 1344). This is what I saw; I did not check other frames for it at full size.
- Brahma's crowned heads are in the lower foreground at the end, looking up. Matches the Ending state apart from the seam.

Verdict: **REDO**. Visible seam at the arch top in the end frame (about 6.6 to 7.4 s), where the sky lotus meets the arch. Also: opening framing is full-length, not the lower third (0 s); duration 7.39 s against 6.62 s.

## 006B (Daksha, Brahma)
- Frame-exact frames at 2.29 s (frame 55) and 3.75 s (frame 90), plus 0.5 s steps from 0.0 to 4.0 s: Daksha is sharp, centre-right, in close medium. Bronze skin, grey topknot, grey beard, red-gold tilak, rudraksha mala, no crown. Matches subject 1.
- Left foreground: a blurred, bearded man in profile with a cream-white shawl with gold edging. He has no visible crowns or three faces, so I cannot confirm him as Brahma (the spec's blurred shoulder).
- Hand: Daksha's raised hand moves through the clip. Light glints on his cheek. The end frame (4.56 s) is a tight close-up of Daksha's face with the blurred shoulder at the left edge. Matches the Ending state.
- **Prompt and plate CONTRADICT (as you noted).** The clip follows the prompt: Daksha sharp centre-right, Brahma blurred foreground. The plate `LOOK_PLATE_006B__final.png` shows the opposite: Brahma seated on a lotus, sharp and centre-right, with three faces, four arms and kamandalu; Daksha's back at left.
- Extraction discrepancy: a seek-based middle frame (`full_006B_mid.png`, about 2.28 s) shows the plate composition (seated Brahma on a lotus). Frame-exact frames 55 and the 1.5 to 3.0 s sheet at 6 fps show only Daksha. I could not reproduce the seated Brahma in the clip itself. Either the seek-based extraction is wrong or the clip differs from what the frame sequence shows. Recheck with frame-exact extraction before deciding.

Verdict: **MINOR**. Usable as the prompt describes it. Duration 4.56 s against 4.00 s. The plate and prompt disagree, so the owner must decide which one is right before any redo. The left figure is not confirmed as Brahma. The audio is present but no speech.

## Files
- Contact sheets and full-size frames: `D:\aai work\anime_studio_merge\reel3_results\frames_review\` (sheet_003/004/005/006B.jpg, full_*_start/mid/end.png, full_006B_f55.png, full_006B_f90.png, sheet_006B_1.5-3.0s.jpg).
- Spec files: `D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\003.txt`, `004.txt`, `005.txt`, `006B.txt`; plates in `gemini_return\fixed\look_plates\`; unit JSON in `blender_kit\units_v2\`.

Not checked: the blender_kit/units_v2 JSON beyond 006B (only 006B was read), and the spec for each unit beyond the prompt text.
