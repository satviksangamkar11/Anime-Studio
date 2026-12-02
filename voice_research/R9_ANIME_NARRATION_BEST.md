# R9: Best anime narration (Japanese, English dub, Hindi dub) and narrator profile

Date: 2026-11-15. Revised after the rules checklist (VOICE_PROMPT_RULES_CHECKLIST_2026-11-15.md). Method: WebSearch (standard) and WebFetch only. No downloads, no audio, no paid services. Most results were search snippets, not full pages. Nothing was listened to.

Labels: **SOURCED (URL)** = supported by a cited source. **INFERENCE** = my reasoning. **NOT FOUND** = no source.

## Best examples (table)

Only a few narrators had usable sourcing. No source described the narration delivery (pitch, pace, warmth) of any named narrator. The table records role, language and what the source states. Actor names appear here only, as evidence, never in prompts.

| # | Show / role | Language | Narrator (as stated) | What the source says | Source |
|---|---|---|---|---|---|
| 1 | Karadi Tales mythology series (Young Hanuman, Birth of Ganesha, others) | Hindi and English | Hindi: Javed Jaffrey; English: Girish Karnad | Narration is a separate role from the characters, split per language across the season. Delivery NOT FOUND. SOURCED (fetched) https://www.karaditales.com/animation/ |
| 2 | The Legend of Hanuman (series, Hindi) | Hindi | Sharad Kelkar | Narrator is a *sootradhar*, the traditional storyteller who ties the story together. Closest role match found. Pitch and pace NOT FOUND. SOURCED (snippet; fetch refused) https://ianslife.in/entertainment/sharad-kelkar-turns-narrator-legend-hanuman |
| 3 | Hanuman (2005 animated film, Hindi) | Hindi | Mukesh Khanna | Narrates Hanuman's life from birth. Delivery NOT FOUND. SOURCED (snippet) https://en.wikipedia.org/wiki/Hanuman_(2005_film) |
| 4 | JoJo's Bizarre Adventure (anime) | Japanese | Toru Okawa | Omniscient narrator for world-building and ability explanations. A critic says narration "serves little function" in the anime. SOURCED (snippet) https://anihk.com/en/character/narrator-jojos-bizarre-adventure-tv |
| 5 | JoJo's Bizarre Adventure (English dub) | English | David Vincent (IMDb credit) | One reviewer calls the English narration "hyper projected and over-enunciated, sounding like a parody of voice-over narration." Main anti-example. SOURCED (search summary; reviewer URL not isolated) https://www.imdb.com/title/tt2359704/characters/nm1720779 |
| 6 | Hunter x Hunter (anime) | English | Michael McConnohie (IMDb, MAL) | Blogs name a different actor; databases conflict with them. Delivery NOT FOUND. SOURCED (snippet) https://m.imdb.com/it/title/tt2098220/fullcredits |
| 7 | Hunter x Hunter (anime) | Japanese | Issei Futamata (MAL) | One blog names another actor; conflict. Delivery NOT FOUND. SOURCED (snippet) https://myanimelist.net/character/50697 |
| 8 | Mushishi | Japanese | Mika Doi (female narrator who introduces the stories) | Narrator delivery NOT FOUND. Reviewers describe the lead as monotone, read as quiet passion. English narrator NOT confirmed. SOURCED (snippet) https://tvtropes.org/pmwiki/pmwiki.php/YMMV/Mushishi |
| 9 | Solo Leveling (System voice / narration) | English and Hindi | Not named for the System voice | No review found that addresses System narration. SOURCED (snippet) https://www.bubbleblabber.com/2024/01/english-dub-review-solo-leveling-im-used-to-it/ |

NOT FOUND (no usable source in this pass): Demon Slayer episode-end narration, Jujutsu Kaisen, Fate, Berserk, Vinland Saga (searches gave pacing and "didactic" complaints only), Death Note, Fullmetal Alchemist, Naruto previously-on, Attack on Titan recap, Cartoon Network India, Hungama, Sony YAY narrators, Chhota Bheem narration.

## Shared characteristics (from what was found)

Supported by more than one source:
1. **Mythological narrators in Hindi are mature male storytellers.** Sharad Kelkar, Javed Jaffrey and Mukesh Khanna all voice the storytelling layer over a god or hero story. SOURCED (rows 1-3). Age and pitch values: INFERENCE.
2. **Narration is a separate role from character dialogue.** SOURCED (row 1 fetched; row 2 snippet).

Single source or INFERENCE only:
- Calm, reverent storytelling over a sacred story: INFERENCE from role.
- Narration should not over-project: SOURCED (row 5, one reviewer) plus INFERENCE for the rest.

## Descriptor phrases (for ElevenLabs Voice Design)

Each phrase uses the guide's vocabulary (R7 timbre and pitch, R8 pacing), has no "accent", no FX word, no actor or character name, and is tagged SOURCED or INFERENCE. Phrases marked "guide" are copied from the ElevenLabs guide (ELEVENLABS_VOICE_PROMPTING_GUIDE_2026-11-15.md).

**Pitch**
1. "normal pitch, male" — guide attribute list ("normal pitch"). SOURCED (guide). Used instead of "low-pitched" for the narrator.
2. "mid-range male pitch, roughly 110-150 Hz" — INFERENCE from the R6 threshold (male 110-150 = mid). Not a prompt phrase; a check on the candidates. R6 F0 is weak (LOW confidence).

**Timbre**
3. "smooth, clear timbre" — guide words "smooth" and "clear" (guide attribute list has "smooth"). SOURCED (guide, word); the combination is INFERENCE.
4. "warm but neutral timbre" — "warm" SOURCED (guide R7 list); "neutral" INFERENCE for not theatrical.
5. "resonant" only for the goddess voice, never for the narrator — SOURCED (guide R7 list); placement is INFERENCE.

**Pace and pauses**
6. "measured pacing" — SOURCED (guide: "Deliberate and measured pacing").
7. "even pacing, with consistent timing between words" — SOURCED (guide, wording as is).
8. "slightly slower at sentence endings" — INFERENCE. Rule R8 says say where pace shifts and why: "slightly slower at sentence endings so each fact lands."
9. "soft pauses between sentences" — INFERENCE. R6 measured one narrator clip with median pause 0.51 s (NORMAL, but pause ratios are flagged unreliable in R6). Use 0.3-0.6 s as a candidate check, not a fact.

**Wonder (one beat, not many)**
10. "small lift in pitch on the one word of wonder, then back to neutral" — INFERENCE. R6 narrator dynamics were low (2.8-8.3 dB), so the lift must stay small.

**Tragedy (no crying, no weeping)**
11. "drawn out, as if savoring each word, lower volume on sad lines" — "drawn out, as if savoring each word" SOURCED (guide wording); "lower volume" INFERENCE.

**Closing open question**
12. "ends on a held, rising question with a short silence after" — INFERENCE. Owner format: each episode ends on the open question only. The rise is small; the silence is what makes it open.

**Staying under music**
13. "steady volume, clear consonants, no whisper" — INFERENCE. Whispered or breathy delivery disappears under music. "breathy" hurts clarity: SOURCED (local VOICE_FINAL_PICKS_EN_HI_2026-11-15.md, rejection note for the breathy voice).
14. "narrow range of loudness" — INFERENCE. R6 narrator clips LRA 2.4-3.0 LU (NORMAL, but two clips only).

**Performance level**
15. "stays neutral, performs only at wonder and sad beats" — INFERENCE, supported by row 5 (over-projection is the failure).
16. "not theatrical" — INFERENCE; avoid trailer-style cliches (SOURCED: guide's Movie Trailer Voice example is a trailer, used here as the thing to avoid).

**Emotion adjectives (2-3)**
17. "calm, reverent, attentive" — INFERENCE (role). Emotion adjectives are free text in the guide.

**Persona (2-5 words)**
18. "mythological storyteller" — INFERENCE for the phrase; role SOURCED (rows 1-2).

**Proximity**
19. "close proximity" — SOURCED (guide, Spanish and Arabic examples use "proximity"). Level is INFERENCE.

Dropped from the earlier draft: "deep warmth without gravel" (conflicts with the mid-pitched narrator); "not projected" (not guide vocabulary; replaced by "not theatrical"); "reverent weight on divine names" (no source, too subtle for a prompt).

## What separates the narrator from the elder god and the goddess

Project rule P6: the three voices must stay clearly different in pitch, age and gender. Figures for pitch use the R6 thresholds (male below 110 Hz deep, 110-150 mid, above 150 high; female below 170 low, 170-230 mid).

| Dimension | Narrator (Reel 3 narration) | Elder god voice (Brahma role) | Goddess voice (Yoganidra role) |
|---|---|---|---|
| Gender and age | Male, 40-50 | Male, 60-70 | Female, 40-50 |
| Pitch | Normal, mid-range male (about 110-150 Hz) | Deep, low (below about 110 Hz) | Deep resonant female, low-mid (below about 170 Hz) |
| Timbre | Smooth, clear, warm but neutral | Dark, rich, weighty | Resonant, warm, smooth |
| Manner | Stays neutral, performs only at wonder and sad beats | Stern, distant, commanding | Serene, majestic, compassionate |
| Pace | Measured; slightly slower at sentence ends | Slow, weighted pauses | Slow, unhurried, long calm pauses |
| Under music | Steady, narrow loudness range; the story carries | Speaks over music at full weight | Floats above music |
| Wonder | One small lift, then back to neutral | Rises on commands, not wonder | Gentle warmth, no lift |
| Tragedy | Slower, softer, lower volume | Cold regret, no crying | Compassion, held pause |
| Closing question | Held rising question, short silence | Not used by this voice | Not used by this voice |

Separation words: the narrator is the only voice that is male, mid-pitched and neutral. The elder god is deep and cold (cold = INFERENCE; "stern, distant" are free emotion words). The goddess is female, so the gender alone separates her from both males.

## Avoid

- **Over-projected narration** like a trailer or parody voice-over. SOURCED (row 5 reviewer; guide Movie Trailer Voice example).
- **Monotone documentary delivery** with no lift at wonder. INFERENCE (row 8 shows monotone can be read as intentional, so it is not a clear fail for every story).
- **Cartoon or comic voice for gods.** SOURCED (Demon Slayer Hindi dub fans said the performance "sounded like a cartoon character", https://sportskeeda.com/anime/news-crunchyroll-adds-hindi-dub-demon-slayer-season-3, via R4).
- **Slang for gods or sages.** SOURCED (R4 section 6, search summary of Devdutt Pattanaik podcast; viewer expectation) and project rule P5.
- **Breathy or whispered delivery** that disappears under music. SOURCED (VOICE_FINAL_PICKS note) plus INFERENCE.
- **Raspy or gravelly narrator.** "raspy" is not supported by R6 (no harshness measured).
- **Word "accent" in the Hindi prompt.** SOURCED (guide R3); use "intonation".
- **FX words** (reverb, echo, phone, tape, radio, megaphone, filtered, robotic). SOURCED (guide R4).

## Recommended profiles

**Hindi narrator**
- Gender and age: Male, 40-50.
- Quality: "Very good quality" (rule R5). Variant B: "Broadcast quality". Narrators are not niche, so the quality phrase should not cost accuracy.
- Guidance Scale start: 30% (rule R16). Lower to 25% if candidates sound stiff.
- Prompt (Hindi):
```
Native Hindi, standard North Indian intonation. Male, 40-50. Very good quality. Persona: mythological storyteller. Emotion: calm, reverent, attentive. Normal-pitched, smooth, clear male voice with warm but neutral timbre, measured pacing and even timing between words, slightly slower at sentence ends with soft pauses, a small lift on the one word of wonder, and a held, rising question with a short silence at the close.
```
- Preview: real Reel 3 narration line (per P1), Devanagari, 100-1000 characters.

**English narrator**
- Gender and age: Male, 40-50.
- Quality: "Very good quality" (variant B: "Broadcast quality").
- Guidance Scale start: 30%.
- Prompt (English):
```
Native English, neutral American accent. Male, 40-50. Very good quality. Persona: mythological storyteller. Emotion: calm, reverent, attentive. Normal-pitched, smooth, clear male voice with warm but neutral timbre, measured pacing and even timing between words, slightly slower at sentence ends with soft pauses, a small lift on the one word of wonder, and a held, rising question with a short silence at the close.
```
- "neutral American accent" is a real named accent (guide example wording), so the R3 exception applies.

**Keep the current pick N-A?** The evidence supports N-A's core (mature mid-pitched male storyteller, calm register). It does not confirm age 40-50 or "even steady" beyond INFERENCE. Changes suggested: add the wonder lift, the held question close, and "not theatrical" (the over-projection critique).

## Evidence level (honest)

- **Low overall.** Most sources were snippets. One page was fetched (Karadi Tales). One fetch failed (Legend of Hanuman article, connection refused).
- **No narration delivery descriptions** (pitch, pace, warmth) were found for any named narrator. All pitch, pace and warmth choices above are INFERENCE or copied from the guide.
- **Role evidence: medium.** The mythological storyteller is consistently a mature male voice in the Hindi examples found.
- **Conflicting credits:** Hunter x Hunter narrator names conflict across sources. Do not rely on them.
- **No Hindi anime (non-mythology) narrator** with a source.
- **R6 numbers:** LOW to NORMAL confidence, two narrator clips only. Used as weak checks only.
- **Listening test is still needed.** Nothing here was heard.

## Gaps

- No Hindi recap or previously-on narrator with delivery detail (Naruto recap, Demon Slayer, Solo Leveling System).
- Mushishi English narrator not confirmed.
- Solo Leveling System narration, Vinland Saga and Berserk narrators: NOT FOUND.
- Next step: listen to three candidates per voice in ElevenLabs (owner), not in this agent.

## Sources visited

Fetched (successful):
- https://www.karaditales.com/animation/

Fetch failed:
- https://ianslife.in/entertainment/sharad-kelkar-turns-narrator-legend-hanuman (connection refused)

Search results used (snippets):
- https://www.animenewsnetwork.com/gia-list/the-7-most-hilariously-narrated-anime/2012-05-05
- https://www.imdb.com/title/tt2359704/characters/nm1720779
- https://anihk.com/en/character/narrator-jojos-bizarre-adventure-tv
- https://jojowiki.com/大川透
- https://m.imdb.com/it/title/tt2098220/fullcredits
- https://myanimelist.net/character/50697
- https://www.animenewsnetwork.com/encyclopedia/anime.php?id=15895
- https://tvtropes.org/pmwiki/pmwiki.php/YMMV/Mushishi
- https://www.bubbleblabber.com/2024/01/english-dub-review-solo-leveling-im-used-to-it/
- https://en.wikipedia.org/wiki/Hanuman_(2005_film)
- https://www.sfcrowsnest.info/manga-anime-guide/title/vinland-saga/ (search result only)

Local notes read:
- voice_research/R4_HINDI_DUB_FORMAT_AND_DIRECTION.md
- voice_research/R6_AUDIO_MEASUREMENTS.md
- voice_research/VOICE_FINAL_PICKS_EN_HI_2026-11-15.md
- voice_research/VOICE_PROMPT_RULES_CHECKLIST_2026-11-15.md
- research/ELEVENLABS_VOICE_PROMPTING_GUIDE_2026-11-15.md

## E. Self-audit table

Columns: item | in guide vocabulary? | no "accent" misuse | no FX word | no actor or character name | sourced or inference | ticks (R = rule, P = project rule)

Descriptor phrases:

| item | guide vocab? | no accent misuse | no FX word | no name | sourced or inference | ticks |
|---|---|---|---|---|---|---|
| normal pitch, male | yes (guide list) | yes | yes | yes | SOURCED (guide) | [x] |
| mid-range male pitch, about 110-150 Hz | n/a (check, not prompt) | yes | yes | yes | INFERENCE (R6 threshold) | [x] |
| smooth, clear timbre | yes (guide) | yes | yes | yes | SOURCED (guide words); pairing INFERENCE | [x] |
| warm but neutral timbre | yes (warm) | yes | yes | yes | SOURCED (warm); neutral INFERENCE | [x] |
| resonant (goddess only) | yes (guide) | yes | yes | yes | SOURCED (guide) | [x] |
| measured pacing | yes (guide) | yes | yes | yes | SOURCED (guide) | [x] |
| even pacing, consistent timing | yes (guide) | yes | yes | yes | SOURCED (guide) | [x] |
| slightly slower at sentence ends | yes (pace words) | yes | yes | yes | INFERENCE | [x] |
| soft pauses between sentences | yes | yes | yes | yes | INFERENCE (R6 weak) | [x] |
| small lift on the one word of wonder | yes | yes | yes | yes | INFERENCE | [x] |
| drawn out, savoring each word (tragedy) | yes (guide) | yes | yes | yes | SOURCED (guide) + INFERENCE on use | [x] |
| held rising question, short silence | yes | yes | yes | yes | INFERENCE (owner format) | [x] |
| steady volume, clear consonants, no whisper | yes | yes | yes | yes | INFERENCE | [x] |
| breathy avoided | yes (guide word) | yes | yes | yes | SOURCED (local note) | [x] |
| stays neutral, performs at wonder and sad beats | n/a (free) | yes | yes | yes | INFERENCE | [x] |
| not theatrical (trailer cliche) | yes (guide example) | yes | yes | yes | SOURCED (guide trailer example) | [x] |
| calm, reverent, attentive | free emotion words | yes | yes | yes | INFERENCE | [x] |
| mythological storyteller | free persona | yes | yes | yes | INFERENCE (role SOURCED) | [x] |
| close proximity | yes (guide examples) | yes | yes | yes | SOURCED (guide wording) | [x] |

Final prompt audit (one row per prompt):

| prompt | R1 | R2 | R3 | R4 | R5 | R6 | R10 | P3 | P6 |
|---|---|---|---|---|---|---|---|---|---|
| Hindi narrator | [x] format (persona 3 words, emotion 3 adj, delivery 2 sentences) | [x] "Native Hindi, standard North Indian intonation" | [x] no "accent" | [x] no FX word | [x] "Very good quality" | [x] Male, 40-50 | [x] "storyteller" is a non-guide anchor, flagged INFERENCE | [x] no name | [x] separate from elder god and goddess (table above) |
| English narrator | [x] format | [x] "Native English, neutral American accent" | [x] "accent" used only for a real named accent | [x] no FX word | [x] "Very good quality" | [x] Male, 40-50 | [x] same note | [x] no name | [x] same |

Notes on the audit: R1 check counts the persona as 3 words and the emotion as 3 adjectives. R10 check: "godlike being" is not used for the narrator; it is for the goddess and elder god roles only, which are outside this deliverable.
