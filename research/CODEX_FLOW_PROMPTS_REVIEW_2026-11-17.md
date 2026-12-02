OpenAI Codex v0.163.0
--------
workdir: D:\aai work\anime_studio_merge
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a1e58c-f742-70f2-bdb6-a26d81980624
--------
user
READ-ONLY review. Do not edit any file. Cross-verify the prompts in D:\aai work\anime_studio_merge\research\FLOW_PROMPTS_REEL3_REPLAN_2026-11-17.md against the owner's FULL request (below, verbatim, speech-to-text so some words are garbled) and against the Flow rules in D:\aai work\anime_studio_merge\research\FLOW_PROMPTING_TECHNIQUES_2026-11-14.md (sections (e) video template and (f) consistency) and Google's "Create videos in Flow" help (frames-to-video: start frame, describe the action, text must match the frame and not contradict it; ingredients: describe how each should appear; keep location/style refs free of extra subjects).
Project context for consistency: character look sheets are in C:\Users\Satvik\reel3_masters (Kamadeva KAMADEVA_FROZEN_owner_sheet, Brahma BRAHMA_FROZEN_*, Daksha/Rati in sheets_native_clean). Era rule: ancient Vedic-Puranic India, no domes, no pointed/cusped arches, no palaces. Owner shot list: D:\aai work\anime_studio_merge\research\REEL3_REPLAN_SHOT_LIST_2026-11-17.md.

OWNER REQUEST (verbatim):
"First scene should be interactive. Kamdeva and Arati Hans are separate. Give me the start frame and do not give the end frame, just describe properly. They should hold hand and visually something good should happen because that is the first scene. It should be dramatic and good enough. Okay. So for the fourth scene, in place of arrow, what I want to do is, in place of arrow, I want a 3D model of Kamdeva come from scratch, as from a void, and it rotates. So you understanding, it's something futuristic kind of good. So prompt properly, ask the codecs as well, the coding examples are giving, okay, full prompt as the user's request to cross verify all the prompts and everything. Okay, the same lotus in the stars I do for the fifth scene. I want 3 eyes of TV, that's it, nothing else, 3 eyes of TV. Okay, in place of that lotus, 8A we have to regenerate because it is very different, it is not following the consistency. Most important thing, the consistency is really important. For the regeneration I am going to use the flow, that's why understand properly once you read the documentation as well of the flow. Rest 12A, I don't see any problem, but give me a 12A, I will confirm if any problem. Only the 12A field."

Questions: (1) For each of the 4 shots, does the prompt do exactly what the owner asked (shot 1: start frame with the two SEPARATE, they hold hands, something good and dramatic happens, no end frame; shot 4: 3D model of Kamadeva builds from a void and rotates, futuristic; shot 5: the lotus replaced by "3 eyes of TV" and nothing else; shot 8A: consistent Daksha)? (2) My reading of "3 eyes of TV" = the three eyes of the Devi (Yoganidra): is that the most plausible reading, or is another reading (e.g. Shiva's three eyes, Devi) more likely? Say which and why. (3) Check each prompt against the Flow rules: structure, positive wording, contradictions between start-frame text and video text, anything that would break frames-to-video, length, audio lines, 8 s feasibility of the action. (4) Era/consistency problems. (5) List concrete fixes as exact replacement sentences. Reply in max 40 short lines.

codex
I’ll read the four-shot prompt draft, the specified Flow guidance, and the shot list, then compare the exact wording against your checklist. I’ll keep this read-only and use the referenced owner sheets only if they’re accessible in the current workspace.
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -Raw 'research/FLOW_PROMPTS_REEL3_REPLAN_2026-11-17.md'; Get-Content -Raw 'research/FLOW_PROMPTING_TECHNIQUES_2026-11-14.md'; Get-Content -Raw 'research/REEL3_REPLAN_SHOT_LIST_2026-11-17.md'" in D:\aai work\anime_studio_merge
 succeeded in 374ms:
# Flow prompts for the 4 replanned Reel 3 shots (2026-11-17)
Rules used (from Google's Flow help "Create videos in Flow" + our research/FLOW_PROMPTING_TECHNIQUES_2026-11-14.md + owner order):
- Flow video mode = Video > Frames (start frame only, NO end frame, owner order). The text describes the action from the start frame on; it must match the picture and never contradict it.
- Prompt order (Veo 3.1 guide): [Cinematography] + [Subject] + [Action] + [Context] + [Style and ambiance]; then "SFX:" and "Ambient noise:" lines. No dialogue (narrator is laid in post).
- Positive wording only ("an open clearing of flowering trees", not "no buildings"). Era: ancient Vedic-Puranic India, timeless, natural; no domes, no arches, no palaces.
- 9:16 portrait, 8 s (Veo 3.1 Lite/Fast: 4, 6 or 8 s) or Omni Flash 3-15 s. Make 2-4 outputs and pick the best; the clip must END on a finished action.
- Consistency: the start frame carries the identity (made from the frozen character sheets). Alternative if the face drifts: Video > Ingredients with the same sheets, one action sentence.
Common style line (put at the end of every video prompt): "Dark mythological 2D anime style, cel-shaded, hand-drawn ink lines, painted depth, Solo Leveling and Demon Slayer influence, rich colour, stable faces and proportions in every frame."

---
## SHOT 1 (001): Kamadeva and Rati come together, hold hands, something beautiful happens
### Start frame (Flow image, Nano Banana Pro, portrait 9:16; chips: KAMADEVA frozen sheet, RATI body sheet)
"Dark mythological 2D anime style, cel-shaded, hand-drawn ink lines. Portrait 9:16 frame, vertical picture. Two people stand SEPARATE, about four metres apart, in an open clearing of flowering champaka and ashoka trees beside a still lotus pond at sunrise, wide shot. On the left third of the frame stands Kamadeva (attached Kamadeva sheet): young, muscular, dark curly hair, small golden crown, flower garland, flower bow slung on his back, his right hand reaching out toward Rati, longing hopeful face. On the right third stands Rati (attached Rati sheet): young woman, gold saree, hair in a bun, her left hand reaching out toward him, loving eyes. Between them an empty path of soft petals. Show only these two people. Golden pink sunrise light from behind, soft mist. Full-frame picture, edge to edge. Mouths closed."
### Video prompt (Frames to video, start frame only, 8 s, 9:16)
"Wide shot, slow dolly-in, camera then rises slightly. Kamadeva (left) and Rati (right) from the start frame walk toward each other along the petal path with soft smiles and meet in the centre; at 4 seconds they take each other's hands and hold them together at their chests. At that moment golden-pink light blooms outward from their joined hands in a ring, every flowering tree in the clearing bursts into full bloom in a wave that spreads outward, and thousands of glowing petals lift and swirl around the couple in a slow spiral. The couple stay holding hands, looking at each other, as the petals settle. Open clearing of flowering trees, lotus pond, sunrise. Dark mythological 2D anime style, cel-shaded, hand-drawn ink lines, painted depth, Solo Leveling and Demon Slayer influence, rich colour, stable faces and proportions in every frame. SFX: soft footsteps on petals, a warm chime when their hands meet, a gentle rising bloom shimmer. Ambient noise: morning birdsong, light breeze."
Ends: held hands, petals settling (finished action).

---
## SHOT 4 (004): a 3D model of Kamadeva builds itself out of a void and rotates
### Start frame (Flow image EDIT of the existing Brahma 004 picture; chip: Brahma body sheet + the 004 frame; model Nano Banana Pro)
"Same shot, make these exact changes only: 1) remove the glowing lotus and the arrow from his hands, his two hands rest open and empty at his chest; 2) in the air in front of him, a small perfectly black circular void floats, edged with thin cyan light; 3) keep Brahma exactly the same: three crowned white-bearded faces, worried brow, cream robe, the Brahmaloka hall behind him, same lighting and style."
### Video prompt (Frames to video, start frame only, 8 s)
"Medium shot, locked camera with a very slow push-in. The black void in front of crowned Brahma (start frame) pulses and a futuristic 3D model of Kamadeva builds itself out of it: first a glowing cyan wireframe made of points of light, then solid cel-shaded surfaces fill in (dark curly hair, small golden crown, flower garland, muscular body, flower bow), like a hologram. The finished 3D model floats upright and rotates slowly through a full turn, showing its front, side and back, while thin cyan scan lines run over it. Brahma watches it with a worried, deep frown and lowers his eyes. At the end the model flickers, breaks into drifting sparks and the void closes. Interior of Brahmaloka, deep blue shadow, cyan and gold light. Dark mythological 2D anime style with a clean futuristic hologram effect, cel-shaded, hand-drawn ink lines, stable faces and proportions in every frame. SFX: low digital hum, rising scan chime as the model forms, soft crackle as it dissolves. Ambient noise: deep quiet hall resonance."

---
## SHOT 5 (005): the three eyes of the Goddess in the stars (in place of the lotus)
(Assumption: "3 eyes of TV" = the three eyes of the Devi, Yoganidra: two glowing white eyes and the third eye on the forehead. Nothing else in the sky.)
### Start frame (Flow image EDIT of the existing 005 picture; chips: plate 005 and the Brahma body sheet; Nano Banana Pro)
"Same shot, make these exact changes only: 1) the glowing star-lotus in the sky is gone; the starry night sky is empty and open between two plain round golden pillars; 2) there is NO arch over the sky; 3) keep Brahma exactly the same, crowned, looking up, blue lotus and scroll in his hands, same pillars, clouds and light."
### Video prompt (Frames to video, start frame only, 8 s)
"Medium-wide shot, slow upward tilt following Brahma's gaze. Crowned Brahma (start frame) looks up at the starry night sky between the two golden pillars. Stars brighten and join with thin lines of light into three glowing eyes of the Goddess, a pair of luminous white eyes side by side and a third eye above them at the centre, floating in the stars. The three eyes slowly open and glow, then stay glowing; nothing else appears in the sky. Brahma stares up in awe. Open starry sky, blue and purple clouds, golden pillars, soft cyan star light. Dark mythological 2D anime style, cel-shaded, hand-drawn ink lines, painted depth, stable faces and proportions in every frame. SFX: a rising shimmer as the stars join, a deep soft hum when the eyes open. Ambient noise: faint celestial wind."

---
## SHOT 8A (008A): Daksha meditating on the Milky Ocean shore (consistency is the priority)
### Start frame (Flow image, Nano Banana Pro, portrait 9:16; chips in this order: DAKSHA body sheet, the 006S frame of Daksha's face, ENV ocean-dawn)
"Dark mythological 2D anime style, cel-shaded, hand-drawn ink lines. Portrait 9:16 frame, vertical picture. Medium-wide shot of Daksha (attached Daksha sheet and Daksha face picture; his exact face, grey-black beard, hair in a topknot, saffron robe, rudraksha beads, white ash lines on his arm and forehead, same age and build as the sheet) sitting cross-legged in meditation on the pale dawn sand of the Milky Ocean shore, eyes closed, hands resting in his lap, a small golden water pot beside him. Behind him a large banyan tree and a small thatched hermit hut; the milky white ocean with gentle waves and a pale golden sunrise behind. Show only Daksha. Soft golden light. Full-frame picture, edge to edge. Mouth closed."
### Video prompt (Frames to video, start frame only, 6 s)
"Medium-wide shot, slow push-in. Daksha (start frame) sits perfectly still in meditation, breathing gently, his robe and a few strands of hair moving in the sea breeze. Soft white waves slide up the sand beside him and pull back, banyan leaves drift down, and the pale sun rises slowly behind the milky ocean until its light glows on his calm face. Dawn shore of the Milky Ocean, banyan tree, thatched hut. Dark mythological 2D anime style, cel-shaded, hand-drawn ink lines, painted depth, stable face and proportions identical to the start frame in every frame. SFX: gentle wave wash, a faint temple-bell shimmer at sunrise. Ambient noise: sea breeze, distant birds."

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

# Reel 3 replan: every scene and the exact shots (2026-11-17)
Owner screenshots (research/reel3_replan_refs/OWNER_SCREEN_*) = the 5 visuals being replanned. Board: reel3_replan_refs/REPLAN_BOARD.png (screenshot + proposed ref images per shot).
Rules for every new shot: ancient Vedic-Puranic India (no domes, no pointed/cusped arches, no palaces), no stray props, one simple action that FINISHES before the clip ends, lips closed unless the line is spoken, 3-year-old readable.

| # | Scene | Status | Simple line (narrator unless named) |
|---|-------|--------|------|
| 1 | 001 Kamadeva + Rati | NEW SHOT A | This is Kamadeva, the god of love. His flower arrow makes hearts fall in love. |
| 2 | 002S Shiva meditating | keep | Shiva sat very still. He did not want a wife. |
| 3 | 003 Brahma worried | keep | Brahma, who makes the world, was worried. |
| 4 | 004 Brahma + arrow | NEW SHOT B | Even Kamadeva might not be able to help. |
| 5 | 005S lotus of stars | NEW SHOT C (small change) | Then Brahma thought of the Goddess. |
| 6 | 006R Brahma and Daksha meet | keep | He told Daksha: |
| 7 | 006S Brahma speaks | keep | Brahma: "Pray to her." |
| 8 | 007 Daksha at the fire | DROP (extra scene) | |
| 9 | 008A Daksha on the shore | NEW SHOT D | Daksha prayed and prayed... |
| 10 | 008B Daksha's glowing heart | keep | ...for a very long time. |
| 11 | 009 Mandara mountain | keep | Brahma went to the mountain. |
| 12 | 010 Brahma praying, 4 seasons | DONE (owner's crowned clip, watermark removed) | He prayed for a hundred years. |
| 13 | 011 Brahma's prayer | keep | Brahma: "Mother of the world, please help!" |
| 14 | 012A Yoganidra arrives on the lion | NEW SHOT E | The Goddess came, riding a lion! |
| 15 | 013B Brahma bows | keep | Brahma: "I bow to you!" |
| 16 | 014 Yoganidra speaks | keep | "What do you want, Brahma?" |
| 17 | 015A Brahma's plea | keep | "Please make Shiva marry." |
| 18 | 016A Yoganidra answers | keep | "I will help." |
| 19 | 016C EXPANSION + LION ROAR (must keep) | keep, last-frame hold | (no words) her power grows big, big, BIG |
| 20 | 016B Shiva, the question | keep | Will it work? |
Dropped for good: 007, 012B, 015B. 19 clips remain, about 100 s.

## The five new shots (exact)
### A. 001 Kamadeva (about 6 s, 9:16, medium two-shot, slow push-in)
Screenshot 5 shows the problem: the bow hangs low and a huge petal covers it. New: Kamadeva lifts ONE glowing pink flower-arrow up in front of his chest, held crosswise in both hands, it pulses pink light; Rati beside him looks at it and smiles; petals fall BEHIND them only, never across the lens. Background: flowering grove at sunrise, NO arches, NO domes. Ends with the arrow glowing brightest (finished action). Refs: owner screen 5, KAMADEVA frozen sheet, RATI sheet. Needs a NEW start picture (garden env E0 has cusped arches and domes: do not use as is).
### B. 004 Brahma worried (about 6 s, medium close-up)
Screenshot 4: crowned Brahma facing camera, cupped hands. New: remove the lotus and the ice. Kamadeva's pink flower-arrow floats in front of his hands, glows, then goes dim grey and sinks away; Brahma lowers his eyes, brow worried. Ends with the arrow gone and Brahma looking down. Refs: owner screen 4, Brahma body sheet, Brahmaloka env E2, plate 004. Start picture: the screenshot 4 frame 1 with the lotus removed.
### C. 005 Lotus of stars (about 7 s)
Screenshot 3 works; the only fault is the pointed cusped arch over the sky. New: same shot, but two plain round pillars with an open starry sky and no arch. Brahma looks up, the star-lotus lights up fully. Refs: owner screen 3, plate 005, stage env E6.
### D. 008A Daksha on the shore (about 4.5 s, wide-to-medium, slow push-in)
Screenshot 2: good Daksha and waves, wrong palace. New: Daksha cross-legged on the dawn sand of the Milky Ocean, water pot beside him; behind him a banyan tree and a small thatched hermit hut; NO palace, NO domes; waves slide in; sun rises. Ends with the sun clearing the horizon. Refs: owner screen 2, Daksha body sheet, ocean-dawn env E4. Needs a new start picture.
### E. 012A Yoganidra arrives (about 6.5 s)
Screenshot 1 is the look to keep: Yoganidra on the cosmic lion, flaming sword, lotus, black eclipse halo. Fixes: plain golden rays on the mandala (no letters); lion walks to camera with a low growl. The big ROAR is saved for scene 19 (expansion). Refs: owner screen 1, Yoganidra master sheet, 016C start frame, stage env E6.

## Open questions for the owner
1. Screenshots 1 and 3: was anything wrong beyond what I wrote (the mandala letters, the pointed arch)?
2. Roar: only in the finale (scene 19), or also when she arrives (scene 14)?
3. OK to drop 007?


web search: 
web search: https://support.google.com/flow/answer/16353334?hl=en
codex
1. **Shot 1 — mostly matches.** The start frame shows Kamadeva and Rati apart; the video brings them together, has them hold hands, and makes a visible dramatic change. There is no end frame. “Arati Hans” appears to mean **Rati**, consistent with the named sheet and shot list.
2. **Shot 1 fix:** It stacks too many actions for 8 seconds: walking, meeting, hand-holding, a light burst, mass blooming, swirling petals, then settling. Replace the action with: **“Kamadeva and Rati walk toward each other, meet at the center, and clasp hands. A warm golden-pink glow blooms from their joined hands as petals rise and spiral around them; they remain holding hands while the petals settle.”** Consider using the shot list’s 6-second duration only if you trim this further.
3. **Shot 4 — matches the core request, with caveats.** The model assembles from a void and rotates, but the Brahma scene framing makes it less clearly a standalone “3D model of Kamadeva.” A full rotation, dissolution, and closing void are too many beats for the 8-second prompt; the shot list’s target is about 6 seconds.
4. **Shot 4 fix:** Replace the action passage with: **“In front of Brahma, points of cyan light assemble into a clearly three-dimensional model of Kamadeva, with his dark curls, small golden crown, flower garland, and flower bow. The finished model makes one slow rotation and holds facing forward.”** This keeps the 3D subject distinct within the anime scene and lets the action finish.
5. **Shot 5 — mostly matches.** It replaces the star-lotus with three eyes and keeps Brahma in the scene. “Nothing else in the sky” is clear in intent, though the start-frame edit should describe the desired open sky affirmatively. The shot list targets about 7 seconds, not 8.
6. **“3 eyes of TV” reading:** **Devi’s three eyes is the likeliest intent** in this context: the preceding line names the Goddess, and Yoganidra is the Goddess in the surrounding shots. Shiva’s third eye is also a familiar association, so naming Devi in the prompt is important to avoid that ambiguity.
7. **Shot 5 fix:** In the start-frame edit, replace “there is NO arch over the sky” with: **“The two plain round pillars frame open starry sky, with no structure spanning above them.”** In the video, replace “three glowing eyes of the Goddess” with: **“Exactly three luminous eyes of Devi form among the stars: two side by side and one centered above them; the open sky contains only these eyes.”** This names Devi and makes the count explicit.
8. **Shot 8A — Daksha’s described look is internally consistent with the stated sheet details**, but I can’t verify the sheet or ENV image itself here. The prompt attaches both a body sheet and a face image; say which supplies the body/costume and which supplies the face. Confirm the ocean-dawn reference contains no extra subjects, as Flow advises for location/style references.
9. **Shot 8A timing and consistency:** The draft uses 6 seconds versus the shot list’s roughly 4.5 seconds, and combines breathing, moving robe and hair, waves, falling leaves, and a rising sun. That is a busy clip; a sun visibly rising during a short shot may also be hard to convey.
10. **Shot 8A fixes:** Replace the reference description with: **“Use the Daksha sheet for his body, robe, beads, and markings; use the 006S image only for his face.”** Replace the action with: **“Daksha remains seated in meditation as gentle waves move beside him and dawn light gradually brightens his calm face.”** If matching the shot list, set the clip near 4.5 seconds and use a start image with the sun just below the horizon.
11. **Flow checks:** All four video prompts broadly follow cinematography → subject → action → context → style, with separate SFX and ambient lines. They have no spoken dialogue, consistent with the draft’s post-laid narration plan. The start-frame descriptions generally agree with the video’s opening state; the edits should still be checked against the actual images before generation.
12. **Rules and era:** “NO arch” is the clearest avoidable negative; describe the open sky instead. Brahmaloka hall and plain pillars are not inherently anachronistic under the stated rule, but check the actual hall/reference for domes, pointed arches, or palace features. The futuristic hologram is an intentional style exception; explicitly keep it as a 3D hologram in the established anime scene.
13. Google’s help says prompts should specify subject, action, environment, lighting, and style; frames text should describe the action or transition; prompt text should complement, not contradict, visual inputs; and location/style references should be free of extra subjects. [Create videos in Google Flow](https://support.google.com/flow/answer/16353334?hl=en)
14. The draft’s “no official prompt-length limit” note is consistent with the cited research; the main concern here is **action density**, not word count.
tokens used
34,089
1. **Shot 1 — mostly matches.** The start frame shows Kamadeva and Rati apart; the video brings them together, has them hold hands, and makes a visible dramatic change. There is no end frame. “Arati Hans” appears to mean **Rati**, consistent with the named sheet and shot list.
2. **Shot 1 fix:** It stacks too many actions for 8 seconds: walking, meeting, hand-holding, a light burst, mass blooming, swirling petals, then settling. Replace the action with: **“Kamadeva and Rati walk toward each other, meet at the center, and clasp hands. A warm golden-pink glow blooms from their joined hands as petals rise and spiral around them; they remain holding hands while the petals settle.”** Consider using the shot list’s 6-second duration only if you trim this further.
3. **Shot 4 — matches the core request, with caveats.** The model assembles from a void and rotates, but the Brahma scene framing makes it less clearly a standalone “3D model of Kamadeva.” A full rotation, dissolution, and closing void are too many beats for the 8-second prompt; the shot list’s target is about 6 seconds.
4. **Shot 4 fix:** Replace the action passage with: **“In front of Brahma, points of cyan light assemble into a clearly three-dimensional model of Kamadeva, with his dark curls, small golden crown, flower garland, and flower bow. The finished model makes one slow rotation and holds facing forward.”** This keeps the 3D subject distinct within the anime scene and lets the action finish.
5. **Shot 5 — mostly matches.** It replaces the star-lotus with three eyes and keeps Brahma in the scene. “Nothing else in the sky” is clear in intent, though the start-frame edit should describe the desired open sky affirmatively. The shot list targets about 7 seconds, not 8.
6. **“3 eyes of TV” reading:** **Devi’s three eyes is the likeliest intent** in this context: the preceding line names the Goddess, and Yoganidra is the Goddess in the surrounding shots. Shiva’s third eye is also a familiar association, so naming Devi in the prompt is important to avoid that ambiguity.
7. **Shot 5 fix:** In the start-frame edit, replace “there is NO arch over the sky” with: **“The two plain round pillars frame open starry sky, with no structure spanning above them.”** In the video, replace “three glowing eyes of the Goddess” with: **“Exactly three luminous eyes of Devi form among the stars: two side by side and one centered above them; the open sky contains only these eyes.”** This names Devi and makes the count explicit.
8. **Shot 8A — Daksha’s described look is internally consistent with the stated sheet details**, but I can’t verify the sheet or ENV image itself here. The prompt attaches both a body sheet and a face image; say which supplies the body/costume and which supplies the face. Confirm the ocean-dawn reference contains no extra subjects, as Flow advises for location/style references.
9. **Shot 8A timing and consistency:** The draft uses 6 seconds versus the shot list’s roughly 4.5 seconds, and combines breathing, moving robe and hair, waves, falling leaves, and a rising sun. That is a busy clip; a sun visibly rising during a short shot may also be hard to convey.
10. **Shot 8A fixes:** Replace the reference description with: **“Use the Daksha sheet for his body, robe, beads, and markings; use the 006S image only for his face.”** Replace the action with: **“Daksha remains seated in meditation as gentle waves move beside him and dawn light gradually brightens his calm face.”** If matching the shot list, set the clip near 4.5 seconds and use a start image with the sun just below the horizon.
11. **Flow checks:** All four video prompts broadly follow cinematography → subject → action → context → style, with separate SFX and ambient lines. They have no spoken dialogue, consistent with the draft’s post-laid narration plan. The start-frame descriptions generally agree with the video’s opening state; the edits should still be checked against the actual images before generation.
12. **Rules and era:** “NO arch” is the clearest avoidable negative; describe the open sky instead. Brahmaloka hall and plain pillars are not inherently anachronistic under the stated rule, but check the actual hall/reference for domes, pointed arches, or palace features. The futuristic hologram is an intentional style exception; explicitly keep it as a 3D hologram in the established anime scene.
13. Google’s help says prompts should specify subject, action, environment, lighting, and style; frames text should describe the action or transition; prompt text should complement, not contradict, visual inputs; and location/style references should be free of extra subjects. [Create videos in Google Flow](https://support.google.com/flow/answer/16353334?hl=en)
14. The draft’s “no official prompt-length limit” note is consistent with the cited research; the main concern here is **action density**, not word count.
