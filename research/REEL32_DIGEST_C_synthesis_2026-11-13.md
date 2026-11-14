# REEL32 DIGEST C: cross-reel synthesis (2026-11-13, read-only)

Sources read: Master Guide `pack/01` lines 1648 to end (Part B, C, D) plus Part A style/Identity lines via search; `pack/03` Part D sections 2-4; `pack/04_reels_32_summary.json` (32 rows); `SUMMARY_AND_PROPOSED_CHANGES.md`. Not read: `02` unabridged. The pack has NO videos. Gemini worked from prompts, OCR, captions and our measurements, so every visual claim is a MODEL or PROMPT claim.

Table # = reel number in the guide (01-32). Realistic-set IDs are listed in section 1.

## 1. Realistic vs anime/other (n of 32)

The JSON has NO style field. Its keys are: duration_s, cuts_count, avg_shot_s, camera_moves, bpm_estimate, cuts_on_beat_share, has_voice, has_hook, peak_second, image/video_prompt_words, time_coded_prompt, continuous_take, top_three_steals. So the split below comes from the guide's per-reel "Identity" and "Art style" text. It is MODEL/PROMPT labelling, not measured.

| Class | n | Table # |
|---|---|---|
| Realistic / live-action / photoreal, explicit | 7 | 07, 08, 11, 13, 19, 20 (borderline: "photoreal 3D" robot), 21 |
| Realistic, likely (cinematic live-action wording, no "photoreal" tag) | 2 | 25, 29 |
| 3D CGI / painterly 3D (stylised, not photoreal) | 6 | 01, 02, 03, 05, 06, 17 |
| Anime / anime-influenced | 3 | 24, 26, 27 |
| Not stated in guide | 14 | 04, 09, 10, 12, 14, 15, 16, 18, 22, 23, 28, 30, 31, 32 |

Realistic set (9 reels; JSON values): 
- IDs: 07 De5vZ9QhJBm, 08 DeyBSXnTz7E, 11 Dego7pnB6Gs, 13 DeBiEEsszx-, 19 Dcd8DlfsVUw, 20 Dd8_uUkSVx_, 21 Dd74v-cSiSN, 25 Dc00aP-ypy_, 29 DZP6jIHyvg2.
- Duration median 18.04 s (range 15.07 to 70.33 s). Cuts median 1.0 (0 to 6). Single takes: 2 (#07, #25). Avg shot median 7.54 s. Voice: 1 of 9 (#29).
- Hard caveat: 9 is small, and 2 of them are inferred, not stated.

## 2. Prompt anatomy

Length (JSON, n=32): video prompt median 177.5 words (min 25, max 342). Image prompt median 79 words (16 reels with one). Guide Q5 quotes video median 198 (n=23) and image+video about 277 total.

Order of blocks, as the guide describes it (Part B sec 2.1, top prompts):
1. Starting-frame / image prompt, 30-130 words: scale contrast, costume materials, weather, "Animate forward from this exact image".
2. Time-coded beats, 150-260 words: windows of 2-5 s, each with a capitalised beat title, one physical action verb, one environmental reaction.
3. CAMERA block, 15-30 words: move, angle, shake timing, cut policy.
4. LIGHTING & PALETTE block, 15-30 words.
5. SOUND or AVOID/NEGATIVE footer, 10-25 words.

Vocabulary frequency (guide sec 2.2, n of 32 prompts): 
- Camera movement terms 28 (87.5%); particle/weather physics 28 (87.5%); lighting/atmosphere contrast 26 (81.3%).
- Style / realism / engine tags 24 (75%), e.g. "photorealistic IMAX", "3D cel-shaded anime sakuga", "ufotable lighting".
- Time-coded or numbered shots 16 (50%); separate first-frame image prompt 14 (43.8%); sound/foley cues 14 (43.8%).
- Multi-reference tokens (@Image1, [[image_1]]) 12 (37.5%); stated duration/cut count 11 (34.4%); negative/restraint lines 10 (31.3%).
- Camera terms in JSON camera_moves (reels with the keyword): pan 19, tilt 15, orbit/360/180 14, push-in 13, pull-back/crane 11, whip 8, handheld 6, zoom/snap 6, dolly 5, shake/judder 4, drone/FPV 4, static/locked 4, POV 2.
- Time-coded prompt flag (JSON): 20 of 32. Guide says 16 (see section 5).
- Materials/mood vocabulary: "wet stone, ash skin, silk dhoti, hammered bronze" (guide 8-block schema); "dark serious tone", "subtle film grain" (#19).

Tools named by creators (in-frame OCR or captions, not inferred): 
- Seedance 2.0 / 2.5: 5 reels (#11, #18, #23, #26, #27).
- Higgsfield: 1 (#26, UI header).
- Flora AI node canvas: 1 (#31).
- Nano Banana 2 (reference images): 1 (#27 caption).
- Topaz AI Proteus v4 (60 fps pass): 1-2 reels (caption).
- Xelta.ai / Syntx UI overlays: 1-2 (#18 watermark).
- Kling and Veo appear only in the guide's own analysis text, not as creator evidence.
- Our stack, as the guide names it: Nano Banana keyframes, MiniMax H3 / Wan2GP video.

## 3. Medians that matter

| Metric | All 32 | Realistic 9 | Notes |
|---|---|---|---|
| Reel duration | 20.97 s (B1 30.12, B2 15.16) | 18.04 s | JSON = guide |
| Cuts per reel | JSON median 3.0; guide table 2.5 | 1.0 | Guide text says "strict median 1.0"; conflict |
| Cuts per 10 s | 0.605 (guide) vs 1.0 (JSON median) | ~0.6 | conflict |
| Avg shot length | 10.24 s (guide table) vs 7.53 s (JSON) | 7.54 s | conflict |
| Single take (0 cuts) | 7 (JSON); 8 incl. #29 stitch (guide) | 2 | |
| Hook | Kinetic <2 s: 15; slow 0-3 s tableau: 10; weak: 7 (guide) | n/a | JSON has_hook = True for all 32, so unusable |
| Peak/impact time | JSON median 11.71 s | | roar or impact near 10-11 s in many reels |
| Subject speed (median) | 0.138 fh/s (0.086-0.260) | | MEASURED; use median, not p95 |
| Subject p95 | 1.133 fh/s | | inflated by cut-straddling frames (guide) |
| Camera moving >0.05 fh/s | B1 0.258; all 32 0.000 | | B2 value is a measurement bug |
| Shake | B1 median 0.0063 fh/s; 0.015-0.045 in 2-3 s impact windows | | MEASURED |
| Cut on beat (+/-1 frame) | 0.200 vs 0.175 chance; +/-0.5 frame 0.000 | | guide; JSON median 0.0 |
| BPM | JSON median 120.2 | | guide also shows ACF/IOI 120.2 / 143.6 |
| Speech | 3 of 32 real; 6 raw Whisper hits | 1 of 9 | |
| Integrated loudness | -14.0 LUFS median (-16.6 to -12.7) | | MEASURED |
| True peak | -0.5 dBTP median (-4.5 to +1.8); 11 of 32 above -1 | | |
| Loudness range | 4.25 LU median (0.8-12.2) | | |
| Dead silence >0.3 s below -50 dB | 0 reels | | continuous bed |
| Letterbox | B1 0.000; B2 0.147 | | B2 = tutorial UI |
| Burned-in text | B1 12 of 16 none; B2 16 of 16 prompt cards | | |

Other behaviours (counts from the guide):
- Speed ramps: explicit in 1 reel (#32: "40% on the transformation", "25% speed"). Otherwise slow-motion appears in prose only.
- Transitions: hard cuts dominate. Dissolves come from water wipes (#12, 5 windows at 0.88-1.33 s) and snow whiteouts that hide seams (#03, 8-12 s).
- Shake: confined to 2-3 s impact windows; buildup stays quasi-static.
- Sound: no narration in 29 of 32; native model SFX; a 2 s sub-bass buildup before each impact (guide sec 5).

## 4. Rules the guide proposes (SUMMARY #1-#11) and relevance to a realistic 3D switch

Relevance is my judgement, not measured.

| # | Proposed change | Matters for realistic 3D? |
|---|---|---|
| 1 | Reel 2 at 25-32 s with 3-5 cuts, or 55-60 s with 5-7 cuts and a 14-20 s hold | Yes. Realistic median is 18 s. Content decision |
| 2 | Video prompts 180-300 words, time-coded 2.5-3.5 s beats, no re-description of the image | Yes, the core change. Needs the canary A/B test first |
| 3 | Blocking caps: slow 0.14, walk 0.28 fh/s; pose change >=2.0 s; turn 90 >=2.0 s, 180 >=3.0 s; max 2 articulated figures | Yes. Limb morph is more visible on photoreal humans. The numbers come from mostly CGI reels, untested on photoreal |
| 4 | Drop beat-snap as a hard rule | Low |
| 5 | Keep -14 LUFS / -1 dBTP; LRA 4-5.5; no dead silence | Low |
| 6 | Sparse voice-over; climax = score + Foley | Product decision. Conflicts with our 3-language narration |
| 7 | Hook: kinetic <2 s, or extreme-scale tableau at frame 0 | Yes |
| 8 | One motivated camera move per shot, mostly <0.02 fh/s | Yes |
| 9 | Captions at y 62-68% with drop shadow | Owner call |
| 10 | Chain >14.4 s from exact last frame + character sheet + state block | Yes for continuous realism. Needs a test; Colab calls are restricted by your 2026-11-07 rule |
| 11 | 5-sheet bible, animatic gate, 8-block image schema, QA thresholds (SSIM_1s >=0.50 action / 0.68 hold, hist corr >=0.60, flash <=0.25) | Medium. The thresholds were not calibrated on photoreal grain |

Gaps the guide does not cover for realistic output:
- No photoreal rules at all: skin, lens, grain, lighting continuity on faces.
- The guide's own uncanny-valley advice is MODEL-tagged: a reveal "avoids the uncanny valley of animating a complex multi-armed ... character model in 3D" (Part A, #14 section, line ~704). A candidate hard rule: keep complex creatures or humans in silhouette or off-frame.
- Anti-morph evidence comes from CGI reels. Owner-facing rule: "The central deity/character MUST remain stationary ... while the camera orbits" (Part D sec 4, camera row 6). Plausible for photoreal, not tested.
- Part D sec 4: "Use one motivated camera move per shot. A camera move needs a narrative reason." (Infographic quote as cited by Gemini).

## 5. Conflicts and uncertainty

MEASURED vs MODEL vs PROMPT:
- Style split (section 1): JSON has no style flag; "photoreal" = creator prompt wording. No video was viewed.
- Guide medians vs its own JSON:
  - Strict cuts median 1.0 (text) vs JSON cuts_count median 3.0. JSON cuts_count matches the guide's "effective cuts" column, not strict cuts.
  - Shot length 10.24 s (table) vs 7.53 s (JSON avg_shot).
  - Continuous takes 8 (text) vs 7 (JSON).
  - Time-coded prompts 16 (text) vs 20 (JSON).
  - Image prompts 14 (text) vs 16 (JSON).
  - Video prompt present 22-23 (text) vs 32 (JSON; all nonzero, min 25 words).
  - Hook detector fires 15 (text) vs has_hook True 32/32 (JSON).
- Gemini's summary says its numbers "match our measured files" (median 0.605 cuts/10 s). The JSON gives median 1.0 cuts/10 s. That validation claim does not reproduce.
- Batch 2 sub-window cuts: strict detector shows 0; sensitive detector shows many. Guide ruled sensitive right (MEASURED + OCR). Batch 2 camera motion 0.000 is a measurement bug (guide admits). Treat B2 camera numbers as unreliable.
- Speech: Whisper 6 raw hits vs 3 real (guide reconciled by transcript). Guide text also says "29 of 32 reels have no speech" and "0 of 32 use voice-over", which are consistent with 3 real.
- Reel 30 (table #30): prompt and rendered video disagree. Visual timings come from measurement only.
- Subject p95 (1.133) is cut-contaminated. Use the median.
- top_three_steals are Gemini prose, not measurements.

## 6. Ten questions for the owner

1. Is "realistic" defined by prompt wording (9 reels, 2 inferred) or by a visual review of the videos first?
2. Approve a canary A/B on one realistic shot: current 25-40 word prompt vs a 260-300 word time-coded prompt?
3. Realistic cut rhythm: 3-5 cuts per 25-32 s (guide), or keep ~7 s cuts?
4. Accept 14-20 s single takes via last-frame chaining, knowing identity drift is the main failure mode?
5. Voice on realistic reels: keep spoken narration, or sparse hook lines with score and foley (guide)?
6. Burned-in captions on realistic frames yes or no? 12 of 16 Batch 1 reels have none.
7. Adopt the 0.14 / 0.28 fh/s caps for photoreal human characters before testing them?
8. Include Seedance-class video models in the test set? Creators named Seedance in 5 reels. Note the paid-call rules.
9. Use the 8-block image schema for realistic keyframes, and recalibrate the SSIM / histogram QA thresholds for film grain?
10. Make "keep complex creatures or humans in silhouette or off-frame" a hard rule?

Note: this research made no paid calls, no downloads, and no edits outside this file.
