# Reel 3 ("E3") completion plan v1 FROZEN (2026-11-15). Reviewed by Fable (1 call). Supersedes NEXT_STEPS_REEL3_COMPLETION_DRAFT and PLAN_v5 section 9/10 where they differ.
CONFIRMED by owner 2026-11-15: E3 = Reel 3 "The Promise of Yoganidra", 90.00 s, 21 units (v4.4.2 pack, unapproved), finals in the owner's languages.
Route: Blender = minimal reference video only (tiny kit, built); H3 Ref2VA (Singularity V2 sing8) = picture; identity = frozen sheets/crops (+ plates only where needed). Standing rules: log every step in PROJECT_LOG.md; ASK the owner before any Fable, Opus, ElevenLabs or Colab run (memory feedback_ask_before_paid_runs); loudness is settled (Reel 2 pipeline); all other work = my judgment, Haiku-medium agents code, I review.
Biggest risk (Fable): identity holding across separately generated clips. Four-faced Brahma is in 10 of 21 units and is not in the pilot design yet (P4 = 015A covers him).

## Strict order (do in this order; each step ends with a log line)
1. SEND the owner both contact sheets (blender_kit/contact_sheet.png, contact_sheet_variants.png) and ask approval of the staging with 012A L35, 013 L50, 016B L100 (016A stays L35). [M, no cost]
2. CLOSE KIT GAPS (free, local) [DONE 2026-11-15 except 2b: clips 016A 124f, 014 141f, 015A 107f verified by ffprobe; 013 lean/006A dais/lion body/prompt_note done; 013 bow reads weakly (depth lean), not a pilot unit; M still reads ref_kit.py]:
   a. Render full mp4 (24 fps, 768x1344) for 016A, 014, 015A; check with ffprobe (frames, size, fps).
   b. M reads ref_kit.py line by line (only tests/sheets were checked so far).
   c. Check 013 (BOW capsule leans away from the goddess? fix lean direction) and 006A (Brahma must be upper-left on a dais, higher than Daksha; fix base z).
   d. Measure Yoganidra's head and lion height on the frozen master (YOGANIDRA_MASTER_FROZEN_v2) and set GODDESS_LION from it (the lion is a thin slab now).
   e. Prompts: one block per unit, NO blank lines (a blank line broke Wan2GP before).
3. RUNNER PATCH + tests (Haiku medium): director allows ref video WITH an audio stream and audio modes K, KS, AS (A optional), per-shot fields; existing suite stays green. Three pilot prompts written; run script reviewed by Nemotron + Xing (free) before --go (blot R28).
4. ASK Colab go. PILOT, one G4 session, one clip first and look, save each clip at once, stop the session, check usage:
   P1 016A clay video only (wide identity, leakage, camera). Picture 1 = frozen master or sheet crop, Picture 2 = unit env plate (NO new Flow plates).
   P2 014 with the stand-in line muxed, mode KS (S modes condition on the actual audio: pipeline.py:1080).
   P3 014 same, mode K.
   P4 015A (Brahma, short, speaking) with the winner mode.
   Stand-in line = an existing Reel 2 HINDI line padded to clip length (no ElevenLabs run).
   Write PILOT_RESULT.md with seconds per clip. Judge: identity (4 arms/third eye/lion; Brahma 4 faces), proxy/grid leakage, camera asked vs got, mouth vs line, SFX survive, colour drift.
   If it goes wrong: capsules/grid leak -> outline pass, then mannequin; move not visible -> double it in the clay clip only; KS drops SFX -> one owner decision; KS and K fail -> AS with no ref video; last resort slide the line to H3's mouth. Call Fable again ONLY if identity fails for both characters.
5. OWNER DECISIONS, one at a time: (a) approve the v4.4.2 pack as script, with the real unit-001 line printed first (it is NOT in the repo files I can read; v3 packet line is 17 words in a 4 s window); (b) [hook: decided, keep original]; (c) which language the lips follow: recommended ONE picture for all languages, others dubbed (alternative: re-render the 5 speaking units per language); (d) Yoganidra voice (owner designs in ElevenLabs); (e) whether Opus writes the 21 prompts (owner rule 11-12) or free models + review; (f) music inputs (section Music).
6. FILL SHEET GAPS (Brahma back/side, Yoganidra face sheet) and make merged plates ONLY where the pilot shows a need; build per setup, close-ups as edits of the wide plate (each regenerated plate risks drift).
7. ASK Colab go. POC of 5 units: 011, 005, 006A, 012A, 001 (reconcile with the pack's poc_unit flags). Then build a CHARACTER BOARD (one frame per clip, grouped by character, next to the sheet) and judge consistency there. Fix before the rest.
8. ASK Colab go. Render the remaining units (2-3 takes each), pick takes, work the fix list (max 3 takes per unit, then change plate/prompt, not seed).
9. VOICES: owner decided 2026-11-15 ALL voices are NEW (Narrator, Brahma, Yoganidra x en/hi; MARATHI PARKED by owner 2026-11-15, finals = EN + HI): final picks Y-A, B-A, N-A in voice_research/VOICE_FINAL_PICKS_EN_HI_2026-11-15.md. Owner creates them in ElevenLabs Voice Design (ASK before any run by me) and sends the ids; then I test-read the real lines. ASK ElevenLabs go for line generation: lines per language (Narrator all units, Brahma 011/013/015A, Yoganidra 014/016A). Assembly (kept frames, 5 ms fades, model SFX kept unless the pilot decided otherwise), music, captions (Reel-1 spec, Baloo 2; include the v3 year labels "3,000 DIVINE YEARS" / "100 YEARS" if the pack keeps them), finals, owner watches, Drive copy, commit (no art/clips), memory, handoff.

## Hook line: OWNER DECIDED 2026-11-15: KEEP THE ORIGINAL hook; do NOT use Fable's options (kept below only as history).
Constraints: about 12 English words, still a recap, the turn lands on the 3.5 s chill wind, never say Kamadeva tried and failed.
1 "The god of love had his bride back. One heart stayed frozen." (Fable's pick)
2 "Love had reunited Kamadeva and Rati. One heart, it had never touched." (use if the names must be spoken)
3 "Kamadeva had his bride again. But who can move the unmoved?" (echoes the closing question)

## Music: four cues by scene, not per shot (Fable)
Cue 1 0-25.5 s the problem: one bed; Shiva's motif stated once. Cue 2 25.5-55.1 s the invocation: ONE slow build that plays through every cut (penance reads as one scene). Silence at 55.1 s, then Cue 3 56.0-86.5 s the goddess: the ONE elevation on the reveal, then a bed under dialogue. Cue 4 86.5-90 s: Shiva's motif returns unresolved.
Score only 4 transitions (5.0, 25.5, 55-56, 86.5 s); music ignores the other 16 cuts.
score-reel skill: relax "every cut is scored", "something new at every shot boundary", and the per-shot hook_type table (apply per scene); allow the tempo changes the pack has (5) instead of act-only. KEEP: voice first, one elevation, reverence, bible themes, one score for all languages, music only.
Before composing: read memory project_reel2_final_v3 and project_music_style_decisions (owner taste rules); the owner's NEW music reference sheet was not found on disk: ask the owner for its path and what "scene built-in" means (Ableton Scenes?). The sheet should give: the roles music plays, reference films with timestamps, where the peak sits.

## What is already DONE (2026-11-15)
Plan v5 + shot spec; kit built (gen_units.py, ref_kit.py, contact_sheet.py, 21 unit JSONs, 5 variants, 3 tests pass, kept sum 2160, 011 renders 124 keeps 108); runner facts verified (Wan2GP audio modes); memory + handoff + log updated. NOT done: nothing rendered, no Flow, no ElevenLabs, no Colab, no commit.
