# ElevenLabs Voice Design: strict rules + checklist for Reel 3 voice prompts (2026-11-15)
Source of every rule: research/ELEVENLABS_VOICE_PROMPTING_GUIDE_2026-11-15.md (owner-pasted official guide). I re-read it fully. R = rule from the guide; P = our project rule. Every agent output and every final prompt must pass this list; the final audit table (one row per prompt, ticks) goes into the deliverable.

## A. Prompt form
R1 Use the recommended format: `Native <Language>. <Gender>, <Age range>. <Quality level>. Persona: <2-5 words>. Emotion: <2-3 adjectives>. <1-2 sentences on timbre, pacing, delivery>`. Persona is 2-5 words, emotion 2-3 adjectives, delivery 1-2 sentences. More descriptive = more accurate, but a short prompt is fine for a neutral voice.
R2 State the language AND the regional variant in the first sentence (prevents drift): Hindi = "Native Hindi, standard North Indian intonation"; English = a clear named accent, never "foreign/exotic/global" (vague descriptors give inconsistent results).
R3 NEVER the word "accent" when you mean intonation/emphasis/delivery (it triggers dialect shifts). For Hindi use "intonation". For English, "accent" is allowed only when a regional accent is really meant.
R4 NO FX words: reverb, echo, phone, tape (they damage output quality). Also no "radio", "megaphone", "filtered", "robotic" unless wanted. Describe the VOICE, not the studio effect.
R5 Quality: one descriptor from the guide's list (Ok / Good / Very good / Excellent / Studio / Broadcast quality). "Perfect audio quality" can also be written "the audio quality is perfect" and may give a different result: allowed as an A/B variant. Quality phrases can REDUCE accuracy when the voice is very specific or niche: for the god voices use "Very good quality" or "Excellent quality", not "Studio/Broadcast".
R6 Age: use the guide's forms ("woman in her 40s", "elderly man", "man in his 60s", ranges like 60-70).
R7 Timbre/pitch words from the guide: deep, low-pitched, smooth, rich, gravelly, raspy, nasally, shrill, airy, breathy, booming, resonant, light, thin, warm, mellow, tinny, metallic, buttery, throaty, harsh, ethereal. "Thick" works better than "strong" for how prominent an accent is.
R8 Pacing words from the guide: speaking slowly, slow rhythm, deliberate and measured pacing, drawn out as if savoring each word, even pacing with consistent timing, relaxed pace, staccato, etc. If the pace shifts, say where and why.
R9 Gender: you may describe the sound instead of the identity ("a lower-pitched, husky female voice"; "a masculine male voice, deep and resonant").
R10 Character/profession words from the guide's own list are good anchors: "godlike being", "TV announcer", "therapist"... (use "godlike being" for gods).
R11 Combine traits (age + tone + pacing) for better control. Wording variants can change results: always make 3 variants (A/B/C) differing in ONE nuance each.

## B. Preview text
R12 Preview text is the performance script: it must COMPLEMENT the voice description (same mood, pacing, emotion) or the model reconciles the clash and gets unnatural.
R13 Prefer a full sentence or short paragraph: longer previews give more stable, expressive results (our tool limit 100-1000 chars).
R14 Write the preview in the voice's own language and script (Devanagari for Hindi).
P1 Preview = real Reel 3 lines of that character (so the saved voice is proven on the script).
R15 In previews, emotion tags such as [laughs], [sighs], [exhales] are used in the guide's examples; test sparingly for gods (reverent, no laughs).

## C. Parameters
R16 Guidance Scale = how strictly the prompt is followed. High (35-40%) when tone/accent accuracy is paramount; low (20-25%) when performance and audio quality matter more or the prompt is niche. Guide examples: 20-40%. Start gods/narrator at 30-35%, lower to 25% if candidates sound stiff.
R17 Loudness controls preview volume and the saved voice: leave default.
R18 Each Generate gives 3 candidates; listen to all; save one.

## D. Project rules (owner)
P2 Anime-dub STYLE: Hindi = Hindi Naruto dub style; English = English anime dubs (Solo Leveling etc.); Narrator = best anime narration; Brahma = Madara-type (deep, cold, regal, commanding, menacing calm). Style is described by VOICE CHARACTERISTICS only.
P3 NEVER name an actor or a character (Madara, Naruto, Jinwoo, etc.) inside a prompt: ElevenLabs treats it as a clone request and the owner wants new voices. Names appear only in evidence sections.
P4 No cloning, no copyrighted audio used as input.
P5 Gods speak a formal, Sanskritised register; no slang (viewer expectation).
P6 Three voices must stay clearly different from each other (pitch, age, gender): Narrator vs Brahma vs Yoganidra.
P7 Yoganidra direction: calm, dignified, deep resonant, "like a thundercloud, not frightening".
P8 Honesty: label every descriptor as SOURCED (URL) or INFERENCE; say NOT FOUND instead of guessing; we cannot listen to audio.
P9 Finals are English + Hindi (Marathi parked).

## E. Self-audit table (required at the end of every deliverable)
One row per descriptor phrase or prompt: | item | in guide vocabulary? | no "accent" misuse | no FX word | no actor/character name | sourced or inference | ticks |.
Final prompt audit: R1 R2 R3 R4 R5 R6 R10 P3 P6 ticked per prompt.
