# Easy Studio: PLAN FINAL (v4, 2026-12-03, after review round 3 of 3; FROZEN)

Round 2 replies: `reviews/EASY_R2_GEMINI.md`, `reviews/EASY_R2_CHATGPT.md`. Every point checked by Claude; decisions in section 12. Sections not named there are unchanged from v2.

## 1. The person
The owner's mother. Very little technical understanding. Reads easy Hindi (Marathi second). Uses a mouse, watches videos, types a little (Hinglish / Roman Hindi is fine everywhere). Never sees technical words, files, errors or settings.

## 2. Her job, and only this
1. Start a reel: pick one of 3-5 one-click story templates or type her idea (Hinglish OK), tick the characters/places from the picture library, pick a music mood.
2. Look and decide at each check: "अच्छा है" / "बदलना है" (+ chips or her words).
3. Two money buttons, always separate steps: "छोटा नमूना बनाओ" (draft) and "उच्च गुणवत्ता वाला वीडियो बनाओ" (2K, approved drafts only; the 2K result needs a new approval).
4. "वीडियो फ़ोल्डर खोलें" opens Explorer with the phone mp4 selected + hint "इसे WhatsApp में खींचकर डालें".

## 3. Steps she sees
`कहानी -> तस्वीरें -> छोटा वीडियो -> बड़ा वीडियो` (+ final).
| Step | App does | She does |
|---|---|---|
| कहानी | Her characters are already picked (step 2.1). CLI job writes the short script + 3 clip summaries + `movement.json`; the APP runs the fixed Blender script headless (section 5) and makes 3 labelled stills per clip | Reads the whole short script in easy Hindi + 3 clip lines + stills -> अच्छा / बदलना |
| तस्वीरें | Shows the library sheets she ticked | Confirms -> अच्छा / बदलना (back to the pick) |
| छोटा वीडियो | CLI job writes + checks prompts; money box; render; checks (E6) | Per clip: अच्छा / बदलना / "अच्छा, थोड़ा काटकर ठीक" |
| बड़ा वीडियो | Money box; 2K of approved clips, same prompt+seed | Per clip: अच्छा / बदलना |
| Final | Join, approved crops, brightness, music, phone copy | Plays it -> folder button |

## 4. Change loop
As v2 (chips -> cause stage; fix sentence + cost first; max 2 draft redos per clip, 3rd draft redo or any 2K redo needs owner PIN), plus:
- Crop: "थोड़ा काटकर ठीक" starts a free CLI job that proposes a crop box (fractions + optional pan, as `make_final.py` does) and shows her 3 cropped preview frames -> अच्छा / बदलना; after 2 rejections it goes to needs_owner. The approved box is stored on that clip version in `reel.json`.

## 5. Workers (owner decision: Claude Code CLI + subagents)
- Each job = one headless `claude -p` with a brief from `easy_studio/jobs/<type>.md`, cwd = the reel folder, `--allowedTools` = Read, Write, Edit, Glob, Grep, Agent (NO Bash, no web). Subagents: only types listed in the brief, each with its own tool list from the same set minus Agent. Permission rules deny every path outside the reel folder and the library (and `secrets/` explicitly). Env: an allowlist of only what the CLI needs to log in (USERPROFILE/HOME, APPDATA, PATH, SystemRoot, TEMP); every other variable dropped. Max turns + wall-clock limit; `result.json` schema-checked. The app never runs AI-written shell commands or AI-written code.
- Blender (round 3 fix): the AI writes only `movement.json` (schema-validated: characters, start/end marks, paths, camera moves, timings on the 17n+5 grid). ONE fixed, owner-reviewed Blender script reads that JSON and does only the supported moves. No AI-written Python is ever run.
- Test (S6): job briefs that try to read `secrets/`, read another reel, run a shell command, or make a subagent with Bash must all fail; a malformed or hostile `movement.json` is refused by the schema.
- Separate low-privilege Windows account for workers: v2 (no AI code is executed in v1).

## 6. Engine
- E1 `reel.json` as v2 (versions + staleness) + per-clip crop box + run state + spend reservations.
- E2 `build_reel.py` as v2 (Lost Child v29 = same settings sha).
- E3 `render_reel.py draft|upgrade`:
  - Clip-level resume: skips every clip already home for its (prompt version, seed, stage); only missing clips are queued. UI: "बाकी X क्लिप फिर से बनाएं".
  - Race = ONE paid operation that may hold two sessions; the money box reserves and shows the worst case of both (each session's cost until the loser is stopped, capped by the loser-stop timeout).
  - Stop proof: a session counts as stopped only when `colab sessions` no longer lists it (checked after `colab stop`, retried; still listed after 3 tries = red alert to the owner via the Help report). Same check at app start for orphans recorded in `reel.json`. In-runtime watchdog (idle 10 min / time cap) stays as a second guard.
  - Sleep blocked during a run; after a PC restart the app reattaches or stops + reports; no automatic paid retries beyond upload-part retries.
  - Disk preflight per run: needed = (clips x expected clip size x 2 for temp copies) + 1 GB margin; refuse with a plain sentence if less. Temp files are deleted only after the clip file is verified (ffprobe frames).
- E4 `final_reel.py`: join, approved crop boxes, brightness to bright-night range, music library, limiter 0.95 level=0, phone copy; temp files cleaned after the outputs are verified.
- E5 job queue: persistent; one paid operation at a time (a race counts as one); every action in PROJECT_LOG.md.
- E8 spend ledger (new): one file for all paid things (Colab units of every session, any paid CLI usage). Before a paid step: reserve worst case; refuse if the reservation breaks the per-reel or daily cap; after the run: replace the reservation with the actual units. Failed runs are charged too.
- E6 checks: code checks (prompt rules, previs 17n+5, picture aspect, clip frames/brightness/audio peak, frozen motion by frame difference over the whole clip). Vision check: NVIDIA Nemotron Super VL through the existing free 14-key scheduler, 6 frames per clip, 60 s timeout, cost 0, advisory only; unavailable or timeout = skipped with a log line, never blocks her.
- E7 launcher as v2. Startup recovery order: stop + prove orphan Colab sessions -> reconcile open spend reservations to actual units -> resume queue.

## 7. Screens
As v2, except: top bar shows "आज बचे: ₹N" (rupees, from the ledger) instead of reels; money box shows the worst-case ₹ of the operation.

## 8. Safety
As v2 + section 5 worker limits + E8 ledger + stop proof by session list.

## 9. v1 scope
As v2 + story templates, crop preview, folder button. Out (v2 of the app): voice input, separate Windows worker account, new character creation by her, ElevenLabs, ACE, post text, full Marathi.

## 10. Build order
- S1 E1 schema (+ crop, run state, ledger fields) + staleness + E2 builder + tests (Lost Child exact). Both reviewers: may start now.
- S2 E3 + E8 with fake-Colab tests: race reservation, loser stop proof, orphan stop, clip-level resume, disk preflight, caps.
- S3 E7 launcher + shell + Home + top bar + money box.
- S4 Draft -> approve -> 2K -> approve -> final (E4, crop preview) on Lost Child (no paid run in tests).
- S5 Change loop + E6.
- S6 Story step: templates, CLI job briefs, result.json schema, worker isolation test, movement.json schema + fixed Blender interpreter.
- S7 Three acceptance tests with the mother: (1) a real interrupted draft render (one small paid draft, owner approves the cost) that she resumes; (2) rejecting a bad clip, then the ledger shows zero extra spend; (3) full Windows shutdown, next day she resumes alone.

## 11. Review decisions round 1
Unchanged (see PLAN_v2 section 11).

## 13. Owner additions (12-03, after round 3 was sent; owner decisions, final)
- O1 Same fix method as ours, made simple: every make/fix job follows Claude writes -> Gemini (Neon/Think) and ChatGPT (Think) check in their own chats -> Claude verifies each point (no blind fixes) -> fix -> repeat, max 3 rounds -> she sees only the result. She never sees the reviews; the owner can read them in the reel folder.
- O2 Login watch: before any job the app checks each account it needs (Claude Code CLI, Gemini, ChatGPT, Colab, Flow). Logged out = the job waits and she sees one big plain card, e.g. "ChatGPT से लॉग आउट हो गया है। नीचे बटन दबाकर लॉग इन करें।" with a button that opens the right login page (Claude Code: opens its login window). After she logs in, "फिर से जाँचें" resumes the job. If login needs a code or password she does not have: "सतविक को बताओ". The app never types passwords.
- Effect on section 5: Gemini/ChatGPT checking needs the browser (Claude Code CLI with Claude in Chrome). This brings back the browser risk the reviewers flagged; O2 is the guard. Picture making stays library-only in v1.

## 12. Review decisions round 2
Accepted: character pick before previs (both); clip-level resume (Gemini; verified: `run_colab_batch.py` has no clip-level skip today); crop proposal + preview (both); vision model named, timeout, fail-open (both); Hinglish + story templates (Gemini); folder button label + Explorer select (both); race worst-case reservation (ChatGPT); spend ledger (ChatGPT); stop proof by session list (ChatGPT); real S7 tests (ChatGPT); dynamic disk preflight + clean temp after verify (both); full short script shown (ChatGPT); rupees not reels (ChatGPT); frozen motion by frame difference, not 3 frames (ChatGPT).
Partly accepted: worker OS isolation (ChatGPT BLOCKER). v1 = no Bash/web tools, path deny rules, scrubbed env, Blender import allowlist run by the app, plus an S6 attack test. A separate restricted Windows account is v2: it needs a second Windows login and password managed on her PC, more to break than to protect while workers cannot run shell commands.

## 14. Review decisions round 3 (last round; main fixed and froze)
Gemini: READY TO BUILD + 3 minors, all accepted: env allowlist so CLI login still works; reservations reconciled at startup after orphan stop; (static Blender check minor is now moot, see below).
ChatGPT: 2 blockers, both verified and accepted: (1) AI-written Blender Python was executable code outside Claude's permissions -> replaced by schema-checked `movement.json` + one fixed Blender script; (2) the tool list had no Agent tool, so no subagents -> Agent added with per-subagent tool lists, no Bash/web.
Both: S1 may start now.
