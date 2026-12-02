# ElevenLabs Voice Design: page notes (fetched 2026-11-15)

Page: https://elevenlabs.io/docs/eleven-creative/voices/voice-design
Companion file (full prompting guide pasted by owner): ELEVENLABS_VOICE_PROMPTING_GUIDE_2026-11-15.md (same folder).
Caveat: the fetch tool returned a condensed rewrite of the page, not the verbatim text. The "Owner paste" section below is the owner's own paste of the page intro, kept as written.

## Owner paste (page intro)

Voice Design lets you create a unique voice from a text prompt. It's designed to help when you can't find the exact voice you need in the Voice Library. Instead of choosing from existing options, you can generate a custom voice by describing it in your own words.

To get started, type a prompt describing the voice you want. You can include details like accent, gender, pacing, tone, and speaking style. The more specific your prompt, the more closely the voice will match your intent. If you're unsure, a simple prompt like "a calm male narrator" also works.

Voices created with Voice Design work with Eleven v4 (the latest model) and with earlier models including Eleven v3. They support audio tags. On Eleven v4 they may be less performative than on earlier models.

Note: Voice Design is still experimental. Professional Voice Clones (PVC) offer the highest quality and consistency; if a PVC fits your needs, use it. PVCs are fully supported on Eleven v4. They are not fully optimized for Eleven v3.

## Details from the fetched page

### Access and workflow
- In the app: Voices -> My Voices -> Add a new voice -> Voice Design.
- API: `/docs/api-reference/text-to-voice/design` (reference: `/docs/api-reference/text-to-voice`).
- Each generation produces THREE voice options. You pay only for the preview-text characters, once for all three samples; the character count shows in the preview text box.
- You select and save one option; saving uses one of your voice slots.
- Credits are consumed only when you generate voices.
- Preview text: write your own, or use Auto-generate, which creates preview text that includes audio tags.
- Quality note: Voice Design suits quick exploration and output quality varies. For consistent, production-ready results use a Professional Voice Clone from the library if one fits.

### Prompt structure (recommended)
Language and regional variant first -> gender and age range -> quality level -> short persona (2-5 words) -> 2-3 emotion adjectives -> 1-2 sentences on timbre, pacing, delivery.

### Pitfalls
- Do not say "accent" when you mean intonation or emphasis (can trigger dialect shifts).
- Avoid effects words: reverb, echo, phone, tape.
- Always state language and dialect explicitly to prevent drift.

### Audio quality
- Quality descriptors: ok, good, very good, excellent, studio, broadcast. "perfect audio quality" / "studio-quality recording" also work. Very niche voices can become less accurate when quality words are added.
- For intentional lo-fi: "poor audio quality", "low-fidelity audio", or omit quality words.

### Core traits
- Age: specific terms ("in their 20s", "elderly man").
- Tone/timbre: physical voice quality (deep, warm, gravelly, breathy), separate from emotion.
- Gender: can describe the sound instead of the identity.
- Accent: be specific; "thick" tends to work better than "strong"; avoid "foreign" / "exotic".
- Pacing: state speed and rhythm explicitly, and note any change and why.

### Text to preview
- Preview text must match the voice's personality and emotion; conflicting text gives unnatural results.
- Longer previews (a full sentence or short paragraph) give more stable, expressive results than short phrases.

### Parameters
- Loudness: volume of the preview and of the saved voice.
- Guidance Scale: how strictly the prompt is followed. Higher = closer to prompt but can lower audio quality for niche prompts; lower = more creative, less accurate. Use higher when accent or tone accuracy matters most. Example guidance values on the page range about 20% to 40%.

### Model compatibility (FAQ)
- Voice Design voices work with Eleven v4 and earlier models (including v3) and support audio tags; on v4 they may be less performative.
- PVCs fully supported on v4, not fully optimized for v3.

### Links
- Voice Library: https://elevenlabs.io/app/voice-library
- Voice Design in the app: https://elevenlabs.io/app/voice-lab?create=true&creationType=voiceDesign
- PVC: /docs/eleven-creative/voices/voice-cloning
- Eleven v4: /docs/overview/capabilities/text-to-speech/eleven-v4
- Voice Design guide: /docs/creative-platform/voices/voice-design

## For Reel 3 (our use)
- New voices needed: Yoganidra (female) in en, hi, mr; Narrator and Brahma already exist from Reel 2 (voice ids in research/REEL2_DAKSHA_VOICE_IDS_2026-11-12.json and pack_reel2 voices_cast).
- Each Voice Design generation returns 3 candidates for one set of preview characters: pick one, then it takes a voice slot.
- Write the prompt in the 3-line format, one per language, naming the language and variant first (Hindi, Marathi), describe intonation rather than "accent", avoid FX words, and use preview text in that language and in Yoganidra's calm, dignified, resonant tone ("like a thundercloud, not frightening" per script direction).
- If a PVC fits, prefer it over Voice Design (higher consistency).
