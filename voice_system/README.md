# voice_system

Reusable voice and word-maths tools for the Anime-Studio series (Reel 3 now; later reels reuse the same voices and rules).
No network calls, no ElevenLabs calls, no API keys. Python stdlib + numpy + soundfile, ffmpeg/ffprobe on PATH.

## Purpose
Each line is a timed window (the pack's speech window). A line fits only if
words <= window x voice pace. The project cap is 3.20 words per second.
Each voice has a measured net speech pace per language.

## Folder layout
- voices\voice_registry.json: voices (narrator, brahma, yoganidra) x languages (en, hi): voice_id, status, prompt, pace.
- reels\<reel>\lines.csv: unit,speaker,lang,line,window_s (one row per line).
- wordmath.py: budgets and verdicts; writes reports\<reel>_word_maths.md and .csv.
- calibrate.py: measures a voice's net pace from clips; --write updates the registry.
- reports\: generated reports (regenerate, do not hand-edit).
- test_voice_system.py: pytest checks.

## Regenerate the report
    python wordmath.py --lines reels\reel3\lines.csv --out-dir reports
Exit code 1 if any line is over the cap (words > window x 3.20).
Verdict order: OVER cap > OVER voice > tight (zero slack) > fits.

## Add a new reel
1. Make reels\<reel>\lines.csv with columns unit,speaker,lang,line,window_s.
2. Run wordmath.py --lines reels\<reel>\lines.csv. The reel name defaults to the folder name.

## Add a new voice
1. Add an entry under voices in voice_registry.json for each language (en, hi), with model_id eleven_v3.
2. Keep status "pending" until the pre-lock checklist below passes.

## Calibrate a voice
    python calibrate.py --voice brahma --lang en --clips <folder or files> --text-file line.txt --write
Speech seconds = clip duration minus silences (ffmpeg silencedetect, -38 dB, 0.25 s).
Without --write it only prints the table and the median.

## Pre-lock checklist (per voice, per language)
- Measured pace >= the required words/s of its lines (see the report).
- Names pronounced correctly (Shiva, Brahma, Daksha, Yoganidra, Vishnumaya, Mandara, Ambika).
- The voice sounds different from the other voices.
- Hindi is measured separately: Hindi runs slower. Never trust English pace for Hindi.
- Pace is measured per speaker AND per language. A pace is never shared across languages.
