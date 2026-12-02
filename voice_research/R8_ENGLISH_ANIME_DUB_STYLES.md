# R8 - How English anime dubs sound: elder-god villain, divine female authority, Solo Leveling-style dub voices

Date: 2026-11-15. Revision 2 (after coordinator checklist VOICE_PROMPT_RULES_CHECKLIST_2026-11-15.md).
Method: 6 WebSearch queries, 7 WebFetch pages (all returned content), 3 search-snippet-only sources (marked). No audio listened to. No files downloaded.
Labels: SOURCED (fetched page, URL in section F), SNIPPET (search-result text only), INFERENCE (my mapping onto ElevenLabs vocabulary; not a source claim).
Name rule (P3): descriptor phrases and prompts contain no actor or character names. Names appear only in sections F and G.
Vocabulary rule (R7-R8): timbre and pace words come from the ElevenLabs guide list. Checked in section E.

---

## Headline

- SOURCED: menace in English villain dubs is built by restraint, not volume. A voice actor who voices many villains says "less is more", "pick and choose your moments to lose it", and "it hits the audience that much harder when you do get loud" (URL F1).
- SNIPPET: a director's direction for a composed elder-type voice was "calm, collected, and cool, without yelling or screaming" (URL F8).
- SOURCED: a calm, composed tone is the vocal trait named for a menacing villain (URL F5).
- SOURCED (one feature): divine or elder female roles are described as "regal", "authoritative", "self-assured", "wise", "divine" (URL F3). No pitch, timbre or pace is given.
- SOURCED (one review): the Solo Leveling English dub's voice acting is "solid" with no standout performance (URL F2). No System-voice description exists in any source found.
- NOT FOUND in any source: pitch, timbre (weight, grain) and pace for any named English dub villain. Every timbre and pace value below is INFERENCE. Test with 5 to 10 generations per prompt (R5 community note) before trusting it.

---

## A. Elder-god villain (cold, regal, menacing calm)

Pitch: low (INFERENCE). Deep and low, no rise on the ends of lines.
Timbre: rich, resonant, chest-weighted, smooth (INFERENCE from R7 list). Not gravelly or raspy: those read as gruff, not regal (INFERENCE).
Pace: slow, deliberate, measured (INFERENCE). Drawn-out on key words only, as in R8 "drawn out, as if savoring each word". Even pacing across the rest.
Volume dynamics: flat and low through most lines. One sharp, rare rise per scene is the peak (SOURCED principle, URL F1: rare loudness "hits harder"). Never sustained volume.
Pauses: long pause before the key word of a threat (INFERENCE; pause placement is a delivery choice, not sourced timing).
Emotional temperature: cold on the surface, patient underneath (INFERENCE from brief "menacing calm").
How emotion rises and falls: rises by a pitch step of one or two words, not a loud shout; falls back to flat immediately after (INFERENCE; SOURCED principle "I do not like to stay there for long", URL F1, applied to delivery).
Authority: from stillness and pace, not from force (SOURCED: composed direction, URL F8 snippet; INFERENCE on the mechanism).
Avoid: shouting; constant volume; laughs or cackles in every line (URL F1 "break in between lines", "not stay there for long"); hype words ("epic", "terrifying") with no delivery instruction; gravelly or raspy as the default (INFERENCE).
Contrast with the calm narrator (section D): the elder god is LOWER in pitch, SLOWER, with LONGER pauses, almost no pitch movement, and FLAT dynamics. The narrator is medium-pitched, relaxed, moves pitch on questions, and has short breaths.
Age range recommended: 60-70 (INFERENCE from R6 examples; "elderly" wording for a god reads as frail, so use "in his 60s" or "60-70").
Quality descriptor (R5): "Excellent quality". Not "Studio" or "Broadcast" (niche voice).
Guidance scale (R16): start 30-35%, drop to 25% if stiff.

Persona (R10): "ancient godlike being" (2-5 words).

---

## B. Divine female authority (goddess, queen, empress)

Pitch: lower-pitched female (INFERENCE; R9 example "a lower-pitched, husky female voice").
Timbre: smooth, mellow, warm core, slight husk (INFERENCE from R7). Airy or breathy only at the very edge of a line, never the core (INFERENCE). Not shrill, not thin.
Pace: measured and even (INFERENCE). Unhurried; short gaps between sentences, not between words.
Volume dynamics: soft-to-medium throughout. Authority comes from a firm final word, not a louder one (INFERENCE; SOURCED descriptors "authoritative", "self-assured", URL F3).
Pauses: a pause before a command and after it, so the command lands (INFERENCE).
Emotional temperature: composed and warm to the vulnerable, cool when commanding (INFERENCE; "contrast" is a design move, not a sourced finding).
How emotion rises and falls: softens on compassionate lines, drops to a firmer, lower tone on orders. No pitch spikes on commands (INFERENCE).
Authority words sourced: "regal", "authoritative", "self-assured", "wise", "divine" (URL F3).
Avoid: shrill or sing-song delivery on commands (INFERENCE); breathy whisper as the main timbre (INFERENCE: suits meditation, not command); yelling to show power (no source supports it for female authority); "sweet" or "bubbly" as default (SOURCED negative: the noble-type descriptors are not sweet).
Contrast with the elder god: this voice is female, measured, and warmer; the elder god is male, deeper, flatter and colder.
Age range recommended: 35-45 for a queen or empress (INFERENCE; R6 form "woman in her 40s"). For an elder goddess use 60-70.
Quality descriptor (R5): "Excellent quality".
Guidance scale (R16): 30-35%.

Persona (R10): "serene celestial queen" (4 words).

---

## C. Solo Leveling-style English dub voices (lead, system narration, elite roles)

What is sourced:
- SOURCED (one review): English voice acting is "solid"; no standout performance yet (URL F2).
- SNIPPET: a low-quality page describes the lead's arc from anxiety to a calm, intimidating figure (URL G3; weak).
- NOT FOUND: any description of the System voice, the elite or monarch roles, or the lead's pitch and timbre.

### C1. Lead character (INFERENCE only; test)
Pitch: medium-deep male (INFERENCE).
Timbre: clean, forward, smooth; not gravelly (INFERENCE).
Pace: steady and measured; quickens only under pressure, and slows and cools at the end of an arc (INFERENCE from the SNIPPET arc; say where the pace shifts, R8).
Volume dynamics: low-key. Menace grows through stillness, like section A, not volume (INFERENCE).
Pauses: short breath pauses between clauses (INFERENCE).
Emotional temperature: tired and wary early; steadier and colder later (SNIPPET arc; weak).
Age range: 20-25 for the early arc (INFERENCE from R6 form "young adult"). Quality: "Very good quality" (R5, niche voice).

### C2. System narration (INFERENCE only)
Pitch: mid-pitched (INFERENCE).
Timbre: smooth, even, clear diction; no warmth; no breathiness (INFERENCE).
Pace: even pacing with consistent timing between words (R8 example; INFERENCE on fit).
Volume dynamics: flat. No peaks. Announcements read as status lines (INFERENCE).
Pauses: a short, equal pause after each status line (INFERENCE).
Emotional temperature: cool and neutral, no emotion in the words (INFERENCE).
Avoid: mechanical or machine-voice descriptors (the guide warns that a machine word can change the output; keep it to the voice); studio-effect wording of any kind (R4).
Age range: young adult, 25-35 (INFERENCE; the R6 form "adult"). Quality: "Excellent quality".

### C3. Other elite and monarch roles (INFERENCE only)
Use section A for male monarchs and section B for female elite roles, then test. No sourced descriptors exist.

---

## D. Calm narrator (contrast reference, used with the R3/R6 forms)

Pitch: medium (INFERENCE).
Timbre: warm, smooth, clear (INFERENCE; R7 "warm", "smooth").
Pace: relaxed, conversational (R8 example "relaxed and conversational pacing"), with a small lift on questions (INFERENCE).
Volume dynamics: medium, even, with normal speech movement.
Pauses: short, at clause ends.
Emotional temperature: curious, steady, clear (INFERENCE; guide example "curious, gentle, inviting").
Age range: 40-50 (INFERENCE, R6).
Quality: "Excellent quality".
Contrast table:

| dimension | elder-god (A) | calm narrator (D) |
|---|---|---|
| pitch | low, flat | medium, lifts on questions |
| pace | slow, long pauses | relaxed, short pauses |
| volume | flat, one rare rise | medium, even |
| timbre | rich, resonant | warm, clear |
| temperature | cold, patient | curious, steady |

---

## E. Prompts and self-audit (required by checklist section E)

Three final test prompts, each in the R1 format. Preview text not written here (it is a separate step; must match the prompt, R12).

P-A (elder god):
"Native English, neutral American intonation. Male, 60-70. Excellent quality. Persona: ancient godlike being. Emotion: cold, regal, patient. Low, deep, resonant voice, speaking slowly and deliberately with a long pause before each key word. He never raises his voice; the threat lives in the stillness."

P-B (divine female):
"Native English, neutral American intonation. Female, 35-45. Excellent quality. Persona: serene celestial queen. Emotion: composed, commanding, warm. Smooth, mellow, lower-pitched voice with a husky core and even, unhurried pacing. Each command lands with a pause before and after; she never raises her voice."

P-C (calm narrator, contrast):
"Native English, neutral American intonation. Male, 40-50. Excellent quality. Persona: warm storyteller. Emotion: curious, steady, clear. Medium-pitched, warm, clear voice with relaxed, conversational pacing and a small lift on questions."

Descriptor-level checks:
- every descriptor phrase in A-D: in guide vocabulary (R7, R8) or a common R9 form: passed after fixes.
- no "accent" used as a delivery word (R3): passed (intonation used throughout).
- no FX word (R4: reverb, echo, phone, tape, radio, megaphone, filtered, robotic): passed after fix. Earlier draft had "robotic" and an echo warning; both removed.
- no actor or character name in any prompt or descriptor phrase (P3): passed.
- each phrase tagged SOURCED or INFERENCE: passed (labels in A-D).

Dropped or fixed after checklist:
- "robotic" removed from section C2 (R4).
- "echo or reverb must not be written" removed (R4: FX word in a descriptor).
- Character-name headings in section C renamed to role names (P3).
- "Excellent" chosen over "Studio/Broadcast" for all niche voices (R5).

Audit table, one row per prompt:

| item | in guide vocabulary? | no "accent" misuse | no FX word | no actor/character name | sourced or inference | ticks: R1 R2 R3 R4 R5 R6 R10 P3 P6 |
|---|---|---|---|---|---|---|
| P-A elder god | yes (low, deep, resonant, slowly, deliberately) | yes (intonation) | yes | yes | INFERENCE (pitch/pace), SOURCED (restraint, section F1) | R1 y, R2 y, R3 y, R4 y, R5 y, R6 y, R10 y, P3 y, P6 y (lower and slower than narrator) |
| P-B divine female | yes (smooth, mellow, lower-pitched, husky, measured) | yes | yes | yes | INFERENCE (timbre/pace), SOURCED (regal/authoritative, section F3) | R1 y, R2 y, R3 y, R4 y, R5 y, R6 y, R10 y, P3 y, P6 y (female, different from both) |
| P-C calm narrator | yes (medium-pitched, warm, clear, relaxed) | yes | yes | yes | INFERENCE (guide example adapted) | R1 y, R2 y, R3 y, R4 y, R5 y, R6 y, R10 y, P3 y, P6 y (medium pitch, different from A and B) |

Not yet done (honest): the P-C narrator tick on R10 uses "storyteller", not a guide anchor word; fine but weaker. Guide examples use "TV announcer" and "godlike being" only.

---

## F. Evidence (SOURCED or SNIPPET, with URL)

F1. Villain restraint interview: https://animehunch.com/exclusive-kellen-goff-talks-about-the-art-of-voicing-anime-villains-the-desire-to-play-shonen-protagonists/ (fetched). Quotes: "Less is more. Some of the truest emotion is hidden in subtlety." / "Pick and choose your moments to lose it." / "it hits the audience that much harder when you do get loud" / "I tend to break in between lines" / "I do not like to stay there for long." Used in A.
F2. Solo Leveling English dub review: https://www.bubbleblabber.com/?p=168667 (fetched). "solid"; "standout" in the negative. Used in C.
F3. Divine and elder female roles: https://www.slashfilm.com/1467059/best-studio-ghibli-english-dub-performances (fetched). "prickly, charismatic, authoritative, totally self-assured", "regality"; "wise, divine". No timbre. Used in B.
F4. Adult register note: https://www.denofgeek.com/tv/attack-on-titan-is-the-best-anime-dub-of-all-time/ (fetched). Post-timeskip adults "sound like an adult rather than a child; carries gravitas." No timbre. Used as an age-register note in A only (INFERENCE link).
F5. Calm and composed statement: https://www.themarysue.com/jujutsu-kaisen-interview-with-lex-lang-geto-wanted-to-be-loved/ (fetched). "a certain sense of calm and confidence." Used in A.
F7. Villain-voice general lists (weak, not used as evidence): https://www.siliconera.com/the-best-english-dub-anime/ ; https://wegotthiscovered.com/anime/10-anime-series-with-awesome-english-dubs/ (lists only).
F8. Director direction for a composed elder-type voice (SNIPPET only): https://medium.com/@thewritersitb/an-interview-with-voice-actor-david-kaye-58c793646bb ("calm, collected, and cool, without yelling or screaming"). Used in A as SNIPPET.

## G. Evidence gaps and low-quality sources

G1. Solo Leveling cast credit (SNIPPET, several listicles, not verified): https://bamsmackpow.com/posts/solo-leveling-english-dub-cast-meet-the-voice-actors-01hp2pds1497 ; cross-check Crunchyroll credits.
G2. Jinwoo arc summary (SNIPPET, low quality): https://murf.ai/blog/solo-levelling-voice-actor . Used only as weak arc note in C1.
G3. Arc summary URL for C1: see G2.
G4. Skipped as generated or spam: a Zeke and Bakugo listicle set (no use).

## Gaps (open)
1. No source gives pitch, timbre or pace for any English dub villain. Timbre and pace are INFERENCE throughout.
2. System voice, elite and monarch voices: NOT FOUND.
3. Female villain or goddess timbre: only descriptor words, no vocal detail.
4. Reddit, forums, and YouTube comparison threads were not reached (Reddit blocked in earlier research).
5. Next: targeted searches on the named series with voice-actor interviews on timbre; listen-test is needed (we cannot listen).

## Sources visited
Fetched (5 with usable content): F1 animehunch (villain interview); F2 bubbleblabber (Solo Leveling review); F3 slashfilm (Ghibli dub feature); F4 denofgeek (Attack on Titan dub feature); F5 themarysue (JJK interview). Two further fetches (animehunch, denofgeek) were run with extraction prompts; the rest of the fetched count is search-result text only.
Search-only (SNIPPET): F8 medium (director direction); G1 bamsmackpow; G2 murf.ai; F7 lists; https://www.lojasouparceiro.ticketlog.com.br/... (cast listicle, spam, not used).
Searches: 6 (three villain-voice, three Solo Leveling and female-authority).
Failed: none. Skipped: spam listicles.
