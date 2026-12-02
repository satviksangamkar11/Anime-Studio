1. **[BLOCKER]** `director/run_colab_batch.py:70-72` — The final download requires `/content/out/FILES.txt`, but `director/colab_batches/reel3_all_in/run.py` never creates it. After rendering, the fetch fails before downloading the clips. **Fix:** have `run.py` write `FILES.txt` listing every output path before it finishes, or change the fetcher to enumerate the row directories.

2. **[HIGH]** `director/run_colab_batch.py:119` — The “copy each finished clip home” path parses IDs with `SHOT-[0-9A-Za-z]+`, which stops at the first hyphen. For `END SHOT-T0-A-S1051 rc=0`, it captures `SHOT-T0`, which is not a manifest ID; none of these T0 rows get copied during the run. If the VM is lost before final download, finished clips are lost. **Fix:** allow hyphens in the captured ID and match against expected IDs.

3. **[MEDIUM]** `gemini_return/fixed/prompts/013_audio.txt:1` — The speaking beat is 2.80–5.30 s, while the supplied English speech window is 3.01–5.14 s. This cues Brahma to move his mouth before and after the voice. **Fix:** set the speaking beat to 3.01–5.14 s and keep the surrounding non-speaking action outside it.

4. **[MEDIUM]** `gemini_return/fixed/prompts/016A_audio.txt:1`, `014_audio.txt:1`, `013_audio.txt:1` — The kept-soundtrack prompts say “Sound effects only” and describe generated ambience, rustles, chimes, and wind. That conflicts with the intended voice-containing soundtrack and could muddy the audio-mode comparison. **Fix:** remove the “Sound effects only” soundscape and sound-generation cues from KS/AS prompts, or explicitly keep any visual action cues from implying new audio.

**Coverage**

- **A — PASS.** All ten rows use the intended model/LoRA pair and matching steps, solver, shift, CFG, and one phase. Frame counts are 107/124/141 on the 107+17k grid and match their reference clips per the preflight’s frame check. Each row has `IV-U`, one `video_guide`, 2–3 images, no start/end frames, and no conflicting leftover settings. KS rows use audio-bearing clips; AS rows use `audio_guide`; no-audio rows have neither.
- **B — PASS.** Row 10 is the standard pruned Ref2VA model with its matching Pika Ref2VA adapter, `pika_renoise`, six steps, shift 12, one phase, CFG 1, and empty custom sigmas/skipping. It satisfies `check_combo`.
- **C — FAIL.** Prompts are single-line and have matching `Video 1`/`Picture N` labels, with no supplied-audio or language wording. The 013 speech timing is off; kept-soundtrack prompts also request sound effects.
- **D — FAIL.** The batch runner’s final download cannot work without `FILES.txt`; its T0-ID parser also defeats per-row copies. The runner selects profile 5 and has no visible G4/16 GB or attention-specific assumption; it checks that the requested GPU matches the session, continues after individual row failures, and runs rows in order. The second model is handled by each row’s settings. The configured per-row and batch limits allow about 1,300 frames, but they do not fix the output collection failure.
- **E — FAIL.** T0 IDs are accepted by the builder, but the runner’s ID parser does not handle their hyphens.
- **F — No additional blocker found** in the reviewed settings and runner paths.

**Verdict: NO-GO** until findings 1–3 are fixed; finding 4 should also be resolved so the kept-soundtrack comparison tests the intended modes.
