# Reel 3: exactly what goes into Blender (2026-11-15, rev 2). Part of PLAN v5. DRAFT for owner.
WHICH SCRIPT: the shot list is the v4.4.2 PACK (pack_reel3_v442: h3_prompts_r3_v1.json + build_reel3_blender_25d_bl5.py), 21 units. Neither it nor the older v3 owner packet (16 shots, has Shiva intercuts in 004 and 015 that the pack does not carry) is approved as final yet. All camera numbers below are the pack's own (cam_start/cam_end, target_start/target_end, lens_mm, trim_frames). They are STARTING VALUES: the pack wrote them for flat cut-out planes (registry scale_h, 1.5-2.6 m, subject at the origin, camera sensor 36 mm, look-at at y=0 except 006A and 013 at y 0.5/0.2) and its own 016A test found the hero too small and had to re-frame it. So we reuse the authored angles and moves, but frame 1 of every unit is confirmed on the contact sheet (gate A) before it is trusted. Where this table says "placement" it is read from the pack prompt text and must be confirmed by overlay on the plate (gate A).

## 1. Blender holds ONLY these 5 things
1. A grey floor with a grid (so the camera move reads). No set, no sky, no props, no lights, no textures.
2. 1-2 plain colour-coded stand-ins (no faces, arms, costume): WHERE each person is, how big, standing / seated / bowing.
3. A camera on keyframes = the pack's cam_start -> cam_end, look-at target_start -> target_end, lens_mm, in metres (subject at the origin, camera about 3-4.3 m away, looking along +Y).
4. Timing: render length 107/124/141 frames at 24 fps, 768x1344; keyed over the KEPT frames (trim_frames), not over the render length; eased; hold where the pack says (011 lock at 84, 016B lock at 48).
5. Voice line muxed as the audio of the same mp4 (only if the pilot shows mode K works), for the 5 speaking units only.
NOT in Blender: identity, face, costume, 4 arms, third eye, lion detail, environment, mouth, light, colour grade, style, background characters (Marichi, sages, Shiva memory), time-lapse, season change, frost. All of that = sheets + look plate + prompt + H3.

## 2. Fixed library (made once)
Stand-ins: STAND (capsule + sphere head), SEATED (short wide capsule), BOW (capsule tilted 30 degrees), GODDESS_LION (tall capsule on a long low box), OTS_BLOB (one big capsule, back to camera, for 006B). Colours, same in every unit and named in every prompt: Brahma orange, Yoganidra magenta, Shiva cyan, Daksha yellow, Kamadeva blue, Rati pink. Mannequin variant = later A/B test.
Camera: ONE generic keyframed camera driven by the numbers in the table (no separate presets needed: push, tilt, truck, pedestal are all just different start/end/target values). Optional later: the 0.7x scale (see section 5).
Layout: ONE fixed mark set per LOCATION (7 locations: E0 garden, E1 Kailash, E2 Brahmaloka incl. close seat + look-up, E3 grove, E4 ocean, E5 Mandara incl. ledge + golden light, E6 stage incl. hold/side/close). Same marks => same eyelines, same screen direction and scale between cuts in a location. E6 holds 012A-016A. Marks are defined once per location in one small JSON (e.g. E6: Yoganidra at the origin facing the camera; Brahma at the right-front mark for 013/015A).

## 3. Per-unit content (generated from the pack; stand-in column and notes are mine, from the prompt text)
| unit | location | render / kept frames | stand-ins in Blender (placement from prompt) | shot size / angle | lens | camera numbers from the pack (metres) | speaks | notes |
|---|---|---|---|---|---|---|---|---|
| 001 | E0_GARDEN | 124 / 120 | Kamadeva blue STAND right; Rati pink STAND left; hands touch at centre | medium 2-shot, eye level | 50.0 mm | cam [0.0, -4.0, 1.15] -> [0.0, -3.8, 1.17]; target [0.0, 0.0, 1.1] -> [0.0, 0.0, 1.12]; push 0.20 m of 4.00 (5%); dz +0.02; look-at z 1.1->1.12 | no | recap |
| 002 | E1_KAILASH | 107 / 96 | Shiva cyan SEATED centre | wide, high angle (cam above target) | 24.0 mm | cam [0.0, -4.2, 1.65] -> [0.0, -3.99, 1.55]; target [0.0, 0.0, 0.9] -> [0.0, 0.0, 0.9]; push 0.21 m of 4.20 (5%); dz -0.10 | no | hard cut from E0; still |
| 003 | E2_BRAHMALOKA | 141 / 132 | Brahma orange STAND lower-left foreground | close-up, slightly down; Shiva memory = plate/prompt only | 85.0 mm | cam [-0.18, -3.6, 1.35] -> [-0.18, -3.42, 1.35]; target [-0.1, 0.0, 1.3] -> [-0.1, 0.0, 1.3]; push 0.18 m of 3.60 (5%) | no | target x -0.1 |
| 004 | E2_CLOSE_SEAT | 141 / 132 | Brahma orange STAND centre | medium-close, high angle | 35.0 mm | cam [0.0, -3.8, 1.75] -> [0.0, -3.61, 1.65]; target [0.0, 0.0, 1.15] -> [0.0, 0.0, 1.15]; push 0.19 m of 3.80 (5%); dz -0.10 | no | frost/arrow = prompt |
| 005 | E2_LOOK_UP | 141 / 132 | Brahma orange STAND seen from behind, faces up | wide, LOW angle; tilt up to the sky | 24.0 mm | cam [0.0, -4.0, 0.85] -> [0.0, -3.85, 0.95]; target [0.0, 0.0, 1.35] -> [0.0, 0.0, 2.2]; push 0.15 m of 4.00 (4%); dz +0.10; look-at z 1.35->2.2 | no | look-at z 1.35 -> 2.2 |
| 006A | E2_BRAHMALOKA | 107 / 72 | Brahma orange SEATED upper-left on a low block (dais); Daksha yellow STAND lower-right | wide-medium; slow truck | 35.0 mm | cam [-0.12, -4.1, 1.2] -> [0.04, -4.1, 1.2]; target [-0.05, 0.5, 1.15] -> [0.05, 0.5, 1.15]; dx +0.16; look-at xy (-0.05,0.5)->(0.05,0.5) | no | Marichi + 3 rishis NOT in Blender (plate/prompt) |
| 006B | E2_CLOSE_SEAT | 107 / 96 | Brahma orange big blob back-to-camera left foreground (OTS); Daksha yellow STAND centre-right | OTS medium close-up | 85.0 mm | cam [0.08, -3.5, 1.3] -> [0.08, -3.32, 1.3]; target [0.05, 0.0, 1.28] -> [0.05, 0.0, 1.28]; push 0.18 m of 3.50 (5%) | no | Marichi NOT in Blender |
| 007 | E3_SAGE_GROVE | 107 / 84 | Daksha yellow STAND centre foreground | low-angle medium (camera below eye line) | 50.0 mm | cam [0.0, -3.9, 1.0] -> [0.0, -3.7, 1.05]; target [0.0, 0.0, 1.2] -> [0.0, 0.0, 1.2]; push 0.20 m of 3.90 (5%); dz +0.05 | no | head bow = prompt action; sages NOT in Blender |
| 008A | E4_OCEAN_DAWN | 107 / 78 | Daksha yellow SEATED | wide, camera low | 24.0 mm | cam [0.15, -4.2, 1.4] -> [0.15, -3.99, 1.35]; target [0.1, 0.0, 0.85] -> [0.1, 0.0, 0.85]; push 0.21 m of 4.20 (5%); dz -0.05 | no | shore/waves = plate |
| 008B | E4_OCEAN_DAWN | 107 / 78 | Daksha yellow SEATED | close-up | 85.0 mm | cam [0.0, -3.4, 1.05] -> [0.0, -3.26, 1.05]; target [0.0, 0.0, 1.0] -> [0.0, 0.0, 1.0]; push 0.14 m of 3.40 (4%) | no | dawn/dusk/night = prompt + 3 plates |
| 009 | E5_MANDARA | 107 / 84 | Brahma orange STAND small, lower third | wide, pedestal up | 24.0 mm | cam [0.0, -4.2, 0.9] -> [0.0, -4.05, 1.05]; target [0.0, 0.0, 1.35] -> [0.0, 0.0, 1.45]; push 0.15 m of 4.20 (4%); dz +0.15; look-at z 1.35->1.45 | no | Mandara = plate |
| 010 | E5_LOW_LEDGE | 141 / 132 | Brahma orange SEATED | medium | 50.0 mm | cam [0.0, -3.9, 1.1] -> [0.0, -3.66, 1.12]; target [0.0, 0.0, 1.05] -> [0.0, 0.0, 1.08]; push 0.24 m of 3.90 (6%); dz +0.02; look-at z 1.05->1.08 | no | seasons = prompt/plates |
| 011 | E5_GOLDEN_LIGHT | 107 / 86 | Brahma orange SEATED | close-up; push to local frame 84 then LOCK | 85.0 mm | cam [0.0, -3.3, 1.25] -> [0.0, -3.17, 1.25]; target [0.0, 0.0, 1.2] -> [0.0, 0.0, 1.2]; push 0.13 m of 3.30 (4%) | YES | speaks |
| 012A | E6_STAGE | 107 / 96 | Yoganidra magenta GODDESS_LION full figure | wide, LOW camera, keep whole figure | 24.0 mm | cam [0.0, -4.3, 0.85] -> [0.0, -4.08, 0.95]; target [0.0, 0.0, 1.25] -> [0.0, 0.0, 1.3]; push 0.22 m of 4.30 (5%); dz +0.10; look-at z 1.25->1.3 | no | no hand crop |
| 012B | E6_STAGE_HOLD | 107 / 96 | Yoganidra magenta GODDESS_LION full figure | medium, eye level | 50.0 mm | cam [0.0, -3.7, 1.25] -> [0.0, -3.55, 1.25]; target [0.0, 0.0, 1.3] -> [0.0, 0.0, 1.3]; push 0.15 m of 3.70 (4%) | no | no tilt, no crop |
| 013 | E6_STAGE_SIDE | 141 / 132 | Yoganidra magenta GODDESS_LION upper-left background plane; Brahma orange BOW lower-right foreground | elevated two-plane medium-wide | 35.0 mm | cam [0.1, -4.0, 1.55] -> [0.15, -3.8, 1.48]; target [0.05, 0.5, 1.15] -> [0.15, 0.2, 1.1]; push 0.20 m of 4.00 (5%); dx +0.05; dz -0.07; look-at z 1.15->1.1; look-at xy (0.05,0.5)->(0.15,0.2) | YES | look-at drifts toward Brahma; bow = 1 rotation key or prompt |
| 014 | E6_STAGE_CLOSE | 141 / 132 | Yoganidra magenta GODDESS_LION, upper body | close-up | 85.0 mm | cam [0.04, -3.25, 1.48] -> [0.04, -3.09, 1.48]; target [0.0, 0.0, 1.55] -> [0.0, 0.0, 1.55]; push 0.16 m of 3.25 (5%) | YES | speaks |
| 015A | E6_STAGE_SIDE | 107 / 84 | Brahma orange BOW | close-up | 85.0 mm | cam [-0.06, -3.35, 1.45] -> [-0.06, -3.21, 1.45]; target [0.0, 0.0, 1.3] -> [0.0, 0.0, 1.3]; push 0.14 m of 3.35 (4%) | YES | speaks |
| 015B | E6_STAGE_CLOSE | 107 / 72 | Yoganidra magenta head/shoulders, looks down-left | close-up | 85.0 mm | cam [0.06, -3.05, 1.52] -> [0.06, -2.93, 1.52]; target [0.02, 0.0, 1.58] -> [0.02, 0.0, 1.58]; push 0.12 m of 3.05 (4%) | no | listener |
| 016A | E6_STAGE_HOLD | 124 / 120 | Yoganidra magenta GODDESS_LION | medium-wide, slightly low | 35.0 mm | cam [0.0, -3.95, 1.1] -> [0.0, -3.71, 1.15]; target [0.0, 0.0, 1.25] -> [0.0, 0.0, 1.28]; push 0.24 m of 3.95 (6%); dz +0.05; look-at z 1.25->1.28 | YES | speaks; PILOT |
| 016B | E1_LOW_HOLD | 107 / 84 | Shiva cyan SEATED | tight (135 mm); push 48 f then static | 135.0 mm | cam [0.0, -2.85, 1.38] -> [0.0, -2.76, 1.38]; target [0.0, 0.0, 1.38] -> [0.0, 0.0, 1.38]; push 0.09 m of 2.85 (3%) | no | last image |
Counts: 17 units have 1 stand-in, 4 units have 2 (001, 006A, 006B, 013), none has 3+. Moves in the pack are small: pushes 3-6% of the distance (0.1-0.25 m), 006A truck only 0.16 m (about 2 degrees), 009 pedestal 0.15 m, 005 tilt = look-at z 1.35 -> 2.2.
Pack inconsistency, settled by arithmetic: kept frames sum to 2138, 22 short of the 2160-frame score, and all 22 are in unit 011 (slot 4.5 s = 108 f, pack trim 86, gen_frames 107). With the eye swap dropped, 011 keeps 108 and renders 124.

## 3b. Framing check, computed (no render needed). Vertical frame height = 36 mm x camera distance / lens (portrait 768x1344, sensor 36 mm on the long side); subject = the first character plane's scale_h from registry_real.json (016A uses the pack's own 2.6 override). Head height is a rough 12% of the figure plane (seated planes: head is larger, so these are floors). Pass mark for a speaking/dialogue face: head >= 150 px.
| unit | subject | figure height m | lens | distance m | frame H x W (m) | figure / frame height | head px (est.) |
|---|---|---|---|---|---|---|---|
| 001 | KAMADEVA_FRONT | 1.95 | 50 | 4.00 | 2.88 x 1.65 | 68% | 109 |
| 002 | SHIVA_SEATED | 1.65 | 24 | 4.20 | 6.30 x 3.60 | 26% | 42 |
| 003 | BRAHMA_3Q_FRONT | 2.0 | 85 | 3.60 | 1.52 x 0.87 | 131% | 212 |
| 004 | BRAHMA_FRONT | 2.0 | 35 | 3.80 | 3.91 x 2.23 | 51% | 83 |
| 005 | BRAHMA_3Q_BACK | 2.0 | 24 | 4.00 | 6.00 x 3.43 | 33% | 54 |
| 006A | BRAHMA_SEATED | 1.65 | 35 | 4.10 | 4.22 x 2.41 | 39% | 63 |
| 006B | DAKSHA_FRONT | 1.95 | 85 | 3.50 | 1.48 x 0.85 | 132% | 212 |
| 007 | DAKSHA_FRONT | 1.95 | 50 | 3.90 | 2.81 x 1.60 | 69% | 112 |
| 008A | DAKSHA_SEATED | 1.5 | 24 | 4.20 | 6.30 x 3.60 | 24% | 38 |
| 008B | DAKSHA_SEATED | 1.5 | 85 | 3.40 | 1.44 x 0.82 | 104% | 168 |
| 009 | BRAHMA_3Q_FRONT | 2.0 | 24 | 4.20 | 6.30 x 3.60 | 32% | 51 |
| 010 | BRAHMA_SEATED | 1.65 | 50 | 3.90 | 2.81 x 1.60 | 59% | 95 |
| 011 | BRAHMA_SEATED | 1.65 | 85 | 3.30 | 1.40 x 0.80 | 118% | 190 |
| 012A | YOGANIDRA_LION_FULL | 2.35 | 24 | 4.30 | 6.45 x 3.69 | 36% | 59 |
| 012B | YOGANIDRA_LION_FULL | 2.35 | 50 | 3.70 | 2.66 x 1.52 | 88% | 142 |
| 013 | BRAHMA_BOWING | 1.95 | 35 | 4.00 | 4.11 x 2.35 | 47% | 76 |
| 014 | YOGANIDRA_LION_FULL | 2.35 | 85 | 3.25 | 1.38 x 0.79 | 171% | 275 |
| 015A | BRAHMA_BOWING | 1.95 | 85 | 3.35 | 1.42 x 0.81 | 137% | 222 |
| 015B | YOGANIDRA_LION_FULL | 2.35 | 85 | 3.05 | 1.29 x 0.74 | 182% | 293 |
| 016A | YOGANIDRA_LION_FULL | 2.6 | 35 | 3.95 | 4.06 x 2.32 | 64% | 103 |
| 016B | SHIVA_SEATED | 1.65 | 135 | 2.85 | 0.76 x 0.43 | 217% | 350 |
Reading: close-ups (003, 006B, 008B, 011, 014, 015A, 015B, 016B) are fine (head 170-350 px). Mid shots 001, 007, 010, 012B are 95-140 px (borderline). Wide units are small in frame and below the 150 px rule: 002 (26%), 005 (33%), 008A (24%), 009 (32%), 012A (36%, head about 59 px), also 004, 006A, 013 (47-51%, 63-83 px), 016A (64%, about 103 px, the PILOT unit). For speaking units 013 and 016A the face is small: the pilot must show H3 still reads Yoganidra's face at that size; if not, the pack's lens/distance change (e.g. 012A 24 mm -> 35 mm, 016A 35 -> 50 mm). Those are owner decisions about the pack's shot design, not Blender work.

## 4. Subject actions (static stand-in vs prompted action)
ALL stand-ins are STATIC in every Reel 3 unit (no rotation keys). The bows (007, 013, 015A) are written in the prompt; BOW is only a tilted pose. Rule: the prompt's reference sentence says "Video 1 defines camera, layout and staging; the characters' own small movements (breathing, bow, hair, cloth) are described in the text and are NOT copied from the placeholders" and "coloured capsules, boxes and grid lines must never appear". (One wording for all units; replaces the earlier "keep geometry unchanged" line for stand-ins.)

## 5. Camera amplitude
The pack's moves are already tiny. H3 overshoots a lot (median 1.4x, up to 3x) but a 3-5% push may also be too weak to read in a grey video. Pilot logs asked vs got; if too weak we scale the pack's moves UP for the reference clip, if overshoot is large we scale down. The 0.7x rule is not applied blindly.

## 6. Gates before any Colab (free, local)
A. CONTACT SHEET, order fixed: Blender frame 1 comes FIRST and the look plate (merged character + environment image, Flow) is composed FROM it (the Mickmumpitz way), so they match by construction. Render frame 1 and the last kept frame of all 21 units (Workbench, seconds each) into one sheet; owner approves layout, scale and camera. For the pilot unit 016A, additionally overlay the capsule frame on the cutout previs already rendered (016A reference video) to check the framing. No look plates exist yet, and env plates have no characters, so no other overlay is possible now.
B. The Blender script asserts, per unit: render frames in 107+17k, kept frames <= render frames, size 768x1344, stand-in head height in pixels (flag < 150 px: wide units 009, 012A, 005, 002, 008A are identity risks), camera numbers equal the pack.
C. Pack/Blender frame numbers agree (011 fixed).

## 7. Why this protects consistency
Nothing about a character lives in Blender. Same colours, same marks per location, same shapes, same prompt wording, same model/settings in every unit; the 21 camera paths are the pack's own numbers, not re-invented.

## 8. Pilot questions (not decided now)
Do capsules leak? Does the tilt (005) read with no sky? Does the 0.16 m truck (006A) read at all (Mae: truck failed)? Do the tiny pushes read? Does a lion box confuse the 4-arm silhouette (GODDESS_LION vs a plain tall capsule)? Mannequin vs capsule.
