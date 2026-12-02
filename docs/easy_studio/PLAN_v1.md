# Easy Studio: PLAN v1 (from scratch, 2026-12-03)

Owner request (12-03): a very simple app so his mother can make and update reels with the whole system by herself. She understands very little technically. Plan with ChatGPT + Gemini; Gemini Neon writes the code; Claude plans and checks every step. The old `ui/` app is NOT reused (owner: replan from scratch).

## 1. The person
- Not technical. Can use a mouse, watch videos, read easy Hindi/Marathi (Devanagari) and a little English, type a little.
- Cannot: copy prompts between websites, read errors, judge frame counts, manage files, know what "Colab", "H3" or "2K" mean.
- So: she never sees technical words. She sees pictures, videos, big buttons, and plain sentences in easy Hindi or Marathi (switch at the top).

## 2. Her whole job = tell the story, look, approve, and press two render buttons
The app does all making by itself (AI workers + scripts on this PC). She only:
1. Starts a reel: types or speaks the story idea in her words (or picks an old reel to continue).
2. Looks at what the app made at each stage and presses Good or Change (+ says what to change, in her words, typed or a voice note).
3. Presses the two money buttons, each in its own step:
   - "छोटा नमूना बनाओ" (Quick draft = base render, short and cheap)
   - "बड़ा साफ़ वीडियो बनाओ" (2K upgrade, long, costs more)
   The 2K upgrade can only be pressed for clips she already approved as drafts. Draft approval and 2K upgrade are always separate steps, never one run.
4. Downloads the final reel.

## 3. Stages of one reel (what the app does / what she sees)
| Stage | App does (no input from her) | She sees and does |
|---|---|---|
| 1 Story | AI writer turns her idea into a short script and 3 clips (A/B/C, 5-13 s each) | Reads the story in easy words + 3 one-line clip summaries -> Good / Change |
| 2 Characters & places | AI image tools make character sheets and world pictures | Pictures -> Good / Change per picture |
| 3 Movement plan (previs) | AI writes the Blender staging script, Blender runs on this PC | A simple grey moving preview per clip -> Good / Change |
| 4 Video instructions | AI writes the H3 prompt per clip; code checks it (length, no blank lines, every character tied to its picture, sides named) | Nothing (shown as "ready") |
| 5 Quick draft | Button 1. Colab A100+G4 race, upload, render ic8draft 704x1280, save clips home, stop Colab | Each clip plays as soon as it arrives -> Good / Change / "Good, small fix later" |
| 6 2K upgrade | Button 2, only approved clips. Same seed and prompt, ic8 1440x2560. Stops Colab at end | Each clip plays -> Good / Change |
| 7 Final reel | Joins clips, applies crop fixes, brightens dark shots to the bright-night range, mixes music, makes a phone copy | Plays the reel -> Download / share |
Voice (ElevenLabs), new music (ACE Studio) and post text are later phases (v2).

## 4. "Change" = the loop that makes it usable
- When she presses Change, the app asks "क्या बदलना है?" with easy chips (e.g. "चेहरा अलग है", "कोई ग़ायब है", "बहुत अंधेरा", "ग़लत जगह", "कुछ और") + free text/voice.
- An AI worker turns her words into the technical fix (prompt edit, picture redo, previs change), runs the automatic checks, and shows her the new result. She never sees the prompt.
- Paid changes (a new render) always go back through the money button with its box.

## 5. AI workers behind the buttons (OWNER DECISION 12-03: the Claude Code CLI and its subagents)
- Every "make" or "fix" job is one headless Claude Code CLI run on this PC (`claude -p "<job brief>"`, working folder = the reel folder, with the project skills such as h3-prompt-writing and the project rules). That run plans the job and hands the pieces to its own subagents (e.g. a writer, a checker, a browser agent for the picture sites), then writes the results into the reel folder and a short machine-readable result file the app reads.
- The app never talks to an AI website itself: it only starts a CLI job with a fixed brief template per job type (story, pictures, previs, prompts, change-fix), waits, and shows the result. Job briefs are files in `easy_studio/jobs/` so the owner can improve them without code changes.
- Pictures and previs still come from the same sites as today (ChatGPT/Gemini/Flow pictures, Gemini Neon Blender scripts), now driven by the CLI's browser subagent instead of by hand.
- Each CLI job has a time limit, a log file, and a result status (done / needs owner / failed); "needs owner" shows her a plain sentence and the Help message.
- Render: existing `director/run_colab_batch.py` (upload in parts, retries, clips home as they land) driven by a new generic runner.
- Final edit: existing `make_final.py` pattern (ffmpeg), made generic.

## 6. Engine pieces to build (behind the screens)
- E1 `reel.json` per reel: story, clips (id, length, previs file, pictures in order, which picture each character is, prompt file, seed), approvals per stage with date, version history. Replaces the hand-written `build_<reel>.py` files.
- E2 `build_reel.py`: one generic batch builder from `reel.json` (same row format the current builders make). Test: rebuilding Lost Child v29 from its `reel.json` gives the same settings files (same sha) as `build_lost_child.py`.
- E3 `render_reel.py draft|upgrade`: builds batch + G4 copy, runs the A100/G4 race, writes a status file (waiting for computer / sending / making clip x of y, step a/b / clip saved / done / stopped), always stops Colab, records units used and time, refuses if disk < 1.5 GB or a session for this reel exists.
- E4 `final_reel.py`: generic join + crop fixes + brightness + music + phone copy.
- E5 job queue + log: one job at a time per reel, every action appended to PROJECT_LOG.md (blot.md format).
- E6 checks: prompt checks, previs frame grid (17n+5), picture aspect, clip brightness and frame count.

## 7. The app (screens)
- Local web app on this PC (127.0.0.1), opens in the browser by a desktop shortcut "Easy Studio". New code, own folder `easy_studio/`.
- Top bar always: reel name, stage dots 1-7, "computer busy/free", money left (units), disk ok.
- Home: big cards of reels (picture + name + stage). "नई रील" button.
- Stage screen: ONE big card for the current stage: what the app is doing (with a moving bar and a plain sentence), the results to look at, Good / Change buttons.
- Money box (draft and upgrade only): "इसमें लगभग X मिनट और Y यूनिट लगेंगे. अभी Z यूनिट बचे हैं. शुरू करें?" Yes / No. Daily cap set by the owner (PIN-protected settings).
- Help button on every screen: makes one message for Satvik (reel, stage, last log lines, no secrets) to copy or send.
- No delete button anywhere; every redo keeps old versions.

## 8. Safety
- Local only; never shows or reads `secrets/`; keys only used by workers.
- Never starts a paid run without the money box; never two runs at once; always stops Colab; daily units cap.
- Every AI output passes code checks before it can reach a paid step.

## 9. Build order (small steps; Gemini Neon writes, Claude checks + tests, reviewers check plan changes)
- S1 E1 + E2 + tests (Lost Child reproduced exactly).
- S2 E3 with dry-run mode + tests (no real Colab in tests).
- S3 App shell: home, top bar, Hindi/Marathi/English, stage screens reading `reel.json` (read-only).
- S4 Draft -> approve -> 2K upgrade -> approve -> final reel (the money path; uses Lost Child as the test reel).
- S5 Change loop for clips (AI worker turns her words into a prompt fix).
- S6 Story, pictures, previs, prompt stages with AI workers.
- S7 One supervised real reel with the owner and his mother.

## 10. Questions for reviewers
1. Is "she only approves + two money buttons" realistic, or will the AI steps fail too often without an expert? Where must an expert step stay?
2. Best way to run the AI workers with no copy-paste (headless Claude Code, browser automation for Gemini/ChatGPT/Flow, APIs)?
3. Is the Change loop (chips + free words -> AI fix) safe enough, or does it need the owner's OK before any paid redo?
4. What will confuse a beginner most in these screens?
5. What is missing for her to finish a reel without calling the owner?
