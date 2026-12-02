# Task for Luna (read-only, internet ON): research five open problems of our reel pipeline
You may read files under D:\aai work\anime_studio_merge (read-only) and search the live internet. Do NOT write files; print the final answer. Cite every internet claim with a URL and the date of the page; mark each claim VERIFIED (source says it), INFERRED, or UNKNOWN. Never invent numbers. Be short: per problem max 12 lines.

Product: vertical 9:16 AI-animated Indian-mythology reels, 24 fps, Hindi/English/Marathi. Video model: MiniMax "H3" (Hailuo-class) run through the open-source Wan2GP app (pinned commit bd1ff59) on Google Colab G4. Keyframes: Google Flow / Nano Banana 2.1. Voice: ElevenLabs. Music: Ableton. Assembly: ffmpeg. Context files (read what you need): research/CHANGE_PLAN_FROM_OPUS_2026-11-12.md, research/OPUS_CALIBRATION_REVIEW_2026-11-12.md, research/IMPLEMENTATION_CHECKLIST_2026-11-12.md, research/UPSTREAM_CHANGES_2026-11-12.md.

## Problem 1: can a 107-frame (4.46 s) render be trimmed to 60-80 frames (2.5-3.3 s) safely?
Our linter rule MO-03 (h3/schema_and_linter.py, h3/v4_to_h3.py: the 24..47-frame tail rule, the "6_impact_result" span) forbids a trim inside the impact-result span, so a 60-frame edit fails and 80 frames passes (research/card_results/M-12.md). Find: (a) how Wan-class / Hailuo-class image-to-video models behave when a clip is cut short (do the last frames "settle/snap", is there a known tail-snap, do creators render long and cut), (b) known practice for minimum useful clip length and for rendering exact frame counts (Wan 4n+1 / 17n+5 style lattices in Wan2GP: check Wan2GP source for the frame-count rule of the H3 model). Recommend: keep MO-03 + 80-frame minimum, or relax it, with evidence.

## Problem 2: do these video models obey time-pointed prompts ("At second 3, ...") and how long should the prompt be?
Opus proposed time-pointed stages and 120-300 motion words; the reference reels were Seedance-class (not our model). Find official/community prompt guides for MiniMax Hailuo (02/03 era), and Wan 2.2 prompt guides: do they support timestamps, recommended prompt length (words), camera-term vocabulary, how to describe sound effects when the model generates audio, negative prompts. Say which parts apply to H3 as run inside Wan2GP (read Wan2GP source/docs for the H3 handler: how the prompt is fed, token/char limits, whether the text is truncated). Recommend values for our profile limits (now min_imd_body_chars 600, max 4000; Opus proposes 900/2600).

## Problem 3: start-only (one frame, image_prompt_type "S") versus start+end
Check Wan2GP at/after commit bd1ff59 (handler around line 844, wgp.py ~1616-1619, pipeline ~1004-1016 per our notes in research/UPSTREAM_CHANGES_2026-11-12.md): does H3 start-only image-to-video work and is there any known quality issue (drift, identity loss over long clips, last-frame snap) compared with first+last frame? Look for issues/discussions on GitHub (deepbeepmeep/Wan2GP) and MiniMax docs. Recommend which route to make default for reel 2 and which single canary to run first.

## Problem 4: caption and UI safe zones for Instagram Reels / YouTube Shorts / TikTok (2026)
Our rule 51 puts caption centre at 67.2% of frame height (y=1290 of 1920), card bottom <= 1420; owner wants a 35% bottom margin and 14% top margin; Opus proposes text-safe vs subject-safe zones (top 14%, bottom 35%; faces above y 0.62). Find the CURRENT official safe-zone guidance (Meta Instagram Reels, YouTube Shorts, TikTok) with exact percentages or pixel values on a 1080x1920 frame. Say whether burned-in captions at y 0.62-0.74 collide with the UI on each platform, and the recommended caption band.

## Problem 5: delivery audio targets
We deliver -14 LUFS integrated, true peak -1 dBTP, LRA warn > 11 LU, and a new rule "no span > 0.3 s below -50 dBFS" (continuous bed). Find the current loudness guidance for Instagram Reels, YouTube Shorts and TikTok (any official statement or credible measurement), and whether a silence-gap rule is sensible for short-form. Recommend final numbers.

## Output format (exact)
For each problem: `P<n> RECOMMENDATION:` one line; `EVIDENCE:` up to 6 bullets each ending with [VERIFIED|INFERRED|UNKNOWN] and URL; `CHANGE TO OUR PLAN:` exact file/symbol and value or "none"; `CONFIDENCE:` low|med|high. End with `OPEN QUESTIONS FOR THE OWNER:` max 3 bullets.
