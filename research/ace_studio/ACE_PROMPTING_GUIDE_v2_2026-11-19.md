# ACE-Step prompting guide v2 (2026-11-19)

Purpose: how a prompt becomes audio on our ACE-Step API, so a final, publishable Reel 3 cue can come straight out of ACE (owner, 2026-11-19: ACE direct output may be the final music).

Status: research and reading only. No generation call was made. `scripts/config.json` was NOT opened. `ace_call.py` was NOT opened (it may hold a key). No key was printed.

## Source tags and short paths

- `REPO/` = `D:/aai work/anime_studio_merge/research/ace_studio/docs_full/repos/ACE-Step-1.5/` (official open-source repo, commit ca1e85f per the research report).
- `SKILL/` = `C:/Users/Satvik/.claude/skills/acestep/` (our local ACE-Step skill).
- `BGM/` = `C:/Users/Satvik/.claude/skills/bgm-prompt-writing/` (our internal rulebook, NOT official ACE docs).
- `CAT/` = `D:/aai work/research/bgm_prompt_catalog/` (catalog, PATTERNS.md, r3_outputs/R3_OUTPUTS.md).
- `RS/` = `D:/aai work/anime_studio_merge/research/ace_studio/` (research report and older notes).
- Line numbers were checked by reading the code on 2026-11-19. Where only a function name is given, the line was not pinned.
- "Code" means the Python in `REPO/`. "Doc" means a page in `REPO/docs/en/`. "Measured" means our own runs (ids in CAT/ or RS/).

## Five things to know first

1. The host `api.acemusic.ai` (used by our skill) has no documented schema (see RS/ACE_FULL_RESEARCH_2026-11-19.md section A). This guide uses `REPO/docs/en/API.md` and the self-hosted code as the working schema. Verify it on the host (section 9).
2. The DiT (the audio generator) never sees your bpm, key, or duration as numbers in the caption. It sees them as a `# Metas` block that sits after the caption, and the whole text is cut at 256 tokens (section 1).
3. If bpm, key, time signature AND duration are all set, the code skips the LM step that rewrites the caption (section 5). This is the single most important control for an exact caption. It is a code reading, not yet tested on our host.
4. Our R3 finding that "CoT caption ON widens dynamics" (CAT/R3_OUTPUTS.md, BGM/rules.md F6) is weak. R3 set all four fields (so the caption rewrite could not run), and the R3 notes record no fixed seed. Treat it as noise until re-tested with fixed seeds (section 10).
5. For final quality we control very little through the skill's completion mode: no shift flag, no steps in completion, no output format flag (only the config file). Section 4 lists exactly what each mode can set.

---

## 1. The pipeline in plain words: what text the model actually sees

Step by step, for a text2music request from our skill:

1. Our command. `SKILL/scripts/acestep.sh generate -c "<caption>" -l "<lyrics>" --duration N --bpm N --key-scale "K" --time-sig "4/4"` (acestep.sh:786-820 flags).
2. The skill builds the JSON body.
   - Completion mode (default in SKILL.md): the caption and lyrics are wrapped as text in the chat message: `<prompt>CAPTION</prompt><lyrics>LYRICS</lyrics>` (acestep.sh:932-933). `<lyrics>` is added only when lyrics are not empty.
   - Duration, bpm, key and time signature go into `audio_config` (acestep.sh:1025-1028). Seed, batch and guidance go at the top level (acestep.sh:1022-1024).
   - Native mode (`api_mode native`): the fields go to `/release_task` as flat JSON (acestep.sh:854-895). This mode also sends `inference_steps` (acestep.sh:889).
3. API route, completion mode: `REPO/acestep/openrouter_adapter.py`.
   - `_extract_tagged_content` (L179-200) pulls out the text inside `<prompt>` and `<lyrics>`.
   - `_to_generate_music_request` (L321-413) maps `audio_config` to the internal request. Lyrics become `[inst]` only when `audio_config.instrumental` is true (L344-351). Missing values get the adapter defaults (section 4).
   - Route: `chat_completions` (L654-716).
4. Job setup: `REPO/acestep/api/job_generation_setup.py`.
   - `instrumental=is_instrumental(lyrics)` (L172). Empty lyrics count as instrumental (`REPO/acestep/api/server_utils.py`, `is_instrumental`).
   - `duration` falls back to an auto sentinel when no duration is sent (about L178).
   - `use_cot_metas = not sample_mode` (L211). This is true for every normal request, even when `thinking` is off.
   - Batch default 2 for native requests (L217).
5. Generation setup: `REPO/acestep/inference.py`.
   - Decides whether the LM runs: `need_lm_for_cot = use_cot_caption or use_cot_language or use_cot_metas` (L653). LM runs if `thinking` OR `need_lm_for_cot` (same block).
   - LM is skipped for `cover`, `cover-nofsq`, `repaint`, `extract`, `complete`, `lego` (DIRECT_CONDITIONING_TASKS, L36-38; skip logic L654-660).
   - Builds `user_metadata` from bpm, keyscale, timesignature, duration (L673-700).
6. LM phase 1 (CoT, text only): `REPO/acestep/llm_inference.py` `generate_with_stop_condition` (L1282 onward).
   - Phase 1 is SKIPPED when all four keys bpm, keyscale, timesignature, duration are in `user_metadata`. The check is `has_all_metas` (L1245-1251) and the branch is around L1351-1440.
   - When phase 1 runs, it writes the `<think>` YAML block with bpm, caption, duration, keyscale, language and timesignature (`_format_metadata_as_cot`, L1253-1280). Caption rewriting happens here unless `use_cot_caption` is off (`skip_caption`).
   - LM prompt, phase 1 and phase 2 (`build_formatted_prompt`, L1668-1714): system text `# Instruction` + `Generate audio semantic tokens based on the given conditions:` (constants.py:120); user text `# Caption\n<caption>\n\n# Lyric\n<lyrics>\n`.
   - In phase 1 the LM's own CFG is forced to 1.0 (comment and `cfg_scale: 1.0`, around L1370-1385). `lm_cfg_scale` is used only for phase 2 (codes).
7. Caption override by the LM: `REPO/inference.py` around L825-826. If `use_cot_caption` is true, `dit_input_caption = lm_generated_metadata.get("caption", ...)`. The LM's caption replaces yours. If the metadata has no caption key, yours stays.
8. LM phase 2 (audio codes), only when `thinking` is true and no codes were given (`need_audio_codes`, L581; `infer_type = "llm_dit"` if thinking, else `"dit"`, L705). The LM writes 5 Hz audio codes; the DiT conditions on them.
9. DiT text encoder input, `REPO/acestep/core/generation/handler/conditioning_text.py` (and the same text in `prompt_utils.py` `build_dit_inputs`, L55-100):
   - Template (constants.py:160-168):
     ```
     # Instruction
     Fill the audio semantic mask based on the given conditions:

     # Caption
     <caption (LM-rewritten if the LM rewrote it)>

     # Metas
     - bpm: <bpm or N/A>
     - timesignature: <ts or N/A>
     - keyscale: <key or N/A>
     - duration: <N seconds>
     <|endoftext|>
     ```
   - Tokenizer for this block: `max_length=256`, `truncation=True` (conditioning_text.py:131 and 175). The metas block is at the END, so a long caption pushes the metas past the cut.
   - Lyrics are tokenized separately with `max_length=2048` (conditioning_text.py:142), in the form `# Languages\n<lang>\n\n# Lyric\n<lyrics><|endoftext|>` (`_format_lyrics`, prompt_utils.py:27-29).
   - Missing metas: `N/A` (metadata_utils.py:13-20 default string says `duration: 30 seconds` when no meta is given at all; `_build_metadata_dict` L62-79 uses `N/A`).
10. Turbo DiT generation, `REPO/acestep/models/turbo/modeling_acestep_v15_turbo.py` (generate signature near L1877):
    - `guidance_scale` is forced to 1.0 for turbo (`REPO/acestep/core/generation/handler/generate_music.py:312-318`).
    - Because `infer_steps` is always sent (default 8), the sampler builds a schedule of `infer_steps` points and applies `shift` to it when shift is not 1.0 (about L1966-1985). The fixed 8-step tables for shift 1, 2, 3 are used only when `infer_steps` is missing.
11. Decode to audio. Output format from `audio_format` (native) or `audio_config.format` (completion). Default mp3 (openrouter_adapter.py:43; API.md:144).

Short form: `[our fields] -> skill JSON -> adapter/job setup -> (LM phase 1: caption rewrite + missing metas, skipped if all four metas set) -> (LM phase 2: codes, only if thinking) -> DiT text = "# Instruction / # Caption / # Metas" cut at 256 tokens + lyrics cut at 2048 -> turbo DiT -> audio`.

---

## 2. Caption: exact rules

Limits:
- Doc: caption under 512 characters; lyrics under 4096 characters (`REPO/docs/en/INFERENCE.md`, GenerationParams table, lines ~342-343; also inference.py:61-62 docstring).
- LM side: the constrained decoder stops the caption at 512 tokens (`REPO/acestep/constrained_logits_processor.py`, around L1889-1895).
- DiT side: caption + instruction + metas share 256 tokens (section 1, step 9). This is the tighter practical limit. Measured: 22-112 words in the official templates, median 31 (RS/ACE_FULL_RESEARCH, section B1; CAT/PATTERNS.md section 1).
- Our rule (ours, from BGM/rules.md C3): 40-110 words; never above ~150 words, or the metas can be cut. The 256-token cut is code-confirmed; the 150-word number is our estimate (not measured).

Content (official, Doc `Tutorial.md` "About Caption", lines ~337-395):
- Dimensions: style/genre, emotion/atmosphere, instruments, timbre texture, era reference, production style, vocal characteristics, speed/rhythm, structure hints.
- Official principles (paraphrased): specific beats vague; combine dimensions; references work ("in the style of 80s synthwave"); texture words (warm, crisp, airy) affect timbre; less detail = more freedom; avoid conflicting words (output degrades); fix conflicts by repetition or by time evolution.
- "Text format doesn't significantly affect model performance" (Tutorial) — tags and prose both work.
- BPM, key and tempo words: do NOT put them in the caption; use the fields (Tutorial, "Recommended Practice", line ~700).

Prose vs tags:
- Official templates are mostly prose: 196 of 200 are prose, 4 are comma lists (CAT/PATTERNS.md section 1.2, measured).
- Our rule (BGM/rules.md C2) is prose. This is in-distribution for the model. The rule itself is ours.

Order that the official demo captions follow (measured on 34 demo captions, CAT/PATTERNS.md section 1.3; ours to copy):
1. Energy and mood, then genre.
2. "driven by / built on" + foundation instruments (rhythm, bass).
3. Lead instrument or voice, with how it is played.
4. Arrangement arc ("opens with ... builds ... strips back to ... ends on ...").
5. Production space and era.
6. One summary clause.

Technique words that work (demo and our rule C5): sul ponticello, col legno, meend glides, rolls, staccato, palm-muted, struck with mallets. A bare "strings" or "epic" falls into the default sound (BGM/rules.md C5).

Culture words: name the instrument, not the culture. Measured: 0 of 200 official templates name sitar, tabla, bansuri, veena, taiko, koto or 808. An "Indian fusion" caption (A23) came out generic (CAT/PATTERNS.md sections 6-7).

Negations: ACE text2music has NO negative field (see section 4). The Tutorial says models "are not good at resolving conflicts" (Tutorial "Maintain Consistency" section). Write the replacement, not "no flute" (BGM/rules.md C8, our rule). Note: our R3 v4 captions used "no vocals, no flute" (RS/ACE_REEL3_PROMPTS_v4.md). That breaks our own rule C8.

Anti-cliché rules (ours, BGM/anti-bias.md): read the captions side by side; at most one of "cinematic", "epic", "orchestral" per caption; "anime" pulls toward bright J-rock (CAT/PATTERNS.md section 6 GUESS).

What the LM rewrite does to the caption:
- Only when `use_cot_caption` is on AND the LM runs phase 1 (i.e. not all four metas set). The LM output replaces the caption before DiT (inference.py ~L825-826).
- Official Tutorial warns the LM "has weaker caption generalization than DiT" when prompts are unusual (Tutorial principle 7).
- With all four fields set, the caption is NOT rewritten (code reading, section 5). Verify (section 9).

Examples (from official data; not our outputs):
- Official (example_120, bossa): "A Chinese bossa nova track with gentle nylon guitar, soft brushed percussion, and breathy female vocals. The production creates a cozy cafe atmosphere with warm, intimate tones." (RS/ACE_FULL_RESEARCH E1)
- Official tag style (Tutorial "Complete Example"): "female vocal, piano ballad, emotional, intimate atmosphere, strings, building to powerful chorus".
- Our R3 example in prose (CAT/R3_OUTPUTS.md, D4): "Triumphant devotional march for a goddess riding a lion, in a bright major mode..." — measured: balanced low end (33% below 120 Hz) in take B only.

---

## 3. Lyrics field for instrumentals

Ways to ask for instrumental (all three exist; behave slightly differently):
1. Lyrics `[Instrumental]` (Doc Tutorial "Writing Instrumental Music" line ~588; INFERENCE.md). Code: lowercased `[instrumental]` and `[inst]` count as instrumental (server_utils `is_instrumental`; openrouter_adapter.py:226-233).
2. Empty lyrics. Code: `is_instrumental("")` returns True (server_utils; job_generation_setup.py:172). This is the path our skill uses when `-l` is not given (SKILL.md "Instrumental only").
3. `audio_config.instrumental: true` (Doc `Openrouter_API_DOC.md` "Instrumental Mode"; adapter L344-351 turns it into lyrics `[inst]` when no lyrics are given). Our skill does NOT send this flag (acestep.sh has no such option). Not reachable from the CLI.
- Not in release_task_models.py: no `instrumental` request field on the native route. INFERENCE.md lists `instrumental` in GenerationParams, but the native request does not send it. The native route derives it from the lyrics.

Tag-only skeleton (what we measured works):
- Official tags, Tutorial "Common Structure Tags" table:
  - Basic: `[Intro] [Verse] [Verse 1] [Pre-Chorus] [Chorus] [Bridge] [Outro]`
  - Dynamic: `[Build] [Drop] [Breakdown]`
  - Instrumental: `[Instrumental] [Guitar Solo] [Piano Interlude]`
  - Special: `[Fade Out] [Silence]`
  - Also seen in official files: `[Instrumental Break - Synth Brass Melody] [Final Chorus] [Drop]` (RS/ACE_FULL_RESEARCH B2).
- Modifier: one dash per tag, e.g. `[Chorus - anthemic]`. Stacking many is "not recommended" (Tutorial "Combining Tags" section): the model may sing the tag text.
- Long descriptive tags (e.g. `[Intro Industrial drones, metallic clangs ...]`) also worked in official demo A01 with 0 sung words (CAT/PATTERNS.md section 2.6).
- Measured: 8 tags gave 8 sections (A03); 7 gave 7 (A09). A lone `[Instrumental]` lets the model pick (A02 5 sections in 79 s; A08 4 in 169 s) (CAT/PATTERNS.md section 2.4).
- Measured: 8 of 8 tag-only Reel 3 takes had 0 sung words (CAT/R3_OUTPUTS.md).

What makes it sing by mistake:
- ANY lyric text line. One stray lyric block breaks an instrumental. A04 sang exactly where its one lyric block sat (CAT/PATTERNS.md section 3.3; BGM/rules.md S3).
- Caption and tags that disagree. Official: "models are not good at resolving conflicts".
- Stage notes such as `(instrumental break)` or `[Song ends abruptly]` (official examples; their effect is not documented).
- Stacked modifiers (more than one dash per tag).
- Heuristic: the adapter classifies plain text (no tags) as lyrics when it contains `[verse`, `[chorus`, `[inst`, etc., or has 4+ lines averaging under 60 characters (openrouter_adapter.py `_looks_like_lyrics`, L203-223). Always use the tags in the completion mode, which the skill does.
- Vocal leak check: speech-to-text on every output. Our tool: `CAT/tools/analyze.py whisper2` (CAT/PATTERNS section 9.6). Any words = fail for BGM (BGM/rules.md M4).

Language markers: the official data has per-line tags like `[zh]`, `[ko]`, `[en]` (RS/ACE_FULL_RESEARCH B2). Not documented; do not use for BGM.

Lyric timing: no seconds in tags. Timestamped tags (e.g. `[Drop @ 45s]`) are NOT documented. ACE does not hit exact seconds (RS/ACE_FULL_RESEARCH section C). Conform in Ableton.

---

## 4. Every field and flag

Notation: CLI = `SKILL/scripts/acestep.sh generate` flag. COMP = completion body (`audio_config.*` or top level). NAT = native `/release_task` body. "Adapter default" = `openrouter_adapter.py` / `openrouter_models.py` ChatCompletionRequest default. "Pydantic default" = `REPO/acestep/api/http/release_task_models.py` GenerateMusicRequest default. "Dataclass default" = `REPO/acestep/inference.py` GenerationParams default (used by Python callers, not by the API).

| Field | CLI | COMP | NAT | Range | Default (where) | Effect | Recommended for final instrumental cue |
|---|---|---|---|---|---|---|---|
| caption (prompt) | `-c` or first arg | `<prompt>` tag in message | `prompt` (alias caption) | under 512 chars; 256 tokens shared with metas in DiT | "" | Style, instruments, timbre, arc | 40-110 words prose, section 2 |
| lyrics | `-l` | `<lyrics>` tag (only when non-empty) | `lyrics` | under 4096 chars; 2048 tokens | "" (= instrumental) | Tags set sections | tags only, zero text lines, section 3 |
| sample_query / description | `-d` | message text, sample_mode true | `sample_query` (aliases description, desc) | 1-25 words (official) | "" | LM writes caption, lyrics, metas | do not use for final |
| sample_mode | (set by -d) | `sample_mode` | `sample_mode` | bool | false (Pydantic, adapter) | LM generates everything | false |
| bpm | `--bpm` | `audio_config.bpm` | `bpm` | 30-300 (API.md; Tutorial) | none; LM fills it if missing (Doc Tutorial) or "N/A" in metas | Tempo anchor; written to metas | set it, from the picture grid |
| key | `--key-scale` / `--key` | `audio_config.key_scale` | `key_scale` (aliases keyscale, keyScale) | free text, e.g. "C Major", "Am" | "" | Key anchor | set it; use common keys (C, G, D, A, E, minor or major) |
| time signature | `--time-signature` / `--time-sig` | `audio_config.time_signature` | `time_signature` (alias timesignature) | "2","3","4","6" (API.md); skill sends "4/4" text | "" | Meter | see note below; "4/4" most reliable (Tutorial) |
| duration | `--duration` | `audio_config.duration` | `audio_duration` (aliases duration, target_duration) | 10-600 s (API.md, Tutorial) | null (LM or auto sentinel) | Length; written to metas | set it in whole seconds (measured: 122 requested, 122.000 s returned, CAT/R3_OUTPUTS) |
| model | `--model` / `-m` | `model` (no slash: `acemusic/` prefix added, acestep.sh:541-546) | `model` | ids: acestep-v15-turbo, acestep-v15-turbo-shift3 (API.md:158), xl-*, sft, base (Tutorial) | server default; skill fallback `acemusic/acestep-v15-turbo` (acestep.sh:560) | DiT model | turbo first; sft as a second candidate (section 6) |
| inference steps | `--steps` (native only) | not sent (acestep.sh does not add it on the completion path) | `inference_steps` | turbo 1-20 (rec 8); base/sft 1-200 (rec 32-64) | 8 (Pydantic, adapter, API.md) | More steps = finer, slower | turbo 8; sft 50 |
| guidance | `--guidance` | `guidance_scale` (top level) | `guidance_scale` | 1.0-15.0 | 7.0 (API.md, Pydantic, adapter) | CFG; ignored on turbo (forced 1.0, generate_music.py:312-318) | ignored on turbo; sft test 5-7 (INFERENCE.md "typical 5-9") |
| shift | none | none | `shift` (no CLI flag) | 1.0-5.0 | 3.0 (Pydantic release_task_models.py:92-95; used by adapter path too) vs 1.0 (Dataclass inference.py:87; INFERENCE.md:377) | Moves steps toward structure (high) or detail (low) | 3.0 on turbo (INFERENCE.md:360) |
| timesteps | none | none | `timesteps` (comma list) | 20 valid points on turbo | null | Overrides steps and shift; turbo snaps to nearest valid point (turbo model code) | leave null |
| infer method | none | `infer_method` (adapter, default "ode") | `infer_method` | ode, sde | "ode" | sde adds randomness | ode |
| seed | `--seed` | `seed` (also sets use_random_seed false in adapter) | `seed` (+ use_random_seed false) | int; -1 random; comma list for batch (adapter) | -1 | Initial noise (and LM sampling) | fixed seed for every A/B; record it |
| batch | `--batch` | `batch_size` | `batch_size` | 1-8 (API.md) | completion: 1 (adapter); native: 2 (job_generation_setup.py:217; API.md:205); skill config: 1 (SKILL.md) | How many takes per call | 2-4 takes, pick by ear |
| audio format | none (config only) | `audio_config.format` (from config `generation.audio_format`, read into the completion body near acestep.sh:1004) | `audio_format` | flac, mp3, opus, aac, wav, wav32 (API.md:144) | mp3 (adapter, Pydantic, API.md) | Container and bitrate | wav or flac if the host returns it (section 9); mp3 is preview only |
| thinking (LM codes) | `--thinking` / `--no-thinking` | `thinking` | `thinking` | bool | completion (adapter): false when missing; skill config: true (acestep.sh:92); native Pydantic: false (release_task_models.py:27); Dataclass: true (inference.py:203) | LM writes audio codes (phase 2) | true for the final candidate (section 5) |
| use_cot_caption | none (config) | `use_cot_caption` | `use_cot_caption` | bool | true (adapter, API.md); skill script default true (acestep.sh:94); SKILL.md says the config default is true | LM rewrites caption (inference.py:825-826) | true with all four metas set (no rewrite in code); false for exact caption |
| use_cot_language | none (config) | `use_cot_language` | `use_cot_language` | bool | true (adapter); SKILL.md says false, script default true (acestep.sh:95) | LM detects vocal language | false is fine for instrumental (not measured) |
| use_cot_metas | none | not sent by adapter | set from `not sample_mode` (job_generation_setup.py:211) | bool | effectively true for normal requests | LM fills missing bpm, key, ts, duration | true; it is a no-op when all four are set |
| use_format | `--use-format` / `--no-format` | `use_format` | `use_format` | bool | false (adapter, Pydantic, API.md); skill script fallback true (acestep.sh:~830 `${def_format:-true}`) and script default block true (acestep.sh:93) | LM rewrites caption AND can overwrite bpm, key, ts, duration (llm_generation_inputs.py:148-187) | false |
| constrained decoding | none | `constrained_decoding` (not sent by skill; adapter does not set it) | `constrained_decoding` | bool | true (Pydantic) | Forces LM output format; 512-token caption cap | true (server default) |
| LM temperature | none | `temperature` (adapter default 0.85) | `lm_temperature` | 0.0-2.0 | 0.85 (Pydantic, adapter, API.md) | LM sampling randomness (both phases) | 0.85 |
| LM CFG | none | `lm_cfg_scale` (adapter default 2.0) | `lm_cfg_scale` | float | 2.5 (Pydantic release_task_models.py:135); 2.0 (Dataclass inference.py:205; adapter; API.md 2.0) | Applies to phase 2 codes only (phase 1 forces 1.0) | 2.0 |
| LM top-k / top-p | none | `top_k`, `top_p` (adapter: 0 and 0.9) | `lm_top_k` (Pydantic None), `lm_top_p` 0.9 | top_k 0 = off; top_p 1.0 = off | 0 / 0.9 | LM sampling filters | defaults |
| LM negative prompt | none | none | `lm_negative_prompt` | text | "NO USER INPUT" | Unconditional text for LM CFG only (llm_inference.py ~L1668-1700). NOT a music negative prompt. | leave default |
| language | `--language` | `audio_config.vocal_language` (adapter default "en") | `vocal_language` (default "en") | en, zh, ja, ... | "en" | Lyric language; LM may detect it | en |
| task type | `--task-type` | `task_type` | `task_type` | text2music, cover, cover-nofsq, repaint, extract, lego, complete (adapter enum, API.md) | text2music; cover if `--src-audio` (acestep.sh) | Which audio job | text2music; repaint only to fix a window |
| source audio | `--src-audio` | message `input_audio` (base64) | `src_audio_path` (server path) or upload | file | none | Source for cover/repaint | our own audio only |
| repaint start / end | `--repaint-start` / `--repaint-end` | `repainting_start` / `repainting_end` (top level) | same | seconds; end -1 = file end; window 3-90 s (Tutorial "Repaint Principle", line ~787) | 0.0 / null | Window to regenerate | 3-90 s windows only |
| cover strength | `--cover-strength` | `audio_cover_strength` | `audio_cover_strength` | 0.0-1.0 | 1.0 | 1.0 keeps structure; 0.2 style transfer (INFERENCE.md table) | not used for final |
| chunk mask mode | none | not sent by adapter | `chunk_mask_mode` | "auto" / "explicit" | "auto" (Pydantic release_task_models.py:65) | "explicit" uses the repaint window as a 0/1 mask | test (section 9) |
| reference audio | none | `audio[1]` input_audio (adapter routing) | `reference_audio_path` | file | none | Timbre and style only | not used |

Note on time signature. The skill sends "4/4" in completion mode. Official data stores "4" (RS/ACE_FULL_RESEARCH E, template stats). The CoT formatter strips "/4" to "4" (llm_inference.py:1253-1280). So "4" matches the training form better. Not measured. For the final candidate, use "4" in native mode and check the metas in the JSON.

Note on completion-mode limits (the skill):
- `inference_steps` is not added on the completion path, so `--steps` does nothing in completion mode (acestep.sh:889 is native only; the completion block is 923-1030).
- No CLI flag for shift, infer_method, or audio format. Audio format comes from the config file only.
- The skill's SKILL.md says the completion mode has no steps or shift, which matches this.

---

## 5. Thinking, CoT, use_format, sample_mode: decision table

Terms: "all four" = bpm AND key AND time signature AND duration all set. Per the code, all four set means phase 1 (the CoT step that also rewrites the caption) is skipped (llm_inference.py ~L1351-1365 with `has_all_metas`).

| Mode | Settings | What the LM does | What DiT sees | Use it for |
|---|---|---|---|---|
| A. Pure DiT, exact caption | thinking off, use_cot_caption off, use_cot_language off, use_format off, all four set | Nothing (phase 1 skipped; no codes) | Your caption, your metas | Exact-caption A/B; unusual instrument mixes |
| B. Thinking off, CoT on, all four set | thinking off, use_cot_caption on, all four set | Phase 1 skipped; no codes | Your caption (no rewrite in code), your metas | Same as A on paper; check with the JSON `prompt` field (section 9) |
| C. Thinking on, all four set (candidate for final) | thinking on, use_cot_caption on, all four set | Phase 2 only: LM writes audio codes from your caption and lyrics | Your caption, your metas, LM codes | Best candidate: the LM plans the music; your words stay |
| D. Thinking on, metas missing | thinking on, any field empty | Phase 1 fills missing metas AND rewrites caption, then phase 2 codes | LM caption, LM metas, LM codes | Avoid for final: least control |
| E. use_format on | use_format on | LM rewrites caption and lyrics, and can overwrite bpm, key, ts, duration (llm_generation_inputs.py:148-187) | LM text | Avoid for final |
| F. sample_mode / -d | sample_mode on | LM writes caption, lyrics, metas from a short description | LM text | Exploration only |
| G. Edit tasks | cover, repaint, extract, lego, complete | LM is skipped (DIRECT_CONDITIONING_TASKS); duration locked to source length (inference.py ~L848-850) | Your caption and lyrics as typed | Repaint of a window |

Facts behind the table:
- Native default: `thinking` false (Pydantic). Dataclass default: true (inference.py:203). Use the explicit value.
- `use_cot_metas` is set to true for normal native requests (job_generation_setup.py:211), so the LM still runs in mode A/B to check metas. With all four set, it does nothing.
- Official Tutorial: thinking mode "enables 5Hz LM Chain-of-Thought reasoning" for metadata and codes (Tutorial, hyperparameter table). The skill's config comment says thinking is "higher quality, slower" (acestep.sh config block / SKILL.md config table). Quality gain: not measured on our host.
- The skill config (SKILL.md) says `use_cot_language: false`; the script default block says true (acestep.sh:95). The effective value on the owner's machine is in config.json, which we did not open. Check with `config --list` (section 9).

---

## 6. Quality levers for a FINAL master

Model choice (verify the ids with `models` first, section 9):
- `acestep-v15-turbo`: default, 8 steps, no CFG. Doc: "best balance", first choice (Tutorial "Turbo Series"). Measured on our host: yes (R3 runs, CAT/R3_OUTPUTS.md).
- `acestep-v15-sft`: 50 steps, CFG works. Doc: "details and semantic parsing better", may be "slightly inferior" in clarity (Tutorial "SFT Model"). Not run on our host. Second candidate for the final.
- `acestep-v15-base`: 50 steps, all tasks (extract, lego, complete). Doc: strongest plasticity; not for final text2music quality (Tutorial).
- XL (4B): `acestep-v15-xl-turbo` / `-xl-sft` / `-xl-base` (Tutorial "XL (4B) Models", needs about 9 GB VRAM for weights). Hugging Face model card does NOT list XL (RS/ACE_FULL_RESEARCH A4). Whether the hosted API serves XL: unknown. Verify.
- Turbo variants: API.md example id `acestep-v15-turbo-shift3` (API.md:158, 551). Tutorial names `turbo-shift1`, `turbo-shift3`, `turbo-continuous` (Tutorial "Turbo Series"). Names conflict. Verify with `models`.

Steps and shift:
- turbo: 8 steps (max 20 per the turbo code). Doc: 8 is the default and turbo is distilled for 8 steps (Tutorial "Turbo Series"). More steps on turbo: not tested.
- shift 3.0 on turbo: INFERENCE.md "Turbo parameter handling" says set `shift=3.0`. The turbo code applies shift when `infer_steps` is sent (turbo model, about L1966-1985), so shift matters on turbo. API.md says shift is "only effective for base models" — the code contradicts it (section 10).
- sft/base: 50 steps (Tutorial). Shift is a Tutorial/INFERENCE setting; no measured effect on our host.

Guidance: ignored on turbo (forced to 1.0). On sft/base the typical range is 5-9 (INFERENCE.md:367). Test 5, 6, 7 with a fixed seed on sft only.

Output format:
- Native mode `audio_format`: wav, flac, opus, aac, wav32 documented (API.md:144). Our host: not verified. R3 files were 48 kHz stereo mp3 at 128 kbps (CAT/R3_OUTPUTS.md). Owner note: ask for WAV or FLAC for anything that goes to Ableton (RS/OWNER_REQUESTS_LIST, section C).
- Completion mode: set `generation.audio_format` in the skill config (read into the completion body near acestep.sh:1004). The chat response MIME for wav is `audio/wav` in the adapter (openrouter_adapter.py:75-81). Verify it plays.
- Our skill's data URL decode saves `<job_id>_N.<ext>` using the config format (acestep.sh:600-632).

Duration:
- Request whole seconds at or just above the cue length; trim in Ableton (R3: 122 asked, 121.667 needed).
- Stable: 30-180 s (PATTERNS section 5 marks this STATED but gives no source; re-check before relying on it). Long outputs can repeat (Tutorial "Duration", line ~677).
- For over ~180 s, generate per act and join at act cuts (BGM/rules.md F5; our rule).

Seeds and batch:
- Fix the seed for every A/B (Tutorial "About Parameter Tuning"). Use a random seed only for picking.
- Batch 2-4 for picking (Tutorial "Our Solution: Large Batch + Automatic Scoring", ~line 926-940). The automatic scoring (DiT Lyrics Alignment Score) is a UI feature, not an API field. We pick by ear and measure.
- Record `seed_value` from the result JSON (SKILL.md "JSON Result Structure"; API.md result example).

Repaint (fix one section):
- Window 3-90 s (Tutorial "Repaint Principle", line ~787). Use `--repaint-start` and `--repaint-end` in seconds; end -1 = file end.
- Keep the same caption, lyrics tags and seed as the source take where possible.
- LM is skipped for repaint (section 5 G). Caption and lyrics are used as typed.
- chunk_mask_mode: default "auto"; the completion adapter never sends it, so completion repaint always uses auto. "explicit" makes the window a hard mask (INFERENCE.md). Test once before relying on it (section 9).

Stems and layers:
- ACE native extract/lego/complete are base-only (Tutorial, Base Model section) and our skill does not expose them (RS/ACE_FULL_RESEARCH D1).
- Stems through ACE Studio are a separate product (RS/ACE_FULL_RESEARCH D4).

Loudness and tone (measured on our R3 takes, CAT/R3_OUTPUTS.md):
- ACE takes sat around -12 to -18 LUFS before mastering; LRA 1.5-15 LU.
- 6 of 8 takes had over 65% of energy below 120 Hz (bass-heavy default). Plan a high-pass or lighter bass caption, and the owner's master chain (not ACE's job).

---

## 7. Known failure modes and fixes (with evidence)

| # | Failure | Evidence | Fix |
|---|---|---|---|
| 1 | Default genre sound: the same "cinematic + strings + bass + kick" four times | RS/ACE_REEL3_PROMPTS_v4 (four captions near-identical); BGM/rules.md R1(a); CAT/PATTERNS section 6 (guitar, synth, piano, drum counts in templates) | Name concrete instruments with technique; anti-bias axes (BGM/anti-bias.md); read captions side by side |
| 2 | Bass-heavy beds (sub and under 120 Hz) | CAT/R3_OUTPUTS: 6 of 8 takes over 65%; PATTERNS section 6: ACE instrumentals 61% below 120 Hz | Mix fix (high-pass). Caption low-end words raise the share (PATTERNS: 0.45 vs 0.36), so leave them out |
| 3 | Bright words did not brighten the spectrum | CAT/PATTERNS section 6 (median above 6 kHz 0.011 vs 0.013) | Fix brightness in the mix, not with words |
| 4 | Vocal leak: text lines in lyrics; stacked tags sung; hallucinated words | CAT/PATTERNS section 3 (A04 sang at its one lyric block); R3 D3A one hallucinated word at 120 s (CAT/R3_OUTPUTS); Tutorial stacked tags note | Tags only, zero text lines, one modifier per tag, speech-to-text gate |
| 5 | Tempo octave errors; caption-only tempo wrong | Caption-only tempo 2 clean of 9 (PATTERNS section 4); bpm FIELD 8 of 8 within 2.5% octave-aware (R3) | Use the bpm field; measure with tools/analyze.py dsp and tempo2.py; expect half or double readings |
| 6 | Rare bpm (30, 280), rare keys, odd meters unstable | Tutorial "Understanding Control Boundaries" (~line 676); PATTERNS section 4 (3/4 works, A12 and A19) | Common bpm 60-180; common keys; 4/4 unless tested |
| 7 | Flat dynamics, no arc in a long cue | CAT/R3_OUTPUTS D1A "flat wall after 8 s"; PATTERNS section 7.6 (negative-space words did not change LRA: 6.3 vs 6.5 LU) | Use [Breakdown] or [Silence] tags, and cut the silences in Ableton; words do not make space |
| 8 | LM rewrote the caption | inference.py ~L825-826; Tutorial warns LM generalises worse than DiT | Pin all four fields (no rewrite in code), or use_cot_caption off; verify with the JSON `prompt` field |
| 9 | Metas cut off by the 256-token limit | conditioning_text.py:131 (truncation=True, max_length=256; metas last) | Keep caption at 40-110 words; check the logged text_prompt for the metas line |
| 10 | Repetition in long outputs | Tutorial ~line 677; PATTERNS section 5 | Shorter takes per act, join at act cuts |
| 11 | Model sings a tag or hums a vocal | Tutorial stacked tags note; PATTERNS section 3.5 (0 of 200 templates instrumental; LM prior is vocal song) | Tag skeleton only; `instrumental` flag is not reachable via the skill |
| 12 | Culture words give a generic result | PATTERNS section 7.2 (A23 "Indian fusion" generic); 0 of 200 templates name sitar, tabla, etc. | Name the instrument, not the culture |
| 13 | Negations summon the thing | BGM/rules.md C8 (ours); RS/ACE_REEL3_PROMPTS_v4 used "no flute" (still to be measured) | Write the replacement |
| 14 | A/B results confounded by random seeds | RS/ACE_REEL3_RESULTS and CAT/R3_OUTPUTS record no fixed seed for the take A/B | Fixed seed for all A/B; n of at least 4 per arm |
| 15 | Requested duration vs output length | R3: 122 requested, 122.000 s returned; official "actual generation may vary slightly" (Tutorial metadata table) | Check with ffprobe; trim in Ableton |

---

## 8. Fill-in template and pre-flight checklist

### Template (fill the brackets)

Caption (40-110 words, prose, one paragraph):
```
[Function and mood sentence: what the cue is for and the feel, no tempo or key numbers.]
Built on [foundation rhythm and bass, with how each is played].
The lead is [one instrument, how it is played, its register; no vocals].
[Arc: opens with ..., brings in ..., strips back to ..., ends on ...].
Recorded in [room or space and era]; [one summary clause].
```

Lyrics field (tags only, one per 8-15 s of cue, one dash modifier each, NO text lines):
```
[Intro - ...]
[Build - ...]
[Breakdown - ...]
[Drop - ...]
[Climax - ...]
[Outro - fade out]
```

Fields (native mode is the preferred route for final; completion mode names in brackets):
```
bpm:            [N]  (picture grid; common 60-180)           --bpm [N]
key_scale:      "[K minor|major]"                          --key-scale "[K]"
time_signature: "4"  (completion: "4/4" as sent by skill)   --time-sig "4/4"
audio_duration: [whole seconds, >= cue length]              --duration [N]
model:          acestep-v15-turbo  (or sft as candidate)    --model [id]
inference_steps: 8 (turbo) / 50 (sft)                       --steps (native only)
shift:          3.0 (turbo; native default)                 (no CLI flag)
thinking:       true                                        --thinking
use_cot_caption: true (all four fields set)                 (config)
use_cot_language: false                                     (config)
use_format:     false                                       --no-format
seed:           [fixed integer]                             --seed [N]
batch_size:     2-4                                         --batch [N]
audio_format:   wav (verify)  | mp3 for preview only        (config) / audio_format
```

### Pre-flight checklist (tick all before any paid run)

- [ ] 1. Caption is 40-110 words, prose, one paragraph, under about 150 words in total.
- [ ] 2. No BPM, key or tempo numbers in the caption.
- [ ] 3. No negations ("no", "without") in the caption; each one replaced by a positive.
- [ ] 4. Instruments named with how they are played; no bare "strings" or "epic"; at most one of cinematic, epic, orchestral.
- [ ] 5. Every banned sound from the owner list is absent, also as a positive mention.
- [ ] 6. Lyrics field is tags only: zero text lines, one dash modifier per tag, one tag per 8-15 s.
- [ ] 7. Caption and tags agree (same instruments, same energy).
- [ ] 8. bpm, key, time signature and duration are ALL set (no caption rewrite in code).
- [ ] 9. bpm comes from the picture grid (act cuts within about 0.1 s of a bar line); bpm between 60 and 180.
- [ ] 10. Key is common; 4/4 unless an odd meter was tested on the host.
- [ ] 11. Duration is whole seconds, at least the cue length (trim later).
- [ ] 12. use_format false and sample_mode false.
- [ ] 13. Seed is fixed for A/B; batch 2-4 for picking; seeds recorded.
- [ ] 14. Output format confirmed on the host (wav or flac), or mp3 labelled "preview".
- [ ] 15. After each take: duration (ffprobe), LUFS and LRA (ffmpeg ebur128), tempo with two estimators (octave-aware), band balance, speech-to-text = zero words, owner listens.

---

## 9. Verify on our host (run only when the owner agrees to spend; do NOT run now)

Each line is a command for the skill folder. Commands that spend credits are marked.

1. Health and models (no credit):
   `cd "C:/Users/Satvik/.claude/skills/acestep" && ./scripts/acestep.sh health` (GET /health)
   `cd "C:/Users/Satvik/.claude/skills/acestep" && ./scripts/acestep.sh models` (GET /v1/models; lists the real model ids: turbo, sft, base, xl-*, shift variants)
2. Key status without printing it (no credit):
   `cd "C:/Users/Satvik/.claude/skills/acestep" && bash ./scripts/acestep.sh config --check-key`
   `cd "C:/Users/Satvik/.claude/skills/acestep" && ./scripts/acestep.sh config --list` (keys are masked)
3. Effective config (no credit; keys masked): the `config --list` output shows the real values of thinking, use_format, use_cot_caption, use_cot_language, api_mode, audio_format. Resolves the SKILL.md vs script-default conflict.
4. WAV output (CREDIT; restores config after): set `generation.audio_format` to wav with `config --set`, run one 20 s take, check with ffprobe, then set it back to mp3.
5. Caption-rewrite test (CREDIT): two takes with the same fixed seed, same caption, same four fields, with `use_cot_caption` true vs false (config). Compare the `prompt` field of each result JSON (actual caption used) with `metas.prompt` (the input), SKILL.md "JSON Result Structure". Expect equal prompt fields when all four are set (section 5).
6. Four-field effect (CREDIT): same seed, same caption, one take with all four fields, one with duration missing. Check whether the metas and the `prompt` field differ.
7. Caption length cut (CREDIT): fixed seed, bpm 137 set, captions of about 30, 120 and 250 words. Measure tempo (tools/analyze.py dsp + tempo2.py) and check whether the bpm holds.
8. Time signature form (CREDIT): one take with `--time-sig 4` versus `--time-sig 4/4`; compare the metas in the JSON.
9. Turbo vs SFT (CREDIT): same seed and caption; `--model acestep-v15-turbo` versus `--model acestep-v15-sft --steps 50 --guidance 6` (native mode only, because steps are not sent in completion mode).
10. Repaint window (CREDIT): `cd "C:/Users/Satvik/.claude/skills/acestep" && ./scripts/acestep.sh generate --src-audio <own_take.wav> --task-type repaint -c "<same caption>" -l "<same tags>" --repaint-start 30 --repaint-end 60 --duration <length>`. Check that only 30-60 s changed (compare the stems or energy curve). Then one run with chunk mask explicit (needs the native body; not a CLI flag).
11. Duration exactness (CREDIT, from the takes above): `ffprobe -v error -show_entries format=duration` on each output.
12. Completion vs native (CREDIT): same settings in both modes; compare metas, steps and format. Confirms whether the completion route applies steps and shift the way the native route does.
13. Instrumental flag (NOT reachable by the skill): `audio_config.instrumental` is only in the API. Test only with the owner's OK; it would need a direct call, which the skill rule forbids.

---

## 10. Corrections to earlier notes (recorded, not silently replaced)

- API.md:211 says shift is "only effective for base models, not turbo". The turbo code applies shift when infer_steps is sent (turbo model, about L1966-1985). INFERENCE.md:360 says set shift 3.0 on turbo. The code and INFERENCE.md agree; API.md is wrong on this point.
- CAT/PATTERNS.md section 1.5 and BGM/rules.md F6: the claim that CoT caption ON widens dynamics. This is weak: the R3 runs set all four fields (CAT/R3_OUTPUTS.md lists duration, 4/4, bpm and key), so the caption rewrite could not run (section 5), and no fixed seed is recorded. Treat F6 as unproven.
- BGM/rules.md (completion mode "has no instrumental flag"): true for our skill. The API does have `audio_config.instrumental` (openrouter_models.py:55; adapter L344-351). The skill just does not send it.
- RS/ACE_REEL3_PROMPTS_v4.md captions use "no vocals, no flute". This breaks our own rule C8 (no negations). Next prompts should use positive replacements.
- Defaults that conflict across sources (use the value the code uses, and check the config on the host):
  - thinking: false (Pydantic, adapter, API.md) vs true (Dataclass inference.py:203, Tutorial, skill config).
  - batch_size: 1 (adapter, skill) vs 2 (native job setup, API.md).
  - lm_cfg_scale: 2.5 (Pydantic) vs 2.0 (Dataclass, adapter, API.md).
  - shift: 3.0 (Pydantic, API.md) vs 1.0 (Dataclass, INFERENCE.md).
  - use_format: false (API, adapter) vs true (script fallback and script default block, acestep.sh:93).
  - use_cot_language: false (SKILL.md) vs true (acestep.sh:95).
  - api_mode: completion (SKILL.md) vs native (acestep.sh default block at ~L90).
- Time signature: "4" (official data, CoT formatter) vs "4/4" (skill, Doc examples in OpenRouter doc). Prefer "4" in native mode until measured.
- INFERENCE.md lists `instrumental` as a GenerationParams field, but the native request has no such field. The native route derives it from lyrics.
- RS/ACE_PROMPTING_GUIDE.md (2026-11-18) says the official docs have no music-prompting chapter. That is true for ACE Studio's docs. ACE-Step 1.5 does have one (REPO/docs/en/Tutorial.md). Superseded for ACE-Step.
- RS/ACE_MUSIC_API_NOTES.md (2026-11-18) says "no public generate endpoint". The R3 runs on 2026-11-18 used the endpoint (RS/ACE_REEL3_RESULTS.md). Superseded.

---

## 11. Gaps: not documented or not checked

- Hosted API schema for `api.acemusic.ai`: not documented in any fetched page (RS/ACE_FULL_RESEARCH A3). We assume the self-hosted API.md schema.
- Model list on the host (XL, sft, base, shift variants): unknown until `models` is run.
- WAV, FLAC or other formats on the host: unknown.
- Hosted support for cover, repaint, lego, extract, complete: unknown. Only text2music ran on the host (CAT/R3_OUTPUTS).
- Whether the completion route on the host applies the four-field rule the same way (code reading only).
- Whether `chunk_mask_mode` is effective in completion mode (not sent by the adapter).
- Auto duration sentinel value (job_generation_setup.py:173): not read.
- Phase 2 caption handling when all four are set: code reading only.
- Credit cost per call on the host, rate limit, and commercial terms of the API (the free plan says commercial use is included, on the web pricing page only: RS/ACE_FULL_RESEARCH A4).
- LM model on the host (0.6B, 1.7B or 4B): server default, not checked. Tutorial says 4B is "strong for composition and melody copying" (HF card).
- Official example captions were read as the research report and PATTERNS summarise them. The 200 example JSON files were not opened one by one.
- The 34 ACE demo captions in CAT/CATALOG.md were read through CAT/PATTERNS.md; CATALOG.md (155 KB) was only skimmed.
- ACE docs pages in docs_full/web/: read through the research summary (RS/ACE_FULL_RESEARCH), not re-opened one by one. ACE Studio pages are a separate product and are out of scope here.
- `SKILL/scripts/acestep.sh` lines 1-120 and the health, status and models functions were grepped, not read in full.
- `SKILL/scripts/config.json`: NOT opened (by rule). Effective owner values unknown until `config --list` is run.
- `RS/ace_call.py`: NOT opened (may hold a key).
- Whether the LM phase-2 cfg (lm_cfg_scale) changes sound quality on our host: not measured.
- Effect of stage notes in lyrics (`(instrumental break)`, `[Song ends abruptly]`): not documented.
- Repaint `chunk_mask_mode` effect: not measured.
- Whether `use_cot_language` changes instrumental output: not measured.
