# ACE full research report (2026-11-19)

Scope: research only. No generation API called, no credits spent, no key file opened (scripts/config.json NOT read).
Goal: background music for Reel 3. Direct generation first, then the Ableton production route.

## Source tags
- [REPO] = docs_full/repos/ACE-Step-1.5/ (commit ca1e85f). Official open-source ACE-Step 1.5 repo.
- [EX-IDX] = docs_full/examples_text2music_index.md (all 200 official text2music examples, indexed from [REPO] examples/text2music).
- [SIMPLE] = docs_full/repos/ACE-Step-1.5/examples/simple_mode/*.json (200 descriptions).
- [ACEMUSIC-API] = docs_full/repos/acemusic-api/ (useapi.net third-party examples, NOT ACE Music official).
- [ACESTUDIO-PLUGIN] = docs_full/repos/acestudio_agent_plugin/skills/ (official ACE Studio agent skills).
- [LOCAL-SKILL] = C:/Users/Satvik/.claude/skills/acestep/ (SKILL.md, api-reference.md). config.json not read.
- [WEB:<file>] = docs_full/web/<file>.md (fetched 2026-11-19 with WebFetch; extracted text, not raw HTML).
- [PRIOR] = research/ace_studio/*.md (earlier notes and Reel 3 runs).
- [BGM] = C:/Users/Satvik/.claude/skills/bgm-prompt-writing/ (our internal rulebook, NOT official ACE docs).

## Blockers and headline
- No official ACE Music cloud API reference was found. acemusic.ai/music-api is an early-access form with no endpoints [WEB:acemusic-music-api-page.md].
- api.acemusic.ai (our skill's cloud host) is not documented in any page fetched. Our Reel 3 run on 2026-11-18 did work against it (health OK, 122.000 s MP3) [PRIOR:ACE_REEL3_RESULTS.md]. The host responds; its request schema is unverified. We assume the self-hosted ACE-Step API schema [REPO:docs/en/API.md].
- Stems/extract on api.acemusic.ai: unknown.

---

## A. Product map

### A1. Four things with "ACE" in the name
| Name | What it is | Source |
|---|---|---|
| ACE-Step 1.5 (open model) | Open-source music model: LM planner (Qwen3-based 0.6B / 1.7B / 4B) + DiT generator (turbo, sft, base). MIT on HF card. | [WEB:hf-ace-step-1.5-model-card.md], [REPO:docs/en/Tutorial.md] |
| ACE-Step XL | 4B-parameter DiT variants: xl-turbo, xl-sft, xl-base. In repo docs, gpu_config.py, model_downloader.py, and HF Space metadata (xl-turbo = default). NOT on HF model card. | [REPO:docs/en/Tutorial.md] "XL (4B) Models"; [WEB:hf-space-ace-step-v1.5.md] |
| ACE Music (acemusic.ai) | Timedomain web app. Site nav lists models: ACE Music v1, ACE Music v1.1 Preview, ACE-Step 1.5. Web MCP at acemusic.ai/mcp (OAuth). API = early-access form only. | [WEB:acemusic-music-api-page.md], [WEB:acemusic-mcp-page.md] |
| ACE Studio (acestudio.ai) | Separate desktop AI music studio (Timedomain). Inspire Me, Add a Layer, Music Enhancer, Stem Splitter, Vocal Synth, AI Instruments, experimental MCP/CLI agent access (same PC only). | [WEB:acestudio-whats-new.md], [WEB:acestudio-external-agent-access.md], [ACESTUDIO-PLUGIN:skills/ace-studio-features/SKILL.md] |

ACE Studio and ACE Music are different products. Our skill calls the ACE-Step API, not ACE Studio.

### A2. What our setup uses
- Local skill [LOCAL-SKILL:SKILL.md], copied from github ace-step/ace-step-skills [WEB:github-ace-step-skills.md].
- Default api_url: http://127.0.0.1:8001 (local). Cloud: https://api.acemusic.ai (set in owner config; key sent as Bearer token).
- Mode `completion` (default): POST /v1/chat/completions, sync, audio returned as base64 data URL. Model from GET /v1/models; fallback id acemusic/acestep-v15-turbo [LOCAL-SKILL:scripts/acestep.sh ~L534-560].
- Mode `native`: POST /release_task, then POST /query_result (task_id_list), audio via GET /v1/audio?path=... [LOCAL-SKILL:api-reference.md], [REPO:docs/en/API.md] sections 4-10.
- Completion mode in the skill does NOT expose inference_steps, infer_method, shift (server defaults) [LOCAL-SKILL:SKILL.md "Completion mode notes"].
- Health: GET /health.

### A3. Models exposed on api.acemusic.ai
UNKNOWN from official sources. Evidence only:
- Skill fallback id "acemusic/acestep-v15-turbo" [LOCAL-SKILL:acestep.sh:560].
- Chat-route ids use prefix "acemusic/" (e.g. acemusic/acestep-v15-turbo) [REPO:docs/en/Openrouter_API_DOC.md] (self-hosted doc).
- useapi.net (third party, different host) exposes "ace-step-1.5-xl", ACE Music v1 and v1.1 [ACEMUSIC-API:README.md].
- To resolve: GET /v1/models with the key. Not done (research only; key not touched).

### A4. Source conflicts (recorded, not silently resolved)
- Variants: HF card lists base / sft / turbo / turbo-rl, no XL [WEB:hf-ace-step-1.5-model-card.md]. Repo docs list turbo + sft + base + XL [REPO:Tutorial.md]. HF Space metadata: xl-turbo default [WEB:hf-space-ace-step-v1.5.md]. Space README says LM 4B "not yet released"; repo Tutorial lists 4B LM as available. XL and 4B status unresolved.
- ACE Music prices: acemusic.ai/pricing (fetched today) = Creator $7.90/mo, Artist $16.58/mo, Free 20 credits/day [WEB:acemusic-pricing.md]. useapi.net README = Creator $9.90, Artist $29 [ACEMUSIC-API:README.md]. Both say ACE-Step v1.5 generation is free. Check before any paid plan.
- Our 2026-11-18 note said "no public generate endpoint" [PRIOR:ACE_MUSIC_API_NOTES.md]; the same day the skill generated Reel 3 variants [PRIOR:ACE_REEL3_RESULTS.md]. The note is stale.
- Task names: repo / chat route = text2music, cover, repaint, lego, extract, complete [REPO:docs/en/Openrouter_API_DOC.md "task_type Types"]. Local api-reference says "text2music / continuation / repainting" [LOCAL-SKILL:api-reference.md]. "continuation" is not in the repo doc.

---

## B. DIRECT GENERATION (text2music)

### B1. Caption rules
Limits:
- Doc: caption "< 512 characters" [REPO:acestep/inference.py:61]. Third-party ACE Music: style up to 512 chars, lyrics up to 2,000 [ACEMUSIC-API:ace-step-options/README.md]. Use 512 chars as the safe cap.
- Code: LM constrained decoder enforces a 512-token caption limit [REPO:acestep/constrained_logits_processor.py:1889-1890].
- Code: text encoder truncates prompt at max_length=256 tokens [REPO:acestep/core/generation/handler/prompt_utils.py:114]. Whether this applies on every caption path is not confirmed; treat 256 tokens as the tighter practical limit.
- Measured (ours): official text2music captions 22-112 words, median 31 [EX-IDX].

Content (official) [REPO:docs/en/Tutorial.md "About Caption"]:
- Dimensions: style/genre, emotion/atmosphere, instruments, timbre texture, era reference, production style, vocal characteristics, speed/rhythm, structure hints.
- Principles (paraphrased): specific beats vague; combine dimensions; references ("in the style of 80s synthwave") work; texture words (warm, crisp, airy, punchy) affect timbre and mix; granularity sets freedom (less detail = more surprise); avoid conflicting words (output degrades); fix conflicts by repetition or by time evolution ("start with soft strings, middle becomes metal rock, end turns to hip-hop").
- BPM / key / tempo: do NOT put in caption; use bpm / keyscale / timesignature fields [REPO:Tutorial.md "Recommended Practice"].
- Format: simple words, comma tags and natural-language all work; "text format doesn't significantly affect model performance" [REPO:Tutorial.md].
- Official caveat: with thinking on, "LM has weaker caption generalization than DiT" [REPO:Tutorial.md principle 7].

Prose vs tags: official text does not say prose is better. Official examples are mostly prose sentences (median 31 words) [EX-IDX]. The 40-110 word prose rule is ours [BGM:rules.md C2-C3], not an ACE rule.

Negations: text2music has NO negative field. Official: models "are not good at resolving conflicts" [REPO:Tutorial.md]. Write the replacement, not "no flute" [BGM:rules.md C8, internal]. useapi.net has a `negative` field (<= 200 chars) [ACEMUSIC-API:ace-step-options/README.md]; not in our API. LM-side only: lm_negative_prompt default "NO USER INPUT" [REPO:docs/en/API.md].

### B2. Lyrics rules
Instrumental:
- "[Instrumental]" is the documented marker [REPO:docs/en/INFERENCE.md; Tutorial.md "Writing Instrumental Music"; acestep/inference.py:62].
- Code treats "[inst]" and "[instrumental]" as instrumental [REPO:acestep/api/server_utils.py:143]. Local skill uses "[inst]" [LOCAL-SKILL:api-reference.md].
- Chat route also has audio_config.instrumental=true [REPO:docs/en/Openrouter_API_DOC.md "Instrumental Mode"].
- Instrumental structure via section tags: "[Intro - ambient] [Main Theme - piano] [Climax - powerful] [Outro - fade out]" [REPO:Tutorial.md].

Section tags (official list) [REPO:Tutorial.md "Common Structure Tags"]:
- Basic: [Intro] [Verse] [Verse 1] [Pre-Chorus] [Chorus] [Bridge] [Outro]
- Dynamic: [Build] [Drop] [Breakdown]
- Instrumental: [Instrumental] [Guitar Solo] [Piano Interlude]
- Special: [Fade Out] [Silence]
- Also seen in official examples: [Instrumental Break - Synth Brass Melody], [Final Chorus], [Drop] [EX-IDX].

Modifiers:
- One dash modifier: [Chorus - anthemic]. Official: stacking ("[Chorus - anthemic - stacked harmonies - high energy - powerful - epic]") is "not recommended"; risks: model sings the tag text, or too many instructions [REPO:Tutorial.md].
- Vocal tags: [raspy vocal] [whispered] [falsetto] [powerful belting] [spoken word] [harmonies] [call and response] [ad-lib] [REPO:Tutorial.md].
- Energy tags: [high energy] [low energy] [building energy] [explosive] [melancholic] [euphoric] [dreamy] [aggressive] [REPO:Tutorial.md].

Punctuation / performance (official [REPO:Tutorial.md]):
- Parentheses = background vocals: "We rise together (together)".
- UPPERCASE = higher intensity.
- Vowel stretch "Feeeling so aliiive" = unstable.
- Blank lines separate sections.
- Official example has a parenthesised stage note: "[Drop]\n(instrumental break)" [REPO:Openrouter_API_DOC.md Mode 4].

Language markers (observed in data, not in prose docs):
- Per-line language tags such as [zh], [ko] with pinyin for Chinese. Example: example_04 "[zh] ye4 wan3 de5 feng1 ..." [REPO:examples/text2music/example_04.json]. Our count across 200 files: [zh] 158, [ko] 24, [en] 20 tag occurrences.
- example_01 ends with the stage note "[Song ends abruptly]" [REPO:examples/text2music/example_01.json]. Effect not documented.

Lyric writing (official, [REPO:Tutorial.md], [LOCAL-SKILL:SKILL.md]):
- 6-10 syllables per line; similar counts for lines in the same position (+/- 1-2).
- Caption and lyric tags must agree (instruments in caption <-> instrumental tags in lyrics).
- Avoid: adjective stacking, rhyme chaos, mixed metaphors, lines too long to breathe.
- Pass full lyrics, never truncated [LOCAL-SKILL:SKILL.md "CRITICAL - Complete Lyrics Input"].

### B3. Parameters (field | range | default | notes)
Sources: API = [REPO:docs/en/API.md]; DC = python dataclass [REPO:docs/en/INFERENCE.md]; CODE = [REPO:acestep/api/http/release_task_models.py]; CHAT = [REPO:docs/en/Openrouter_API_DOC.md].

Text inputs
- prompt (alias caption) | string | "" | API. Max 512 chars (B1).
- lyrics | string | "" | max 4096 chars [REPO:acestep/inference.py:62]. "[Instrumental]" or "[inst]" for instrumental.
- sample_mode | bool | false | LM writes caption + lyrics from sample_query (API, CHAT).
- sample_query (aliases description, desc) | string | "" | simple mode. Official descriptions 1-25 words, median 6 [SIMPLE].
- use_format (alias format) | bool | false | LM enhances caption + lyrics (CODE:33).
- vocal_language | string | "en" (API) / "unknown" (DC) | en, zh, ja, ko, es, fr, de, pt ... "unknown" = auto-detect.

Music metadata
- bpm | int 30-300 | null (LM may fill) | common 60-180; 30 and 280 unstable [REPO:Tutorial.md].
- key_scale (aliases keyscale, keyScale) | string | "" | "C Major", "Am", "F# minor". Rare keys may be ignored or shifted.
- time_signature (alias timesignature) | "2","3","4","6" (API) / "4/4" text (CHAT, local skill) | "" | 4/4 most reliable; 5/4, 7/8 unstable. Official example files store "4" [EX-IDX].
- audio_duration (aliases duration, target_duration) | float 10-600 s | null | [REPO:acestep/inference.py; Tutorial]. useapi.net says 10-240 [ACEMUSIC-API:ace-step-options/README.md]. Measured: request 122 s -> file 122.000 s [PRIOR:ACE_REEL3_RESULTS.md].

Generation control
- inference_steps | int | 8 | turbo 1-20 (rec 8); base 1-200 (rec 32-64) [API]. HF card: base/sft 50, turbo 8.
- guidance_scale | float | 7.0 | 1.0-15.0 [DC]. Turbo auto-corrected to 1.0 [REPO:docs/en/INFERENCE.md "Turbo parameter handling"]. CFG on base/sft only (HF card).
- use_random_seed | bool | true
- seed | int | -1 | fix it for A/B tests [REPO:Tutorial.md "About Parameter Tuning"].
- batch_size | int | API 2 / CHAT 1 / local skill 1 | max 8 [API]. Conflict on default.
- audio_format | string | "mp3" (API) / "flac" (DC) | flac, mp3, opus, aac, wav, wav32.
- infer_method | "ode" | "ode" deterministic; "sde" stochastic.
- shift | float 1.0-5.0 | CODE default 3.0 [release_task_models.py:92]; DC default 1.0 [INFERENCE.md]. API.md says effective only for base models; INFERENCE.md recommends 3.0 for turbo. CONFLICT. Test both on turbo before picking.
- timesteps | comma list | null | overrides inference_steps and shift. Example "0.97,0.76,0.615,0.5,0.395,0.28,0.18,0.085,0".
- use_adg | bool | false | base only.
- cfg_interval_start / cfg_interval_end | 0.0 / 1.0 | window where CFG applies.
- model | string | server default | ids: acestep-v15-turbo, acestep-v15-turbo-shift3 [API], acestep-v15-base, -sft, -xl-*. Query /v1/models.

LM (planner) controls
- thinking | bool | CODE false [release_task_models.py:27]; DC True; local skill config true. CONFLICT.
- lm_model_path | e.g. acestep-5Hz-lm-0.6B | server
- lm_backend | "vllm" | "pt"
- lm_temperature | 0.85 (0.0-2.0)
- lm_cfg_scale | CODE 2.5 [release_task_models.py:135]; DC 2.0. CONFLICT.
- lm_top_k | 0 = off (typical 40-100)
- lm_top_p | 0.9 (1.0 = off)
- lm_repetition_penalty | 1.0
- lm_negative_prompt | "NO USER INPUT"
- use_cot_caption (alias cot_caption) | true | LM rewrites caption
- use_cot_language (alias cot_language) | true | LM detects vocal language
- use_cot_metas | true (DC) | LM fills bpm / key / ts / duration
- use_constrained_decoding (alias constrained_decoding) | true | FSM output format

Audio-task controls (section D)
- task_type | text2music (default), cover, repaint, lego, extract, complete
- src_audio_path, or upload field src_audio | server path or file
- reference_audio_path, or upload field reference_audio | server path or file
- audio_cover_strength | 0.0-1.0 | 1.0 (use 0.2 for style transfer)
- repainting_start | 0.0 | seconds
- repainting_end | null | -1 = end of file
- chunk_mask_mode | "auto" | "explicit" = start/end used as a 0/1 mask
- instruction | auto | e.g. "Generate the guitar track based on the audio context:"

### B4. thinking and use_cot: what they do, when to turn off
Official:
- thinking=false: LM makes no audio codes; DiT runs text2music and ignores audio_code_string [REPO:API.md "thinking Semantics"].
- thinking=true: LM generates codes (lm-dit). LM is skipped for cover, repaint, extract even if thinking=true [REPO:API.md].
- use_cot_* and missing metas: LM may fill bpm, key_scale, time_signature, audio_duration. User values always win [REPO:API.md "Metadata Auto-Completion"].
- Tutorial: skip the LM "by not using thinking mode" when you are clear about what you want [REPO:Tutorial.md "Architecture"].
- Speed: "No LM" fastest; "turbo + No LM" lowest VRAM [REPO:Tutorial.md "Combination Strategies"].

When to turn off (based on the above):
- You set bpm / key / duration yourself and do not want the LM to change them: keep fields set; LM only fills empty fields anyway.
- You want the caption exactly as written: use_cot_caption=false (official says the LM rewrites caption unless disabled; the effect size is not measured officially).
- cover / repaint: LM is skipped anyway.
- Our measured note (internal): with CoT caption ON, LRA was wider in 4 of 4 directions and tempo closer in 2 of 4 [BGM:rules.md F6]. Keep ON; test OFF as a second take.

Official selection tool: DiT Lyrics Alignment Score for lyric accuracy; batch + AutoGen + automatic scoring [REPO:Tutorial.md "Random Factors"]. Scoring is a UI feature; not documented as an API parameter.

### B5. Known failure modes
Official [REPO:Tutorial.md, INFERENCE.md]:
- Conflicting caption words, or caption vs lyrics: degraded output.
- Stacked tags: tag text may be sung; too many instructions.
- Extreme BPM (30, 280): unstable. Common 60-180 safe.
- Rare keys: may be ignored or shifted.
- Complex time signatures: effect varies by style.
- Very long generations: repetition, structure issues.
- Long lines (syllable mismatch): rhythm breaks.
- Vowel stretching: unstable.
- Same prompt, different seed: different result (randomness).

Not documented officially:
- Genre-bias fix, vocal-leak fix, weak-drums fix: none.
- Our measurements (not ACE docs): caption defaults to strings + sub bass + kick; 6 of 8 Reel 3 takes had >65% energy below 120 Hz [BGM:rules.md B2]. Caption-only tempo unreliable (2 of 9 in our catalog) [BGM:rules.md F3]; use the bpm field and measure.

### B6. Output format
- Chat route: choices[0].message.audio[0].audio_url.url = "data:audio/mpeg;base64,..."; content has "## Metadata" (Caption, BPM, Duration, Key, Time Signature, Language) and "## Lyrics" [REPO:docs/en/Openrouter_API_DOC.md "Non-Streaming Response"].
- Native route: query_result gives a result string with file, prompt, lyrics, metas {bpm, duration, keyscale, timesignature}, seed_value, lm_model, dit_model [REPO:docs/en/API.md section 5].
- Local skill saves <job_id>.json and <job_id>_N.mp3 into acestep_output. Use the top-level "lyrics" (LM-enhanced), not metas.lyrics [LOCAL-SKILL:SKILL.md "JSON Result Structure"].

---

## C. SECTION CONTROL ON A FIXED TIMELINE

Question: can events land at given seconds?

Documented:
- Total length: audio_duration (10-600 s). "Actual generation may vary slightly" [REPO:Tutorial.md "Duration"]. Our run: 122 s asked, 122.000 s returned [PRIOR:ACE_REEL3_RESULTS.md].
- Section order and character: lyric tags, one per section. No seconds in tags. Our measurement: 8 tags -> 8 sections [BGM:rules.md S4].
- Repaint: repainting_start / repainting_end in seconds; operation range 3-90 s [REPO:Tutorial.md "Repaint Principle"]. -1 = end.
- Continue: "through multiple Repaint operations, can continuously extend audio"; each segment 3-90 s [REPO:Tutorial.md "Advanced Repaint Usage"].
- Lego: repainting start/end = time window for the new track [REPO:Tutorial.md "Lego"].
- ComfyUI: duration range 10 s - 10 min; no tag timing [WEB:comfy-ace-step-1.5-guide.md].
- ACE Studio Add a Layer: the Canvas selection sets start and length of the new layer [WEB:acestudio-add-a-layer.md]. The only exact-time placement documented in ACE products.

Not documented:
- Timestamped tags ([Drop @ 45s]).
- Per-section durations in lyrics.
- Landing a chorus on a given second in text2music.
- Our rule (GUESS): "ACE does not hit seconds; conform in the edit" [BGM:rules.md S6].

Practical: generate the full length and cut/place in Ableton, or generate per act and join at act cuts, repainting the seams (3-90 s windows).

---

## D. ABLETON PRODUCTION ROUTE

### D1. Task table (official)
| Task | Models | Required input | Key fields | Source |
|---|---|---|---|---|
| text2music | turbo, sft, base, xl-* | none (optional reference) | prompt, lyrics, bpm, key, duration | [REPO:INFERENCE.md] |
| cover | turbo, sft, base (HF card) | src_audio | audio_cover_strength (0.2 style transfer, 1.0 keeps structure) | [WEB:hf-ace-step-1.5-model-card.md], [REPO:Tutorial.md "Cover"] |
| repaint | turbo, sft, base | src_audio + start/end | repainting_start/end, chunk_mask_mode explicit, 3-90 s | [REPO:Tutorial.md "Repaint"] |
| lego | base ONLY | src_audio + instruction | repainting start/end, instruction "Generate the {TRACK} track..." | [REPO:Tutorial.md "Lego"], [WEB:hf-space-ace-step-v1.5.md] |
| extract | base ONLY | src_audio + instruction | instruction "Extract the vocals track from the audio:" | [REPO:Tutorial.md "Extract"] |
| complete | base ONLY | src_audio + instruction | instruction "Complete the input track with drums, bass, guitar:" | [REPO:Tutorial.md "Complete"] |

Track names for lego/extract/complete (official): vocals, backing_vocals, drums, bass, guitar, keyboard, percussion, strings, synth, fx, brass, woodwinds [REPO:Tutorial.md].

Our skill exposes cover and repaint only (`acestep.sh cover`, `generate --src-audio --task-type repaint`) [LOCAL-SKILL:SKILL.md]. Lego, extract, complete are not in our skill.

### D2. Input rules
- src_audio: native = absolute server path, or multipart upload field src_audio [REPO:API.md section 4 "Method B"]. Chat = base64 input_audio; audio[0] = src_audio, audio[1] = reference_audio [REPO:Openrouter_API_DOC.md "Audio Routing Rules"].
- reference_audio: global timbre/style only. Converted to stereo 48 kHz; under 30 s is repeated; 10 s segments from front, middle, back form a 30 s reference; VAE-encoded [REPO:Tutorial.md "Reference Audio"].
- Size: cloud may reject large files; skill suggests ffmpeg -b:a 64k -ar 24000 -ac 1 [LOCAL-SKILL:SKILL.md]. Mono 24 kHz will hurt stems. Not an ACE rule.

### D3. Availability on api.acemusic.ai
- cover / repaint: our skill sends them; our only cloud run used text2music [PRIOR:ACE_REEL3_RESULTS.md]. Hosted support: UNKNOWN.
- lego / extract / complete: UNKNOWN.
- useapi.net (third party, not our host): cover, remix (coverStrength, remixStrength), edit (start/end seconds), mashup, stems [ACEMUSIC-API:covers-remix-edit/prompts.json, stems-and-downloads/README.md]. Costs there: cover on v1.1 = 4 credits; cover/remix/edit on ACE-Step XL = 0; stems vocal+instrumental = 5 credits, all stems = 60 (paid plans) [ACEMUSIC-API:README.md "What it costs"].
- ACE Music own MCP: covers, mashups, "start from audio"; downloads MP3/WAV/MIDI on paid plans. Stems not named [WEB:acemusic-mcp-page.md].

### D4. Stems
- ACE-Step OSS: extract (base only) isolates single tracks; Space lists "track separation" [REPO:Tutorial.md; WEB:hf-space-ace-step-v1.5.md].
- ACE Studio Stem Splitter (separate desktop product). Modes: Basic = vocal + instrumental; Professional = vocal, drums, bass, piano, guitar, others; Advanced = all detected stems (fixed list not stated); Customized = describe the sound. Works on a selected region; stems appear below the original; "a few seconds". Input limits and cost not stated [WEB:acestudio-stem-splitter.md]. Caveat: categories are coarse; several guitars may land in one stem [ACESTUDIO-PLUGIN:skills/ace-studio-features/SKILL.md].
- ACE Studio workflow: stems -> Vocal to MIDI (melody + lyrics); Basic Pitch outside Studio for instrument stems; not for drums [ACESTUDIO-PLUGIN:skills/ace-studio-workflows/SKILL.md].
- Stems on our API: unknown.

### D5. ACE Studio parts
- Add a Layer: select region on Canvas; types Song Track, Vocal, Backing Vocals, Custom; Styles field; Lyrics for the first three; Instrument for Custom [WEB:acestudio-add-a-layer.md]. Official skill: do not describe rhythm or chords (surrounding audio is the reference); do not pile up negative prompts [ACESTUDIO-PLUGIN:skills/ace-studio-features/SKILL.md].
- Music Enhancer: AI cover of a selected region; lyrics and styles auto-recognised and editable; consistency slider; Enhance [WEB:acestudio-ai-tools-summary.md].
- Inspire Me: text to song (Idea tab: description + Instrumental checkbox; Lyrics tab: lyrics + Styles/Tags). Track count and length not stated [WEB:acestudio-ai-tools-summary.md].
- AI Instruments: Violin, Trumpet, Saxophone, Duduk; string section (Violins I/II, Violas, Celli, Basses); cloud render, no turbo, no pre-render; solo instruments not polyphonic; smart articulation default; Pizzicato and Mute must be set explicitly [WEB:acestudio-ai-instruments.md], [ACESTUDIO-PLUGIN features skill].
- Vocal Synth: "New AI Voices Powered by Verse V2": 140+ voices, eight languages [WEB:acestudio-whats-new.md].
- ACE Studio MCP tools: named ace-studio__<group>_read / _edit (groups include generative, track, clip, note, lyric, transport, tempo, export, import). Call get_docs with {"path": "<group> <subcommand>"} for arguments (per the MCP server instructions in this session). The official page does not list tool names [WEB:acestudio-external-agent-access.md]. Needs ACE Studio running on the same PC. Experimental.

### D6. Pipeline (official docs + our rules)
1. Plan: caption (B1), lyric tag skeleton (B2), fields bpm / key / time sig / duration (B3). Caption and tags must agree.
2. Generate text2music on turbo (default); thinking per B4. Fixed seed for A/B; batch 2-4 for choice.
3. Listen and screen. Measure duration and tempo; do not trust caption tempo.
4. Stems (optional): ACE Studio Stem Splitter (Professional) or a third-party service. Import stems to Ableton as audio.
5. Repaint weak parts: 3-90 s windows, same caption and seed where possible (turbo / sft / base).
6. Cover for a style move on a whole loop: audio_cover_strength 0.2-0.5 (1.0 keeps structure).
7. Build the arrangement inside Ableton as editable clips (owner rule, internal).
8. Master on our chain (internal).

---

## E. PROMPT LIBRARY (official examples)

Counts:
- 200 text2music examples (captions, lyrics, bpm, duration, key, ts, lang) in [REPO:examples/text2music]. Full index with captions cut at 40 words and lyric tags: [EX-IDX].
- 200 simple-mode descriptions in [REPO:examples/simple_mode] [SIMPLE].
- Measured (ours): bpm 40-201 (median 100); duration 124-240 s; ts "4" 183, "2" 9, "3" 8; languages zh 51, en 52, ja 31, fr 19, ko 21, de 13, es 5, others 1-3. Captions 22-112 words (median 31). Simple descriptions 1-25 words (median 6).
- Genre hints (first keyword match, heuristic): pop 28, rock 20, trap 16, orchestral 14, hip-hop 10, folk 9, j-rock 7, j-pop 7, r&b 7, k-pop 7, ballad 6, other 13. Full list in [EX-IDX].

### E1. Representative official captions (quoted from examples)
- example_120 (bossa, zh, 105 bpm, F major, 198 s): "A Chinese bossa nova track with gentle nylon guitar, soft brushed percussion, and breathy female vocals. The production creates a cozy cafe atmosphere with warm, intimate tones."
- example_142 (folk pop, ja, 98 bpm, G major, 235 s): "A nostalgic Japanese folk pop song with acoustic instruments, harmonica, and warm male vocals. Features countryside imagery and themes of hometown memories with a gentle, storytelling quality."
- example_131 (j-rock anime opening, ja, 178 bpm, E minor, 240 s): "An energetic J-rock anime opening with powerful electric guitars, driving drums, and passionate male vocals. Features intense guitar riffs, dynamic tempo changes, and an anthemic chorus perfect for battle scenes."
- example_11 (K-pop/EDM, ko, listed bpm 40, 210 s): "An explosive, high-energy K-pop and EDM track driven by a relentless four-on-the-floor beat and a pulsing synth bassline." (Note: listed bpm 40 conflicts with the energy words; example data quirk.)
- Tutorial comma-tag style: "female vocal, piano ballad, emotional, intimate atmosphere, strings, building to powerful chorus", with lyric tags [Intro - piano] [Verse 1] [Pre-Chorus] [Chorus - powerful] [Bridge - whispered] [Final Chorus] [Outro - fade out] [REPO:Tutorial.md "Complete Example"].
- Tutorial bad example: caption "violin solo, classical, intimate chamber music" with lyric tag [Guitar Solo - electric - distorted] (conflict); fixed to [Violin Solo - expressive] [REPO:Tutorial.md].
- Chat-route docs: "Epic orchestral cinematic score, dramatic and powerful" (instrumental, 30 s); "Energetic EDM with heavy bass drops" with lyrics "[Verse 1] ... [Drop] (instrumental break)" [REPO:Openrouter_API_DOC.md].
- Local skill: "Electronic pop, energetic synths"; "Jazz with saxophone" (instrumental); "Rock cover style" [LOCAL-SKILL:SKILL.md].

### E2. Simple-mode descriptions (official)
- example_01: "a soft Bengali love song for a quiet evening" [SIMPLE]
- example_02: "an upbeat summer pop song with catchy hooks" [SIMPLE]
- example_16: "groovy funk jam with slap bass and wah-wah guitar riffs" [SIMPLE]
- example_114: "Energetic surf rock instrumental with reverb-drenched twangy guitars, driving drums, and a catchy melody evoking sun-soaked beaches and crashing waves" [SIMPLE]
- example_137: "Funky breakbeat track with chopped drum breaks, funky basslines, and energetic vocal hooks" [SIMPLE]

### E3. Third-party examples (useapi.net, not official ACE docs)
- Midnight Waltz: 3/4, 84 bpm, D minor, 120 s, negative "trap drums, EDM, autotune", thinking 60. Style: "dark cabaret waltz, accordion, pizzicato strings, upright bass, brushed snare, theatrical female vocal" [ACEMUSIC-API:ace-step-options/prompts.json].
- Harbour Jig: instrumental, 6/8, 116 bpm, G major, 90 s. Style: "lively celtic instrumental jig, fiddle and tin whistle trading the melody, bodhran, strummed bouzouki, foot stomps" [same].
- Almost Home: 4/4, 174 bpm, F minor, 150 s, thinking 80. Style: "liquid drum and bass, rolling breakbeats, deep warm sub bass, airy pads, soulful female vocal" [same].
- Covers / remixes / edits: cover "stripped-back acoustic folk cover, fingerpicked steel-string guitar, warm cello, soft close-mic'd male vocal"; remix "deep house remix, four-on-the-floor kick, plucky chords, rolling bassline, filtered vocal chops" (coverStrength 40, remixStrength 50); edit seconds 30-50 "cinematic indie pop ballad, felt piano, swelling strings, intimate female vocal" [ACEMUSIC-API:covers-remix-edit/prompts.json].

### E4. ACE Studio official examples
- Inspire Me Idea: "upbeat dance pop with a retro 80s synth feel". Lyrics tab Styles: "acoustic folk ballad", "high-energy future house" [WEB:acestudio-ai-tools-summary.md].
- Music Enhancer style edit: "funky drums, brass, organ" -> "symphonic orchestra, epic choir, cinematic strings" [WEB:acestudio-ai-tools-summary.md].
- Sound Generator: "Heavy rain falling on a cobblestone street." [PRIOR:ACE_PROMPTING_GUIDE.md, from docs sound-generator page].

### E5. Dos and don'ts
Do (official unless marked):
- Name specific instruments and how they are played; combine 3+ dimensions; add texture words.
- Use references in words (era, style).
- Write time evolution for a style change.
- Use section tags; match instrument tags to caption.
- Use [Instrumental] or [inst] for instrumental.
- Keep 6-10 syllables per line.

Don't:
- Put BPM, key or tempo numbers in caption.
- Stack many dash modifiers on one tag.
- Mix conflicting styles without time or repetition.
- Use adjective stacking or mixed metaphors in lyrics.
- Use negations in caption; no negative field in text2music (ours; consistent with official "conflicts" guidance) [BGM:rules.md C8].
- Put [chorus] in the style field (third-party skill note, not official ACE).
- Describe rhythm or chords in ACE Studio Add a Layer (official ACE Studio skill).
- Expect tags to hit exact seconds (no official support).

---

## F. OPEN QUESTIONS / NOT DOCUMENTED
1. api.acemusic.ai request schema, auth header, model ids, task types, output format: not in any source fetched. Action: GET /v1/models with the key (not done).
2. Hosted support for cover, repaint, lego, extract, complete: not documented.
3. Stems/extract on api.acemusic.ai: unknown.
4. Credit or price per API call on api.acemusic.ai: not stated.
5. XL models on the hosted API: unknown (HF card omits XL; repo and Space list it).
6. shift default and whether it applies to turbo: sources conflict (API.md vs INFERENCE.md; code default 3.0 vs dataclass 1.0).
7. thinking default: API/code false vs dataclass True.
8. batch_size default: 2 vs 1.
9. Whether 256-token text-encoder truncation applies to every caption path.
10. Meaning of inline [zh] / [ko] line tags: observed in examples, not documented.
11. Effect of stage notes in lyrics ("[Song ends abruptly]", "(instrumental break)"): not documented.
12. Timestamped lyric tags: not supported in any doc.
13. ACE Music MCP tool names and parameters: page lists only get_skill.
14. ACE Studio Inspire Me length / track count; Stem Splitter input limits and cost: not stated.
15. ACE Studio external-agent credit use: not stated.
16. HF card licence (MIT) vs community note that the weights repo has no licence file: unresolved.
17. Gradio UI tabs and default caption/BPM values: not stated in README.
18. Official genre-bias or vocal-leak fixes: none documented.

---

## Files saved (docs_full/)
- repos (cloned earlier, reused): ACE-Step-1.5, acemusic-api, acestudio_agent_plugin.
- web/: hf-ace-step-1.5-model-card.md, comfy-ace-step-1.5-guide.md, acestudio-add-a-layer.md, acestudio-stem-splitter.md, acemusic-music-api-page.md, acemusic-mcp-page.md, acemusic-pricing.md, acestudio-external-agent-access.md, acestudio-ai-instruments.md, acestudio-whats-new.md, github-ace-step-skills.md, acestudio-doc-index.md, acestudio-ai-tools-summary.md, hf-space-ace-step-v1.5.md.
- examples_text2music_index.md (200 official examples).
