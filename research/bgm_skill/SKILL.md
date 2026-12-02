---
name: bgm-prompt-writing
description: Write background-music (BGM) prompts for cinematic anime reels and episodes, mainly for ACE-Step 1.5 (acemusic.ai via the acestep skill), with strict caption, structure-tag, field and anti-bias rules. Use when planning, writing, reviewing or generating BGM / score / cue prompts for any anime story, or when a music model keeps giving the same default sound.
---

# BGM prompt writing (cinematic anime, ACE-Step first)

Evidence: D:\aai work\research\bgm_prompt_catalog\ (CATALOG.md = 60 prompt+audio pairs measured, 34 ACE-Step; PATTERNS.md = STATED / MEASURED / GUESS findings with sources). Rule tags below: STATED (doc or code), MEASURED (catalog analysis or our own outputs), GUESS (untested), OWNER (owner rule).
Read `references/rules.md` (full rulebook) and `references/anti-bias.md` (direction generator) before writing. Worked example: `references/example-reel3.md`.

## Workflow
1. Picture first: get the cue's length, act/section times, voice windows, hit points and the one moment the music must peak (from the shot list). Music serves the picture.
2. Owner taste check (OWNER, read memory + PROJECT_LOG): what was liked, what was rejected, banned sounds (for this studio: no flute, no chants/sung hooks/shouts, no phonk/808/cowbell, never copy the previous reel's score, short hard kick that sits in the mix, voice gaps carry the busy parts).
3. Diagnose the last failed prompts before writing new ones (rules.md R1): name each failure cause in one line.
4. Generate 3-5 DIRECTIONS with the anti-bias generator (anti-bias.md): each direction differs from the others in at least 3 of 5 axes (lead family, rhythm engine, tempo band, mode/key colour, space/production era). Never 4 versions of "cinematic orchestral + bass + kick".
5. Per direction write: caption (rules C1-C9), tag skeleton lyrics (S1-S7), fields (F1-F6). Run the lint (L1-L12).
6. Generate with `~/.claude/skills/acestep/scripts/acestep.sh generate -c ... -l ... --duration --bpm --key-scale --time-sig` (never call endpoints by hand). 2 takes per direction at most in a first round; record seed/JSON.
7. Measure every output (duration, loudness, tempo with two estimators, band balance, vocal-leak speech-to-text) with D:\aai work\research\bgm_prompt_catalog\tools; log asked vs measured. Owner listens and picks; only the picked direction gets more takes or repaint.

## Hard rules (short form; full text in references/rules.md)
- Caption = prose, 40-110 words, most important words first; order: function + mood -> foundation rhythm + bass -> lead instrument and how it is played -> arrangement arc -> production space/era -> one-line summary. No BPM/key in the caption; no artist names; no negations ("no flute" can summon a flute) - write the replacement instead.
- Lyrics = tag skeleton only for instrumental BGM: one tag per 8-15 s, one dash modifier per tag, zero lyric lines (one stray line makes it sing).
- Fields carry bpm, key_scale, time_signature, duration. Pick bpm from the picture grid (act cuts on bar lines), not from habit.
- Unusual instrument mixes: run with use_cot_caption=false (exact caption reaches the model) and compare with a default take.
- Dynamics and silences come from tags + editing, not adjectives.
- Every output is measured and listened to before it is called good.
