# Creator prompts for realistic / hyper-real 3D (research, 2026-11-13)

Source: D:\aai work\anime_studio_reel_extractor\reanalysis\prompts\<id>.json (29 files). `_all.json` does NOT exist. Read-only analysis; no model or paid calls.
Confidence on everything below is limited by OCR (caption-based for some reels) and by the small sample.

## 1. Coverage (29 reel JSONs)

- Image prompt non-empty: 21. Video prompt non-empty: 26.
- Both: 20. Image only: 1 (Db290LwiKX9). Video only: 6. Neither: 2 (Dd85Ih3hxL5, DfZeXo5BIdD; both reliability low, no prompt in caption).
- Flag/text mismatch: DcX_Lkdv0s3 has has_image_prompt=true but empty image text.
- Tool named in the prompt: 7 of 29 (Seedance 2.0 x6, Seedance 2.5 x1). No Kling, Veo, Sora, Runway, Midjourney, Flux, Hailuo or Nano Banana mentioned in any file.
- Stated aspect in 8 reels (16:9 x4, 2.35:1, 2.39:1 anamorphic, "anamorphic widescreen" x2, "vertical frame" x1). Stated duration in 12 reels (15 s x6, 30 s x3, 20, 25, 27). Stated fps in 2 (24). Stated resolution: 0.
- Reliability: high 9, medium 17, low 3.
- Missing from prompts/: DetwqtpBcgp, DeBiEEsszx-, DYxLNf4M1dF (listed as analysed in COVERAGE.md, but no JSON). COVERAGE.md "NOT_RUN" flags for De5vZ9QhJBm, Dd1OhelBa2y, DcX_Lkdv0s3 are stale: their JSONs exist.

## 2. Style split (by style_terms, headings, notes; UNVERIFIED where inferred)

- Explicit realistic / live-action / 3D photoreal / hyper-real: 14
  DZP6jIHyvg2 (IMAX), Db290LwiKX9, Dc00aP-ypy_, Dc3mfW6SLJZ (3D realistic rendering), DcX_Lkdv0s3, Dcd8DlfsVUw, Dd6h9xAy_sS, Dd74v-cSiSN, Dd8_uUkSVx_ (photoreal 3D), DddQ1hlBhAn, De5vZ9QhJBm, Dego7pnB6Gs, DeyBSXnTz7E, DfRx1nLhxH9.
- Creature / kaiju VFX, realism NOT stated (UNVERIFIED): DZrSotPhi2v, DZua04Yh0f0, DZwJE4_hMuG, DYR1DWJvftu.
- Cinematic / epic, style NOT stated (UNVERIFIED): DXQgnRJvLzQ, DYLsb2cCh3J, DYPUg_KPU8u, DY2AvnNTNdP, DdxwQdRB3PS, Dd1OhelBa2y, DeJEchnhowL, DeoWrqdhI0b, DfhVkywhsin.
- Anime / 2D flat cel / other: 0 found in these 29.
- No prompt: 2 (Dd85Ih3hxL5, DfZeXo5BIdD).

## 3. Prompt anatomy

- Heading families (regex-mapped, doc-frequency over 29 reels): REFERENCES 11, ENVIRONMENT 11, TIMELINE beats 8, CHARACTERS 8, ASPECT 7, STYLE 7, START FRAME 6, DURATION 6, SCENE CONTEXT 6, CAMERA 5, LIGHTING 5, AUDIO 2. 12 headings unmapped (shot names, custom labels). 3 reels have no headings.
- Most common ordered sequences (mapped):
  - SCENE CONTEXT > REFERENCES > ENVIRONMENT: 3 reels (exact-heading match, mostly Shiva/Mahadev/Rama family: De5vZ9QhJBm, DfRx1nLhxH9, DfhVkywhsin, DeJEchnhowL, DdxwQdRB3PS, Dd1OhelBa2y).
  - STYLE > ASPECT > ENVIRONMENT > DURATION > LIGHTING > CHARACTERS: 2 reels (spec-sheet style, Dc3mfW6SLJZ, Dd74v-cSiSN style).
  - START FRAME (or REFERENCE) first: 6 reels, then time-coded beats.
- Image prompt vs video prompt: image prompt = first-frame / identity / look (median 68 words, n=21, min 24, max 312). Video prompt = the shot plan (median 200.5 words, n=26, min 25, max 578).
- Time-coded beats: 16 reels have time_coded=true; 17 reels have a beat list (75 beats total). Beat labels: "0-3s" style (45), "SHOT n" (10), "mm:ss-mm:ss" (10), decimal seconds (about 10). Beat text median 37 words (min 2, max 216).
- Typical block order in the longest prompts: reference/identity lock, then style line, then per-shot time blocks, then a continuity block ("CURRENT CHARACTER STATE"), then negatives.

## 4. Vocabulary (counts = number of reels using the term, full image+video text; top items)

Camera (20): tracking 5 | no cuts / single continuous shot 5 | aerial 6 | shake / steadicam / rolling shutter / micro-jitter 4 | wide / wide-angle 5 | snap 4 | handheld 3 | anamorphic 5 | slow motion 4 | dolly 3 | close-up 3 | shallow depth of field 3 | orbit 3 | low angle 3 | push-in 2 | whip 2 | tilt 2 | POV / first-person 2 | 35 mm lens (in 4 reels) | 50 mm switch (1)

Motion / physics (20): snow 9 | mist / fog / vapour 13 | impact 8 | fracture / cracks 6 | wind 6 | dust 5 | shockwave 5 | shake / shook 4 | ripple 4 | rain 3 | smoke 3 | weight 3 | debris 3 | momentum 2 | splash / spray 2 | stagger / recoil 2 | sparks 1 | swirl 1 | embers 1 | inertia 0 (not used anywhere)

Lighting (14): glow 6 | amber 6 | shadow 6 | contrast 5 | crimson 4 | natural daylight 4 | molten 2 | rim / backlight 3 | overcast 3 | volumetric 2 | golden hour 1 | lens flare 1

Style / material (13): cinematic 11 | realistic / realism 9 | photoreal 5 | live-action 5 | 35 mm 4 | film grain 4 | handheld 3 | documentary 2 | 3D 2 | VFX / CGI 1 | IMAX 1 | hyper-realistic 1 | subsurface / skin texture 1

Negative / avoid (13): explicit "no cuts" 5 | never / not (general) 11 | beautification 1 | slow fade 1 | montage 1 | reset 1 | no text / lettering 1 | no blood or gore 1 | no stabilization 1 | no background music 1 | (phrases in negative_or_avoid: "never cropped", "never pulling back", "stylization changes", "scene change", "redesign", "restyle")

Sound / music (9): roar 8 | breath / exhale 7 | subsonic 3 | silence 3 | bells 2 | hum 2 | music 1 | diegetic SFX 1 | dialogue 1
- sound_or_music field filled in 10 reels (e.g. "subsonic pulse felt before heard", "rising orchestral score peaking at reveal", "no background music at start").

## 5. Six best full prompts for realistic / over-the-top shots (PARAPHRASED)

Verbatim excerpts are withheld from this file on copyright caution (the rule against reproducing copyrighted observed content). Each entry is a paraphrase plus at most a few short creator phrases (under 15 words each). Full text: prompts\<id>.json, field video_prompt.

1. DZP6jIHyvg2 (IMAX-look transformation, medium reliability, video 578 words, image 71 words). Man crashes into rubble, rises to one knee; a relic pulses. 3-10 s transformation: activation gesture, crimson energy veins across the arm, a red light pillar, sparks and smoke, armor plates snap on in sequence. Continuity block: outfit becomes armor, same face. Creator phrases: "Single continuous shot. No cuts." and "Use uploaded last frame as the first frame."

2. Dd8_uUkSVx_ (photoreal 3D spectacle, medium, video 318 words). Style line first (photoreal 3D, mechanical anatomy, "physically convincing metal weight", warm amber haze, gunmetal shadows, restrained anamorphic highlights), then 16:9, then a barren ochre battlefield with two armies about 800 m apart. Rule: each shot shows only one army. Creator phrase: "STRICT VISUAL SEPARATION" and "never use a shared battlefield master shot."

3. DZrSotPhi2v (kaiju-scale creature, high reliability, video 290 words). Five time-coded beats: slow dolly back to reveal scale, snow sheds off the spines in slow motion, one slow chest inhale with snow trembling, the head turns very slowly and the amber eye locks on a tiny warrior, then a subsonic build and roar with ground shake and hold. Creator phrases: "Ancient. Unhurried." and "impossible scale". Realism is not stated (UNVERIFIED).

4. De5vZ9QhJBm (photoreal aerial, high reliability, video 198 words). One continuous 15 s live-action aerial shot over snowy peaks in natural daylight. A colossal seated figure (identity reference @image1) has three large falls pouring onto him (water, earth, fire) that keep moving in every frame; mass is said to travel down the falls. At 9 s the eyes open and glow. Creator phrase: "photorealistic live-action aerial shot" and "falling slowly and heavily".

5. DddQ1hlBhAn (live-action fight, medium, video 408 words). 2 s blocks: night storm on a container-ship deck, 35 mm lens, rain driven by wind, wet clothing and hair moving, ship rolling. Attacker charges, lens switches to 50 mm, protagonist evades and strikes; then silence except rain. Constraints: fully human, no supernatural moves, no blood or gore. Creator phrase: "Heavy rain strikes the lens naturally".

6. Dcd8DlfsVUw (live-action mythic epic, high reliability, video 272 words). Shot 1: wide low angle, 35 mm, a tiny rider on a colossal horned creature; handheld slow backward drift with natural shake; creature walks out of fog with heavy, controlled steps; hair and fur whip in the wind. Shot 2: medium-wide side angle, handheld creep with slight push-in as the creature halts. Creator phrases: "The creature does not run" and "Epic dread, ancient power, silent dominance."

## 6. Unusual techniques (top 20 by reel count, paraphrased; most occur once)

1. Subsonic pulse felt before the roar is heard (2 reels)
2. Use the last frame of clip 1 as the first frame reference of clip 2 (1)
3. Identity lock: face and outfit must match the reference, "without beautification" (1)
4. Single continuous shot, no cuts, no scene change, no reset, no montage (1, plus 4 reels with similar "no cuts" wording)
5. Outfit-to-armor continuity across a transformation (1)
6. Macro-to-micro scale transition through an arrow surface (1)
7. Camera snaps behind a flying arrow in extreme slow motion (1)
8. Orbiting camera around a mage inside an area-of-effect grid (1)
9. Phase- or shot-based structure with named shots ("SHOT 01 OPENING CHARGE") (3)
10. Reference-image roles stated per @image (identity master, environment sheet, camera guide) (5)
11. Ice surface cracks in hairline fractures under the subject (1)
12. Moving fog or vapour staged as "real wet vapour" (1)
13. Creature emerges from fog with slow, heavy steps as a scale cue (1)
14. Gravity-driven falls kept in motion in every frame (1)
15. Dust bursts and molten sparks with debris on each impact (several)
16. Stated "no slow fade" and "no montage" to force hard continuity (1)
17. Lightning used as the only fill light in a storm (1)
18. Silence beat after the fight, only rain audible (1)
19. Heavy snow ripples outward in rings from each step (2)
20. Comment-gated delivery of the full prompt (marketing hook, not a rendering technique) (2)

## 7. Kalika Purana skeletons (DRAFT, untested, max 70 words each)

1. God portrait (DRAFT): Photoreal live-action look, 35 mm, 16:9. Kalika stands in a dim temple doorway, dark red cloth and gold ornaments, skin with natural pores. Slow push-in from knee height to face. Soft amber key from a diya on the left, cool rim from behind. Eyes open slowly. Single continuous shot. No beautification, no text, no cuts.

2. Divine appearance (DRAFT): Light rises from the ground as a pillar of gold and smoke. Cloth and hair lift in a slow, heavy wind; embers drift upward. Camera orbits 90 degrees around the figure, slight handheld shake. Volumetric god rays, 3D realistic. Silhouette first, face last. No cuts within the 6 s beat, no morphing.

3. Curse and fire (DRAFT): Close-up of the sage's hand releasing a curse; fire runs along the ground in a ring, sparks and ash swirl, a shockwave ripples through dust and water. The sage staggers one step back, weight shifts onto the rear foot. Short whip-pan, then steady push-in. Orange-red fire key, cold blue ambient. No blood, no hand morphing, no text.

4. Court scene (DRAFT): Wide, locked-off shot of a stone court hall in 2.39:1 anamorphic look. The king sits; ministers in rows rise as the sage enters. Slow dolly along the aisle. Dust in shafts of window light, cloth movement. Silence, then a low drone. No cuts inside the 8 s beat, no shake, no music at start.

5. Nature bloom (DRAFT): Lotus opens in slow motion on still water; petals unfold, dew falls, ripples spread outward in rings. Camera low and static, then slow push-in. Natural overcast daylight with mist. Photoreal macro detail, 35 mm feel. No cuts, no slow fade, no text.

6. Travel run (DRAFT): Handheld tracking shot behind a running figure through forest and rain; mud splashes, wind moves cloth. Camera lags, then catches up; shake only on footfalls. 35 mm, shallow depth of field, daylight. Breath and footsteps as sound. No montage, no slow fade, no cuts for 6 s.

## Problems and gaps

- No _all.json. Run that produced prompts/ crashed at 02:45 on a key-pool lock (PermissionError on nvidia_pool.json.lock in run_prompts_nv2.log). Only 29 per-reel JSONs exist; 3 of the 32 are missing (DetwqtpBcgp, DeBiEEsszx-, DYxLNf4M1dF).
- Vocabulary counts are low (most extracted phrases appear once). Curated full-text counts above are more reliable than the extractor lists.
- Only 7 reels name a tool. Resolution is never stated, so no reel gives a usable resolution.
- Measured camera motion in GUIDE_DIGEST.md is mostly static (median 0.0 of seconds with camera motion above threshold, max 0.45). That conflicts with the many dolly/orbit moves in the prompts. Flow-based, contaminated by cut pairs: low confidence, but worth a check before copying camera-heavy prompts.
- Style classes for 13 of 29 reels are inferred, not stated.
- DcX_Lkdv0s3 video prompt is only 27 words for a 20 s reel (likely truncated). Dego7pnB6Gs and DeyBSXnTz7E captions are cut off mid-shot.
- Verbatim 120-word excerpts were replaced with paraphrase (see section 5).
