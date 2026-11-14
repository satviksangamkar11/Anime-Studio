# Google Flow prompting techniques (images + video), for the mythology reels
Date: 2026-11-14. Author: haiku-flowtech (research only; no Flow, no model, no login, no download).
Legend: [OFFICIAL] = Google page fetched. [SECONDARY] = third-party or search snippet. [OURS] = our proven rule (file cited). [UNVERIFIED] = not in a fetched page.
Caveat: WebFetch returned small-model summaries of pages, not verbatim text. Quotes are short and marked. Re-check any rule before it becomes a hard gate.

## Sources
Fetched (9):
1. https://support.google.com/flow/answer/16894016?hl=en (Flow ingredients / prompting) [OFFICIAL]
2. https://support.google.com/flow/answer/16353334?hl=en (Create videos in Flow) [OFFICIAL]
3. https://support.google.com/flow/answer/16352836 (Flow models and features) [OFFICIAL]
4. https://blog.google/technology/ai/flow-video-tips/ (5 tips for Flow; 2025, dated) [OFFICIAL blog]
5. https://blog.google/innovation-and-ai/models-and-research/google-labs/flow-refine-videos/ (refine tools) [OFFICIAL blog]
6. https://blog.google/products/gemini/prompting-tips-nano-banana-pro/ (Nano Banana Pro tips) [OFFICIAL blog]
7. https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana [OFFICIAL]
8. https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 [OFFICIAL]
9. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/generate-videos-from-first-and-last-frames [OFFICIAL API docs]
Not fetched: https://labs.google/fx/tools/flow/faq (redirects to support.google.com/flow; redirect not followed). Search snippets only: Leonardo, Replicate, Atlas Cloud, Substack/SEO guides [SECONDARY, not used for hard rules].

## (a) Prompt structure that works in Flow images
[OFFICIAL, NB guide] Text-to-image: "[Subject] + [Action] + [Location/context] + [Composition] + [Style]". With references: "[Reference images] + [Relationship instruction] + [New scenario]". Say what each reference supplies (pose, style, background). Write narrative sentences, not keyword lists. Start with a strong verb.
[OFFICIAL, Flow] Be specific about subject, action, environment, lighting, style. Text must complement the visual inputs, not contradict them. Refer to each ingredient by name and say how it should appear.
[OURS] Reel keyframe format (anime_studio_merge/flow/generated/kalika_puran_bhag1 jobs; REEL2_KEYFRAME_A_PROMPTS_2026-11-12.md):
  1. style prefix (fixed text from bible style_lock.prefix)
  2. exact people count + "(attached CHAR-NAME)" + look sentence
  3. setting sentence (fixed ENV text)
  4. shot sentence (action from the shot script, t=0 positions only for a start frame)
  5. screen positions
  6. "Show only these people, no extra people, no creatures"
  7. light sentence
  8. aspect sentence ("Portrait 9:16 frame, vertical picture.")
  9. "Full-frame picture, edge to edge. Mouths closed. No text, no letters, no logo, no halo."
Rule: positive phrasing ("empty street", not "no cars") [OFFICIAL, NB guide]. Our "no ..." tail lines are a known weak spot (MISTAKES Q4); use "only these ..." wording instead, and verify by eye [OURS].
Length: no official limit for Flow prompts [UNVERIFIED]. Nano Banana 2 input context 131,072 tokens, Pro 65,536 [OFFICIAL, NB guide]. Keep our prompts short enough to read at a glance; long job prompts caused 5-8 resubmits (MISTAKES F4).
Text in image: quote the exact words; name font, weight, colour, position [OFFICIAL, NB guide]. Our rule: no text in pictures at all (style lock).

## (b) Character sheet prompt template
[OURS] Order: identity master first (name it CHAR-X in Flow with the exact chip title) -> turnaround -> acting sheet -> action poses -> costume detail -> style chip sheet -> place plates. Each sheet accepted before the next. Sheets are 16:9 landscape.
Template: "[STYLE PREFIX]. Character sheet of [NAME]: [look: age, build, skin, hair, costume, props with hand held]. [Pose/view]. Plain background, no other people, no text, no props not listed."
[OFFICIAL] Subject references on a plain or segmented background [Flow help]. Keep style and location references free of extra subjects [Flow help]. Keep the look consistent across all ingredient images [Flow help].
[OURS, owner 2026-11-08] Always download characters and sheets at 2K (memory: granthstudio-save-2k) [OURS].
[UNVERIFIED] Exact number of ingredients per prompt in current Flow. The Flow blog (2025, Veo 2 era) says up to three ingredients per prompt [OFFICIAL blog, dated]. Our jobs attach up to 4-5 chips in image mode; confirm the limit in the UI before each new set.

## (c) Plate / environment template
[OURS] Place plate = 16:9 landscape, no people, fixed palette. Name it ENV_<PLACE> in Flow, one exact chip title.
Template: "[STYLE PREFIX]. Empty [place]: [key architecture/landmarks, fixed colours], [time of day and light], no people, no creatures, no text."
[OFFICIAL] Location references must avoid extra subjects unless intended [Flow help]. Use "empty street" wording, not "no cars" [OFFICIAL, NB guide].
Pillars: the Brahma-sabha pillars belong to ENV_BRAHMA_SABHA; never prompt or fail against them (blot RULE 25) [OURS].

## (d) Edit / rework prompt template (edit-first rule)
[OFFICIAL, NB guide] Say what changes and what stays the same. Be explicit that other elements are kept. Iterate with short follow-up prompts; conversational edits beat new long prompts.
[OURS, blot RULE 25; IMAGE_SYSTEM_FULL section 4] Rework = EDIT, not regenerate: attach ONLY the best finished picture of the same shot (or a neighbour frame) as the single chip. Type a short exact change list:
  "Change only <defect>. Keep everything else exactly the same: <pose, props, background, style>."
  or "same <shot>, make these exact changes only: 1) ... 2) ... 3) ..."
Do not stack the long job prompt on a rework. Regenerate only when identity, age, framing or pose is wrong (job prompt + one REGEN_SENTENCE, replaced not stacked).
Model: first pass Nano Banana 2.1 x2; reworks Nano Banana Pro (owner exception, one chip) [OURS, RULE 25].
Do NOT ask for one open and one closed eye: Flow draws a wink. Make both eyes closed in 1A [OURS, RULE 25].
[OFFICIAL, Flow refine blog] Doodle prompting: mark the image; Flow puts the marks into the frame [OFFICIAL]. Insert/remove via the pencil icon on a clip [OFFICIAL]. Object removal is experimental [OFFICIAL].

## (e) Video prompt template (Flow video / Veo / first-last frame)
[OFFICIAL, Veo 3.1 guide] Formula: [Cinematography] + [Subject] + [Action] + [Context] + [Style & ambiance]. Audio separately: dialogue in quotes ("A woman says, '...'"), "SFX: ..." and "Ambient noise: ...".
Camera words [OFFICIAL]: dolly, tracking, crane, aerial, slow pan, POV; wide, close-up, extreme close-up, low angle, two-shot; shallow depth of field, wide-angle, soft focus, macro, deep focus. Lighting: "single beam of afternoon light through a dusty window"; "golden hour backlighting" [OFFICIAL, NB guide].
Negatives: describe the wanted state instead of "no X" ("a desolate landscape with no buildings or roads" is the example given) [OFFICIAL]. Veo API also has a negative-prompt field [OFFICIAL, API docs]; the Flow UI field is [UNVERIFIED].
First and last frame [OFFICIAL]: describe the action or transition between the frames; use complementary frames so the camera has a clear path; keep speech short (fits 8 s).
Vertex API limits [OFFICIAL, API docs]: first frame JPEG or PNG only; duration 4, 6 or 8 s; 16:9 or 9:16; 720p default, 1080p; 1-4 outputs per request; optional last frame.
Omni Flash 1.2 in Flow [OFFICIAL, models page]: 3-10 s free, 3-15 s paid; text, frames, ingredients, video-to-video editing; both aspect ratios. Veo 3.1 Lite: 4/6/8 s, text and frames; ingredients 8 s only. Veo 3.1 Fast and Quality: retire 2026-12-05 (see open question 6).
Our rule: H3 video route is NOT Flow Veo. Start/end keyframes are our pictures; B is an EDIT of A when the shot needs two frames (blot RULE 52(4), RULE 25). The end frame must be reachable within the shot time (blot RULE 52(3)).

## (f) Consistency tricks (ranked)
1. One reference sheet per character, accepted in order, one exact chip name per character (CHAR-X). Attach only the job's chips, in order, and screenshot the chip list before submit [OURS, RUNBOOK; OFFICIAL: consistent look across ingredients].
2. Rework as a single-reference edit with a change list; never a fresh long prompt [OURS, RULE 25]. Gemini tip: when drafting a series, tell the model to repeat essential details from earlier prompts [OFFICIAL, Flow blog].
3. Name roles for each reference ("image 1 gives the face, image 2 the costume") [OFFICIAL, NB guide]. Use @Name to reference characters in Flow [OFFICIAL, Flow help].
4. A/B of one shot: design A and B together; B = edit of A with a written change list [OURS, RULE 25, MISTAKES F2].
5. Neighbour chips: attach the previous/next accepted frame for continuity; drop the chip when the job changes position or light [OURS, IMAGE_SYSTEM_FULL section 8].
[SECONDARY] Claims of percentage consistency (93%, 95%+) in SEO guides are unverified; do not quote them.

## (g) Our routine and mistakes to avoid
Routine (proven, Anime Studio, IMAGE_SYSTEM_FULL.md + RUNBOOK_KEYFRAMES.md):
- Data first: style bible -> series file (owner approves) -> sheets accepted in order -> spec -> jobs built -> settings checked (model chip, x2, aspect, credits 0).
- Phase 1 per job: attach chips with exact-title rule; paste job prompt; submit x2; open tiles; NVIDIA review (advisory) + full-size check by Claude; keep or fix (edit first); rename to exact title; queue; progress line.
- Phase 2: download 2K Upscaled only after owner OK; in-page hook + save_dl.py; collect by exact title.
- Watermark: LaMa on every final; keep __final.png; never let the watermarked file into a glob.
- Tabs: own tab per agent, tabId on every browser action, close finished agents' tabs (about 9-tab cap).
- Settings: check model, count and aspect before first job and after every reload or PC restart (Flow resets them).
Mistakes (cost known, MISTAKES_AND_LESSONS.md, blot.md):
- Account and URL: jobs launched in the wrong Google account; the R1 project opens only via /u/1/ (blot line 254; memory reference_flow_account_u1). Check the URL and account before launching any agent (M6). CONFLICT: RUNBOOK_KEYFRAMES.md uses flow.google.com/project/9d936443... with no /u/1/. Resolve before next run.
- Tab accident: one agent acted without tabId and renamed the whole project (F6).
- Chips: @ picker showed OLD- tiles beside the exact name; wrong picks (F5). Retire first, one tile per title, rename then reload and re-read.
- 2K download: clicked a menu at a wrong x coordinate; four agents got null captures for 20+ minutes (F7). Find the ref or screenshot before each click.
- Sign-in: project signed out in the pane; three agents stalled while reporting "done" (F8).
- Regenerating with long prompts (F4): 5-8 submits per tile. Use single-reference edits.
- Keyframes accepted from small thumbnails (F1); check every kept picture at full size.
- Start/end mismatch: A and B made as separate generations (F2, 8A vs 8B). Make B an edit of A.
- Prompt drift: keyframe contradicted the shot script (Q5, W7). Check each picture against the script's pose and count lines.
- Stale clips: sent renders built from old keyframes (W5). State which keyframes each clip used.
- Trusting agent text: reported "tile could not be opened" without looking (Q8). Verify against the picture.
- Usage limit: agent stalled on the Flow usage limit; relaunch, never switch model silently (RUNBOOK section 8).
- Reel 1 and Reel 2 share one Flow project (REEL2_PROBLEMS P-12): wrong-tile picks possible. Verify title + edit id before every Flow action; plan one project per reel.

## (h) Open questions (10)
1. Does a Flow edit keep the same tile id and history? IMAGE_SYSTEM_FULL says an edit replaces the tile picture; the F1 audit says edits and regenerations were filed under v01 with no lineage. Confirm in UI before relying on the log.
2. Exact chip limit per image prompt in current Flow (we use 4-5 chips; the blog's "three" is for Veo 2). [UNVERIFIED]
3. Correct R1 Flow URL: /u/1/ (blot, memory) or no /u/1/ (RUNBOOK). Decide one and fix the runbook.
4. Outputs per submit: x2 is our rule; is x4 or x1 allowed for Nano Banana Pro edits, and what does each cost in credits? [UNVERIFIED]
5. Credit cost per Nano Banana Pro edit vs 2.1 on our plan; the owner's "credits 0" check does not say what a rework costs. [UNVERIFIED]
6. Veo 3.1 Fast and Quality retire 2026-12-05. Do we use any Flow Veo at all, or only H3 (Colab)? If Veo is used, pick Omni Flash 1.2 or Veo 3.1 Lite before that date.
7. Does the Flow UI accept JPEG for frames and chips, or PNG only (API says JPEG and PNG for Veo, examples use PNG for Omni)? [UNVERIFIED for UI]
8. Is there a seed or negative-prompt field in the Flow UI? API has both; UI unknown. [UNVERIFIED]
9. Does the in-page 2K download hook still work after Flow UI changes? Last proven 2026-11-08; re-test on one tile before a batch.
10. Text in image: do the Nano Banana models keep exact words reliably for titles/signs? Our style lock forbids text, so this only matters if we add captions in-picture. [UNVERIFIED]

## Problems found while writing this
- The sheet has no official Flow prompt-length rule; limits are our practice, not Google's.
- Labs FAQ (the best ingredient guidance) did not load; Flow help pages gave the same points but were thin.
- Two conflicting Flow URLs in our own notes (question 3).
