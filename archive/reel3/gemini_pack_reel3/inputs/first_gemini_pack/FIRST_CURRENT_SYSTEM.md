# How my pipeline works today (context for the analysis)

Product: vertical 9:16 reels, 24 fps, flat/cel Indian-mythology anime look, three language versions (Hindi, English, Marathi) from one master picture timeline. Reel 1 (Kalika Puran) is finished: 72.8 s, 10 shots. Reel 2 is next.

Production chain: story -> script (hook, pacing rules) -> voice (ElevenLabs, natural speed, no speed-up) -> one **timeline lock** (integer frames at 24 fps; every shot length is 17n+5 frames, 107..345 frames = 4.5-14.4 s; cuts can snap to the music beat within half a frame) -> routes and keyframes (Flow / Nano Banana start and end pictures per shot; each shot is generated from a start picture A and an end picture B, with B made as an edit of A) -> video clips (MiniMax H3 on Wan2GP, Google Colab G4, one shot at a time, one shot first as a canary) -> clip QA (motion, identity, new-object checks) -> assembly (ffmpeg, captions burned in Devanagari font, music mixed in Ableton, delivery loudness -14 LUFS integrated, true peak -1 dBTP) -> per-language exports r1, r2 ...

Sound: the video model makes the sound effects itself (kept); music is composed in Ableton Live + Serum and cut to the timeline; voice-over in three languages.

Guesses I want to calibrate with your analysis (all uncalibrated):
- blocking limits per shot: walking speed cap 0.5 frame-heights/s (slow 0.25); pose change >= 1.0 s; turn 90 degrees >= 1.0 s and 180 degrees >= 2.0 s; at most 3 moving characters; continuity tolerance 0.05 frame-heights between shots
- video prompt length 25-40 words per clip (the proven reels use 300+ word prompts)
- hard cut about every 7 s; reel length 60-70 s
- hook rule: strong change in the first 2 s (optional for some reels)
- captions: at most 6 words, burned in; the owner wants bottom safe margin 35% of the height and top 14% blocked
- cut-to-beat snapping tolerance +-20.83 ms
- clip QA flicker limit 0.1 (placeholder)

What I could not measure: pose/turn timing, original resolution, views/likes, which generator each creator used.
