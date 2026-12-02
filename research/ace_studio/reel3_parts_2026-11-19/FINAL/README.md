# Reel 3 FINAL (ACE route) - for owner verify, 2026-11-19
Music: R3P_full_s5130 (owner froze it), 4 ACE parts joined on the 130 BPM grid (see ../RESULTS.md).
Ducking (tools/duck_mix.py): music at -24 LUFS before mix; 0.5 dB duck + 6 dB dip of 1-4 kHz only while the voice speaks (30 ms attack, 300 ms release).
Gates (F3): EN voice over music 5.6 dB (2-8 ok), 1-4 kHz 8.5 dB (>=8 ok); HI 6.6 dB, 9.1 dB.
Loudness: VOICE_MUSIC EN -14.2 LUFS, HI -13.7 LUFS, peak -1 dBFS; MUSIC ONLY -14 LUFS.
Master: ffmpeg loudnorm, NOT the owner's Pro-L 2 preset (blot RULE 67). For the published master, run the two VOICE_MUSIC wavs through Pro-L 2 'master l2.vstpreset' in Ableton.
Voice: reel3_score/stems_v8/voice_<lang>.wav. Picture: reel3_score/mixb/picture_only_<lang>.mp4.
Files: FINAL_REEL3_<EN|HI>_ACE_s5130.mp4 (+ _phone.mp4), R3_FINAL_VOICE_MUSIC_<EN|HI>.wav, R3_FINAL_MUSIC_ONLY.wav/.mp3, R3_MUSIC_DUCKED_<EN|HI>.wav (music bus after ducking, for Ableton).
