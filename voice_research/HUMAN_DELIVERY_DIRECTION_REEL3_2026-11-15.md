# Reel 3 human delivery direction (Part 3) 2026-11-15

## TL;DR
- The fix is timing first, style second. Most lines have 0 to 0.3 s of spare time; no pause fits on them.
- Use ElevenLabs Multilingual v2 for all EN and HI lines (registry-proven), speed 1.0-1.05 to start, stability 0.45-0.5, similarity 0.75, speaker boost on.
- Audio tags only on v3/v4 tests. Plain punctuation is the safe default.
- Pauses are planned against the window: window_s minus words / pace (registry pace per voice and language). A pause only goes in the spare time left after the line.
- Biggest risk: Hindi Brahma. Registry pace 1.57 words/s makes 015A and 015B overrun by about 1.2 to 1.5 s. Decide on speed test first.
- Conflict: our word-maths report does not reproduce from the registry for several HI lines. Re-run the maths on measured clips before cutting anything.

## Method (short)
- Speech time = words / registry pace (EN narrator 2.7, EN Brahma 2.69, EN Yoganidra 2.48; HI narrator 2.9, HI Brahma 1.57, HI Yoganidra 1.93).
- Spare time = window_s minus speech time. Pauses are placed inside the spare time only, and only about 60 to 80 percent of it is used.
- Words are whitespace words. Hindi counts differ from the report for some lines (006A, 013B, 015A, 015B): we flag both numbers.
- No line was lengthened or meaning-changed. Only punctuation and tags were added to the ElevenLabs text.
- Full per-line data: voice_research/human_delivery_lines.csv (delivery note, pause map, stress words, PUNCT and TAGS text, settings).

## Timing conflicts to resolve first
- EN 006A: over 0.09 s by both methods; the report verdict says fits (wrong).
- EN 013B: over 0.10 s (ours) vs over 0.06 s (report); the report verdict says fits (wrong).
- EN 015B: over 0.37 s (ours) vs spare 0.12 s (report). Conflict.
- HI 006A: spare 0.09 s (ours) vs over 0.6 s (report). Conflict.
- HI 008B: spare 0.24 s (ours) vs over 0.1 s with a fits verdict (report). Conflict.
- HI 013B: over 0.05 s (ours) vs over 0.78 s (report). Conflict in size.
- HI 015A: over about 1.5 s by both methods.
- HI 015B: over 1.22 s (ours) vs spare 0.04 s (report). Conflict.
- HI 001, 009, 011: both methods agree the line fits.
- Action: measure real seconds on 6 generated takes per conflict line before fixing any window.

## How to ask ElevenLabs (exact settings)
- Model: eleven_multilingual_v2 for EN and HI. Language code en or hi.
- Narrator: speed 1.0-1.05, stability 0.5, similarity 0.75, style 0, speaker boost on.
- Brahma EN: speed 1.0, stability 0.45, similarity 0.75, style 0.15, boost on.
- Brahma HI: speed 1.05 (test 1.0 vs 1.15), stability 0.45, similarity 0.75, style 0.15, boost on.
- Yoganidra EN: speed 1.0, stability 0.5, similarity 0.75, style 0.1, boost on.
- Yoganidra HI: speed 1.0, stability 0.5, similarity 0.75, style 0.1, boost on.
- Tags: only on v4/v3 tests. The TAGS_text column is for those tests. HI tags are untested: do not send them to v2.
- Generate 2 takes per line; choose the one that fits the window and sounds right. Keep the chosen take's seed or record it.
- Trim each take's lead and tail silence before placing it. Pauses are added by the editor as silence, not by stretching words.

## 12-test plan (value / cost)
1. High value, low cost: speed 0.95 / 1.0 / 1.1 on HI 015A. Measure seconds. Decides the Hindi Brahma overrun.
2. High value, low cost: trim lead/tail silence on 5 existing takes. Count reclaimed seconds.
3. High value, low cost: one break tag 0.4 s in EN 006B on Multilingual v2. Measure the silence. Shows whether break works on v2.
4. High value, medium cost: phrase split for EN 015A ("Shiva, alone, wants no wife." + "Enchant him.") joined with 0.4 s silence vs one take. Ear check.
5. High value, medium cost: stability 0.35 vs 0.5 on EN 011 (hymn), 2 takes each.
6. Medium value, low cost: ellipsis vs no ellipsis on EN 005 and EN 003. Ear check.
7. Medium value, low cost: style 0 vs 0.15 on EN 003 and EN 014.
8. Medium value, medium cost: v4 with [pause] tags on EN 006B, 015A, 016B. Check tags are not read aloud.
9. Medium value, medium cost: [softly] on EN 011 (v4). Compare with the v2 take.
10. Medium value, medium cost: HI tag test on v4: [pause] on HI 011. If read aloud, stop HI tags.
11. Lower value: room-tone bed (-40 dB) and pre-line breath on EN 015A. Ear check with owner.
12. Lower value: continuity test across lines using previous_text / next_text in the API, only if the API reference confirms the fields. Otherwise skip.

## Per-language tables
Columns: unit, speaker, delivery note (short), pause map (seconds and spare time), stress words, PUNCT text, TAGS text (v3/v4 only).

### English (EN), 22 lines

| unit | speaker | delivery | pause map | stress | PUNCT text | TAGS text (v3/v4 only) |
|---|---|---|---|---|---|---|
| 001 | Narrator | Recap, warm storyteller. Question at end rises on 'marry'. | after 'reunite.' 0.2 s; slack +0.30 | reunite; persuade | Kamadeva and Rati reunite. Who could persuade Shiva to marry? | - |
| 002 | Narrator | Flat, sober; stillness of Shiva. | before 'staying' 0.15 s; slack +0.24 | no wife; meditation | Shiva wanted no wife, ... staying deep in meditation. | - |
| 003 | Narrator | Memory tone, slight lean back. | after 'Brahma' 0.2; after 'woman;' 0.3; slack +0.80 | rebuked; remembered | Shiva once rebuked Brahma for desiring a woman; ... Brahma remembered. | - |
| 004 | Narrator | Worried; rising concern, then a held question. | none (slack -0.21, spill 0.21 s across cut) | might fail; continue | Even Kamadeva might fail. Brahma worried: without Shiva's marriage, how could creation continue? | - |
| 005 | Narrator | Remembering with awe; names given in a slow list. | after 'Yoganidra,' 0.3; after 'Vishnumaya,' 0.2; before 'whose' 0.1; slack +1.27 (use 0.6) | Yoganidra; enchant | Brahma remembered Yoganidra, ... Vishnumaya, ... whose beauty could enchant Shiva. | - |
| 006A | Narrator | Formal, neutral staging line. | none (over 0.09 by both methods; report verdict says fits) | Daksha; sages | Brahma addressed Daksha before Marichi and sages. | - |
| 006B | Brahma | Brahma commands Daksha: calm, firm, a hold before the order. | after 'Daksha,' 0.6 s hold; slack +2.38 (use 0.6) | worship | Daksha, ... worship her. | Daksha, [pause] worship her. |
| 007 | Narrator | Narrator, soft acceptance; quick and light. | after 'agreed.' 0.25; slack +0.31 | agreed; Goddess | Daksha agreed. He began worshipping the Goddess. | - |
| 008A | Narrator | Calm scene-setting, slow. | after 'shore,' 0.05 only; slack +0.09 | northern; meditated | On the Milky Ocean's northern shore, Daksha meditated. | - |
| 008B | Narrator | Reverent, slow; devotion held. | none (slack -0.33; spill) | Ambika; three thousand | His heart held Ambika through three thousand divine years. | - |
| 009 | Narrator | Neutral transition. | none (slack -0.06) | Mandara | Meanwhile, Brahma went near the sacred mountain, Mandara. | - |
| 010 | Narrator | Measured, time passing; long devotion. | after 'Single-mindedly,' 0.35; before 'for a hundred years' 0.2; slack +0.84 | hundred years; praised | Single-mindedly, ... Brahma praised Yoganidra for a hundred years. | - |
| 011 | Brahma | Hymn cadence: three vocatives, each a small lift; soft, not shouted. | after 'worlds,' 0.2; after 'Universal,' 0.15; slack +0.33 | Mother; gracious | Mother of worlds, Universal, Eternal One, be gracious! | [softly] Mother of worlds, Universal, Eternal One, be gracious! |
| 012A | Narrator | Awe at first sight; slow reveal. | dash after 'appeared' 0.2; slack +0.44 | tall; kajal | Yoganidra appeared—tall, beautiful, shining like glossy dark kajal. | - |
| 012B | Narrator | Catalogue of attributes; steady, not rushed. | none (slack -0.20; spill) | Four-armed; lotus | Four-armed, she rode her lion, bearing sword and blue lotus. | - |
| 013N | Narrator | Narrator, brief bow in words. | after 'bowed,' 0.1; slack +0.15 | bowed | Brahma bowed, praising her again. | - |
| 013B | Brahma | Brahma, reverent greeting. | none (over 0.10 mine; report over 0.06 but verdict says fits) | welfare | Vishnumaya, I bow for the world's welfare! | - |
| 014 | Yoganidra | Goddess: calm, low, amused authority; no shouting. | after 'Brahma,' 0.15; slack +0.16 | why; succeed | Brahma, why praise me? Tell your wish; your task will succeed. | - |
| 015A | Brahma | Brahma's earnest request; a short hold before the command. | after 'Shiva,' 0.3; before 'Enchant' 0.3; slack +0.40 (use 0.4 total) | alone; Enchant | Shiva, alone, wants no wife. Enchant him. | Shiva, [pause] alone, wants no wife. [pause] Enchant him. |
| 015B | Brahma | Brahma gives the reason, quieter. | none (over 0.37 mine; report says fits |  0.12: conflict |  FLAG) | welfare |
| 016A | Yoganidra | Yoganidra's promise: confident, warm, serene. | none (slack -0.14) | Daksha's daughter; Shiva | I shall become Daksha's daughter and enchant Shiva to marry me. | - |
| 016B | Narrator | Narrator, open question, rising at the end; no next-episode line. | before 'Will' 0.2; slack +0.22 | accept | Will Shiva accept her? | [pause] Will Shiva accept her? |

### Hindi (HI), 22 lines

| unit | speaker | delivery | pause map | stress | PUNCT text | TAGS text (v3/v4 only) |
|---|---|---|---|---|---|---|
| 001 | Narrator | Recap; warm narrator; question rises on 'मनाएगा'. | after 'मिले।' 0.15; slack +0.21 (both methods fit) | फिर मिले; कौन | कामदेव और रति फिर मिले। शिव को विवाह हेतु कौन मनाएगा? | - |
| 002 | Narrator | Sober; Shiva's stillness. | after 'थे;' 0.2; slack +0.44 | ध्यानमग्न | शिव विवाह नहीं चाहते थे; वे ध्यानमग्न थे। | - |
| 003 | Narrator | Memory; a held colon before the rebuke. | after 'याद आया:' 0.2; slack +0.36 | फटकारा था | ब्रह्मा को याद आया: स्त्री की चाह पर शिव ने फटकारा था। | - |
| 004 | Narrator | Worried; rising question. | none (slack -0.23) | कैसे चलेगी | कामदेव भी हार सकते थे। शिव का विवाह न हो, तो सृष्टि कैसे चलेगी? | - |
| 005 | Narrator | Awe; a list of names set in dashes. | 0.2 s at each dash (2 dashes); slack +0.81 | योगनिद्रा; मोहित | ब्रह्मा को योगनिद्रा—विष्णुमाया—याद आईं, जो शिव को मोहित कर सकती थीं। | - |
| 006A | Narrator | Formal narrator line. | none (mine +0.09, report -0.6 over: conflict) | ब्रह्मा; बोले | मरीचि-सहित ऋषि-सभा में ब्रह्मा दक्ष से बोले। | - |
| 006B | Brahma | Brahma commands Daksha: firm, a hold after the vocative. | after 'दक्ष,' 0.25 s; slack +0.95 mine, -0.46 report (use 0.25) | आराधना | दक्ष, उनकी आराधना करो। | - |
| 007 | Narrator | Narrator, light acceptance. | after 'मान गए;' 0.1; slack +0.14 | मान गए; आराधना | दक्ष मान गए; देवी की आराधना करने लगे। | - |
| 008A | Narrator | Calm, slow scene-setting. | none (mine -0.05, report +0.05 over) | तट; तप | क्षीरसागर के उत्तरी तट पर दक्ष ने तप किया। | - |
| 008B | Narrator | Reverent, slow. | none (mine +0.24, report +0.1 over: conflict) | तीन हज़ार; दिव्य | तीन हज़ार दिव्य वर्ष दक्ष अम्बिका-ध्यान में रहे। | - |
| 009 | Narrator | Neutral transition. | after 'उधर,' 0.1; slack +0.14 (report -0.14) | मन्दर पर्वत | उधर, ब्रह्मा पवित्र मन्दर पर्वत के पास गए। | - |
| 010 | Narrator | Measured, time passing. | none (slack +0.01) | सौ वर्ष | एकाग्र मन से ब्रह्मा ने सौ वर्ष योगनिद्रा की स्तुति की। | - |
| 011 | Brahma | Hymn: vocative lift, soft, reverent. | after 'जगत-जननी,' 0.3; slack +0.75 (report -0.58 fits) | जगत-जननी; कृपा | हे जगत-जननी, कृपा करें! | - |
| 012A | Narrator | Awe at the goddess's appearance; dash as a held breath. | at dash 0.15; slack +0.64 (report +0.05 over: use 0.15) | ऊँची; काजल | तब योगनिद्रा प्रकट हुईं—ऊँची, सुंदर, काजल-सी दमकती हुईं। | - |
| 012B | Narrator | Attribute list; steady. | none (slack +0.05; report -0.05) | खड्ग; नीलकमल | सिंह पर विराजी चतुर्भुजा देवी खड्ग और नीलकमल थामे थीं। | - |
| 013N | Narrator | Narrator, short bow. | none (mine -0.07, report +0.07 over) | झुककर | ब्रह्मा ने झुककर फिर स्तुति की। | - |
| 013B | Brahma | Brahma's greeting: reverent; the long word needs time. | none (mine -0.05; report +0.78 over: conflict, FLAG) | लोकहितार्थ; नमन | हे विष्णुमाया, लोकहितार्थ नमन! | - |
| 014 | Yoganidra | Goddess: calm, low authority; question rises on 'क्यों की'. | none (mine -0.06, report +0.06 over) | क्यों की; इच्छा | ब्रह्मा, स्तुति क्यों की? इच्छा कहिए, कार्य सिद्ध होगा। | - |
| 015A | Brahma | Brahma's request; the longest over-run in the set. | none (over about 1.5 s by both methods: FLAG) | शिव; मोहित कीजिए | शिव विवाह नहीं चाहते; उन्हें मोहित कीजिए। | - |
| 015B | Brahma | Brahma gives the reason, quieter. | none (mine -1.22 over, report +0.04 fits: conflict, FLAG) | लोकहित | ताकि वे लोकहित में विवाह करें। | - |
| 016A | Yoganidra | Yoganidra's promise: confident. | after 'बनूँगी;' 0.15; slack +0.67 mine (report -0.15 fits) | दक्ष-पुत्री; वरूँगी | दक्ष-पुत्री बनूँगी; शिव को मोहित कर वरूँगी। | - |
| 016B | Narrator | Narrator's open question; rising. | before 'क्या' 0.15; slack +0.32 mine (report -0.32) | अपनाएँगे | क्या शिव उन्हें अपनाएँगे? | - |

## Ranking and notes
- Lines with pause map "none" have no spare time: the take must come in at its pace. Use speed test 1 first.
- Hindi lines have fewer spare seconds; for HI, pause points follow dashes and vocatives (INFERENCE; NOT FOUND in sources).
- Owner decides: whether the Hindi Brahma voice needs replacing if test 1 fails.
