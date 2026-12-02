# Reel 3 environment plan v2 (2026-11-14): replaces REEL3_BACKGROUNDS_LIST_2026-11-14.md

## Why v1 failed
- Every plate was the same thing: dark cave/void + violet flames + one palette. It read as a generic dark-fantasy dungeon, not Brahmaloka, Kailash, the Ocean of Milk or Mandara.
- Solo Leveling does NOT use one colour. Its rule (bible 10.1): colour temperature follows the story (cold 3500-4000 K = curse/penance/solitude; warm 5500 K gold = boon/resolution), two opposing forces get separate colour bands, and ~60% dark cool neutrals / 25% midtones / 10-15% emissive accent.
- Solo Leveling environments are SPECIFIC places with huge scale, one clear architectural idea, a few big shapes, vertical framing, floor-level camera, soft-painted depth planes. Not noise and not ten glowing props.

## Look rules for ALL plates (Solo Leveling grammar)
1. Four planes: far BG soft/hazy (value drop-off, 10-22% fog), midground 2-tone cel, foreground silhouette frame (dark rocks, pillars, branches), one emissive accent.
2. Base desaturated 15-32%; ONE emissive accent colour per plate, 85-100% saturation; shadows cool indigo, never grey; highlights warm gold or cyan.
3. Big simple shapes, bold ink contour on structures, hard 2-tone shading, no stone/foliage noise in the central 40% (that is where the character will be composited).
4. Low camera, 15-28 degree upward pitch where a deity or sacred mountain appears; huge scale vs a tiny human.
5. Black floor 3-6 IRE tinted indigo, never pure black. Vignette. No characters, no text.
6. Each plate gets an empty, readable CENTRAL ZONE for the character.

## The places (what each one really is) and their colour logic
| ID | Place | Shots | Story temperature | Accent |
|---|---|---|---|---|
| E0 | Kamadeva's pleasure garden at golden hour (recap) | 1 | WARM 5500 K gold (love, reunion) | rose-pink + gold |
| E1 | Shiva on Kailash: bare snow summit at night | 2, 4, 15, 16 | COLD 3500 K (solitude), total stillness | cyan-white moon, one crescent |
| E2 | Brahmaloka: Brahma's lotus seat above an ocean of clouds | 3, 4, 5 | gold-on-indigo (creation, thought) | warm gold |
| E3 | Rishi assembly: high sacred grove, yajna fire, kusha mats | 6, 7 | two bands: warm fire vs indigo dusk | fire orange |
| E4 | Northern shore of the Ocean of Milk: milk-white calm sea | 8 (3 time variants) | cold pearl to warm dawn over time | pearl white + dawn gold |
| E5 | Mount Mandara: colossal mountain rising from forest + sea; Brahma's hermit ledge at its foot | 9, 10, 11 (3 variants) | cold night to golden light gathering | gold gathering |
| E6 | Cosmic manifestation stage for Yoganidra | 12, 13, 14, 15, 16 | gold light vs her glossy dark form | gold + one violet-blue |

## Per-plate design briefs (these become the prompts)
**E0 garden (shot 1, warm).** Walled royal pleasure garden at golden hour: blossoming ashoka and mango trees, a lotus pond with a carved stone bench, drifting pink petals, a carved moon-gate arch framing the far distance. Warm gold light from the low sun, soft rose haze, dark indigo foreground foliage as silhouette frame. Empty centre. The warmest plate on purpose: shot 2 hard-cuts from this to E1's cold.
**E1 Kailash (cold, still).** One enormous snow summit under a huge star field, thin crescent moon, long cold cyan rim light on the ridge, windless: flat calm clouds below, NO storm. A single flat black rock ledge in the centre. Vast negative space and absolute stillness. Cyan/indigo only, a trace of warm gold on the highest peak. (v1 had a stormy sky: wrong for a motionless yogi.)
**E2 Brahmaloka.** A floating plateau of white-gold stone above a sea of clouds, huge golden-white lotus seat on a pedestal in the centre-low, tall slender pillars of soft golden light rising into an indigo cosmos with faint Vedic geometric rings far above, one swan-white mist. Gold on deep indigo. Reads as a divine realm, not a cave. Brahma is the only figure that will be added.
**E3 sage assembly.** Hill-top sacred grove at dusk: ancient banyan trunks framing both sides, flat stone platform with kusha-grass mats in a half circle, a central yajna fire pit (agnikunda) with orange flame and rising sparks, thin smoke, hanging leaf garlands, temple-style stone steps. Warm orange fire against cool indigo twilight. Replaces v1's gothic basalt hall with violet braziers.
**E4 Ocean of Milk, north shore (3 variants of ONE layout).** Gently sloping pale sand shore with ancient twisted trees on the left, a still milk-white luminous sea to the horizon with a low rolling mist, a faint distant mountain line. Variant A dusk (blue-pearl), B deep night (moon + cyan shimmer on milk), C dawn (gold on the milk). Same camera and layout so a time-lapse dissolve works for 3,000 years. Water is MILK: opaque pearlescent white, not glassy sea.
**E5 Mount Mandara (3 variants of ONE layout).** Colossal mountain of layered cliffs with dense forest at its base and mist, rising from a calm dark sea, seen from a low hermit ledge in the foreground (empty flat rock for Brahma). Variant A night cold, B deep-time (snow on the ledge, stars wheeling), C golden light gathering around the summit and ledge (shot 11). Mandara must dominate the frame.
**E6 manifestation stage.** Brahma stands on a reflective dark floor (still water over black stone) in a space of colossal vertical columns of gold light, a vast cosmos behind with giant concentric gold mandala rings and a huge dark disc (her kajal-dark form). Low camera, 1:10-1:15 scale. Gold light vs deep indigo vs one violet-blue accent. Kept very clean so Yoganidra + lion silhouette stays unbroken.

## How to generate (changes from v1)
- Prompts name the SPECIFIC place, its time of day, its single accent colour and an empty centre; never a generic style paragraph.
- Always forbid: dungeon, castle, gothic hall, repeated violet flames, storm clouds (except where stated), figures, text.
- Plate sizes: Nano Banana 2.1 x2, 16:9. Pick the better of 2 per plate.
- E4 and E5: lock plate A first, then generate B and C as edits of A that change only time/light (same layout).
- Check each at FULL size with the 4 plane rule and the central-40% rule before accepting; main inspects.
- Budget: E0-E3, E6 = 5 plates x 1-2 submits; E4, E5 = 3 variants each = ~6-8 submits. Cap 14 submits total.
- Shot 1 garden is back in scope (reverses v1).

## Order
E1 (Kailash, easiest to judge) -> E2 -> E6 -> E3 -> E4 -> E5 -> E0.

## ADDENDUM (main, 2026-11-14 late): what the animation level means for the backgrounds
Read from REEL3_PLAN_2026-11-13 + BLENDER_STEP_COST notes + H3 guide references.
- Delivery is 9:16 (1080x1920). The plates made so far are 16:9: they were drawn too wide. Every plate must be redone/recomposed as 9:16 (H3 reference rule: aspect kept).
- Animation level = Flow keyframes (A start, B end = an EDIT of A) -> MiniMax H3 reference-to-video clip with slow camera push, parallax and atmosphere (mist, fire, water shimmer, star drift). It is NOT frame-by-frame animation. So the BACKGROUND carries the scene; characters are placed into it by the keyframe; the environment plate is the LAST reference image of each H3 call.
- Consistency problem: 16 shots hit 7 places from different camera positions. One plate per place is not enough, and a fresh generation per shot will change the place. Fix = a SET PACK per place: one 9:16 MASTER, then every other angle/time is an EDIT of the master (one chip, only the camera or light changes), the same method that already worked for the Ocean and Mandara time variants.
- Each plate keeps animatable layers (mist bands, fire, shimmer, stars) and an empty character zone in the lower-middle third (9:16 leaves headroom above).

### Set packs (angles are edits of the 9:16 master)
| Place | Master | Angles / variants (shots) |
|---|---|---|
| E0 Garden | warm golden hour, Indian arches + jharokha + ashoka (not Chinese moon gate) | S1 medium |
| E1 Kailash | cold summit, empty ledge | wide (S2), close on ledge (S4, S15), low hold (S16) |
| E2 Brahmaloka | lotus seat on cloud sea | close seat, shallow DOF (S3), look-up to cosmic sky (S5) |
| E3 Grove | fire pit + banyan frame | wide assembly (S6), reverse medium for Daksha (S7) |
| E4 Ocean north shore | milk-white sea, gentle waves, NO rune stone | dusk, night, dawn (S8) + one closer shore angle |
| E5 Mandara | mountain dominant | wide (S9), low hermit ledge (S10), gold light (S11) |
| E6 Stage | gold columns + dark disc | low wide (S12), side medium (S13), close blurred (S14), hold (S16) |

### Phases (so credits are not burnt blind)
1. Phase 1: 7 masters at 9:16, each built from the approved 16:9 plate as one chip ("same place, recomposed vertical") + fixes (Ocean waves/no rune stone, garden Indian). About 8-10 submits. Main reviews at full size. STOP for owner.
2. Phase 2: angle/time variants as edits of the approved masters, about 16-20 submits, one agent per Flow project.
3. Later: character placement keyframes (A/B) reuse these as plates; one pilot shot (Yoganidra on lion) before the batch.
