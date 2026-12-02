# R5 - ElevenLabs Voice Design + TTS settings for Hindi and English anime-dub voices

Research date: 2026-11-15. Web research only. No ElevenLabs API calls, no credits spent, no audio generated.
Labels: OFFICIAL = ElevenLabs docs/blog. COMMUNITY = third-party or unofficial. NOT FOUND = nothing located.
Blocked or failed: Reddit (www.reddit.com), one redlib mirror (TLS error), several ElevenLabs pages (HTTP 403: voice-cloning, eleven-api voice-design .md, v3 tags section). Items from search snippets only are marked "(snippet)".

---

## (1) Official docs: Voice Design, models, audio tags, Hindi support

### 1a. Voice Design prompt structure (OFFICIAL)
- Source: https://elevenlabs.io/docs/eleven-creative/voices/voice-design
- Template: "Native <Language>. <Gender>, <Age range>. <Quality level>." Then a persona line (2 to 5 words), 2 to 3 emotion adjectives, and 1 to 2 sentences on timbre, pacing and delivery.
- Descriptor table in the docs: Age ("Young, younger, adult, old, elderly, in his/her 40s"); Accent; Gender; Tone/Timbre/pitch ("Deep, warm, gravelly, smooth, shrill, buttery, raspy, nasally, throaty, harsh, robotic, ethereal"); Pacing ("Normal cadence, fast-paced, quickly, slowly, drawn out, calm pace"); Audio Quality ("Perfect audio quality", "ok", "poor"); Character/Profession ("Pirate ... ogre, godlike being, TV announcer"); Emotion; Pitch ("Low-pitched, high-pitched, normal pitch").
- Docs: "Be explicit about language and dialect"; "always specify the language and regional variant in the first sentence to prevent drift."
- Docs: "more descriptive and granular prompts tend to yield more accurate and nuanced results."
- Docs example prompts (OFFICIAL, same URL): "A calm male narrator"; "An army drill sergeant shouting at his team of soldiers."; "An older woman with a thick Southern accent. She is sweet and sarcastic."; "Native Spanish, español europeo (sin rasgos de español latinoamericano). Female, 35–40. Ok quality."

### 1b. Voice Design: what to avoid (OFFICIAL)
- Source: https://elevenlabs.io/docs/eleven-creative/voices/voice-design
- Use "intonation" not "accent" for rising/falling patterns: "accent" "can trigger unwanted dialect shifts."
- Avoid FX words: "reverb," "echo," "phone," "tape."
- Avoid vague descriptors "foreign" or "exotic."
- Quality phrases can reduce prompt accuracy for very niche voices.
- Docs: Voice Design "is still experimental"; Professional Voice Clones recommended for highest quality and consistency.
- Preview text must match the voice. "longer preview texts tend to produce more stable and expressive results"; "Short phrases can sometimes sound abrupt or inconsistent."

### 1c. Voice Design v3 blog guidance (OFFICIAL)
- Source: https://elevenlabs.io/blog/voice-design-v3
- Example prompts quoted: "An Indian woman with a soft, calm delivery."; "Perfect audio quality. Elderly male, thick Scottish accent, slow and reflective, gravelly timbre."; "middle-aged New Yorker with rising intonation and a half-smile".
- Guidance scale: example "guidance scale 10"; the post says try 8 to 12 for accuracy and 3 to 5 for exploration.
- Advice: "Keep prompts short, specific, and free of jargon"; "Remove any word that can be cut"; cover age, accent, tone, pacing and audio quality "in a single sentence."
- The post does not mention Hindi.

### 1d. Voice Design API parameters (OFFICIAL)
- Source: https://elevenlabs.io/docs/api-reference/text-to-voice/design
- `voice_description` (required); `text` (100 to 1000 characters); `auto_generate_text` (default `false`); `model_id` (enum: `eleven_multilingual_ttv_v2` default, `eleven_ttv_v3`).
- `guidance_scale` default `5`. Docs: lower = more creative freedom; higher = closer to prompt but "can make the voice sound artificial or robotic."
- `loudness` default `0.5`, range -1 to 1 (0 is about -24 LUFS).
- Also: `seed`, `should_enhance` (default `false`), `quality`, `stream_previews`; `reference_audio_base64` and `prompt_strength` (both only with `eleven_ttv_v3`).
- Number of previews not stated in the reference; the example response shows one.
- Conflict: the Voice Design docs page shows guidance examples "range from 20% to 40%" (UI labels); the API reference says 0 to 100, default 5. Use the API value for API calls.
- fal.ai copy of the same schema agrees: default 5, range 0 to 100 (https://fal.ai/models/fal-ai/elevenlabs/text-to-voice/design/eleven-v3/llms.txt).
- Output: each run gives "three voice options"; the only charge is "the number of credits to generate your preview text," charged once for all three (https://elevenlabs.io/docs/eleven-creative/voices/voice-design).

### 1e. Models and Hindi support (OFFICIAL)
- Source: https://elevenlabs.io/docs/overview/models
  - `eleven_v4`: 90+ languages, 10,000 characters. Hindi (hi) listed.
  - `eleven_v4_turbo`: 90+ languages. Hindi listed.
  - `eleven_v3`: 70+ languages, 5,000 characters. Hindi (hi) listed.
  - `eleven_v3_conversational`: 70+ languages. Hindi listed.
  - `eleven_multilingual_v2`: 29 languages, 10,000 characters. Hindi listed.
  - `eleven_flash_v2_5`: 32 languages, 40,000 characters. Hindi included (multilingual_v2 set).
  - `eleven_turbo_v2_5` (deprecated): 32 languages.
  - `eleven_flash_v2`: English only. Hindi NOT supported.
- Docs recommend Flash over Turbo.
- Hindi-specific docs section: NOT FOUND. Hindi appears only in language lists.
- Gap: whether Voice Design accepts `eleven_v4`. The reference lists only `eleven_multilingual_ttv_v2` and `eleven_ttv_v3`.

### 1f. Audio tags (OFFICIAL)
- Full v4 tag list (usable on v4, v4 Turbo and v3 per the post): https://elevenlabs.io/blog/elevenlabs-audio-tags-list
  - Emotion: [excited], [playful], [amazed], [powerful], [proud], [optimistic], [startled], [mad], [aggressive], [bitter], [critical], [repelled], [anxious], [stressed], [scared], [threatened], [vulnerable], [confused], [busy], [tired], [bored], [distant], [despair], [let down], [peaceful], [content], [curious], [thoughtful], [trusting]. Examples: [jittery], [intrigued], [smug], [puzzled], [disgusted], [frazzled], [hopeful], [nervous], [triumphant], [mischievous].
  - Delivery and volume: [whispers], [shouts], [softly], [quietly], [low, threatening]; examples [hushed], [barely audible], [booming], [disbelief].
  - Pacing: [slowly], [rushed], [pause], [drawn out]; examples [long pause], [snappy], [speedy], [slightly pause].
  - Human reactions: [laughs], [sighs], [gasps], [clears throat], [crying]; example [starts crying].
  - Accents: [British accent], [French accent], [Australian accent], [pirate voice]; example [Irish accent].
  - Sound effects: [thunder rumbling], [footsteps], [door creaking], [clapping]; examples [owl hooting], [many footsteps], [zipper opening], [dog barking], [twig snapping].
- v3 tag examples (OFFICIAL): https://elevenlabs.io/blog/v3-audiotags. Tags named: [sad], [angry], [happily], [sorrowful], [quietly], [sighs], [chuckles], [whispers], [shouts], [softly], [dismissive], [cheeky], [laughing], [sighing], [cautiously], [panicking], [jumping in], [surprised], [overlapping], [interrupting], [laughs], [clears throat], [excited], [shouting], [French accent], [British accent], [pirate voice], [australian accent], [gunshot], [explosion], [clapping]. Also [whisper], [sarcastically], [awe], [booming], [big laugh], [coughing], [beginning to speak], [annoyed], [pause], [rushed], [drawn out], [slowly].
- Tag count: no hard cap found. v4 post: "Use one tag per clause: Contrasting tags on the same words can blur the performance" and "you only need to introduce another tag when you want the delivery to shift." v3 blog: more than one tag in a sentence is allowed and can be combined. NOT FOUND: a numeric cap.
- If a tag is read aloud, the post blames the model not supporting tags or wrong formatting.
- Free-text cues: v4 post says "describe how a line should be delivered in natural language," example [said angrily in French accent] (https://elevenlabs.io/blog/eleven-v4; published Sep 28, 2026, updated Oct 19, 2026).
- v3 status: https://elevenlabs.io/docs/best-practices/prompting says v4 techniques "also apply to Eleven v3, including voice selection, audio tags, punctuation, and multi-speaker dialogue," and "Professional Voice Clones (PVCs) are not fully optimized for Eleven v3."
- v3 stability labels Creative/Natural/Robust: NOT FOUND in fetched docs.

### 1g. Pauses, punctuation, normalization (OFFICIAL)
- Source: https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
  - `<break time="x.xs" />` for pauses up to 3 seconds on supporting models. "Using too many break tags in a single generation can cause instability."
  - "Eleven v4 and Eleven v3 do not support SSML break tags." Use "audio tags, punctuation (ellipses), and text structure."
  - Older models: dashes or ellipses, "less consistent."
  - "Punctuation significantly affects delivery in v4": ellipses add pauses and weight; capitalization adds emphasis.
- Source: https://elevenlabs.io/blog/v3-audiotags: write a word in all caps for emphasis; ellipsis for a natural pause; a line break gives "a longer beat."
- Source: https://elevenlabs.io/docs/best-practices/prompting/normalization: "Normalization is enabled by default for all TTS models." Spell out "3.5" as "three point five"; use a model trained to read numbers; "Expand all abbreviations to their full spoken forms." Multilingual v2 reads large numbers better than Flash v2.5 (for example "$1,000,000").

### 1h. Pronunciation (OFFICIAL)
- Source: https://elevenlabs.io/docs/best-practices/prompting/pronunciation
- IPA on v4: wrap in forward slashes, e.g. `/IPA/`, inside the text. Mark stress with ˈ and ˌ. "IPA pronunciation is more consistent than in previous models, but results can still vary by voice and phrase."
- CMU Arpabet recommended for v2 models. Phoneme tags only work on `eleven_flash_v2`. For Multilingual v2 (no phoneme tags), use phonetic respelling or alias tags.
- Pronunciation dictionaries: only phoneme or alias replacements; search is case sensitive.
- Hindi/Devanagari guidance on this page: NOT FOUND.
- Hindi docs version (snippet only, https://elevenlabs.io/docs/hi/overview/capabilities/text-to-speech/best-practices): v3 IPA "70+ languages," "80-90% pronunciation consistency." Not verified in full.

### 1i. Voice settings (OFFICIAL)
- Source: https://elevenlabs.io/docs/product-guides/playground/text-to-speech
  - Stability: default 50 ("generally a great starting point"). Low = wider emotional range but "overly random"; high = "monotonous."
  - Similarity (`similarity_boost`): common setting about 75. "Similarity is not available for the Eleven v3 model."
  - Style exaggeration: default 0. Docs recommend keeping it at 0 "at all times." Higher values add compute and latency and make the model "slightly less stable." Not available on Eleven v4.
  - Speaker boost (`use_speaker_boost`): "not available for the Eleven v3 model."
  - Speed: default 1.0; range 0.7 to 1.2; not on v3 or v4.

### 1j. Credits, slots, clone types
- Voice Design cost: preview-text credits only, once per run of three (https://elevenlabs.io/docs/eleven-creative/voices/voice-design). OFFICIAL.
- Hindi page (OFFICIAL, https://elevenlabs.io/text-to-speech/hindi): free tier "10,000 characters per month"; text box shows "302 / 1000" (about 1,000 characters per generation). Pricing based on characters generated.
- Clone types: Voice Design "experimental"; Professional Voice Clone recommended for quality; PVCs not fully optimized for v3.
- Voice-slot counts and Instant Voice Clone limits: NOT FOUND (voice-cloning page HTTP 403).

### 1k. Policy on real voices
- OFFICIAL help center, "What are No-Go Voices?": https://help.elevenlabs.io/hc/en-us/articles/22584327690897 (snippet only). Safeguard against clones that approximate prominent public figures, including political figures.
- COMMUNITY summaries: https://conductatlas.com/platform/elevenlabs/elevenlabs-usage-policy/impersonation-of-real-individuals/ says you cannot make a recording that sounds like a real person if the aim is to mislead about who is speaking. Consent rule covers public figures and private individuals.
- ElevenLabs runs an Iconic Voice Marketplace with licensed celebrity voices (https://terms.law/ai-output-rights/elevenlabs/, COMMUNITY summary).
- Practical rule: describe traits (age, timbre, pacing, region); never name a real actor or say "sounds like X."

---

## (2) Voice settings for expressive dramatic speech

| Setting | Default | Docs say | Elder/god/narrator | Shouting | Source |
|---|---|---|---|---|---|
| Stability | 50 | Low = wider range, more random; high = monotonous | Mid (about 40 to 60, COMMUNITY) | Lower (about 25 to 40, COMMUNITY) | OFFICIAL default; ranges COMMUNITY (promptspace.in, DataCamp) |
| Similarity | ~75 | Adherence to original voice; off on v3 | 75 where model allows | 75 | OFFICIAL (playground page) |
| Style exaggeration | 0 | Keep at 0 | 0 | 0 | OFFICIAL |
| Speaker boost | on | Off on v3 | n/a on v3 | n/a on v3 | OFFICIAL |
| Speed | 1.0 | 0.7 to 1.2 | 0.9 to 1.0 (my suggestion, untested) | 1.0 to 1.1 (my suggestion, untested) | OFFICIAL range; values not sourced |
| Guidance scale (design only) | 5 (API) | Higher = stricter prompt, risk of robotic | 8 to 12 for accuracy, 3 to 5 for exploration | same | OFFICIAL (API ref, v3 blog) |

Notes:
- Drama should come from tags, punctuation and text, not the style slider, per the docs' keep-at-0 advice.
- COMMUNITY guide (https://www.promptspace.in/blog/elevenlabs-ai-voice-generator-complete-guide-2026) suggests character/drama stability 25 to 40 and style 80. Style 80 conflicts with the official advice and is not usable on v3.
- COMMUNITY (DataCamp Hindi tutorial, Aug 2026, https://www.datacamp.com/hi/tutorial/elevenlabs-voice-cloning): start stability 40 to 50 percent and similarity about 75 percent.

---

## (3) Writing Hindi text for TTS

- Official Hindi page sample is Devanagari (https://elevenlabs.io/text-to-speech/hindi). The page says the TTS "can adapt to various regional Hindi accents" and mentions "Mumbai to Delhi accents" (marketing; no specifics).
- Devanagari vs Roman Hinglish: official guidance NOT FOUND. Test both.
- Numbers: spell out in words (normalization doc). Hindi number-word guidance: NOT FOUND.
- Abbreviations: expand them (normalization doc).
- Pauses: ellipses, full stops, line breaks. SSML break not supported on v3 or v4.
- Emphasis: capitals work for Roman text (v3 blog). For Devanagari, use a tag such as [shouts] or [booming] instead.
- Nukta letters (क़, ज़, फ़): NOT FOUND.
- Schwa deletion (e.g. नमस्ते read as "namaste"): only a third-party reseller claims this (Segmind). NOT verified.
- Long vowels and Sanskritised names: NOT FOUND in docs. Test each name with 3 generations.
- Pronunciation fixes: IPA in slashes on v4; alias or phonetic respelling on Multilingual v2; pronunciation dictionaries for replacements (pronunciation page).
- Regional accent: put the variant in the first sentence (docs). Whether "Mumbai" or "Delhi" changes output: NOT verified.

---

## (4) Community knowledge (COMMUNITY, unofficial)

Status: Reddit could not be fetched. One r/ElevenLabs thread surfaced in search ("Voice design tips please?", https://redlib.cypherpunktools.com/r/ElevenLabs/comments/1l849df/voice_design_tips_please), but the fetch failed on TLS so the replies are unread. No community.elevenlabs.io threads were reachable. No YouTube transcripts were read. No real Hindi voice-design prompt with a guidance value was found.

- DataCamp Hindi tutorial (https://www.datacamp.com/hi/tutorial/elevenlabs-voice-cloning): generate at least 5 to 10 variations before choosing.
- NarrationBox guide (https://help.narrationbox.com/en/articles/12910157-enbee-v2-style-instructions-guide): example style "Speak in a deep, calm, meditative voice with slow pacing and warm authority." Warns against long bracketed descriptions; put them in the style box. Elderly voices: not covered.
- Segmind Hindi pages (https://www.segmind.com/pixelflows/hindi-elevenlabs-tts-api): reseller, low authority; claims eleven_multilingual_v2 with `hi`.
- Plushcap anime blog (https://www.plushcap.com/content/elevenlabs/blog/elevenlabs-anime-voice-generator-create-realistic-ai-anime-narration): no settings; low value.

---

## Copy-ready list: community prompts (with source URL, language, guidance value, verdict)

Target was 20 real community prompts. Found 18 third-party prompts, plus 2 official examples. None is Hindi. Guidance value = the source's own "prompt adherence %" label (Dubformer), not the API guidance_scale. No audio was generated, so verdict is "untested" unless the source states a result.

Dubformer Voice Design prompt table (https://help.dubformer.ai/articles/8847778-voice-design-prompting):
1. Female Sports Commentator: "High-energy female football commentator, thick British accent, very quick pace, lively and immersed in the action" | English (British) | 25% | untested.
2. Drill Sergeant: "Angry army drill sergeant shouting at soldiers at a fast pace" | English | 25% | untested.
3. Evil Ogre: "Massive evil ogre at a quick pace with a silly, resonant tone" | English | 30% | untested.
4. Relatable British Entrepreneur: "Man in his 30s to early 40s, thick British accent, natural pace, like talking to a friend" | English (British) | 40% | untested.
5. Southern Woman: "Older woman with a thick Southern accent, sweet and sarcastic" | English | 35% | untested.
6. Movie Trailer Voice: "Dramatic voice for building anticipation in action or thriller trailers" | English | 20% | untested.
7. Squeaky Mouse: "Cute, little, squeaky mouse" | English | 20% | untested.
8. Angry Pirate: "Angry old pirate, loud and boisterous" | English | 30% | untested. Closest to an elder shouting voice.
9. New Yorker: "Deep, gravelly, thick New York accent, tough, world-weary, cynical" | English (US) | 40% | untested. Closest to a deep elder voice.
10. Spanish Support Agent: "Native Spanish, español europeo (sin rasgos de español latinoamericano). Female, 35–40, Ok quality, reliable support operator, reassuring and confident" | Spanish | 30% | untested. Shows the "Native <Language>" template with a regional variant.
11. Arabic Customer Service: "Female, 30–40, excellent quality, professional customer service agent, warm, confident, polite" | Arabic | 35% | untested.
12. Polish Creative Narrator: "Male, 48–58, excellent quality, creative dreamer, curious, gentle, inviting" | Polish | 32% | untested. Narrator template.
13. Mad Scientist: "Eccentric scientist with rapid, erratic speech that speeds up with excitement, a German-tinged accent that strengthens when agitated, and a wide pitch range" | English (German-tinged) | 38% | untested.

Techpresso ElevenLabs prompt library (https://academy.techpresso.co/prompts/elevenlabs-prompts), no settings given:
14. Cinematic Movie-Trailer Voice: dense paragraph covering gender, age, accent, timbre, pace; "deep, gravelly, resonant baritone with chest weight" | English | none | untested.
15. Noir Detective: "middle-aged male, mid-Atlantic American accent, smoky low register"; "tired, cynical, slow delivery" | English | none | untested.
16. Calm Meditation Guide: "soft, breathy" voice with "soothing mid-low pitch"; paired with high stability and low style | English | none | untested.

Gptprompts.ai templates (https://gptprompts.ai/ai-prompts-elevenlabs), no settings given:
17. Structure: "A [age-range] [gender] voice with a [accent] accent," then tone, pacing, emotional feel | English | none | untested.
18. "British male narrator, 40s, deep and measured voice, BBC documentary style, precise diction, slight gravitas" | English | none | untested. Narrator template.

Official examples (OFFICIAL, for wording only):
19. ElevenLabs Voice Design v3 blog (https://elevenlabs.io/blog/voice-design-v3): "Perfect audio quality. Elderly male, thick Scottish accent, slow and reflective, gravelly timbre." | English | guidance 10 cited in post | no verdict stated.
20. fal.ai copy of the ElevenLabs design schema (https://fal.ai/models/fal-ai/elevenlabs/text-to-voice/design/eleven-v3/llms.txt): "A scary old and haggard witch who is sneaky and menacing. She has a croaky, harsh, shrill, high-pitch voice that cackles." | English | guidance default 5 | no verdict stated. Closest official elder/creature example.

Seen only as search snippets (not counted): ElevenLabs Voice Design 2.0 blog (https://elevenlabs.io/blog/voice-design-update) lists "A scary witch with a hushed voice," a yeti with a deep, rumbling voice, and an old British male with a raspy, deep voice; it says "we haven't nailed a 'robot' voice yet."

---

## Do / Don't for Hindi (sourced)

1. DO state the language in the first sentence ("Native Hindi"). https://elevenlabs.io/docs/eleven-creative/voices/voice-design
2. DO add the regional variant in that same sentence if you want one. Same page.
3. DON'T use "accent" for rhythm or tune; use "intonation." Same page.
4. DON'T use reverb, echo, phone or tape in the description. Same page.
5. DON'T use "foreign" or "exotic." Same page.
6. DO use `eleven_v3` (Hindi listed, 5,000 characters) for tags and drama. DON'T use `eleven_flash_v2` (English only). https://elevenlabs.io/docs/overview/models
7. DO check large numbers on the model you pick: Multilingual v2 reads "$1,000,000" correctly, Flash v2.5 does not. https://elevenlabs.io/docs/best-practices/prompting/normalization
8. DON'T use SSML `<break>` on v3 or v4; use ellipses, full stops, line breaks and tags. https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
9. DON'T stack many break tags (instability). Same page.
10. DO spell out numbers and expand abbreviations; normalization is on by default. https://elevenlabs.io/docs/best-practices/prompting/normalization
11. DO write Devanagari, as the official Hindi page does, and test a Roman version beside it. https://elevenlabs.io/text-to-speech/hindi (Roman guidance NOT FOUND)
12. DO use IPA between slashes on v4 for single words the model gets wrong. https://elevenlabs.io/docs/best-practices/prompting/pronunciation
13. DON'T rely on phoneme tags for Hindi: they only work on `eleven_flash_v2`, which is English-only. Pronunciation page and models page.
14. DO keep preview text in the voice's tone and use a full sentence or two. https://elevenlabs.io/docs/eleven-creative/voices/voice-design
15. DO generate 5 to 10 variations and keep the best (COMMUNITY). https://www.datacamp.com/hi/tutorial/elevenlabs-voice-cloning
16. DO use English audio tags and English style instructions even for a Hindi transcript (COMMUNITY). https://help.narrationbox.com/en/articles/12910157-enbee-v2-style-instructions-guide
17. DON'T turn on similarity or speaker boost for v3; not available there. https://elevenlabs.io/docs/product-guides/playground/text-to-speech
18. DON'T name a real actor or singer in the prompt. COMMUNITY summary of policy: https://conductatlas.com/platform/elevenlabs/elevenlabs-usage-policy/impersonation-of-real-individuals/

---

## Sources visited

OFFICIAL (fetched):
- https://elevenlabs.io/docs/eleven-creative/voices/voice-design
- https://elevenlabs.io/blog/voice-design-v3
- https://elevenlabs.io/docs/api-reference/text-to-voice/design
- https://elevenlabs.io/docs/overview/models
- https://elevenlabs.io/docs/product-guides/playground/text-to-speech
- https://elevenlabs.io/blog/v3-audiotags
- https://elevenlabs.io/blog/elevenlabs-audio-tags-list
- https://elevenlabs.io/blog/eleven-v4
- https://elevenlabs.io/docs/best-practices/prompting
- https://elevenlabs.io/docs/best-practices/prompting/eleven-v3 (v4 cross-reference only)
- https://elevenlabs.io/docs/best-practices/prompting/pronunciation
- https://elevenlabs.io/docs/best-practices/prompting/normalization
- https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
- https://elevenlabs.io/text-to-speech/hindi
- https://elevenlabs.io/blog/generate-high-quality-indian-accent-text-to-speech (no Hindi content)

OFFICIAL (snippet only):
- https://elevenlabs.io/blog/voice-design-update
- https://help.elevenlabs.io/hc/en-us/articles/22584327690897
- https://elevenlabs.io/text-to-speech/indian-accent
- https://elevenlabs.io/docs/hi/overview/capabilities/text-to-speech/best-practices

COMMUNITY / THIRD-PARTY (fetched):
- https://help.dubformer.ai/articles/8847778-voice-design-prompting
- https://academy.techpresso.co/prompts/elevenlabs-prompts
- https://gptprompts.ai/ai-prompts-elevenlabs
- https://www.datacamp.com/hi/tutorial/elevenlabs-voice-cloning
- https://www.promptspace.in/blog/elevenlabs-ai-voice-generator-complete-guide-2026
- https://help.narrationbox.com/en/articles/12910157-enbee-v2-style-instructions-guide
- https://www.plushcap.com/content/elevenlabs/blog/elevenlabs-anime-voice-generator-create-realistic-ai-anime-narration
- https://fal.ai/models/fal-ai/elevenlabs/text-to-voice/design/eleven-v3/llms.txt
- https://zoutons.com/news/elevenlabs-voice-youtube-indian-languages-2026 (coupon page, no usable content)

COMMUNITY (snippet only):
- https://help.dubformer.ai/en/articles/6504616-voice-design
- https://www.segmind.com/pixelflows/hindi-elevenlabs-tts-api
- https://conductatlas.com/platform/elevenlabs/elevenlabs-usage-policy/impersonation-of-real-individuals/
- https://terms.law/ai-output-rights/elevenlabs/
- https://redlib.cypherpunktools.com/r/ElevenLabs/comments/1l849df/voice_design_tips_please (fetch failed)

Failed or blocked:
- https://www.reddit.com/r/ElevenLabs/search/?q=voice+design+hindi (blocked)
- https://elevenlabs.io/docs/overview/capabilities/voice-cloning (HTTP 403)
- https://elevenlabs.io/docs/eleven-api/guides/how-to/voices/voice-design.md (HTTP 403)
- https://help.elevenlabs.io/hc/en-us/articles/29316373074577-... (HTTP 403)

Searches: about 30. Fetches: about 35 attempted, about 27 returned content.

---

## Gaps

1. Real Reddit or ElevenLabs forum posts with Hindi or elder/god voice prompts: NOT FOUND (Reddit blocked; forum not reachable).
2. No real Hindi Voice Design prompt with a guidance value found anywhere.
3. Official god/elder/narrator Voice Design prompt with guidance: NOT FOUND (only the Scottish elderly male example and the witch example).
4. Official full v3 tag list and tag-per-sentence cap: NOT FOUND (v3 section cross-refers to the v4 list; no numeric cap).
5. v3 stability labels Creative/Natural/Robust: NOT FOUND.
6. Voice Design preview count per call: NOT FOUND (API example shows one; docs say three in the UI).
7. Whether Voice Design accepts `eleven_v4`: NOT FOUND.
8. Guidance scale conflict: API 0 to 100 default 5; docs UI examples 20% to 40%; blog 8 to 12. Mapping between UI slider and API value: NOT FOUND.
9. Hindi-specific rules (Roman vs Devanagari, nukta, long vowels, Sanskritised names, Hindi number words, schwa deletion): NOT FOUND in official docs.
10. Mumbai vs Delhi vs neutral accent control: marketing text only; no official example.
11. Voice-slot limits and Instant vs Professional clone limits and plan credit costs: NOT FOUND (voice-cloning page 403).
12. No audio was generated; no verdict in this file is from listening.
13. Output path: C:\Users\Satvik\reel3_masters\voice_research\ was refused by the worktree path guard hook, so this file is written inside the worktree at voice_research\R5_ELEVENLABS_HINDI_ENGLISH_DEEP.md. Copy to C: needed.
