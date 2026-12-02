# Easy Studio: PLAN v2 (2026-12-03, after review round 1)

Changes from v1 come from ChatGPT (Think) and Gemini (Neon) round 1 (`reviews/EASY_R1_*.md`), each checked by Claude; decisions in section 11.

## 1. The person
The owner's mother. Very little technical understanding. Reads easy Hindi (Marathi second). Uses a mouse, watches videos, types a little. She never sees technical words, files, errors or settings.

## 2. Her job, and only this
1. Start a reel: pick a story idea, type it (voice input later), pick the characters from a picture library, pick a music mood.
2. Look and decide at each check: "अच्छा है" or "बदलना है" (+ what is wrong, by chips or her words).
3. Two money buttons, always separate steps:
   - "छोटा नमूना बनाओ" = quick draft (base render)
   - "उच्च गुणवत्ता वाला वीडियो बनाओ" = 2K upgrade, only for drafts she approved; the 2K result needs its own new approval.
4. Press "वीडियो सेव करें / WhatsApp पर भेजें".

## 3. Steps she sees (4 plain steps, not 7)
`कहानी -> तस्वीरें -> छोटा वीडियो -> बड़ा वीडियो` (+ the final reel at the end).
| Step | App does | She does |
|---|---|---|
| कहानी (story) | CLI job writes the short script + 3 clip summaries + the movement plan (Blender script written by Claude itself, rendered on this PC) | Reads 3 one-line clip summaries; sees each clip's movement plan as 3 still frames (start/middle/end) with coloured name labels and a Hindi caption, not a grey video -> अच्छा / बदलना |
| तस्वीरें (pictures) | Uses characters/places from the LIBRARY (approved sheets we already have). New ones are an owner job for now | Ticks who is in the story; sees the pictures -> अच्छा / बदलना |
| छोटा वीडियो (draft) | CLI job writes + checks the video prompts (she never sees them); money box; Colab render; free AI frame check of each clip | Watches each clip -> अच्छा / बदलना / "अच्छा, थोड़ा काटकर ठीक" (crop fix done in the final reel) |
| बड़ा वीडियो (2K) | Money box; Colab 2K of approved clips only, same prompt+seed | Watches each clip again -> अच्छा / बदलना |
| Final | Joins clips, crop fixes, brightness to the bright-night range, chosen music, phone copy | Plays it -> Save / WhatsApp |

## 4. Change loop (safe)
- She picks a chip ("चेहरा अलग है", "कोई ग़ायब है", "बहुत अंधेरा", "ग़लत जगह", "कुछ और") + optional words.
- Each chip maps to the stage where the cause is (face wrong -> picture/library first; someone missing -> prompt/previs; too dark -> final brightness, free).
- A CLI job proposes the fix and shows it in one plain sentence + what it costs ("यह मुफ़्त है" / "इसमें 1 छोटा वीडियो लगेगा") before anything runs.
- Paid redo limits: max 2 draft redos per clip by her; a 3rd draft redo or ANY 2K redo needs the owner PIN.

## 5. Workers (owner decision: Claude Code CLI + its subagents)
- Every make/fix job = one headless `claude -p` run with a fixed brief from `easy_studio/jobs/<type>.md`, working folder = the reel folder, limited tools (`--allowedTools`), no access to `secrets/`, max turns + wall-clock limit, writes `result.json` (status done / needs_owner / failed + plain-Hindi message) that the app validates against a schema. The app never runs commands written by the AI.
- No browser automation in v1 (reviewers: logins, captcha, UI changes break it). Previs: Claude writes the Blender script itself and Blender 5.2.3 runs headless. Pictures: library. New characters, Flow/ChatGPT pictures: owner-supervised job.
- Render = existing `director/run_colab_batch.py` (upload in parts, retries, clips home as they land); Final = generic version of `make_final.py`.

## 6. Engine
- E1 `reel.json` (schema-validated): story, clips, pictures, characters->picture map, prompt files, seed, music, approvals, and VERSIONS: every artefact (script, previs, prompt, draft, 2K) has a version id + the ids it was made from. Changing an upstream artefact marks everything downstream "stale" (needs redo + new approval).
- E2 `build_reel.py`: generic batch builder. Test: Lost Child v29 from its `reel.json` = same settings sha as `build_lost_child.py`.
- E3 `render_reel.py draft|upgrade`: A100+G4 race (owner rule; G4 wins if both), loser session verified stopped; session ids written into `reel.json` so a restart can stop orphans; Windows sleep blocked during a run; a watchdog inside the Colab run stops the runtime if idle 10 min or over its time cap; resumable: after a PC restart the app finds the run state and either reattaches or stops+reports; no automatic paid retries beyond the upload-part retries; records actual units used.
- E4 `final_reel.py`: join, crop fixes, brightness, music (library of 5-10 owner-approved tracks labelled "भक्ति", "शांत", "उत्साह"...), limiter at 0.95 (level=0), phone copy, "open in WhatsApp" folder button.
- E5 job queue: persistent (survives restart), one paid job at a time, every action in PROJECT_LOG.md.
- E6 checks: prompt rules, previs 17n+5 frames, picture aspect, clip frames/brightness/audio peak, and a free vision-model check of 3 frames per clip (missing character, extra limbs, frozen motion) shown to the owner, advisory.
- E7 launcher: desktop shortcut runs a hidden-console starter (pythonw) that starts the server, waits for /health, opens the browser in app mode; startup recovery runs first.

## 7. Screens
- Top bar: reel name, the 4 steps (current one big), "आज बचे: N रील" (from the daily cap), nothing technical. Disk warning only when low.
- Home: reel cards (picture, name, step). "नई रील".
- One big card per step; while working: a plain sentence + moving bar + "लगभग X मिनट" (from real past run times).
- Money box: "इसमें लगभग X मिनट लगेंगे, ₹Y (Z यूनिट). आज बचे: N. शुरू करें?" Yes / No. Per-reel and daily hard caps; changing caps needs the owner PIN.
- Help: one button "सतविक को बताओ" that sends/copies a short report (reel, step, plain status, last log lines, no secrets).
- No delete; old versions are archived automatically (owner-controlled retention); disk floor 5 GB for a 2K run.

## 8. Safety
Local only (127.0.0.1); no secrets shown; CLI jobs tool-limited and budget-limited; no paid run without the money box; no two paid runs at once; Colab always stopped (local + in-runtime watchdog + orphan cleanup at startup); every AI output schema- and rule-checked before a paid step.

## 9. v1 scope (cut)
In: story -> 3 clips with Claude-written previs (stills shown) -> library pictures -> draft -> approve -> 2K -> approve -> final with music -> save/WhatsApp. Lost Child + Narasimha characters as the first library.
Out (v2): voice input (local Whisper), new character creation by her, ElevenLabs voices, ACE music, post text, Marathi full translation (v1 Hindi + English, Marathi for the main buttons).

## 10. Build order (Gemini Neon writes code, Claude checks + runs tests, reviewers check plan changes)
- S1 E1 schema + versions/staleness + E2 builder + tests (Lost Child exact).
- S2 E3 runner with dry-run/fake-Colab tests: race, loser stop, orphan stop, restart recovery, caps.
- S3 E7 launcher + app shell + Home + top bar + money box (Hindi/English).
- S4 Draft -> approve -> 2K -> approve -> final (E4) on the Lost Child reel (no paid run in tests).
- S5 Change loop + E6 checks.
- S6 Story step: CLI job briefs (script, previs, prompts) + result.json schema.
- S7 Three acceptance tests with the mother before calling it done: (1) a failed render she recovers from, (2) rejecting a bad clip without spending money by accident, (3) resuming the next day without the owner.

## 11. Review decisions (round 1)
Accepted: browser automation not in v1; versioned artefacts + staleness; proposed fix + cost before paid redo; redo caps + owner PIN; fresh approval after 2K; restart recovery, orphan Colab stop, in-runtime watchdog, sleep block; actual spend tracking, per-reel + daily caps, ₹ shown; launcher; 4 plain steps; music library; previs as labelled stills; free vision-model check; CLI tool/turn/budget limits and schema-checked outputs; 3 acceptance tests.
Rejected: remove the 2K upgrade or the A100/G4 race (owner decisions); paid image APIs (owner rule: no new paid scope without asking; library first); remove "fix by crop later" (the owner uses it, done in the final step); 10 GB disk floor (D: is small; 5 GB for 2K).
