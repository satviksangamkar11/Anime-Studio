# ElevenLabs: models, bilingual use, pace and pauses (web research 2026-11-15)
Sources: elevenlabs.io/docs/overview/models; .../text-to-speech/best-practices; .../capabilities/dubbing; .../text-to-speech/eleven-v4; elevenlabs.io/docs/product/prompting/pauses; /v1/models API (our account). Some pages conflict; items marked CONFLICT must be tested.
- Models with Hindi: eleven_v4 (90+ langs, max 10,000 chars, "consistent voice quality across language switches"), eleven_v4_turbo, eleven_v3 (70+, 5,000), eleven_multilingual_v2 (29, 10,000, "most stable on long-form", keeps speaker characteristics across languages, stronger text normalization), flash_v2_5 / turbo_v2_5 (32, lower quality).
- Voices are not tied to the model that designed them: a saved Voice Design voice can speak through any model; one voice can speak several languages (accent risk: check by ear).
- Speed setting: 0.7 to 1.2 (default 1.0), extreme values may reduce quality. CONFLICT: the v4 model page says Style and Speed sliders are NOT available in v4; our test showed speed on v3 is weak and noisy (Brahma -8%, Yoganidra +6-9%). Multilingual v2 is the model where speed is expected to work.
- Pauses: SSML <break time="x.xs"/> (up to 3 s) is NOT supported in v4 or v3; v4/v3 use punctuation, ellipses, dashes and audio tags such as [pause], [long pause]. Too many break tags cause instability. Multilingual v2: break tags not ruled out (test).
- Audio tags ([whispers], [sighs], voice-quality tags) in v4 and v3.
- Dubbing (translate audio, keeps speaker voice and timing, Hindi supported, API on all plans for create/download, transcript editing Enterprise only): not suitable for us, no script control and the length-matching method is undocumented.
- Pronunciation: IPA between slashes in v4; alias tags / respelling for Multilingual v2; pronunciation dictionaries (.PLS) in API and Studio.
- Consistency across many clips: same settings, several takes, pick the best, keep tags consistent.
PLAN: test the SAVED Brahma voices on eleven_multilingual_v2 (speed 1.0 / 1.15, 2 takes) and eleven_v4 (speed may be ignored); judge by measured seconds + owner's ear; if proven use for all characters except narrators.
