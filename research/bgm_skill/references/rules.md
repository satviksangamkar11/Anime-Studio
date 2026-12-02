# BGM prompt rulebook (strict)

Version 2026-11-19 v1. Evidence ids (A01-A34 ACE-Step demos, M01-M26 other models) point to D:\aai work\research\bgm_prompt_catalog\CATALOG.md; R3-* ids point to our own Reel 3 outputs (r3_outputs\R3_OUTPUTS.md).

## R. Diagnose before rewriting
R1. OWNER + MEASURED. Before new prompts, list why the last prompts failed, one line each. Reel 3 (2026-11-18, ACE_REEL3_PROMPTS_v4) failed because: (a) all four captions were the same tag soup ("cinematic orchestral, strings, deep bass, hard kick") = one default sound four times; (b) no lyrics skeleton, so the 122 s had no planned sections or act changes; (c) "no vocals, no flute" negations in the caption (ACE has no negative field); (d) BPMs 136-150 picked by habit, not from the picture grid; (e) use_cot_caption on, so the LM could rewrite the caption back toward its template mean; (f) one genre for the whole reel although the picture has four acts.
R2. OWNER. Read the owner's liked/rejected list and the banned sounds before writing. A rejected sound never comes back under a new name.

## C. Caption
C1. STATED (ACE Tutorial). The caption is the main lever for style, instruments, timbre and emotion; lyrics are the time script.
C2. MEASURED (200 official templates, median 31 words, 196/200 prose). Write prose sentences, not a comma tag list.
C3. STATED (code: caption + metas cut at 256 tokens, metas after the caption). 40-110 words; the most important words first; never above ~150 words or the fields can be cut off.
C4. MEASURED (A02, A05, A06, A21 order). Order: function + mood -> foundation rhythm and bass -> lead instrument with its playing technique -> arrangement arc ("opens with ... brings in ... strips back to ... ends on ...") -> production space / era -> one summary clause.
C5. MEASURED (A05, A13, A15, A21, A22). Name instruments AND how they are played (col legno, sul ponticello, meend glides, rolls, staccato, palm-muted, bowed, struck with mallets). "Strings" or "epic" alone falls into the default sound.
C6. MEASURED (A23 "Indian fusion" came out generic; 0 of 200 templates name sitar/tabla/bansuri/taiko). Name the instrument, never the culture.
C7. STATED (Tutorial, songwriting skill). No BPM, key or tempo numbers in the caption; they go in the fields.
C8. STATED (ACE has no negative field; Tutorial: conflicts are resolved badly). No negations. Write the replacement ("bowed cello carries the melody") instead of "no flute"; a named banned instrument can appear.
C9. STATED (Tutorial). A style conflict is written as a time evolution ("opens as ..., becomes ... at the drop") or the wanted element is repeated; never two genres at once without a time.
C10. GUESS (vocabulary bias). Avoid the bare words "anime", "epic", "cinematic" as the main style word: "anime" pulls to bright J-rock theme songs, "cinematic/epic" to strings+brass+taiko. Use them at most once, after the concrete instruments.

## S. Structure tags (lyrics field)
S1. STATED (Tutorial). Tags: [Intro] [Verse] [Pre-Chorus] [Chorus] [Bridge] [Build] [Drop] [Breakdown] [Climax] [Instrumental] [Interlude] [Outro] [Fade Out] [Silence].
S2. MEASURED (A01, A02, A03, A08, A09: 0 sung words; Reel 3 run 8 of 8 tag-only takes: 0 sung words). Instrumental BGM lyrics = tags only, zero lyric lines.
S3. MEASURED (A04 sang exactly where its one lyric block sat). One stray text line breaks an instrumental. Lint for it.
S4. MEASURED (A03 8 tags -> 8 sections, A09 7 -> 7). Tags set the number and character of instrumental sections. One tag per 8-15 s of cue.
S5. STATED (Tutorial). One dash modifier per tag ("[Drop - full power, low brass]"); stacking many invites sung tag text.
S6. GUESS. Map tags to the picture's acts and peak: an intro tag for the hook, a breakdown tag under the quietest long voice window, a drop tag at the reveal, a climax tag on the wordless peak, an outro tag for the end card. Exact times are conformed in the edit (ACE does not hit seconds).
S7. MEASURED (negative-space words did not change loudness range). Silences and drop-outs are made with [Breakdown]/[Silence] tags and cut in the DAW, not with adjectives.

## F. Fields
F1. STATED (API). bpm 30-300, key_scale ("E minor"), time_signature (2/3/4/6 = 2/4, 3/4, 4/4, 6/8), duration 10-600 s.
F2. OWNER + GUESS. Pick bpm from the picture: choose a tempo where the act cuts fall within about 0.1 s of a bar line when the grid is anchored at the main drop (a short script search; Reel 3: 93, 120, 126, 153 BPM).
F3. MEASURED (caption-only tempo 2 of 9 clean in the catalog; bpm FIELD 8 of 8 within 2.5 % octave-aware in our Reel 3 run R3-D1..D4). Tempo written in words is unreliable; the field carries it and every output is tempo-measured (octave-aware; expect half/double readings).
F4. STATED (Tutorial). Odd meters (5/4, 7/8) and extreme tempos are unstable; test with one take before relying on them.
F5. STATED (instrumental 30-180 s works well; long outputs repeat). For cues over ~180 s, generate per act and join at act cuts.
F6. MEASURED (Reel 3 run, n=4 per arm): default use_cot_caption ON gave wider dynamics in 4 of 4 directions (LRA 7.0-15.0 vs 1.5-6.4 LU with it OFF) and closer tempo in 2 of 4. Keep it ON by default; use OFF (acestep.sh config --set generation.use_cot_caption false, restore after) only as a second take when the instruments must be exactly as written. Listen before generalising.

## B. Anti-bias (see anti-bias.md)
B1. OWNER. Several directions per request, each different in at least 3 of 5 axes (lead family, rhythm engine, tempo band, mode colour, space/era).
B2. MEASURED (M01-M15 same prompt -> 118/194/140 BPM; ACE instrumentals 61% energy below 120 Hz; Reel 3 run: 6 of 8 takes over 65% below 120 Hz, only the horns+santoor+pizzicato take balanced at 33%). Every model has a default sound; pin tempo, name instruments and plan the low end ("tight low end, mid-range bowed strings") when voice must sit on top.
B3. STATED (ElevenLabs "statistically likely" fill; ACE "granularity determines freedom"). What you leave open is filled with the average. Leave open only what you want surprised by.
B4. GUESS. Include at least one direction outside the owner's stated genre words, labelled as a wildcard, so the owner hears a real alternative.

## V. Picture and voice (studio rules)
V1. OWNER. The score never writes sound effects; picture + voice + music only (Reel 3).
V2. OWNER. Under speech keep 1-4 kHz calm: busy and bright parts sit in voice gaps; write it as arrangement ("sparse under the narration, the lead answers in the gaps").
V3. OWNER. Music ducks 0.5 dB only under voice; clarity comes from thinning the arrangement.
V4. OWNER. Deliver music-only and voice+music; master -14 LUFS with the owner's Pro-L 2 preset; arrangement stays editable in Ableton.
V5. OWNER. Never copy the previous reel's score; ACE outputs are raw material to cut, edit and layer in Live.

## M. Measure every output
M1. Duration, sample rate, integrated loudness and LRA (ffmpeg ebur128).
M2. Tempo with two estimators, octave-aware (tools/analyze.py dsp, tools/tempo2.py); compare with the bpm field.
M3. Band balance (<120, 120-500, 500-2k, 2-6k, >6k); flag 1-4 kHz heavy beds for voice-heavy reels.
M4. Vocal leak: speech-to-text on every instrumental output (relaxed pass); any words = fail for BGM.
M5. Section boundaries vs the tag skeleton; owner listens before any pick.

## L. Lint (any "no" = fix)
L1 caption prose 40-110 words. L2 order C4. L3 instruments named with technique. L4 no culture-only words. L5 no numbers for bpm/key in caption. L6 no negations. L7 lyrics = tags only, 1 per 8-15 s, one modifier each. L8 fields bpm/key/time-sig/duration set; bpm from the picture grid. L9 directions differ in 3 of 5 axes. L10 banned sounds absent (owner list). L11 voice-window plan in the arc. L12 plan for measurement + owner listen.
