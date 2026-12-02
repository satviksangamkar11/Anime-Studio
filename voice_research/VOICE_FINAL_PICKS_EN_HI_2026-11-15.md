# Reel 3 voices: FINAL PICKS, English + Hindi (2026-11-15). Marathi is PARKED (owner).
Made after re-reading all 21 prompts in VOICE_REPORT_AND_PROMPTS_2026-11-15.md and the ElevenLabs Voice Design guide (research/ELEVENLABS_VOICE_PROMPTING_GUIDE_2026-11-15.md). Owner: all voices are NEW, made in ElevenLabs Voice Design, anime-dub style (anime-dub layer = section 10 of the report). No ElevenLabs call has been made.

## What I checked against the guide, and what I changed
- Format: the guide wants "Native <Language>. <Gender>, <Age range>. <Quality>. Persona: <2-5 words>. Emotion: <2-3 adjectives>. <timbre, pacing, delivery>". Our earlier prompts had the right content but not that form, and used "excellent audio quality" where the guide's descriptor is "Excellent quality" / "Broadcast quality". Fixed below.
- English accent: all earlier English prompts said "neutral global accent" (vague; the guide asks for a clear accent). Below: "neutral American accent". Owner may swap to Indian English (one word).
- The guide's own attribute list includes "godlike being" as a character type and "resonant" as timbre: used for Yoganidra.
- Preview text must match the mood and should be 100-1000 characters (longer = more stable). The earlier previews were invented (lullaby, Madhu and Kaitabha). Final previews are the REAL Reel 3 lines (v3 packet wording; the v4.4.2 wording is unapproved), so each saved voice is proven on our script.
- Guidance Scale: higher sticks to the prompt, lower gives better audio. For gods/narrator accuracy use 30-35%; go to 25% if the 3 candidates sound stiff.
- Rejected: Y-B (lullaby, "breathy": wrong role, she is calm and dignified, "thundercloud, not frightening", and breathiness hurts clarity); B-B (urgent, commanding: Brahma in Reel 3 is concerned, reverent, hopeful); N-B as primary (deep mid-low 50s would sound like Brahma).
- The three voices must stay clearly apart: Narrator = mid-pitched male 40s; Brahma = deep older male 60s; Yoganidra = deep resonant female.
- Continuity: Reels 1-2 have their own Narrator and Brahma voices; new voices change the series sound (owner chose this).

## PICK 1: YOGANIDRA (old prompt Y-A; backup Y-C). Guidance 35%.
Hindi prompt:
```
Native Hindi, standard North Indian intonation. Female, 40-50. Excellent quality. Persona: godlike cosmic mother. Emotion: serene, majestic, compassionate. Deep resonant mid-low female voice, smooth and warm, slow unhurried pace with long calm pauses, quiet authority like distant thunder held gently, clear diction.
```
Hindi preview:
```
ब्रह्मा जी, आपने मेरी स्तुति क्यों की? अपनी इच्छा बताइए। अब जब मैं आपके सामने प्रकट हो चुकी हूँ, आपका कार्य अवश्य सिद्ध होगा। मैं दक्ष की पत्नी से उनकी पुत्री बनकर जन्म लूँगी। मैं शिव जी को मोहित करूँगी, ताकि वे स्वयं मुझे अपनी पत्नी बनाएँ।
```
English prompt:
```
Native English, neutral American accent. Female, 40-50. Excellent quality. Persona: godlike cosmic mother. Emotion: serene, majestic, compassionate. Deep resonant low-mid female voice, smooth and warm, slow unhurried pace with long calm pauses, quiet authority like distant thunder held gently, clear diction.
```
English preview:
```
Brahma, why have you praised me? Tell me your wish. Now that I stand before you, your task can be accomplished. I shall be born from Daksha's wife as his daughter. I shall enchant Shiva, so that he himself takes me as his wife.
```
Backup Y-C (commanding, 50s): use Y-HI-C / Y-EN-C from section 4 of the report, rewritten in the same form, only if A sounds too soft.

## PICK 2: BRAHMA (old prompt B-A; backup B-C). Guidance 33%.
Hindi prompt:
```
Native Hindi, standard North Indian intonation. Male, 60-70. Excellent quality. Persona: ancient creator god. Emotion: wise, concerned, reverent. Deep warm mid-low male voice, dark rounded tone, slow pace with thoughtful pauses, volume rises on important words and falls back softly.
```
Hindi preview:
```
हे विष्णुमाया, समस्त जगत के स्रोत, संसार के कल्याण के लिए आपको प्रणाम। शिव जी अकेले रहते हैं और पत्नी नहीं चाहते। कृपया उन्हें मोहित कीजिए, ताकि वे स्वयं विवाह करना चाहें। मैं यह संसार के कल्याण के लिए माँगता हूँ।
```
English prompt:
```
Native English, neutral American accent. Male, 60-70. Excellent quality. Persona: ancient creator god. Emotion: wise, concerned, reverent. Deep warm mid-low male voice, dark rounded tone, slow pace with thoughtful pauses, volume rises on important words and falls back softly.
```
English preview:
```
O Vishnumaya, source of all worlds, I bow to you for the welfare of all. Shiva lives alone and desires no wife. Enchant him, so that he himself wishes to take a wife. I ask this for the welfare of the world.
```

## PICK 3: NARRATOR (old prompt N-A; backup N-B only if it stays clearly different from Brahma). Guidance 30%.
Hindi prompt:
```
Native Hindi, standard North Indian intonation. Male, 40-50. Broadcast quality. Persona: mythological storyteller. Emotion: calm, wise, engaging. Smooth mid-pitched male voice, even steady pace with clear diction, soft pauses at sentence ends, gentle rise on moments of wonder.
```
Hindi preview:
```
पिछली बार, ब्रह्मा जी ने कामदेव का शाप हल्का किया था। प्रेम के देवता कामदेव अपनी वधू रति से फिर मिल गए थे। लेकिन शिव जी विवाह नहीं करना चाहते थे। वे अकेले, गहरे ध्यान में लीन रहते थे। एक बार, एक सुंदर स्त्री की इच्छा करने पर शिव जी ने ब्रह्मा जी को फटकारा था।
```
English prompt:
```
Native English, neutral American accent. Male, 40-50. Broadcast quality. Persona: mythological storyteller. Emotion: calm, wise, engaging. Smooth mid-pitched male voice, even steady pace with clear diction, soft pauses at sentence ends, gentle rise on moments of wonder.
```
English preview:
```
Last time, Brahma softened Kamadeva's curse. Kamadeva, the god of love, was reunited with his bride, Rati. But Shiva wanted no wife. He remained alone, absorbed in deep meditation. Shiva had once rebuked Brahma for desiring a beautiful woman.
```

## How the owner runs it (ElevenLabs Voice Design)
Eleven v3. Paste the prompt, paste the preview, set Guidance Scale as above, Loudness default, Generate (3 candidates per generation). Listen to all 3 for each of the 6 voices, save one per voice, send me the 6 saved voice ids. Then I test-read the real lines (014, 016A, 013, 015A, 001-004) before locking. If a set is poor: try the backup prompt, then lower Guidance to 25%.
