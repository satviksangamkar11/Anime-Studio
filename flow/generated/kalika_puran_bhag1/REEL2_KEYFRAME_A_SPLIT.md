# Reel 2 Keyframe A: 4-agent split (Haiku, effort LOW). PREPARED, NOT RUN.

Start only when the owner/coordinator says the timeline is locked (blot RULE 52(6)) and gives the Flow go. Jobs file: `flow/generated/kalika_puran_bhag1/kalika_puran_bhag1_reel2_flow_jobs_A.json` (5 jobs, route S, A only, blot RULE 59(1)). Prompts are the owner-approved text of `anime_studio/research/REEL2_KEYFRAME_A_PROMPTS_2026-11-12.md`, copied unchanged (prompt_sha256 in each job).

## Split (one tab each; 5 jobs, so agent 4 gets two)

| Agent | Job ids (shot_id / flow_title) | Chips in order |
|---|---|---|
| flow-r2-1 | SHOT-001 / SHOT-001__v01_A | CHAR-KAMADEVA, CHAR-BRAHMA, ENV_BRAHMA_SABHA__v01, STYLE_CHIP_SHEET__v01, SHOT-010B__v01 (reel 1 last picture, neighbour chip; see OPEN) |
| flow-r2-2 | SHOT-002 / SHOT-002__v01_A | CHAR-BRAHMA, CHAR-KAMADEVA, ENV_BRAHMA_SABHA__v01, STYLE_CHIP_SHEET__v01 |
| flow-r2-3 | SHOT-003 / SHOT-003__v01_A | CHAR-BRAHMA, CHAR-KAMADEVA, ENV_BRAHMA_SABHA__v01, STYLE_CHIP_SHEET__v01 |
| flow-r2-4 | SHOT-004 then SHOT-005 / SHOT-004__v01_A, SHOT-005__v01_A | 004: CHAR-DAKSHA, CHAR-RATI, CHAR-KAMADEVA, ENV_BRAHMA_SABHA__v01, STYLE_CHIP_SHEET__v01. 005: CHAR-KAMADEVA, CHAR-RATI, CHAR-DAKSHA, ENV_BRAHMA_SABHA__v01, STYLE_CHIP_SHEET__v01 |

Agent 4 takes the two 3-person shots because they have the same new chips (CHAR-RATI, CHAR-DAKSHA); run SHOT-004 first.

## Shared rules (all from existing files; none new)

Sources: RUNBOOK_KEYFRAMES.md (RB), AGENT_BRIEF_keyframes.md (AB), CLAUDE.md "BIG MISTAKES" (CL), blot RULE 25 (R25).

- Built-in browser (Claude_Browser), pane at its normal size, no resize to 1280 (RB rules, AB). Own tab via tabs_create; pass YOUR `tabId` on every action (CL: one agent without tabId renamed the whole project). Close your tab when finished (CL: pane holds about 9 tabs).
- Project: Flow project named 'Anime Kalika Puran R1', https://flow.google.com/project/9d936443-27e4-4192-a040-a72aa77f086f ONLY (RB). Never download via the Flow menu, delete, Upgrade or Share. Stop on sign-in, CAPTCHA, payment, terms (RB).
- Settings bar before EVERY submit: Nano Banana 2.1, PORTRAIT icon (9:16), x2, credits 0 (RB "RATIOS", AB). Aspect can reset after reload: check again. The tile picture must be 768x1376.
- Chips: exactly the job's `chips`, in that order, by exact title (never an OLD- or RETIRED- row); max 2 chips in the first batch (RB A). After submit, verify via "Show asset info" that the chip list and prompt equal the job (RB B, AB LESSONS). Thumbnails above the box must equal the number of chips.
- Prompt: the job's `prompt` field typed EXACTLY with the computer `type` action after the last chip (RB A). No added sentence on the first try.
- Keep the better tile (people count, arms, bow hand, mouths closed, no text; review as in RB C). Rename the loser `RETIRED-<flow_title>-x` first, then rename the keeper to the chip name `<flow_title>` (e.g. SHOT-002__v01_A); title one tile per name; verify after reload (RB RENAME THAT WORKS; CL: retire before you rename). Safety stop: 6 submits per job, then NEEDS_REVIEW (RB C; attempt_cap in the job is 8).
- Reworks, if ever needed: one chip (the best picture), exact change list, Nano Banana Pro (R25, CL). Not part of the first pass.
- The owner approves each kept picture at FULL size (CL KEYFRAMES; reviewer is advisory). 2K download is a LATER step (AGENT_BRIEF_download_2K_2026-11-08.md), not part of this run.
- Do not edit repo files; append every step to `D:/aai work/anime_studio/PROJECT_LOG.md` with the logging command from CLAUDE.md. Reply with the fixed short template: job, status, kept edit id, one line of anything unexpected.

## OPEN

1. SHOT-001 neighbour chip name is not confirmed in the repo. The reel 1 last picture is SHOT-010B (progress: kept edit 93a82e1e-2124-4a65-8e7e-16d82b093332, Flow title most likely `SHOT-010B__v01`). Agent 1 must verify the exact title in the @ picker before use. The approved SHOT-001 prompt text does not mention the neighbour chip and was not changed (the job's `neighbour_sentence` is a spare line; add it only if the owner agrees).
2. CHAR-RATI and CHAR-DAKSHA must exist as kept tiles named exactly that (owner approved; progress shows CHAR-RATI__v01 DONE, kept title may be CHAR-RATI__v01: agent 4 checks the picker and reports the exact name).
3. Reel 2 job titles `SHOT-00N__v01_A` differ from reel 1's `SHOT-00NA__v01`, so the picker will not confuse them; chip search must still match the exact title.
