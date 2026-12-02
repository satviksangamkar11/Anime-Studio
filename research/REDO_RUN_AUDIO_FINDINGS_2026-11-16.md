# Redo run (12 clips): frame + audio review, 2026-11-16
Frames: all 12 PASS (015A, 011, 010, 002S, 006S, 005S, 012A, 012B, 014, 015B, 016A, 016B).
Audio (faster-whisper small, EN and HI forced, no_speech_prob < 0.3 = real voice):
- OK, English voice matches plan: 011, 014, 015A, 016A.
- OK silent (only "You"/"Thanks for watching" hallucinations at no_speech 0.45-0.6, or empty): 002S, 005S, 010, 012A, 012B, 016B.
- DEFECT 006S: unknown non-English vocal sound (no_speech 0.15) in a shot that should be silent (old 006B final clip: no_speech 0.6 = silent).
- DEFECT 015B: unknown non-English vocal sound (no_speech 0.13); Yoganidra's lips also look slightly parted in frames 2,3,6,7 (prompt says lips closed, listening). My frame pass said "she speaks": that was wrong, it should be silent.
Options (owner decides, costs units): A) redo 006S+015B in a new session (~5-6 units, ~25 min + capacity luck); B) mute those two clips' audio in post and lay ambient/SFX myself (free; 015B lip motion stays, minor); C) accept.
