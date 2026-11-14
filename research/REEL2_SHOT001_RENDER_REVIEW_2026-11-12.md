# Reel 2 SHOT-001 render package review (2026-11-12, agent opus-h3-r2)

Package: `director/colab_batches/reel2_shot001/` (run.py 7 KB, upload_00.py 490 KB, upload_wheel.py 80 KB, README_RUN.md, SHA256SUMS.txt). NOT RUN.
Review cap kept (RULE 8 / brief): 1 self-review + 1 Nemotron pass + 1 check after the fixes. Xing not used (OpenRouter key expired).

## 1. What was written by Opus (owner order 2026-11-12)

The 13 H3 authored fields of all five shots: `pack_reel2_v24/h3_fields_opus_r2.json` (text), fed through the repo tools with
`pack_reel2_v24/author_h3_opus_r2.py` (h3_author.author_shot with a fake caller returning the Opus JSON: the tool's parse, key check and
mini-pack convert + lint ran; h3_author.save_result wrote `h3_authored/SHOT-00N.json` with the tool hash). No model was called.
Frame windows use the LOCKED pixel frames 124/277/209/277/175 (timeline_lock_v1). CN-07/CN-08: the cut-in of SHOT-002..005 is the
blueprint copy of the previous cut-out. Cut tags follow Kamadeva, the one figure in all five shots.
Result: 0 messages on the authored fields for all five shots; `v4_to_h3 --lock` reads all five caches as fresh.

## 2. Self-review (Opus) - defects found and what was done

| # | Defect | Real? | Action |
|---|---|---|---|
| S1 | My first cadence clauses repeated the stage sentences in the compiled body | real (mine) | rewritten as rhythm-only clauses, caches re-saved |
| S2 | Soundscape: "First voice cracks on the cry; then Kamadeva's voice cracks on the plea." (shots.json audio_cue + blocking cue "voice crack" + SX sentence). Asks the video model for a vocal sound while both mouths must stay closed; breaks the RULE 32 noun-phrase rule | real (pack) | NOT fixed: shots.json and blocking/SHOT-001.json are timeline-lock inputs; editing them makes the lock stale. OPEN for the owner (README OPEN 2) |
| S3 | Camera sentence "The camera pushes in slowly, because press into the plea." (compiler joins blocking camera.motivation after "because") | real (tool/pack, low) | OPEN 3; harmless to the picture |
| S4 | Brief says "arm C sing8"; the repo builder (build_h3_batch, RULE 27/30(4)) renders pika6 FL2VA LoRA 6-step with image_prompt_type S; sing8 is a Ref2VA preset and has no start-only path in the builder | conflict | package uses the proven builder; OPEN 1 for the owner |
| S5 | Fail-closed `--go` needs `--qa-plan`, but director/qa_plan.py needs the clip and a clip review that exist only after the fetch | tool gap | README uses explicit `--no-qa` for the one-shot canary (recorded, RULE 59(7)) and lists the manual QA after the fetch |
| S6 | No audio part in the package (brief asked image + audio parts) | deliberate | route S = I2VA, pure Foley; an audio ref would route the shot to Ref2VA (h3/router.route_shot). Voice is laid in at assembly |
| S7 | Prompt says "Brahma's silhouette far behind"; in the picture Brahma is fully lit | pack text, low | kept (pack text) |

## 3. Tool / pack conflicts (cannot be met by editing the authored fields; tools not edited, per brief)

| Code | Message | Cause | Needed fix |
|---|---|---|---|
| converter | `h3_fields.location_id missing` x5 | shots.json reference_anchors.fixed_landmarks has a 4th landmark "petals scattered on the steps" that ENV-BRAHMA-SABHA continuity_landmarks lacks, so v4_to_h3._location finds 0 ENV cards; blocking location_id `LOC-brahma-sabha` is not read by the converter | pack: add the landmark to the bible card, or the converter reads blocking.location_id (mapped to ENV-BRAHMA-SABHA) |
| converter | `boundary frames missing (...-A.png, -B.png); FL2VA needs both` x5 | v4_to_h3._shot is not route-S aware | converter: no B needed when the route is S |
| converter | `L16 shot 1 needs a hook_type` on SHOT-002..005 | v4_to_h3._lint_sheets lints each sheet alone, so every sheet is "shot 1" | pass the reel order to blocking_lint |
| converter | `SX-02 cue 'silk rustle' ... missing from the soundscape` SHOT-002 | blocking cue at 1.0 s vs shots.json audio_cue "cloth rustle" | pack text |
| lint SC-01 | `extra top-level keys ['cast_lock']` x5 | the converter adds cast_lock (X-05); SHOT_KEYS lacks it | linter: allow cast_lock |
| lint SC-02 | `timing_and_lattice extra keys ['end_frame_position']` x5 | converter adds it with a lock; TIMING_KEYS lacks it | linter: allow it |
| lint KF-03 | `picture_1 is 1536x2752, base_resolution is 864x1536` x5 | 2K pictures vs the converter's default profile; the builder crops to 768x1344 anyway | profile/lint: accept same-aspect-class 2K or check after the crop |
| h3_author | `--dry-run` has no `--lock` | without the lock SHOT-004/005 derive 311/243 pixel frames (lock: 277/175) and other trims, so the dry run calls the lock-built caches stale | h3_author: take `--lock` like v4_to_h3 |

With routes = S, `lint_story` on the compiled prompts reports exactly 15 errors, all SC-01/SC-02/KF-03 above; 0 on the authored fields, 0 PR/MO/CM/TG/LEN codes.

## 4. Nemotron 3.5 Super VL advisory pass (14-key scheduler, 2 slices; raw: research/_review_reel2_shot001_nemotron_raw.json)

Slice 1 (prompt + blocking + shot row, 7.5 KB): 8 findings, each checked against the files.

| N# | Claim | Verdict |
|---|---|---|
| 1 | time ranges in the shot row action / directives | rejected: the row is input; the prompt has no range (stages use First/Then/...) |
| 2 | repeated camera text in the row | rejected: row quirk; the prompt has exactly one camera sentence (CM-05 clean) |
| 3 | "Brahma does not move" three times (stages 5-7) | real, low: converter hold filler (M-03), not an exact duplicate, it also reinforces the hold. Tool note, kept |
| 4 | "voice cracks" cue, creature action | real: same as S2, OPEN 2 |
| 5 | row hook_type "suspense" vs blocking "voice_call" | true but not used: blocking is the single source (RULE 57); the prompt does not carry it |
| 6 | time words "at 0.00 seconds" and "first second" | header: rejected (official S line, RULE 59(2), PROMPT_I2VA_RE requires it). "for the first second" in MY cadence clause: real (RULE 59(2) time points off) -> fixed: "a short still opening hold" |
| 7 | "deva_neon palette colours" vs the gold picture | rejected: bible style_lock prefix, RULE 13/19 fixed style |
| 8 | continuity note says Brahma "far centre" | rejected: the incoming note is not compiled into the prompt |

Slice 2 (run.py + decoded settings + manifest + commands, 10.4 KB, retried once at 6.5 KB): empty answer both times (the model spent its tokens
thinking). Covered by my own full read of run.py (RULE 32): settings decode to minimax_h3_fl2va_pruned + pika_h3_flex_fl2va_6step LoRA,
pika_renoise, 6 steps, cfg 1, flow_shift 12, 768x1344, 124 frames, image_prompt_type S, image_start only (no image_end), fixed seed; the prompt in
run.py is byte-identical to prompt_SHOT-001.txt, 4 lines, no blank line; HF 429 retry, 2700 s per-command kill, setup retry present.

## 5. Check after the fixes

Rebuilt author -> convert --lock -> compile -> build_h3_batch -> runner dry run: free checks pass (URLs, disk, parts <= 3 MiB, wheel sha,
settings sha vs manifest); embedded JPEG sha256 ec3ece9b unchanged; start PNG sha256 b5c60f11 = clean file; prompt 1522 chars, no blank line,
lint 0 on authored fields; SHA256SUMS.txt written last.

## 6. Owner decisions before --go

1. Profile pika6 (proven, built) or sing8 (no start-only builder path).
2. The "voice crack" sound cue in SHOT-001 (recommended: change to a non-vocal noun phrase, then rebuild the lock and this package).
3. Use `--no-qa` for the canary (QA by hand after the fetch) or wait for a qa_plan path that works before the clip exists.
