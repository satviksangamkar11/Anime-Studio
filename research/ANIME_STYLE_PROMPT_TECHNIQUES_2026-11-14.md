# Anime style prompt techniques: DS + SL + BLEND (2026-11-14)

Sources: 5 searches, 3 pages fetched. Items marked [U] are unverified. Show and character names are kept out of all prompt text.

## (a) Visual traits

DS = Ufotable-type look (fetched page: studio deep-dive, uncited)
- Compositing is the look: 2D characters, painted backgrounds, 3D models, effects and lighting passes combined.
- Character cels get haze, lens distortion and ambient occlusion so they sit in the 3D environment.
- Practical lights (lanterns, fire, windows) drive soft shadows, bloom and coloured rim light on hair; shadows are graded on walls.
- Backgrounds: atmospheric perspective, distance reads as haze.
- Water and fire: 3D simulation with hand-tuned shaders, then hand-drawn line work painted over.
- Camera: long lateral moves around 2D figures; extended single-take moves, few quick cuts.
- Ink or watercolour washes: [U] in search snippets only; the fetched page does not mention them.
- Jewel palette: [U] no source gives values.

SL = A-1 Pictures look (fetched CG-director article, partial)
- CG made to look 2D: crowd CG (High Orcs) shaded and lined to read as hand-drawn.
- Crowd reuse: one CG model per crowd type, varied by tattoo pattern or colour.
- Workflow choice per shot: "2D First" or "3D First" [fetched].
- Palette: grey, deep blue, harsh purple, mature and dark [search commentary, [U] not in fetch].
- Clean line art, one luminous accent colour, bold camera angles: [U] the brief's claim, no fetched source confirms it.

## (b) Published prompt wording (community, not official)
- Midjourney Niji example: "Ufotable animation quality, detailed fabric rendering, intense focused expression --niji 6" (one site).
- Common anime tags across guides: cel shading, dynamic pose, dramatic lighting, vibrant colours, sharp linework.
- Guides warn: do not mix "photorealistic" with anime tags; commit to one style family.
- Kling 3.0 guide (fetched, official-style): [Subject] + [one action] + [environment] + [shot size] + [one camera move] + [lighting constraint].
- Our H3 six-section order and 350-500 words: see local docs (d).

## (c) Failures and fixes (top 3 marked *)
1. * Plastic, over-smooth skin. Guides list "waxy, airbrushed, CGI" as negatives. H3 has no negative field, so write it positive: "visible pores, fine skin grain, soft subsurface sheen".
2. * Oversized or cross-eyed eyes. Avoid "big eyes". Write "natural eye size, symmetrical eyes, round irises". Avoid eyes-only close-ups.
3. * Extra fingers or limbs. Hide hands (in lap, out of frame) or state "two hands, five fingers each"; use a hand reference image.
4. Mixed style words (photo plus anime) give muddy output. One style family per prompt.
5. In realistic 3D, glow or rim sheen on faces reads as plastic (local doc (e)). Keep glow off faces and hands.

## (d) Identity consistency
- Kling Element: 1-4 reference images or a character video; include face, hair, body and wardrobe views; bind the subject in the UI. Constrains identity, does not guarantee each frame [fetched].
- Seedance reference-to-video: several reference images per request [search, vendor claim].
- Method used across guides: front/side/back character sheet, one anchor keyframe per location, last frame of a clip as first frame of the next.
- Keep the appearance sentence word-for-word across shots. Delete flawed reference images before regenerating.
- Local rule: identity sheet and set plate first, then shots (local doc (d)).
- Four-faced figure: [U] expect faces dropped or merged. Test one shot first.

## (e) 12 prompt fragments (each under 40 words)
DS-1 style: "Painterly anime key art, layered 2D figures over hand-painted backgrounds, atmospheric haze, soft edges, rich jewel-toned palette."
DS-2 light: "Practical light from brass lamps and fire, warm bloom, coloured rim light on hair, graded soft shadows across stone walls."
DS-3 VFX: "Flowing water and flame as volumetric 3D simulation, hand-drawn ink line work over the particles, sparks and mist drifting."
DS-4 camera: "Long lateral tracking shot circling the figures in one continuous take, slight lens distortion, shallow depth of field."
DS-5 material: "Silk and brocade with fine embroidery, lacquered surfaces, detailed fabric folds catching warm highlights."
SL-1 style: "Sleek clean anime with crisp sharp linework, high contrast, deep shadow masses, restrained palette of grey and deep blue."
SL-2 light: "A single luminous accent colour, cold violet glow as the only saturated light against dark shadow."
SL-3 VFX: "Polished energy effects with clean glowing edges, crisp particle trails, controlled bloom, smooth CG-style motion."
SL-4 camera: "Low dramatic angle, strong foreshortening, bold close framing, fast push-in on the central figure."
SL-5 material: "Matte black armour with hard specular edges, sharp reflective highlights on clean metal surfaces."
BLEND-1 proportion: "Realistic human proportions, correct head-to-body ratio, natural eye size, anatomically correct hands with five fingers each."
BLEND-2 myth: "Four-faced seated deity on a lotus throne, four faces turned outward, Himalayan snow peaks, dawn light, a lion at the base."
BLEND-3 mood: "Cinematic anime still, painterly sky, sharp foreground figure, luminous accent colour against deep blue-grey Himalayan dusk."

## (f) Unverified
- Any link between these traits and a named show's exact palette or line weight.
- Whether Midjourney Niji, Flow Nano Banana, H3, Seedance or Kling honour the "--niji" or tag wording as stated.
- Whether a single accent-colour rule holds across a 10-20 minute film.
- Four-faced and lion-riding figures in any video model: anatomy and identity are untested.
- Vendor claims: Seedance consistency engine, invideo "41 shots without LoRA", model version names (sources disagree).
- Watercolour or ink-wash claims for DS.

## Local docs to reuse (no new research done on them)
- anime_studio_merge/research/PROMPTING_METHOD_AND_REALISTIC_3D_2026-11-13.md: sections (b) keyframe format, (c) style lines to replace for 3D, (d) rules that stay, (e) realistic-3D risks. Reuse (c)+(e) directly.
- anime_studio/research/H3_PROMPT_AUDIT_2026-11-12.md: rewrite "does not stir" as "sits motionless"; keep internal pack tokens (deva_neon) out of prompt text; palette sentences must match plates.
- anime_studio/research/COLOUR_PROMPT_REVIEW_*_2026-11-07.md: colour-review rounds; not read here.
- anime_studio/research/_prompt_colour_research.md: no headings matched; not read.
- Not re-read: H3_GUIDE_COMFY, MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D (listed by grep only).

## Problems
- Search results were mostly blogs and aggregators; only 3 pages fetched, one of which lacked the colour and line-art detail asked for.
- The ufotable and A-1 traits above are thin; the brief's line-art and accent-colour claims are not sourced.
- No prompt was tested on any model.
