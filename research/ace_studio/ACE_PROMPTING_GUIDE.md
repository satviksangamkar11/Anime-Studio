# ACE Studio prompting guide (official docs only, read 2026-11-18)

The official docs have NO dedicated music-prompting chapter. No tag system, no tempo/key fields, no credit costs, and no do/don't list were found. Every rule below is quoted or paraphrased from a named page. Anything not on this list is NOT an official rule.

## Where prompts are typed
| Feature | Field | Source |
|---|---|---|
| Inspire Me, "From Idea" | Description box (mood, genre or concept). "Instrumental" checkbox for no vocals. Then Generate. | https://docs.acestudio.ai/ai-tools/inspire-me.md |
| Inspire Me, "From Lyrics" | Lyrics box plus "Styles / Tags" field for the musical style. | same |
| Add a Layer | "Styles": a short description of the sound. Song Track, Vocal, Backing Vocals also take lyrics. Custom takes an instrument name. Tempo/key are NOT typed: the page says the AI "will analyze your project". Bar range is set by dragging a time selection on the Canvas. | https://docs.acestudio.ai/ai-tools/add-a-layer.md |
| Music Enhancer | "Styles" field can be rewritten; lyrics editable; "consistency with selection" slider sets how closely the output follows the original audio. | https://docs.acestudio.ai/ai-tools/music-enhancer.md |
| Sound Generator | Text box describing the sound. Example: "Heavy rain falling on a cobblestone street." Type @ to reference audio (SeedAudio 1.0). | https://docs.acestudio.ai/ai-tools/sound-generator.md |

## Official rules and examples (quoted or paraphrased)
1. Describe the track by "a mood, genre, or concept" (Inspire Me). Example: "upbeat dance pop with a retro 80s synth feel". Source: inspire-me.md
2. For instrumentals, use From Idea and check "Instrumental". Source: inspire-me.md
3. For songs from lyrics, paste lyrics and describe the sound in Styles/Tags. Examples given: "acoustic folk ballad", "high-energy future house". Source: inspire-me.md
4. "Combining a genre with a feel" is the suggested pattern (paraphrase of the ACE answer built from inspire-me.md). Source: inspire-me.md
5. Add a Layer: "a short description of the sound you want" in Styles. Source: add-a-layer.md
6. Style words used in official examples: upbeat, retro 80s synth, acoustic folk ballad, high-energy future house, funky drums, brass, organ, symphonic orchestra, epic choir, cinematic strings. Sources: inspire-me.md, add-a-layer.md, music-enhancer.md
7. Music Enhancer example: style changed from "funky drums, brass, organ" to "symphonic orchestra, epic choir, cinematic strings". Source: music-enhancer.md
8. Song writing: set the same tempo in ACE as the DAW track before recording/converting. Source: https://docs.acestudio.ai/guides/for-newcomers/use-cases/song-writing.md
9. Sound Generator: describe the sound in one line, concrete and physical (the official example is a sound scene). Source: sound-generator.md
10. Sound Generator limits: selection length 1-120 s (SeedAudio 1.0) or 0.5-30 s (ElevenLabs). Source: sound-generator.md
11. Reference audio up to 30 s and 10 MB per file. Source: sound-generator.md

## Not found in official docs (do NOT treat as ACE rules)
- Bracket structure tags such as [Verse] or [Chorus] for lyrics: not in the pages read. The lyrics pages (editing-lyrics.md, singing-languages.md) were not read in full.
- Tempo or key in the prompt text: no field; BPM is set in the project.
- Credit costs, per-generation limits, do/don't lists: not stated.

## Pages not readable in full
- Gentle or Powerful (guides): page returned only a title.
- Docs ask endpoint (`?ask=...&goal=...`) returned a paraphrase only.

## How this applies to Reel 3 (our own experiments, not ACE rules)
- Use the official pattern: a genre + feel description in Styles, Instrumental checked, no lyrics, since the owner forbids vocals.
- Tempo and key are set by our project BPM and key, so state them in the notes, not as ACE tags.
- Keep each prompt to a few concrete style words from the official example list, plus our own words marked as "ours" in ACE_REEL3_PROMPTS.md.
