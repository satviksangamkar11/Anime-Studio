# Human delivery research (Parts 1 and 2) 2026-11-15

## TL;DR
- Official ElevenLabs docs say SSML break tags do NOT work on v3 or v4. Pauses there come from punctuation, ellipses, dashes and audio tags such as [pause], [long pause], [softly]. Break tags are said to work on older models (Multilingual v2 is not confirmed either way: TEST).
- Pauses in acting are a small set of types, each doing one job. Typical lengths are not in any source we found: our lengths are INFERENCE.
- Breath, room tone and small hesitations make a voice sound human. Vendors agree; treat them as fine detail after timing is right.
- Hindi-specific direction (vocative pauses, sandhi, formal register) is NOT FOUND in any web source we searched. Hindi choices below are INFERENCE and must be judged by ear.
- Speed 0.7-1.2 is documented. Speed on v3 is weak (our own measurement). Style, stability and continuity settings are only partly documented: several items are NOT CONFIRMED.
- Our biggest timing problem is not the voice style: most units have 0 to 0.3 s of spare time. Pauses must be planned against that budget (see Part 3).

Evidence levels: [OFFICIAL] = ElevenLabs docs fetched; [WEB] = search result or third-party page; [INFERENCE] = our reasoning; [NOT FOUND] = searched, no source.

---

## Part 1: how speech is directed and performed

### (a) Pause types
- Beat: a brief pause between connected thoughts; marks a shift in thinking. [WEB] https://deepdub.ai/glossary/beat
- Longer pause: lets a detail register. [WEB] https://deepdub.ai/glossary/beat
- Dramatic pause placed before a word emphasises that word instead of hitting it harder; keep it short or it sounds theatrical. [WEB] https://edgestudio.com/?p=2031
- Overuse of drawn-out pauses sounds gimmicky and tiresome. [WEB] https://www.pioneerdrama.com/Newsletter/Articles/Using_Pauses_in_Dialog.asp (summary, not fetched)
- Punctuation timing: commas give the shortest pause, periods a little longer (one user test). [WEB] vendor guide https://narrationbox.com/blog/scene-break-section-pause-conventions-ai-audiobooks
- Paragraph/section breaks need longer pauses than sentence ends; too short feels rushed, too long feels like a scene change. [WEB] same vendor page
- Caesura, trailing off, hold before a command: definitions and lengths NOT FOUND as such; hold before a command is used by us as INFERENCE (0.3-0.6 s).
- Typical lengths in seconds: NOT FOUND in sources. Working values for our tests (INFERENCE): beat 0.15-0.3 s; dramatic pause before a key word 0.2-0.4 s; pause after a revelation 0.4-0.8 s; command hold 0.3-0.6 s; sentence end 0.2-0.3 s.

### (b) Breath
- Breath can carry the performance: keep it when it fits the character; cut when it does not. [WEB] https://www.suchavoice.com/?p=16018 and https://www.suchavoice.com/?p=16739
- Take breath ahead of need; audible breaths are normal speech. [WEB] same sources (search summary)
- If a breath is removed, replace it with the same length of room tone so the pause survives. [WEB] https://www.suchavoice.com/?p=16018
- Audible inhale before a long line: a pre-line breath is common in film VO practice. [INFERENCE] (no specific source found; test on 015A)

### (c) Emphasis and stress
- Falling pitch on simple statements and wh-questions. [WEB] https://opentext.ku.edu/amenglishpronunciation/chapter/intonation-and-prosody
- Yes/no questions usually rise, not always. [WEB] https://watch.psychol.ucl.ac.uk/courses/pals0009/week8.php
- Lists: items before the last rise, last item falls. [WEB] https://opentext.ku.edu/amenglishpronunciation/chapter/intonation-and-prosody
- Either/or: rise on the first option, fall on the last. [WEB] https://pronounce.tv/blog/intonation-english-rising-falling-patterns
- Dialect caveat: British and Irish English vary; study-level claims (Konstanz) say rise/fall alone is insufficient. [WEB] https://kops.uni-konstanz.de/server/api/core/bitstreams/5096e772-4d17-4722-bd69-697dc28fa02b/content
- Hindi intonation and stress rules: NOT FOUND in our search. Use ear tests.

### (d) Pace variation
- Documentary narration: slower, measured, story-like; vary speed to mark key points. [WEB] https://www.docfilmacademy.com/blog/narration-style and https://www.studiobinder.com/blog/narration-in-documentary/
- Trailer rule of thumb: about 2 words per second of script (vendor rule of thumb). [WEB] https://bunnystudio.com/blog/?p=11959
- Slowing on solemn words, speeding on connectives, rule of three: NOT FOUND as a sourced rule. [INFERENCE] only.

### (e) Narration craft
- Recap ("previously"), epic narration, stays under music, open-question ending: NOT FOUND as sourced craft rules.
- Neutral vs performed delivery: documentary narration is neutral and measured; a performed narrator adds colour. [WEB] https://www.studiobinder.com/blog/narration-in-documentary/ (summary)
- Our packet's own rule: no next-episode line; end on the open question. [OWNER]

### (f) Divine, elder and commanding voices
- Weight without shouting: NOT FOUND as a sourced rule. Our registry prompts already say "never shouts" and "quiet authority". [OWNER]
- Stillness and low energy: [INFERENCE] supported by the ElevenLabs tag list, which has [softly], [quietly], [whispers] and separately [booming], [shouts]. [OFFICIAL/WEB] https://elevenlabs.io/blog/v3-audiotags
- Prayer / stotra delivery: metre drives the cadence; practice guides stress pauses after guru and laghu syllables; one scholar notes many stotras are recited monotonously. [WEB] https://enfolding.org/stotra-ornamented-speech/ and https://www.granthaalayahpublication.org/Arts-Journal/ShodhKosh/article/download/6607/7831/46873
- Hindi shloka pace: NOT FOUND.

### (g) Hindi specifics
- Hindi dubbing: voice artists study the on-screen actor's pauses and delivery; this is dubbing, not narration. [WEB] https://www.outlookindia.com/art-entertainment/the-art-of-dubbing-and-creating-the-magic-of-the-original-in-hindi-cinema-magazine-249020
- Mythological / katha narration: one AI voice-style description says slow pace with pauses for impact (not authoritative). [WEB] https://fish.audio/app/m/a6515ab253ba42beabad19de09b7f9e0
- Pauses after vocatives (हे..., दक्ष,): NOT FOUND. Our choice (INFERENCE): 0.2-0.3 s after a vocative in command lines.
- Sandhi / compound weight, formal register delivery: NOT FOUND.
- Hindi dub evidence overall: thin. Say so in every decision.

### (h) Human details
- Micro-hesitations, breath patterns, vocal irregularities: vendor view that these are what make a voice sound human. [WEB] https://www.respeecher.com/blog/how-to-make-ai-voice-sound-human (vendor, commercial)
- Room tone, level changes, overlap, cut-ins: practice advice only; no independent test. [WEB] https://www.suchavoice.com/?p=16018
- "Not too clean" recordings: phrase NOT FOUND; the practice is covered by the room-tone advice above.
- Subtext: NOT FOUND as a method; we use the delivery notes in the CSV. [INFERENCE]

---

## Part 2: what we can ask ElevenLabs

Models: [OFFICIAL] https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices and https://elevenlabs.io/docs/product/prompting/pauses

| Lever | Models | What it does | Risk | Concrete test |
|---|---|---|---|---|
| Break tag `<break time="x.xs"/>` up to 3 s | Official: NOT on v4 or v3. Multilingual v2: NOT confirmed (help-center says break tags work on models other than v3/v4) | Inserts silence | Too many breaks = instability (official) | Test 1 break 0.4 s on 006B EN in v2. Measure the silence. |
| Audio tags [pause] [long pause] [short pause] | v3 (help-center) [WEB] https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-can-i-add-pauses ; v4 pages mention [short pause] | Pause or delivery | Tags may be read aloud if the voice is weak at tags (WEB blog); other models ignore them | v4 test on 006B, 015A |
| [softly] [whispers] [sighs] | v3/v4 [WEB] https://elevenlabs.io/blog/v3-audiotags | Delivery | Not for every voice; can be over-used | One [softly] on 011 EN |
| Ellipses and dashes | all (official) | Add pause and weight | "less consistent" than break (official) | Ellipsis vs break on 005 EN |
| Stability | v3 modes Creative / Natural / Robust [WEB] https://www.webfuse.com/blog/what-is-new-in-elevenlabs-v3 ; API 0-1 | Lower = more expressive; Creative most emotional but can hallucinate; Robust ignores tags | Instability, odd sounds | Stability 0.35 vs 0.5 on 011 EN, two takes |
| Speed | all; range 0.7-1.2, default 1.0 [OFFICIAL] | Speaks faster or slower | Quality drops at extremes; v3 weak (our measurement); v4 page says not supported [CONFLICT] | Speed 0.95 / 1.0 / 1.1 on 015A HI; measure seconds |
| Style | v2 [WEB] (third-party: amplifies emotion) | Expressiveness | Exaggeration | Style 0 vs 0.15 on 003 EN |
| Similarity boost, speaker boost | all | Closer to the saved voice | Artifacts when high | Keep 0.75 + boost on (registry) |
| Seed | all | Repeatable output | Seed does not fix the start time (see H3 file) | Not tested for TTS |
| previous_text / next_text / previous_request_ids / next_request_ids | API | Continuity between separately generated lines | NOT CONFIRMED in the docs we could fetch | Check the API reference before use: NOT FOUND in fetched pages |
| apply_text_normalization | API | Number and symbol reading | Default on (official) | Keep default; avoid digits |
| Language code | all | Forces language | Wrong language accent | Set `hi` for HI, `en` for EN |
| Pronunciation dictionaries / alias / IPA | v2 alias and dictionaries; v4 IPA between slashes [OFFICIAL] | Fixes names (Yoganidra, Vishnumaya, Mandara) | Hindi IPA not checked | Only if a name is mispronounced |
| Splitting a line into phrases and joining with silence | our editor, any model | Exact pause length we control | Seam audible if levels differ | Generate "Shiva, alone," and "Enchant him" as two takes; join with 0.4 s silence |
| Trim TTS take silence | editor | Reclaims lead/tail silence in each take | None | Measure lead and tail on 5 takes; reclaim seconds |
| Room tone bed, breath sample | editor | Human presence | Too much is noise | Ear test 015A with and without |
| EQ, light compression | editor | Consistent level | Over-compression | Match levels across lines |

Summary of model support (official page fetched): v4 90+ languages, 10,000 characters; v3 70+, 5,000; Multilingual v2 29 languages, 10,000 characters, most stable on long-form. [OFFICIAL] https://elevenlabs.io/docs/overview/models (table fetched; the page did not list settings support)

Dubbing (ElevenLabs): Hindi supported, timing and voice kept, no lip sync, length matching undocumented. [OFFICIAL] https://elevenlabs.io/docs/overview/capabilities/dubbing

## Gaps
- Stability, style and continuity parameters: partly NOT CONFIRMED in official pages we could read. Check the API reference before use.
- Hindi delivery direction: NOT FOUND.
- Pause lengths in seconds for each type: NOT FOUND in sources; our values are INFERENCE.
