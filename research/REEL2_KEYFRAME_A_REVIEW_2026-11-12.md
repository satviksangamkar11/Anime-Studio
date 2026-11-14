# Reel 2 Keyframe A review + rework (opus-keyframes-r2, 2026-11-12)

Owner order 2026-11-12: Opus reviews all 5 Keyframe A pictures at full size and fixes faulty ones in Flow (Nano Banana Pro, one reference chip = the best picture + exact change list; blot rule 25, CLAUDE.md KEYFRAMES). Spec: anime_studio/research/REEL2_KEYFRAME_A_PROMPTS_2026-11-12.md. Owner gives the final approval at full size; this file is NOT an approval.
Note: written in anime_studio_merge/research/ because the worktree path guard hook blocks writes to anime_studio/research/ from this session.

## Step 1: review of the first-pass kept tiles (768x1376, full size + crops)

| Shot | Verdict | Defects found | Planned fix |
|---|---|---|---|
| SHOT-001 | FIX (minor) | Brahma 4 arms + 3 faces OK (mala, book, pot, lotus; crop checked). Kamadeva lips slightly parted (rule: mouths closed). Petal floats in the air, prompt says it rests on the bow. | Edit: close lips, petal on bow. |
| SHOT-002 | FIX | Brahma raises TWO arms (fist on picture-left, open palm on picture-right); prompt: ONE right arm half raised in the cursing point, three lowered. Brahma faces camera rather than screen right (minor). | Edit: one pointing arm, three lowered. |
| SHOT-003 | FIX | Brahma shows only 2 arms (prompt: 4 arms all lowered, right palm empty). Camera eye level / slightly high; prompt wants a gentle low angle. | Edit: 4 lowered arms; low-angle camera. |
| SHOT-004 | FIX (minor) | 3 people OK; bow in Kamadeva's LEFT hand OK (he faces left, near hand = left); Rati fully draped, eyes lowered. Kamadeva lips slightly parted. Pink/red tint in the upper-left sky (off palette, saffron-adjacent). | Edit: close lips, sky to pale gold/grey, Rati lightest. |
| SHOT-005 | FIX | Snow peak visible on the horizon (prompt: still hidden in cloud). Central dais carries a golden lotus-bud shape while SHOT-001..004 show a high-backed throne on the round dais (set inconsistency). Bow in OUTER RIGHT hand, inner left holds Rati's right hand, Daksha small at left edge with palms joined: OK. | Edit: remove peak; throne like the other shots. |

All five: same cel shading, gold petal steps, Charcoal Iron pillars, same palette; no text, halo or modern objects.

## Step 2: rework (Nano Banana Pro, portrait 9:16, x2; Flow showed "0 credits" before every submit)

| Shot | Submits | What happened | Kept (new edit id) | Status |
|---|---|---|---|---|
| SHOT-001 | 1 (edit) | both tiles: lips closed, petal on bow, rest unchanged | 4bba6787-2e41-458e-a8d2-1b95ec5b3226 | reworked, fits prompt |
| SHOT-002 | 3 (edits) | #1 tile a: exactly 4 arms, one half raised pointing at Kamadeva, three lowered, stern, mouths closed; tile b lost an arm. #2 and #3 tried to move the pointing to Brahma's RIGHT arm (picture-left): results kept the left arm, lowered it, or gave 2 raised arms / 3 or 5 arms. Best = #1 a. | 00fd997d-2200-4e69-b7af-ba29e6cba943 | NEEDS_REVIEW: points with his upper LEFT arm (picture-right); prompt says "one right arm" |
| SHOT-003 | 4 (2 edits, 1 one-chip regenerate, 1 full-prompt 4-chip regenerate) | #1 tile a: exactly 4 arms all lowered, hands empty, faces/set kept; tile b eyes closed + palm out. Edits and the one-chip regenerate never changed the camera. #4 (job chips) gave a different set (lotus pedestal, no steps) or a high angle with 2 arms. Best = #1 a. | 115f7eb4-6514-4414-88bf-2ebbb6b933e4 | NEEDS_REVIEW: camera eye level, not the low angle in the prompt |
| SHOT-004 | 1 (edit) | tile a: lips closed, sky pale gold/grey, Rati's bronze sari kept; tile b recoloured Rati's sari pale gold (identity drift) | aa2b44b5-bc39-40a5-bfa4-f67327321012 | reworked, fits prompt |
| SHOT-005 | 1 (edit) | tile a: no peak, high-backed golden throne on the dais, palette kept; tile b turned the whole sky gold (palette drift) | 76415329-8312-4145-99a8-e67c2720bbc6 | reworked, fits prompt |

Flow naming (each verified after reload): old kept tiles 188a97f7, 6e2a5954, 7c38509f, 4202b71f, 15d06f8b are now OLD-SHOT-001..005__v01_A; the five tiles above are SHOT-001..005__v01_A; the picker shows exactly one tile per SHOT title. The 13 rework loser tiles keep Flow's auto titles (not renamed, nothing deleted).
Files: flow_outputs/anime_kalika_puran_bhag1/reel2/keyframes/SHOT-00N__v01_A.png = new (768x1376), SHOT-00N__v01_A_prev.png = old. Captured by fetching the displayed image (no Flow download menu).

## Open for the owner
1. SHOT-002: Brahma points with his upper LEFT arm (the near arm, toward Kamadeva). Accept, or ask for a fresh regenerate where the RIGHT arm points (the model would not swap it in 2 edits).
2. SHOT-003: camera is eye level, not low angle. Edits cannot move the camera; a fresh regenerate broke the set or the arms. Accept, or let the clip's slow tilt-up carry the low-angle feel.
3. Tip learned: on this pane the title "Done editing" button does not save a rename; clicking the button with aria-label "Done" (small check next to the title) does.
