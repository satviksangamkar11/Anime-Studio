You are a hostile pre-flight reviewer for ONE paid GPU run (a Colab A100 session, 10 video renders, no second run allowed). Read-only. Find anything that would waste a render or give a misleading test. Paths are relative to D:/aai work/anime_studio_merge (cwd).

Goal of the run: test MiniMax H3 Singularity V2 (pruned, int8) + Pika Turbo 8-step LoRA with ONE Blender reference video (video_prompt_type IV-U) + 2-3 reference images, and the official H3 audio modes: KS (voice muxed inside the reference clip, kept as the output soundtrack) and AS (audio_guide wav kept as soundtrack), versus no audio, and one A/B against the proven pika6 route (row 10). Speaking mouth must follow the voice. Language = English wav only.

Files to read:
1. reel3_pack/results_all_in/DECODED_SETTINGS_all_in.json (decoded Wan2GP settings of all 10 rows, in run order) and reel3_pack/results_all_in/ROW_MAP.md
2. director/colab_batches/reel3_all_in/run.py (on-VM runner, ~80 KB), render_manifest.json; upload_*.py only need a skim (base64 blobs)
3. director/build_reel3_pilot.py, director/reel3_preflight.py, the audio-mode edits in director/h3_director.py and director/build_h3_batch.py, director/test_audio_modes.py
4. gemini_return/fixed/prompts/*.txt used by the rows (006A, 016A, 016A_audio, 014_audio, 013_audio, 001)
5. research/blender_h3/H3_AUDIO_MODES_OFFICIAL_2026-11-15.md (summary of the official docs) and the primary source: D:/aai work/kaggle_h3_test/wan2gp_src/models/minimax_h3/minimax_h3_handler.py (pinned commit bd1ff59; audio_prompt_type rules around lines 77-153, 880-905, 1127-1215)
6. director/run_colab_batch.py (how the batch is run on an A100; it was only ever run on G4 before)
7. Reference clips and audio: reel3_pack/refvideo/*.mp4 (016A_ks, 014_ks, 013_ks carry AAC audio; others video-only), voice_system/unit_audio/en/{016A,014,013}.wav

Check, and say PASS/FAIL with evidence for each:
A. Every row's settings vs the handler's rules: model_type/LoRA pair, steps/solver/shift/CFG, video_length on the 107+17k grid and equal to the reference clip frames, video_prompt_type IV-U with exactly one video_guide, audio_prompt_type KS needs the clip to carry audio and AS needs audio_guide; no start/end frames; no leftover keys that conflict.
B. Row 10 (pika6) is a legal Pika combination (check_combo rules in director/h3_director.py).
C. Prompts: official guidance for kept-soundtrack speech (no spoken words, no language, no supplied-audio wording, sound with the speaking wording), one line, six sections, Video 1/Picture N labels match the number of images; the speaking beat timing (from/to seconds) vs the English wav speech window (016A 0.30-3.88 s, 014 0.40-4.63 s, 013 Brahma 3.01-5.14 s) ; anything in the 'Sound effects only' soundscape line that could fight a kept soundtrack.
D. run.py on an A100: does anything assume a G4 / 16 GB GPU (profile, memory flags, attention), does it write the .wav and .mp4 inputs correctly, does it handle rows in order, copy ALL 10 clips back, handle the second base-model download for row 10, and have dead-man/time limits that fit about 1,300 frames; any place a single row failure could kill the others or lose finished clips.
E. Row ids (SHOT-T0-A/B/C/D-S<seed>) : does any T0-specific logic in the runner/builder treat these differently (e.g. expects another settings shape)?
F. Anything else you believe will waste a render.

Output: a numbered list, most severe first: [BLOCKER|HIGH|MEDIUM|LOW] file:line - problem - concrete fix. Then a verdict line: GO or NO-GO. Be specific; no generic advice.
