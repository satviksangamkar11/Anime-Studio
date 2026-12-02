# Reel 3 START FRAME AUDIT, 2026-11-16 (read-only audit)

Sources: blender_kit/units_v2/*.json (22 units incl. 016C; 013A/013B superseded), gemini_return/fixed/A_h3_prompts_r3_v2_FIXED.json (21 units, no 016C), gemini_return/fixed/G_colab_run_manifest_FIXED.json, gemini_return/fixed/prompts, research/blender_h3/PILOT_RESULT_2026-11-15.md, reel3_pilot_clips/README_WHAT_TO_CHECK.md, METHODOLOGY_AND_STEPS.md, research/blender_h3/SPLIT_013_SPEC_2026-11-16.md, flow/reel3_lookplates/FROZEN/README_FROZEN.md.

Rule used: a unit needs a Flow START frame (look plate) when a Brahma is in frame (sheets alone gave 5 faces in pilot rows 1 and 11, so sheets do not fix the head count), or when a wide shot or a group count is involved with no pilot evidence. Single-figure units with pilot evidence, or no pilot yet but a single figure in a close shot, use the sheets alone.

Pilot key: usable = clip passed the pilot check; not = failed; not rendered = no pilot clip.

## Table

| unit | characters | set | pilot-rendered? | needs Flow start frame? | why | chain from previous unit? | sheet / ref pictures to attach |
|---|---|---|---|---|---|---|---|
| 001 | Kamadeva, Rati | E0_GARDEN | usable (row 10 sing8; row 12 pika6 = alt look) | no | two sheet-identified figures, no multi-head risk, pilot clean | no (first unit) | KAMADEVA_FROZEN_owner_sheet_2026-11-14.jpg, ENV_E0_GARDEN_9x16_2K, SHEET_RATI_BODY_native |
| 002 | Shiva | E1_KAILASH | not rendered | no | one face; 24 mm, head about 42 px: test, plate only if face or third eye fails | no (001 is another set) | SHEET_SHIVA_BODY_2K, ENV_E1_KAILASH_9x16_2K |
| 003 | Brahma, Shiva | E2_BRAHMALOKA | not rendered | YES | Brahma in frame, sheet-only head count not safe | no (002 another set) | Brahma plate (new), SHEET_BRAHMA_HEAD_EXPR_native, SHEET_SHIVA_FACE_PROPS_native, ENV_E2_BRAHMALOKA_9x16_2K; frozen 006A plate as identity ref |
| 004 | Brahma | E2_CLOSE_SEAT | not rendered | YES | Brahma head count; longest unit (192 render frames), head about 82 px | 003 to 004: same set and Brahma, camera differs (lens 85 to 35), so cut, no chain | Brahma plate (new), SHEET_BRAHMA_BODY_native, SHEET_BRAHMA_HEAD_EXPR_native, ENV_E2_BRAHMALOKA_CLOSE_SEAT |
| 005 | Brahma | E2_LOOK_UP | not rendered | YES | Brahma head count; large upward tilt (z 1.35 to 2.20) | 004 to 005: same set and Brahma, camera differs (lens 35 to 24), no chain | Brahma plate (new), SHEET_BRAHMA_BODY_native, ENV_E2_BRAHMALOKA_LOOKUP_9x16_2K |
| 006A | Brahma, Daksha, Marichi, sages | E2_BRAHMALOKA | NOT usable (rows 1 and 11: Brahma 5 faces) | YES: FROZEN plate exists, render test still needed | the failure case itself; plate frozen with 4 heads and 4 arms | 005 to 006A: same set and Brahma, camera differs, no chain | LOOK_PLATE_006A__FROZEN_2026-11-16.png (start), SHEET_BRAHMA_BODY_native, SHEET_DAKSHA_BODY_native, ENV_E2_BRAHMALOKA_9x16_2K |
| 006B | Daksha, Brahma, Marichi | E2_CLOSE_SEAT | not rendered | YES | Brahma in foreground OTS blob plus head count | 006A to 006B: same set, Brahma and Daksha continue, camera differs (lens 35 to 85), no chain | Brahma plate (new) with Daksha, SHEET_DAKSHA_FACE_PROPS_native, SHEET_BRAHMA_BODY_native, ENV_E2_BRAHMALOKA_CLOSE_SEAT |
| 007 | Daksha, Marichi, sages | E3_SAGE_GROVE | not rendered | YES (recommended) | no pilot; Marichi has no stand-in; sage group count is the same failure type as Brahma heads | no (006B is E2, set changes) | plate (new), SHEET_DAKSHA_BODY_native, SHEET_SAGES_GROUP_native, ENV_E3_GROVE_9x16_2K |
| 008A | Daksha | E4_OCEAN_DAWN | not rendered | no | one figure, sheet-only; 24 mm, head about 38 px: test | no (007 is E3) | SHEET_DAKSHA_BODY_native, ENV_E4_OCEAN_DAWN_9x16_2K |
| 008B | Daksha | E4_OCEAN_DAWN | not rendered | no | one figure, prompt-only time-lapse | 008A to 008B: same set and Daksha, camera differs (lens 24 to 85), no chain | SHEET_DAKSHA_FACE_PROPS_native, ENV_E4_OCEAN_DAWN_9x16_2K, ENV_E4_OCEAN_OF_MILK_NIGHT_9x16_2K |
| 009 | Brahma | E5_MANDARA | not rendered | YES | Brahma head count; wide 24 mm, head about 51 px | 008B to 009: different set, no. 009 to 010 is the next pair | Brahma plate (new), SHEET_BRAHMA_BODY_native, ENV_E5_MANDARA_MASTER_FLATTOP_9x16_2K |
| 010 | Brahma | E5_LOW_LEDGE | not rendered | YES | Brahma seated, head count | 009 to 010: same set and Brahma; end and start camera close but lens 24 vs 50, not exact, no chain | Brahma plate (new), SHEET_BRAHMA_BODY_native, ENV_E5_MANDARA_LOW_LEDGE_9x16_2K, ENV_E5_MANDARA_GOLDEN_9x16_2K |
| 011 | Brahma | E5_GOLDEN_LIGHT | not rendered (not in pilot table) | YES | speaking; three faces visible, head about 190 px, Brahma head count | 010 to 011: same set and Brahma, camera differs (lens 50 to 85), no chain | Brahma plate (new), SHEET_BRAHMA_HEAD_PROPS_native, SHEET_BRAHMA_HEAD_EXPR_native, ENV_E5_MANDARA_GOLDEN_9x16_2K |
| 012A | Yoganidra | E6_STAGE | not rendered | YES | 35 mm wide, head about 86 px, high risk; pilot wide shot (013) lost her white eyes and sword | no (011 is Brahma, other set) | Yoganidra plate (new) from YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_9x16_2K |
| 012B | Yoganidra | E6_STAGE_HOLD | not rendered | no | 50 mm, head about 142 px; master sheet and clean pilot Yoganidra | 012A to 012B: same set and character, camera differs (35 to 50), no chain | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_HOLD_9x16_2K |
| 013 | Brahma, Yoganidra | E6_STAGE_SIDE | rows 8-9 usable with re-seed (blocky patch on Brahma 3.7-4.5 s) | YES | two characters, Brahma in frame, wide-ish; 013 stays ONE scene (013A/013B superseded) | 012B to 013: same set and Yoganidra, Brahma enters, camera differs, no chain | plate (new) with both characters, SHEET_BRAHMA_BODY_native, YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_SIDE_9x16_2K |
| 014 | Yoganidra | E6_STAGE_CLOSE | usable (rows 5-7) | no | single face close-up, pilot clean | 013 to 014: same set, Yoganidra continues, camera differs, no chain | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_CLOSE_9x16_2K |
| 015A | Brahma | E6_STAGE_SIDE | not rendered | YES | Brahma four heads, speaking, head about 222 px | 014 to 015A: Yoganidra leaves, no | plate (new), SHEET_BRAHMA_HEAD_PROPS_native, ENV_E6_STAGE_SIDE_9x16_2K |
| 015B | Yoganidra | E6_STAGE_CLOSE | not rendered | no | single figure, 85 mm, listening | 015A to 015B: characters change, no. 015B to 016A is the next pair | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_CLOSE_9x16_2K |
| 016A | Yoganidra | E6_STAGE_HOLD | usable (row 2 no-audio best; rows 3-4 voice modes) | no | four arms, sword, lotus, lion all correct in pilot | 015B to 016A: same set and Yoganidra, camera differs, no chain | YOGANIDRA_MASTER_FROZEN_v2, ENV_E6_STAGE_HOLD_9x16_2K |
| 016C | Yoganidra (tiny Brahma in END frame only) | cosmic finale (START has stage light columns) | not rendered | YES: START and END FROZEN | owner frozen START (plain form) and END (cosmic form) | 016A to 016C: SAME CAMERA (016A end cam 0,-3.71,1.15 target 0,0,1.28 = 016C start). Only exact chain in the reel. Option: START = last frame of the rendered 016A, but that needs 016A first (two runs). Default: frozen START | FRAME_016C_START__FROZEN, FRAME_016C_END_OWNER_v2__FROZEN (END), no pillars in END |
| 016B | Shiva | E1_LOW_HOLD | not rendered | no | one face, 100 mm close-up; check third eye and crescent | 016C to 016B: different, no | SHEET_SHIVA_FACE_PROPS_native, ENV_E1_KAILASH_LOW_HOLD_9x16_2K |

Counts: 22 units. START frame YES = 13 (of which 2 frozen already: 006A, 016C; 11 new plates: 003, 004, 005, 006B, 007, 009, 010, 011, 012A, 013, 015A). NO = 9 (001, 002, 008A, 008B, 012B, 014, 015B, 016A, 016B).

## Chain pairs (same set, same continuing character, consecutive in reel order)

| pair | camera continuous? | verdict |
|---|---|---|
| 003 to 004 | no (lens 85 to 35) | cut, use plate |
| 004 to 005 | no (lens 35 to 24) | cut, use plate |
| 005 to 006A | no | cut, use plate |
| 006A to 006B | no (lens 35 to 85) | cut, use plate |
| 008A to 008B | no (lens 24 to 85) | cut, sheets only |
| 009 to 010 | near, not exact (lens 24 to 50) | cut, use plate |
| 010 to 011 | no (lens 50 to 85) | cut, use plate |
| 012A to 012B | no (lens 35 to 50) | cut, sheets only |
| 012B to 013 | no | cut, plate |
| 013 to 014 | no (lens 50 to 85) | cut, sheets only |
| 015B to 016A | no | cut, sheets only |
| 016A to 016C | YES, exact | last frame of 016A usable as START, or frozen START (already exists) |

Only 016A to 016C is a true continuation. Last-frame chaining elsewhere would not match the next unit's framing.

## ORDER OF WORK (fewest A100 runs)

1. Check the frozen 006A plate at natural size once more (4 heads, 4 arms), then use it as the Brahma identity reference for every Brahma unit.
2. Flow look plates for the 11 new START units (003, 004, 005, 006B, 007, 009, 010, 011, 012A, 013, 015A). Haiku LOW agents, 4 in parallel, own tabs. Each tile viewed at natural resolution before acceptance, LaMa watermark removal, 2K download. Save to look_plates/LOOK_PLATE_<id>__final.png (the path the manifest already names).
3. Fix the manifest and prompts before any run: add plate paths for the 11 units, add a row for 016C, add the sheet clause to the prompts that lack it (see PROBLEMS), and make a missing plate a hard error (today it is optional and fails silently).
4. Preflight on all 19 units still to render (file existence, one-line breaks, frame counts). Not re-rendered: 001, 014, 016A (pilot clips kept).
5. ONE A100 session with all 19 units in this order: 006A (plate test), 013, 016C, then the rest. Owner go needed first. If 006A still shows 5 faces after the first clip, stop the session and re-plan before spending the rest.
6. Second, small run only for units that fail the check.

## PROBLEMS

- G_colab_run_manifest_FIXED.json names look-plate paths for all 21 units; only the 006A plate exists on disk (flow/reel3_lookplates/FROZEN and final). 016C has no manifest row at all.
- 016C END frame shows a tiny kneeling Brahma (owner-approved), but unit 016C.json lists only Yoganidra as a character and no Brahma stand-in. The 016C prompt must name him or he may be dropped.
- Sheet clause missing in prompt files: 004, 005, 011, 012A, 012B, 014, 015B, 016A (and the matching _audio files). Handoff 12e says six (003 004 005 006B 007 011); files show 003, 006B, 007 have it and 012A, 012B, 014, 015B, 016A lack it.
- 015B.json has speaking false, but the FIXED prompt risk note says speaking true.
- 013A.json and 013B.json still exist (superseded by the one-scene decision): do not render them.
- Audio mode value "S" in the FIXED JSON is not defined in the spec files read here; assumed to mean AS (kept soundtrack) per the pilot result.
