# Prompting method today, and what changes for realistic 3D (2026-11-13)

Read-only research. No Flow, Colab, H3 or paid calls. Sources are cited by path (anime_studio = `D:\aai work\anime_studio\`, merge = `D:\aai work\anime_studio_merge\`).
Owner goal: move the channel from flat-colour anime to realistic / hyper-realistic 3D "over the top" animation of Indian mythological stories.

Naming note: the current anime look is two-tone cel shading with hard shadow planes (bible `style_lock`, see REEL2 keyframe doc). "Flat colour" is the GranthStudio film rule (`granthstudio-film-format`), not the anime_studio rule. Confirm which one the owner means to replace (Q1).

## (a) Video prompt format (H3, Ref2VA, six sections)

Sources: `anime_studio\research\H3_GUIDE_HF_RULES_2026-11-12.md` (rules R#), `H3_V4_CONTRACT_2026-11-07.md`, `H3_PROMPT_AUDIT_2026-11-12.md`.

Template (order is fixed, all English):
```
subject_definitions:
<Subject N> is <who/what>, from <Picture N> (<role: character sheet / set plate>), preserving <traits>.
<Video 1> supplies only camera movement, cut timing and rhythm (attribute_transfer).
summary: [reference generation] <one paragraph, the shots in brief>
retention_analysis:
<Subject N> (appears in [Shot a], [Shot b]): fully_preserved | partially_preserved - <kept traits>; <new traits>.
detailed_description: <1-2 style sentences: medium, palette> [Shot 1] <composition, subject, place, light, action, camera words>.
  [Shot 2] At 00:02.500, the camera cuts to <new subject/space/state/viewpoint>. ... Only <Subjects> appear; no extra figures.
overall_soundscape: 1-4 sentences, physical sounds only, no dialogue, no music.
non_diegetic_music: N/A
```
Rules that bind it: Shot 1 untimed; cut times mm:ss.mmm, strictly increasing, inside duration; cut only for new information (else use camera motion); allowed cut phrase "the camera cuts to"; camera words are natural English with optional "small/large amplitude", "slow/fast speed" (R3, R8-R10). detailed_description 350-500 words (R27). Labels never change meaning (R29). Frames: length snaps to 17n+5, 24 fps (`H3_GUIDE_COMFY_2026-11-12.md`). Lattice and per-second directives come from `h3/shot_table_spec.py` (V4 contract).

Example (trimmed from `merge\stories\kalika_puran_bhag1\pack_reel2_new_shots\prompt_CLOSING_v8_2shot.txt`, 8 lines of 15 max):
```
subject_definitions:
<Subject 1> is Shiva, a blue-grey-skinned ascetic, from <Picture 1>, preserving his crescent moon and tiger-skin wrap.
summary: [reference generation] Show <Subject 1> sitting alone before <Subject 2>, ending on a slow pull out.
retention_analysis:
<Subject 1> (appears in [Shot 1] and [Shot 2]): fully_preserved - identity, crescent moon, tiger-skin wrap retained; the seated pose is new.
detailed_description: A hand-drawn 2D cel-shaded Indian classical anime ... The palette is pale blue, snow white and gold. [Shot 1] Close-up on <Subject 1>'s calm face ... the camera is a Static Shot. [Shot 2] At 00:02.500, the camera cuts to a wide view ... The camera pulls out and rises at slow speed ...
overall_soundscape: A high thin wind over snow and a long stretch of near silence.
non_diegetic_music: N/A
```

Route and limits (`H3_REFVIDEO_SETTINGS_2026-11-12.md`, `H3_GUIDE_COMFY_2026-11-12.md`): up to 9 images, 3 videos, 3 standalone audio. Reference video 2-15 s, one video, no audio stream, first 15 s used. Picture N only for frame anchors; character and style images go inside Subject definitions. Pure-Foley mode: no speech, no `(S1)`, no `<d>` tags, narrator mouth closed (V4 contract, lint codes SL-01..03, MO-01).

## (b) Keyframe / picture prompt format (Flow, Nano Banana)

Sources: `anime_studio\research\REEL2_KEYFRAME_A_PROMPTS_2026-11-12.md`, `anime_studio\research\IMAGE_SYSTEM_AUDIT_2026-11-06.md`, `merge\flow\IMAGE_SYSTEM_FULL.md`, `anime_studio\blot.md` RULE 25, 52, 59.

Template, typed in full per job, in this order:
```
PREFIX: <style_lock.prefix from the story bible> (today: "2D hand-drawn cel-shaded anime, ..., deva_neon palette colours")
Exactly N people: <Name> (attached CHAR-X): <look, costume, props>; exactly as in the attached character sheet; ...
SET: <setting from the ENV card>. <shot size, lens, angle>: <screen left/centre/right and depth for each person>; <expression, mouth closed>.
Show only these people and no others. Light: <key from upper right>; <rim or glow only on non-face areas>. Faces stay in the upper two thirds.
TAIL: Portrait 9:16 frame, full-frame, no border. Mouths closed. No text, no letters, no logo, no modern objects, no halo.
```
Chips per job, in order: character sheets, then ENV plate, then ONE style chip (STYLE_CHIP_SHEET). At most 2 chips in a first batch. Attach only exact names; screenshot the chip list before submit.

Start/end rule: route S = one start picture A per shot (RULE 59, 52). B is an edit of the kept A with a short change list, never a fresh long prompt (RULE 25). A shows state at t=0 only; the video does the motion. Reworks use Nano Banana Pro; first pass Nano Banana 2.1 x2 (RULE 25, IMAGE_SYSTEM_FULL section 1).

Character sheets and plates: sheets 16:9 on a plain backdrop, accepted in order before any keyframe (IMAGE_SYSTEM_FULL section 3, step 2; V4 contract CHAR and ENV entries carry sheet or card prompts). Sheet and card downloads at 2K (`granthstudio-save-2k`).

Review: NVIDIA reviewer advisory only; Haiku review Q1-Q6; coordinator looks at the full-size picture before accepting (RULE 25; IMAGE_SYSTEM_FULL section 4).

## (c) STYLE-SPECIFIC rules (flat or cel anime) that change for realistic 3D

- Style prefix and opening sentence: "2D hand-drawn cel-shaded anime ... hard cel shadow planes ... painted multi-plane depth" is in every video and keyframe prompt (REEL2 keyframe doc; `prompt_OPENING.txt`, `prompt_CLOSING.txt`). Replace with the 3D or live-action style words the H3 guide lists ("3D CG", "live-action").
- Palette sentences ("The palette is gold, black and deep blue", "pale blue, snow white and gold") and the `deva_neon` / `karna_surya` pack names (blot RULE 13, 19). Needs a new style pack, and STYLE-01/02 swatch checks must pass against it.
- Shading words: "hard cel shadow planes", "flat cel shading" on faces, "no airbrushed gradients" (bible `style_lock.shading`, `forbidden_looks`). These are the anime look itself; they must go, and the opposite (soft shading, subsurface skin) needs its own words.
- Light names from the bible: "Surya White", "Kavach Glow", "Molten Gold" (REEL2 keyframe doc). They are colour tokens for a painted look; in realistic 3D they need physical light words (key, fill, rim, bounce).
- Colour gates: G1 palette_check (Lab mean vs measured plates, dE2000) is designed for flat palettes (`COLOUR_ATTENTION_RETENTION_AUDIT_2026-11-07.md` section 4.4). Plates must be re-measured after the new look.
- Colour meaning (audit section 4.6: white = mourning, saffron/gold = sacred, red = auspicious) is story logic, not style. It stays; only the hex values change.
- Outline / line-weight language: "organic hand-drawn line weight", "frame-by-frame cel redraw feel" (REEL2 keyframe doc). Delete for 3D.
- Anime-only stylisation: "cross-shaped anime anger mark" on the forehead, "sweat drops" (prompt_OPENING.txt, Shot 1 and 3). Anime visual shorthand; realistic 3D needs a physical equivalent or drop.

## (d) MODEL-specific rules that stay regardless of style

- H3 six-section order, `<Subject>/<Picture>/<Video>` roles, retention labels, cut phrases, mm:ss.mmm cut times, camera vocabulary, 350-500 word target (R1-R38).
- No negative-prompt field: ban lists do not work. State what should appear instead (H3_GUIDE_COMFY, "Mistakes to avoid"). The current packs use "no extra figures", which is weak; keep it positive.
- Pure-Foley audio: no speech, no `<d>` tags, mouth-closed lock in every shot (V4 contract MO-01). Realistic 3D does not remove the need.
- Reference limits and video rules (9 images, 3 videos, 2-15 s video, first 15 s used).
- Face and glow lesson: owner rule (per `H3_PROMPT_AUDIT_2026-11-12.md` header) is that light and glow words are banned only for faces, eyes and hands. The audit found "eyes-only" close-ups that conflict with "behind his head" framing (prompt_OPENING.txt Shot 1). Keep this rule and the "one framing per instruction" check.
- Sheets before shots: Ref2VA needs the identity sheet and the set plate first (IMAGE_SYSTEM_FULL section 3; blot RULE 52 order).
- Route rules: S / SE / REF / POST and the timeline lock before keyframes (blot RULE 52). Not style-dependent.
- Story rules: Rati fully draped, no body close-up (bible `style_lock.restraint`). Set by story, not style.
- Reel 1 is closed (blot RULE 53). Any 3D work starts from reel 2 or later.

## (e) What realistic 3D adds or breaks (assessment; not tested on this pipeline)

- Supported: the H3 guide already lists "3D CG" and "live-action" as style openers (`H3_GUIDE_COMFY` section Style). The style sentence is not the blocker.
- Skin and face consistency: a photoreal face shows drift that a cel face hides. Identity sheets must be photoreal before any shot uses them. Retention labels stay.
- Uncanny risk: close-ups of faces and hands in realistic 3D sit in the valley. The current close-up shots (eyes-only, face-only) are the riskiest.
- Four-faced Brahma: a photoreal four-faced figure is an anatomy risk in any model. Expect the model to drop faces or merge them. Test first.
- Hand and eye glow: the glow ban exists because glow on faces broke the anime look. In realistic 3D, sheen and rim light on skin can read as plastic. Needs a test, not a rule guess.
- "Over the top" physics: cracking steps, shockwaves, whipping cloth and lightning are harder to keep physically believable when rendered realistically. Expect more physics artefacts per clip.
- Render cost and time: the current H3 path runs on a rented GPU (Colab) with a no-call rule in force (`feedback_no_colab_calls`). No per-clip cost or time is recorded in the files I read; measure before committing.
- Flow image model: the default is Nano Banana 2.1 x2 with Pro for reworks (RULE 25). Nothing in these files tests realistic 3D stills on either model. Test before the switch.
- Colour gates: palette tolerances from flat anime do not carry over; realistic light varies more within a frame.
- Flow agents: Haiku LOW per the latest owner rule (`feedback_flow_agents_haiku_low`). No change needed for style.

## (f) 10 questions for the owner

1. Which look do you replace: the anime cel look (anime_studio, what the files show) or flat colour (the GranthStudio film term)?
2. Photoreal live-action look, or stylised 3D CG (Pixar-like) with "over the top" motion? These need different prompts and different tests.
3. Should the characters keep their designs (Brahma's four faces, Shiva's blue skin) in 3D, or be redesigned for the new look?
4. Keep the glow-free rule for faces, eyes and hands in 3D as well?
5. Start with a 3-image test plate for the new look before any reel, and who signs it off?
6. Which reels switch: reel 2 only, reel 2 and 3, or all new reels? Reel 1 stays closed (blot RULE 53).
7. Are the five approved reel 2 A-pictures redone in 3D, or kept and only the later shots switch?
8. Flow image model for 3D: keep Nano Banana 2.1 x2, or test Nano Banana Pro first on the same test set?
9. Per-clip render budget and time limit for the new look, since no cost figure is in the files?
10. How "over the top" may the action be (shockwaves, lightning, flames) when it is realistic, and is the physics artefact risk acceptable?

## Problems found while reading

- The audit `H3_PROMPT_AUDIT_2026-11-12.md` was run on an older `prompt_CLOSING.txt` (cuts 2.5 / 4.5). The current file (23:04) has cuts 2.0 / 3.8, so some audit items may already be fixed or moved. Re-audit before reuse.
- `prompt_OPENING_vref.txt` (the reference-video version, palette crimson/black/blue/gold, "flame-wrapped throne") is not in the audit. Its differences from `prompt_OPENING.txt` have not been checked.
- The keyframe doc `REEL2_KEYFRAME_A_PROMPTS_2026-11-12.md` is a long file; only the first 9 KB and the image audit were read here. Its later shots (4-5) were not checked for style words.
- The H3 guide text came from a summarising fetch, not raw files (caveat in both H3 guide files). Re-check the raw HF guide before relying on exact wording.
