# Reel 3 voices: report + 18 Voice Design prompts (Hindi + English, Marathi dropped)
Date 2026-11-15. Voices needed: Narrator, Brahma, Yoganidra (new). Style only; no actor is cloned or named in any prompt.

## 1. Honest evidence level (read first)
- Actors: only ONE Hindi Naruto voice is confirmed with 2 sources (Naruto = Urvi Ashar, Cartoon Network India 2008-09). All other Hindi names come from one fan site (animemirchi) = unconfirmed. English cast of 14 is confirmed (Viz dub). Hindi studio/director/adapter: NOT FOUND.
- Tonality: written sources on how the Hindi dub voices sound are almost empty (R2 0 of 11 characters, R3 1 of 19, R4 thin). So tonality below is MEASURED from 29 clips (R6) where possible, and marked INTERPRETATION where not. The pitch tracker was weak (8 of 29 clips reliable). Nobody has listened to the clips yet.
- Full cast tables and conflicts: R1_NARUTO_DUB_CASTS.md. Measurements: R6_AUDIO_MEASUREMENTS.md.

## 2. Tonality per character type (what we can state)
| Type | Measured | Status | Words we use |
|---|---|---|---|
| Elder sage (Hagoromo-type, 1 reliable Hindi clip) | F0 ~116-139 Hz, dark tilt, wide loudness range, long pauses (0.16-0.46 s) | Partly measured | mid-low, dark, unhurried, long pauses |
| God / Pain-type | F0 ~113 Hz, dark, low brightness | Measured on median; "raspy" rejected (no evidence) | deep, dark, weighty. NOT raspy |
| Female authority (Konan/Kushina/Tsunade-type) | F0 ~223 Hz, moderate loudness variation, clear, controlled | Moderate, low-confidence clips | mid-pitched, clear, controlled, dignified |
| Narrator (Hindi recap/intro) | F0 ~202 Hz, ~4.5 syll/s, narrow loudness range, almost no pauses | 2 reliable clips | steady, even, brisk |
| Monster-god (Kurama) | nothing reliable | Insufficient data | not used |
Reel 3 speed note: our narration is slower than the dub narrators (script is contemplative), so we ask for "unhurried" even though the measured dub narrator is brisk. That is a creative choice, not a measurement.

## 3. How to run (settings, from the official guide)
- Format per prompt: line 1 language+variant, gender, age, quality; line 2 persona (2-5 words) + 2-3 emotions; line 3 timbre, pace, delivery.
- Hindi: write "intonation", never "accent". No effect words (reverb, echo, phone, tape).
- Preview text in the voice's own language (Devanagari for Hindi), 100-1000 chars, matching the mood.
- Model: Eleven v3 (lists Hindi). Guidance scale 30-35% for gods/narrator accuracy; use 25% if the three candidates sound stiff. Each Generate = 3 candidates for one preview charge; try each of the 3 prompt variants (A/B/C) and pick the best. Loudness default.
- Check after saving: read it the real Reel 3 lines (shots 6, 11, 13, 14, 15, 16 for Brahma/Yoganidra) before locking.
- Existing Reel 2 ids stay valid (Narrator en XTdzBt8oIEvodkwhxeA0, hi kZKm3BYbXfahOLAxYZG0; Brahma en qNkzaJoHLLdpvgh5tISm, hi cPoqAvGWCPfCfyPMwe4z - owner memory also lists NWJeAzKaFXnGAdseGUGV, CONFIRM which). The prompts below are for NEW or replacement voices; Yoganidra is the only mandatory new one.

---
## 4. YOGANIDRA (new, female, divine, calm; "thundercloud, not frightening")
### Hindi
**Y-HI-A (dignified, resonant)**
```
Hindi, standard North Indian intonation, female, 40s, excellent audio quality.
Cosmic goddess, serene, majestic, compassionate.
Deep resonant mid-low female voice, smooth and warm, slow unhurried pace with long calm pauses, quiet authority like distant thunder held gently.
```
Preview: `मैं वही हूँ जो हर जीव की आँखों में नींद बनकर उतरती हूँ। जब सृष्टि थक जाती है, तब मैं उसे अपनी गोद में सुला लेती हूँ। डरो मत, यह अंत नहीं है, यह विश्राम है। जागने का समय आएगा, और तब सब कुछ फिर से नया होगा।`

**Y-HI-B (softer, lullaby-adjacent)**
```
Hindi, standard North Indian intonation, female, 30s, very good audio quality.
Gentle goddess of sleep, tender, mysterious, reassuring.
Soft low-pitched voice with a slight breathy warmth, very slow pace, each line drawn out and settling down at the end, never harsh.
```
Preview: `सो जाओ, थके हुए संसार। रात की चादर तुम्हारे ऊपर है। मैं यहीं हूँ, हर साँस के साथ, हर स्वप्न के पार। सब कुछ ठीक है। बस आँखें बंद करो और मुझ पर भरोसा रखो।`

**Y-HI-C (commanding, stronger)**
```
Hindi, standard North Indian intonation, female, 50s, broadcast audio quality.
Ancient divine queen, commanding, calm, unshakeable.
Rich deep female voice with a slow measured pace, firm clear diction, low steady volume that fills the room without shouting, emphasis on key words.
```
Preview: `मैं ही वह शक्ति हूँ जिसमें विष्णु विश्राम करते हैं। मेरे बिना जागरण नहीं, और मेरे बिना निद्रा नहीं। सुनो, यह वचन ध्यान से सुनो। जो मैं देती हूँ, उसे कोई छीन नहीं सकता।`

### English
**Y-EN-A (dignified, resonant)**
```
English, neutral global accent, female, 40s, excellent audio quality.
Cosmic goddess, serene, majestic, compassionate.
Deep resonant low-mid female voice, smooth and warm, slow unhurried pace with long pauses, quiet authority like distant thunder held gently.
```
Preview: `I am the one who descends as sleep into every living eye. When creation grows tired, I lay it down in my lap. Do not be afraid. This is not an ending, it is rest. The time to wake will come, and everything will begin anew.`

**Y-EN-B (softer)**
```
English, neutral global accent, female, 30s, very good audio quality.
Gentle goddess of sleep, tender, mysterious, reassuring.
Soft low-pitched voice with a slight breathy warmth, very slow pace, each line settling down at the end, never harsh or whispery to the point of losing clarity.
```
Preview: `Sleep now, weary world. The night is a blanket over you. I am here, in every breath, beyond every dream. All is well. Only close your eyes and trust me.`

**Y-EN-C (commanding)**
```
English, neutral global accent, female, 50s, broadcast audio quality.
Ancient divine queen, commanding, calm, unshakeable.
Rich deep female voice, slow measured pace, firm clear diction, low steady volume that fills the room without shouting, emphasis on key words.
```
Preview: `I am the power in whom Vishnu rests. Without me there is no waking, and without me there is no sleep. Listen. Listen closely to this promise. What I give, none can take away.`

---
## 5. BRAHMA (male, elder creator, four-faced god; replacement/alt to Reel 2 voice)
### Hindi
**B-HI-A (elder sage, warm)**
```
Hindi, standard North Indian intonation, male, 60s, excellent audio quality.
Ancient creator god, wise, weary, benevolent.
Deep warm mid-low male voice, dark rounded tone, slow pace with thoughtful pauses, loudness rises on important words and falls back softly.
```
Preview: `हे नारायण, मैंने सृष्टि रची, पर मैं भी थक गया हूँ। चारों वेद मेरे मुख से निकले, फिर भी मेरे भीतर एक प्रश्न बाकी है। यह निद्रा क्या है जो तुम्हें घेर लेती है? बताओ, मैं सुन रहा हूँ।`

**B-HI-B (stronger, vigilant)**
```
Hindi, standard North Indian intonation, male, 50s, very good audio quality.
Majestic god, grave, urgent, authoritative.
Deep chest-resonant male voice, steady controlled pace, firm and clear, slightly louder on commands, long pause before key lines.
```
Preview: `सुनो, देवताओ। संकट गहरा है और समय कम है। कोई भी अकेला इस विपत्ति को नहीं रोक सकता। हमें मिलकर उस देवी की शरण में जाना होगा जो सब की निद्रा का कारण है। उठो और मेरे साथ चलो।`

**B-HI-C (gentle grandfatherly)**
```
Hindi, standard North Indian intonation, male, 70s, good audio quality.
Grandfatherly creator, tender, reflective, patient.
Mid-low male voice, soft and slightly aged, slow gentle pace, quiet pauses, warm smile in the voice.
```
Preview: `बेटा, मैंने तुम सबको बनाया है, और मैं तुम्हारे हर डर को जानता हूँ। घबराओ मत। जब रात सबसे गहरी होती है, तब सुबह सबसे पास होती है। थोड़ा धैर्य रखो, सब ठीक होगा।`

### English
**B-EN-A (elder sage, warm)**
```
English, neutral global accent, male, 60s, excellent audio quality.
Ancient creator god, wise, weary, benevolent.
Deep warm mid-low male voice, dark rounded tone, slow pace with thoughtful pauses, volume rises on important words and falls back softly.
```
Preview: `O Narayana, I created the worlds, yet even I have grown tired. The four Vedas came from my mouths, and still a question remains within me. What is this sleep that surrounds you? Tell me, I am listening.`

**B-EN-B (stronger, vigilant)**
```
English, neutral global accent, male, 50s, very good audio quality.
Majestic god, grave, urgent, authoritative.
Deep chest-resonant male voice, steady controlled pace, firm and clear, slightly louder on commands, long pause before key lines.
```
Preview: `Listen, gods. The danger is deep and time is short. None of us can stop this calamity alone. We must go together to the goddess who is the cause of all sleep. Rise, and come with me.`

**B-EN-C (gentle grandfatherly)**
```
English, neutral global accent, male, 70s, good audio quality.
Grandfatherly creator, tender, reflective, patient.
Mid-low male voice, soft and slightly aged, slow gentle pace, quiet pauses, a warm smile in the voice.
```
Preview: `Child, I made you all, and I know every one of your fears. Do not be afraid. When the night is deepest, the morning is nearest. Be patient a little longer, and all will be well.`

---
## 6. NARRATOR (story voice; most shots)
### Hindi
**N-HI-A (calm storyteller)**
```
Hindi, standard North Indian intonation, male, 40s, broadcast audio quality.
Warm mythological storyteller, calm, wise, engaging.
Smooth mid-pitched male voice, even steady pace with clear diction, soft pauses at sentence ends, gentle rise on moments of wonder.
```
Preview: `बहुत समय पहले, जब सृष्टि अभी नई थी, देवताओं ने एक ऐसी शक्ति को पुकारा जो हर प्राणी को विश्राम देती है। कहते हैं, उस रात आकाश भी चुप हो गया था। और तब शुरू हुई वह कथा जिसे आज भी लोग याद करते हैं।`

**N-HI-B (grave epic)**
```
Hindi, standard North Indian intonation, male, 50s, very good audio quality.
Epic Puranic narrator, solemn, reverent, awe-struck.
Deep mid-low male voice with a dark steady tone, slow measured pace, dramatic pauses before key names, never rushed.
```
Preview: `ब्रह्मांड के उस पार, जहाँ समय भी ठहर जाता है, विष्णु गहरी योगनिद्रा में लीन थे। उनके नाभि-कमल पर ब्रह्मा विराजमान थे। और तभी दो असुर, मधु और कैटभ, उस कमल की ओर बढ़े।`

**N-HI-C (soft intimate)**
```
Hindi, standard North Indian intonation, female, 30s, excellent audio quality.
Gentle story guide, tender, thoughtful, calm.
Clear mid-pitched female voice, warm and soft, unhurried pace, smooth connected phrasing, quiet emphasis on important words.
```
Preview: `आज मैं तुम्हें एक पुरानी कथा सुनाती हूँ। यह उस देवी की कथा है जो हर रात हमें सपनों में ले जाती हैं। सुनो ध्यान से, क्योंकि इसमें एक रहस्य छिपा है जो हम सबके लिए है।`

### English
**N-EN-A (calm storyteller)**
```
English, neutral global accent, male, 40s, broadcast audio quality.
Warm mythological storyteller, calm, wise, engaging.
Smooth mid-pitched male voice, even steady pace with clear diction, soft pauses at sentence ends, gentle rise on moments of wonder.
```
Preview: `Long ago, when creation was still new, the gods called upon a power that gives rest to every living being. They say that night, even the sky fell silent. And so began the tale that people still remember today.`

**N-EN-B (grave epic)**
```
English, neutral global accent, male, 50s, very good audio quality.
Epic Puranic narrator, solemn, reverent, awe-struck.
Deep mid-low male voice with a dark steady tone, slow measured pace, dramatic pauses before key names, never rushed.
```
Preview: `Beyond the edge of the cosmos, where time itself stands still, Vishnu lay lost in deep yoga-sleep. Brahma sat upon the lotus of his navel. And then two demons, Madhu and Kaitabha, advanced toward that lotus.`

**N-EN-C (soft intimate)**
```
English, neutral global accent, female, 30s, excellent audio quality.
Gentle story guide, tender, thoughtful, calm.
Clear mid-pitched female voice, warm and soft, unhurried pace, smooth connected phrasing, quiet emphasis on important words.
```
Preview: `Tonight I will tell you an old story. It is the story of the goddess who carries us into our dreams every night. Listen carefully, because a secret is hidden inside it, one that belongs to all of us.`

---
## 7. Next steps (owner picks)
1. Generate A/B/C for Yoganidra EN+HI first (mandatory new voice); pick 1 of 3 candidates each; give me the saved voice ids.
2. Decide whether Brahma and Narrator keep Reel 2 voices (consistency) or get new ones from section 5/6.
3. Optional: owner listens to the 29 downloaded clips (voice_research/clips) to correct the measured tonality words.
4. After ids are saved I add them to the Reel 3 voice cast file and run a test read of the real lines.

---
## 8. ADDED 2026-11-15 (check before ElevenLabs): Yoganidra MARATHI prompts (3), same 3-line format
Gap found: sections 4-6 had Hindi + English only; the Reel 3 finals include Marathi, and Yoganidra is the only NEW voice, so she needs a Marathi voice too (Narrator and Brahma keep their Reel 2 mr ids: Narrator 4mCfn38CsM9hGLvDrPxv, Brahma WkJcHHkxVUZl4ua7fWlW). Unverified: whether Voice Design gives a good Marathi voice (Eleven v3 lists Hindi in the official notes; Marathi support not confirmed in our saved docs). Try A/B/C, listen, and if all three are poor, use the Hindi/English voice id with Marathi text only after a test read.
**Y-MR-A (dignified, resonant)**
```
Marathi, standard Maharashtrian intonation, female, 40s, excellent audio quality.
Cosmic goddess, serene, majestic, compassionate.
Deep resonant mid-low female voice, smooth and warm, slow unhurried pace with long calm pauses, quiet authority like distant thunder held gently.
```
Preview: `मी तीच आहे जी प्रत्येक जीवाच्या डोळ्यांत झोप बनून उतरते. जेव्हा सृष्टी थकते, तेव्हा मी तिला माझ्या मांडीवर निजवते. घाबरू नकोस, हा शेवट नाही, ही विश्रांती आहे. जागे होण्याची वेळ येईल, आणि तेव्हा सर्व काही पुन्हा नवे होईल.`

**Y-MR-B (softer)**
```
Marathi, standard Maharashtrian intonation, female, 30s, very good audio quality.
Gentle goddess of sleep, tender, mysterious, reassuring.
Soft low-pitched voice with a slight breathy warmth, very slow pace, each line settling down at the end, never harsh.
```
Preview: `झोपा आता, थकलेल्या जगा. रात्रीची चादर तुमच्यावर आहे. मी इथेच आहे, प्रत्येक श्वासासोबत, प्रत्येक स्वप्नापलीकडे. सर्व काही ठीक आहे. फक्त डोळे मिटा आणि माझ्यावर विश्वास ठेवा.`

**Y-MR-C (commanding)**
```
Marathi, standard Maharashtrian intonation, female, 50s, broadcast audio quality.
Ancient divine queen, commanding, calm, unshakeable.
Rich deep female voice with a slow measured pace, firm clear diction, low steady volume that fills the room without shouting, emphasis on key words.
```
Preview: `मीच ती शक्ती आहे जिच्यात विष्णू विश्रांती घेतात. माझ्याशिवाय जागरण नाही, आणि माझ्याशिवाय निद्राही नाही. ऐका, हे वचन लक्ष देऊन ऐका. जे मी देते, ते कोणीही हिरावून घेऊ शकत नाही.`

## 9. READINESS CHECKLIST for the ElevenLabs run (owner asks before the run)
[x] 18 prompts (Yoganidra / Brahma / Narrator x Hindi / English x A/B/C) + 3 Marathi Yoganidra prompts = 21 prompts
[x] Format = official 3-line, no accent words, no effect words, previews in the voice's own language
[ ] Owner decides: Brahma and Narrator keep Reel 2 voices (consistency, recommended) or get new ones
[ ] Confirm Brahma Hindi id: cPoqAvGWCPfCfyPMwe4z (voices_cast_reel2) vs NWJeAzKaFXnGAdseGUGV (owner memory 11-13)
[ ] Owner generates in ElevenLabs (Generate = 3 candidates per prompt, Eleven v3, guidance 30-35%), picks one per language, sends the saved voice ids
[ ] Then I read the real Reel 3 Yoganidra lines (014, 016A) to test before locking

---
## 10. ADDED 2026-11-15 (owner: ALL voices are NEW, made in ElevenLabs Voice Design, anime-dub style): Marathi prompts for Brahma and Narrator + anime-dub layer
Owner decision: Narrator, Brahma and Yoganidra all get NEW voices in en / hi / mr (27 prompts = 3 characters x 3 languages x A/B/C). Existing: Hindi + English for all three (sections 4-6), Marathi Yoganidra (section 8). Added here: Marathi Brahma and Narrator. The old Reel 2 ids are no longer used for Reel 3 (kept only as a fallback). Same unverified-Marathi caveat as section 8.

### Brahma, Marathi
**B-MR-A (elder sage, warm)**
```
Marathi, standard Maharashtrian intonation, male, 60s, excellent audio quality.
Ancient creator god, wise, weary, benevolent.
Deep warm mid-low male voice, dark rounded tone, slow pace with thoughtful pauses, loudness rises on important words and falls back softly.
```
Preview: `हे नारायणा, मी सृष्टी रचली, पण मीही थकलो आहे. चारही वेद माझ्या मुखातून निघाले, तरीही माझ्या मनात एक प्रश्न उरला आहे. ही निद्रा काय आहे जी तुला वेढून टाकते? सांग, मी ऐकतो आहे.`

**B-MR-B (stronger, vigilant)**
```
Marathi, standard Maharashtrian intonation, male, 50s, very good audio quality.
Majestic god, grave, urgent, authoritative.
Deep chest-resonant male voice, steady controlled pace, firm and clear, slightly louder on commands, long pause before key lines.
```
Preview: `ऐका, देवांनो. संकट गहिरे आहे आणि वेळ कमी आहे. कोणीही एकटा ही आपत्ती थांबवू शकत नाही. आपल्याला एकत्र येऊन त्या देवीला शरण जावे लागेल जी सर्वांच्या निद्रेचे कारण आहे. उठा आणि माझ्यासोबत चला.`

**B-MR-C (gentle grandfatherly)**
```
Marathi, standard Maharashtrian intonation, male, 70s, good audio quality.
Grandfatherly creator, tender, reflective, patient.
Mid-low male voice, soft and slightly aged, slow gentle pace, quiet pauses, warm smile in the voice.
```
Preview: `बाळा, मी तुम्हा सर्वांना घडवले आहे, आणि मला तुमची प्रत्येक भीती ठाऊक आहे. घाबरू नका. जेव्हा रात्र सर्वात गडद असते, तेव्हा सकाळ सर्वात जवळ असते. थोडा धीर धरा, सर्व काही ठीक होईल.`

### Narrator, Marathi
**N-MR-A (calm storyteller)**
```
Marathi, standard Maharashtrian intonation, male, 40s, broadcast audio quality.
Warm mythological storyteller, calm, wise, engaging.
Smooth mid-pitched male voice, even steady pace with clear diction, soft pauses at sentence ends, gentle rise on moments of wonder.
```
Preview: `फार फार वर्षांपूर्वी, जेव्हा सृष्टी नुकतीच नवी होती, तेव्हा देवांनी अशा एका शक्तीला हाक मारली जी प्रत्येक प्राण्याला विश्रांती देते. सांगतात, त्या रात्री आकाशही शांत झाले होते. आणि तेव्हा सुरू झाली ती कथा जी आजही लोक आठवतात.`

**N-MR-B (grave epic)**
```
Marathi, standard Maharashtrian intonation, male, 50s, very good audio quality.
Epic Puranic narrator, solemn, reverent, awe-struck.
Deep mid-low male voice with a dark steady tone, slow measured pace, dramatic pauses before key names, never rushed.
```
Preview: `ब्रह्मांडाच्या पलीकडे, जिथे काळही थांबतो, तिथे विष्णू गाढ योगनिद्रेत मग्न होते. त्यांच्या नाभीकमलावर ब्रह्मदेव विराजमान होते. आणि तेव्हाच दोन असुर, मधु आणि कैटभ, त्या कमळाकडे सरसावले.`

**N-MR-C (soft intimate)**
```
Marathi, standard Maharashtrian intonation, female, 30s, excellent audio quality.
Gentle story guide, tender, thoughtful, calm.
Clear mid-pitched female voice, warm and soft, unhurried pace, smooth connected phrasing, quiet emphasis on important words.
```
Preview: `आज मी तुम्हाला एक जुनी कथा सांगते. ही त्या देवीची कथा आहे जी दर रात्री आपल्याला स्वप्नांत घेऊन जाते. नीट ऐका, कारण यात एक रहस्य दडलेले आहे जे आपल्या सर्वांसाठी आहे.`

### ANIME-DUB LAYER (how the research is applied; from R4 checklist, sourced facts only)
Voice Design sets the VOICE (timbre, age, pace). The anime-dub PERFORMANCE is added when each real line is generated:
- Emotion over words: write the emotion into the line direction (Eleven v3 audio tags such as [softly], [pause], [awe] where supported; test which tags v3 accepts in Hindi/Marathi) rather than re-translating literally (R4 1a).
- Divine/sage speech stays formal, Sanskritised register, no slang (R4 section 6, viewer expectation, INFERENCE).
- Keep non-verbal reactions short and clear (R4 3a); keep each scene's volume range consistent, no sudden screams (R4 3b); do not push pitch until the voice cracks (R4 3a).
- Hindi/Marathi run longer than English: lines already fit the unit windows (<= 3.20 words per second, score_plan windows); where a line overruns the mouth, shorten the line, do not speed the voice.
- Evidence limit (honest): the research found almost nothing written about how Hindi anime-dub gods, narrators and sages SOUND, so the voices follow our measured clips (R6) and the script's own mood, not a copied cast. Nobody has listened to the 29 clips yet; the owner's ear picks the final voices.

---
## 11. FINAL PICKS: see VOICE_FINAL_PICKS_EN_HI_2026-11-15.md (Marathi PARKED by owner 2026-11-15; sections 8 and 10 Marathi prompts are kept for later, not used).
