# Owner's ACE research: what is missing (checked 2026-11-19)

Input: the owner's "ACE-Step / ACE Studio complete resource directory". Focus: Reel 3 audio and reverse-engineering reference songs (owner sends the song list later).

## 1. Section 10 "identify your API" is already answered (our own runs)
- Endpoint: https://api.acemusic.ai, both modes work through the official acestep skill: completion `/v1/chat/completions` and native `/release_task` + `/query_result` (ACE_MUSIC_API_NOTES.md, ACE_REEL3_RESULTS.md).
- Model used so far: ACE-Step 1.5 turbo (R3_OUTPUTS.md). XL / base availability on this host: not checked yet (research agent section A).
- Auth: Bearer key, read only from the skill's config.json. Health check OK on 2026-11-18. 12 generations done, no billing text in any response.
- Still unknown: rate limit, cost per call, WAV/FLAC output on the host (we only got MP3 128 kbps so far), whether the edit tasks (cover/repaint/lego/extract/complete) are enabled.

## 2. Conflicts with owner rules in the research text
- Examples A, C and the caption example use bansuri/flute: owner rule says no flute.
- "low male choir", "wordless choir": owner rule says no chants or sung hooks. Test choir only as a pad if the owner asks.
- Example F ends with "no melodic instruments": ACE has no negative field; negations can summon the thing (skill rule C8). Write the replacement instead.
- Caption examples are comma tag lists; our measured rule is prose of 40-110 words, most important first (skill C2-C4).
- Natural-language mode (sample_mode) gives the LM full freedom, so it is useful only for exploration.

## 3. Reverse-engineering + sample extraction: MOVED
Owner 2026-11-19: separate system, not Reel 3, not ACE generation. See D:/aai work/music_reverse_engineering/SYSTEM_PLAN.md.

## 4. Missing: ACE features useful for reverse-engineering (check in docs, then test once)
- Audio understanding / audio-to-caption: ACE-Step 1.5's LM may describe uploaded audio (caption, bpm, key). If our host has it, it gives the model's own words for a reference song, which make the best prompts. Unverified.
- reference_audio (timbre/style conditioning) and `cover` with audio_cover_strength: hear the reference style at a set strength. For published reels, use only our own audio or licensed audio as the source.
- `lego` / `complete`: build missing parts over our own Ableton bounce at the same tempo/key.
- `repaint` with start/end seconds: fix one section without regenerating the whole cue.
- LoRA training on owner-picked songs (ACE-Step 1.5 supports LoRA): needs a local GPU or Colab (ask first; no Colab calls without OK). Copyright risk if trained on commercial songs.

## 5. Missing: production steps for Reel 3
- Timeline conform: grid anchored at the drop 73.125 s; act cuts 29.292 / 109.083 on bar lines; warp markers in Live; per-act generation then join at act cuts (skill F5).
- 4 silent drop-outs (7.583, 72.708, 104.583, 108.667 s) and the peak hit 101.167 s are cut and placed in Ableton: ACE does not land events on exact seconds.
- Intensity versions of one theme: same seed + caption, different tag modifiers; or mute stems.
- Voice fit: 1-4 kHz calm under speech, duck 0.5 dB only; measure every take.
- Ask for WAV/FLAC output for production; keep MP3 only for quick listening.
- Deliver music-only + voice+music (rule 69); arrangement stays editable clips in Live (rule 68).

## 6. Missing: legal and limits
- ACE free plan says commercial use is included for v1.5 (pricing page); confirm this covers the API and the host's terms.
- Reference songs: analysis is fine; uploading copyrighted songs for cover/LoRA and publishing the result is a risk.
- Rate limits and quotas are not documented; log every call.

## 7-8. MOVED to D:/aai work/music_reverse_engineering/SYSTEM_PLAN.md (owner 2026-11-19)
