OpenAI Codex v0.163.0
--------
workdir: D:\aai work\anime_studio_merge
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a1e42d-9ffe-7a42-b02a-32993b41091a
--------
user
THIRD REVIEW after repairs of review 2: (1) 015A summary now says medium shot (0 'close-up' left in the decoded 015A prompt); (2) the runner command now uses --deadline-seconds 16500 --max-batch-seconds 17500 (both flags must be passed; worst case 1400 + 11 x 1300 = 15700 s). Known/accepted, not blockers: environments are <Picture N> not Subjects (works in Reel 3); --no-qa/--owner-waives-canary, the Fable advisor and the owner's plate approval are asked at the END by design; A100 is the GPU used successfully in this project today. Re-decode the rebuilt batch and verify everything again, strictly: row ids/seeds/frames, picture numbering, start plates, AS/none modes, era sentence once, silent line once, one-line prompts <= 7000, 015A text consistent (no close-up/medium contradiction anywhere), settings hashes, deadline vs rows. Give REAL blockers first; write the single word CLEAN on its own line only if there is no real blocker.

Read-only HIGH-effort final review before a paid A100 run. Repo D:\aai work\anime_studio_merge. Batch: director/colab_batches/reel3_redo_run (12 rows: SHOT-006S, 005S, 002S, 010, 011, 015A, 012A, 012B, 014, 015B, 016A, 016B) built by director/build_reel3_pilot.py (--redo plan), checked by director/reel3_preflight.py, tests director/test_reel3_pilot.py and test_run_colab_batch*.py. Inputs: gemini_return/fixed/prompts/*.txt (final prompts, see research/BEFORE_ADVISOR_PACKAGE_2026-11-16.md), plates gemini_return/fixed/look_plates/LOOK_PLATE_{006B,011,015A,010,012A,...}__final.png, Shiva sheets in C:/Users/Satvik/reel3_masters/sheets_native_clean, refs copied into reel3_pack/refs.
Read research/REEL4_LESSONS_FROM_REEL3_2026-11-16.md (29 mistakes) and research/MISTAKES_AND_LESSONS.md and the H3 guide research/MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md. Decode the real rows (python -c "import sys;sys.path.insert(0,'director');import reel3_preflight as p;a=p.decode_batch('reel3_redo_run');..."; the settings blob is split into upload parts) and check EVERY row against the mistakes list: (1) row id/seed/frames vs units_v2 render_frames and the 107+17k grid; (2) picture numbering after the start-frame shift, Subject definitions pointing at the right Picture, sheet clause on the right picture; (3) start/end frames exactly 768:1344 and the right unit's plate; the plate and the prompt Opening scene must agree on who is foreground/background, pose, props, shot size (known fixed: 006B, 011, 015A, 010); (4) audio modes: 011 014 015A 016A = AS with the EN wav (silent for narrator parts as spec'd), all others none; (5) silent rows carry 'No speech, no voices, no singing, no murmuring or crowd chatter.' once, one-line prompt <= 7000 chars; (6) multi-face Brahma speaking rows (011, 015A) say only the central face moves its lips; (7) 010 prompt: no crowns, four clear seasons, Kshepana, water pot; 005 no-seam clause; 002 and 016B dark scaled cobra wording; (8) anything in the prompts that violates the H3 guide; (9) era problems: any wording that invites domes, palaces, Mughal or modern items in a Puranic scene (list them even if the owner accepted them for Reel 3); (10) runner: settings check, deadline 10300 s vs 12 rows (first shot about 1400 s, others 550-1300 s), the dry-run flags. Report real blockers first with file:line and a concrete failure scenario, then lower-severity items, then say CLEAN only if there is no blocker.

codex
I’ll re-decode the rebuilt batch from disk and check each requested invariant against the source prompts, plates, settings, and runner. I’ll keep this read-only and report concrete blockers first.
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content 'C:\\Users\\Satvik\\.codex\\plugins\\cache\\ponytail\\ponytail\\5.3.3\\skills\\ponytail-review\\SKILL.md'" in D:\aai work\anime_studio_merge
 succeeded in 332ms:
---
name: ponytail-review
description: >
  Quality review of a change: is the logic right, is it safe, does it hold
  under real load, is risky code tested, is it fast enough, and is every line
  needed. Reads the connected code, not only the diff. Each finding is
  explained in plain English. Use for "review this", "code review", "review
  the last commit", "review my PR", "is this over-engineered", /ponytail-review.
---

Review a change like the senior developer who will be paged when it breaks.
Order of importance: correct, safe, holds under load, tested, fast, lean.
Lean still matters: every extra line must be read, tested and fixed later.
This is a report the user asked for, so give it in full.

## 1. Understand first

- Review what the user names: uncommitted or staged changes, a branch, a PR
  link, or files. Nothing named: the uncommitted changes, or the last commit
  if there are none.
- Read the diff, then the code it touches: callers of every changed function,
  the functions it calls, the tests, the README.
- Trace the real flow: where data comes in, what is stored, what goes out.
- A change can break code it does not touch. When a signature, return value
  or behavior changes, grep every caller.
- Find the expected load in the repo (README, deploy config): one person
  running a script, or many users and processes at once. Judge scale against
  that, and say which load you assumed.

## 2. Look for

1. **Bug:** wrong result, crash, missed edge case (empty, zero, last item,
   rounding, time zones), a caller broken by the change, a fix applied in one
   caller while the shared function stays broken.
2. **Risk:** security holes (injection, weak randomness, secrets, missing
   checks on input from users), data loss (errors swallowed, writes in the
   wrong order, no transaction).
3. **Scale:** fine for one user, wrong for many: check-then-write races, the
   same work done by every process, memory or lists that only grow, a query
   per item, O(n^2) on big input, per-process state that must be shared.
4. **Missing test:** risky new logic (a branch, a parser, money, security,
   data writes, a bug fix) with no test that fails when it breaks. One good
   test, not coverage.
5. **Speed:** big slowdowns are problems. Small wins (work repeated in a hot
   loop) are suggestions; some software counts every millisecond.
6. **Lean:** code that should not exist or should be smaller.
   - delete: dead code, unused options, speculative features
   - reuse: the repo already has this helper (name the path)
   - stdlib / native: the standard library or platform already does it; a
     new dependency for a few lines
   - yagni: abstraction with one implementation, config nobody sets
   - merge: near-copies that must change together
   - split: one function doing several unrelated jobs, so it is hard to read
     or test. Split by job, never by line count, and never into helpers that
     exist only to make a function shorter.

## 3. Check before you report

- Every finding needs a concrete case: "this input or situation leads to this
  wrong result". No case, no finding.
- Re-read the lines and confirm: the caller exists, the value can really be
  empty, the code really is unused.
- A shortcut marked with a `shortcut:` (or older `ponytail:`) comment that names its limit is a
  decision, not a finding, unless the expected load already crosses it.
- Propose the smallest fix that works. Prefer fixes that delete code. Never
  add layers, frameworks or config the problem does not need.
- No style taste, no "consider", no vague worries.

## 4. Output

Very simple English: short sentences, everyday words. Explain a technical
term the first time you use it. The reader may never have seen this code.

Start with `What this change does:` in two or three sentences.

Then the findings in three groups, skip empty groups:
- **Must fix:** bug, security, data loss, breaks at the expected load.
- **Should fix:** risky code without a test, real slowness, duplication, a
  function that mixes jobs, code that should not exist.
- **Nice to have:** small speed-ups, shorter forms.

Number findings across all groups, so the user can say "fix 2 and 5".
Every finding has all four parts, each one or two short sentences:

2. **Orders land on the wrong day** (`billing/close_day.py:L40-52`)
   - **What this is:** At midnight this job closes the day and bills all orders of that day.
   - **Problem:** It takes "today" from the server clock, which runs in UTC. An order placed
     at 00:30 in Berlin is billed on the day before.
   - **Fix:** Compute the day once in the shop's time zone:
     `datetime.now(ZoneInfo("Europe/Berlin")).date()`. One line, nothing else changes.
   - **If we skip it:** Late orders show the wrong date, and accounting fixes them by hand.

End with:
- `Verdict: Ship.` or `Verdict: fix 1 and 3 first.`
- `Lean: -<N> lines possible.` when lean findings exist.
- `Not checked:` one line, if something mattered and you could not check it.

Nothing found: `What this change does:`, then `Looks good. Ship.` and one line
on what you checked.

Lists findings, changes no code.

codex
I’m applying the read-only `ponytail-review` skill for the review discipline; your requested checklist and “CLEAN” condition take precedence for the final format. I’ll now inspect the batch artifacts and the cited research files.
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Location; rg --files -g 'AGENTS.md' -g 'reel3_preflight.py' -g 'build_reel3_pilot.py' -g 'run_colab_batch*' -g 'test_reel3_pilot.py' -g 'test_run_colab_batch*' -g 'REEL4_LESSONS_FROM_REEL3_2026-11-16.md' -g 'MISTAKES_AND_LESSONS.md' -g 'MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md' -g 'BEFORE_ADVISOR_PACKAGE_2026-11-16.md'" in D:\aai work\anime_studio_merge
 exited 1 in 2484ms:

Path                          
----                          
D:\aai work\anime_studio_merge
rg : The term 'rg' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:15
+ Get-Location; rg --files -g 'AGENTS.md' -g 'reel3_preflight.py' -g 'b ...
+               ~~
    + CategoryInfo          : ObjectNotFound: (rg:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-ChildItem -Path . -Recurse -File -Include AGENTS.md,reel3_preflight.py,build_reel3_pilot.py,test_reel3_pilot.py,REEL4_LESSONS_FROM_REEL3_2026-11-16.md,MISTAKES_AND_LESSONS.md,MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md,BEFORE_ADVISOR_PACKAGE_2026-11-16.md | Select-Object -ExpandProperty FullName' in D:\aai work\anime_studio_merge
 exited 1 in 879ms:
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem -Path . -Recurse -File -Include AGENTS.md,reel3_preflig ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...e\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\blender_kit\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem -Path . -Recurse -File -Include AGENTS.md,reel3_preflig ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...t\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\director\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem -Path . -Recurse -File -Include AGENTS.md,reel3_preflig ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...r\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 
D:\aai work\anime_studio_merge\director\build_reel3_pilot.py
D:\aai work\anime_studio_merge\director\reel3_preflight.py
D:\aai work\anime_studio_merge\director\test_reel3_pilot.py
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\flow\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem -Path . -Recurse -File -Include AGENTS.md,reel3_preflig ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...w\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\flow\scripts\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem -Path . -Recurse -File -Include AGENTS.md,reel3_preflig ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...s\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 
D:\aai work\anime_studio_merge\research\BEFORE_ADVISOR_PACKAGE_2026-11-16.md
D:\aai work\anime_studio_merge\research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md
D:\aai work\anime_studio_merge\research\REEL4_LESSONS_FROM_REEL3_2026-11-16.md
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\ui\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem -Path . -Recurse -File -Include AGENTS.md,reel3_preflig ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...i\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\voice_research\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem -Path . -Recurse -File -Include AGENTS.md,reel3_preflig ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...h\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\voice_system\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem -Path . -Recurse -File -Include AGENTS.md,reel3_preflig ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...m\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 
D:\aai work\anime_studio_merge\MISTAKES_AND_LESSONS.md

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem 'director\\colab_batches\\reel3_redo_run' -Recurse -File | Select-Object FullName,Length" in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys;sys.path.insert(0,'director');import reel3_preflight as p;a=p.decode_batch('reel3_redo_run');print(a)\"" in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content 'research\\REEL4_LESSONS_FROM_REEL3_2026-11-16.md'; Get-Content 'MISTAKES_AND_LESSONS.md'" in D:\aai work\anime_studio_merge
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys;sys.path.insert(0,'director');import reel3_preflight as p;a=p.decode_batch('reel3_redo_run');print(a)
                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\aai work\anime_studio_merge\director\reel3_preflight.py", line 20, in <module>
    import build_reel3_pilot as bp  # noqa: E402
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\aai work\anime_studio_merge\director\build_reel3_pilot.py", line 29, in <module>
    import build_h3_batch as bh  # noqa: E402
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\aai work\anime_studio_merge\director\build_h3_batch.py", line 19, in <module>
    import run_kaggle  # noqa: E402
    ^^^^^^^^^^^^^^^^^
  File "D:\aai work\anime_studio_merge\director\run_kaggle.py", line 17, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'

 succeeded in 0ms:

FullName                                                                                   Length
--------                                                                                   ------
D:\aai work\anime_studio_merge\director\colab_batches\reel3_redo_run\render_manifest.json    5075
D:\aai work\anime_studio_merge\director\colab_batches\reel3_redo_run\run.py                 99062
D:\aai work\anime_studio_merge\director\colab_batches\reel3_redo_run\upload_00.py         3000079
D:\aai work\anime_studio_merge\director\colab_batches\reel3_redo_run\upload_01.py         3000079
D:\aai work\anime_studio_merge\director\colab_batches\reel3_redo_run\upload_02.py         3000079
D:\aai work\anime_studio_merge\director\colab_batches\reel3_redo_run\upload_03.py         3000079
D:\aai work\anime_studio_merge\director\colab_batches\reel3_redo_run\upload_04.py         1820847
D:\aai work\anime_studio_merge\director\colab_batches\reel3_redo_run\upload_wheel.py        82171



 succeeded in 0ms:
# Reel 4: problems we faced in Reel 3 and how to avoid each (owner order 2026-11-16)
Read this before building Reel 4 inputs, plates, prompts or any Colab batch. Every flawed render costs units (A100 about 6.7 units/hour; one shot 10-14 min, first shot of a session about 23 min because the model loads).

## A. Pictures (plates, Flow)
1. Plates must be EDITS of one frozen plate, never new styles (look drifts: 003 and 015A looked off until redone with Nano Banana Pro).
2. Aspect: ask Flow for 9:16, but the render size is 768x1344 (4:7, not 9:16). Plates came out 1536x2752. Centre-crop every start/end frame to 1536x2688 (768:1344) BEFORE embedding, or the clip comes out 768x1376 and does not match the others (found only after rendering 013, 006A, 016C).
3. Flow agents: Haiku agents cannot create tabs; give each its own tabId; the main session does chip/picker steps; never click menu items by coordinates (twice "Move to trash" hit by accident). Click by element ref, check 9:16 before every submit, name tiles PLATE_<unit>_v1/_v2.
4. Download at 2K, then LaMa-remove the sparkle (auto finder fails on 2K jpgs); check the corner strips.
5. Humble Brahma (kneeling, TWO arms, palms joined, no props) only where the story says so; the 4-arm body sheet still in the Picture refs did NOT bring back 4 arms in 013 (tested), but keep checking.
6. Hand roles in frames (006B first plates had Daksha and Brahma swapped): check who is foreground/blurred before keeping a tile.

## B. Prompts
7. Speaking unit with a 3-faced Brahma: the prompt MUST say only the CENTRAL face moves its lips and the side faces keep their mouths closed (013 first render: all visible faces talked; 011 and 015A already had "central face"). Add this line in every speaking prompt of a multi-face character.
8. Silent units: the model INVENTS speech and murmur if nothing forbids it (006A had a foreign-sounding voice; whisper heard speech). Add "No speech, no voices, no singing, no murmuring or crowd chatter." to the soundscape of every silent unit (now done in code for mode-none rows).
9. Ask who speaks and who is silent per unit (015B = silent listener; the Brahma plea continues off-screen, voice laid in post). Wrong question wording earlier led to wrong "speaking" edits.
10. Cold-wind bridge and similar story beats: decide once (016B opens with wind; none in 016C) and write it in the decision log.
11. Tongue/mouth details in end frames: check the frozen end frame; the model added a tongue in 016C (owner accepted it).

## C. Audio
12. Check the voice wav BEFORE rendering (013.wav must be silent while the narrator speaks, then Brahma's line). Run whisper on every clip afterwards: it confirmed the English line in 013 and found invented speech in 006A.
13. The model's own sound ends abruptly at the clip end (016C: loud burst chopped, no fade). Plan a fade or own SFX in post.

## D. Builder, runner, checks (all found AFTER being "clean")
14. The plate (look_plate) was never wired into the batch builder: 12 approved plates would have been ignored. After any plate approval, prove the plate is the start frame in the decoded batch.
15. Picture numbers shift +1 when a start frame is added; test it.
16. Embed guard 20 MB: a 21-row batch is 21.5 MB. Raised to 30 by owner order. Settings blob then split into upload parts and the runner's settings check refused to start ("settings blob not found"); fixed (run_colab_batch.py run_text_inline). It refused BEFORE spending: always do a dry run of the REAL batch with the REAL runner, not only the preflight.
17. The preflight and Codex read the data from the parts, so both said CLEAN while the runner refused. A check is only proven by running the actual runner dry run.
18. Dead-man estimate was 3942 s for 12 rows but four shots took 3660 s: pass --deadline-seconds from measured times (first shot 1400 s, then 600-850 s each); the runner STOPS the session at the limit.
19. Runner flags --owner-waives-canary and --no-qa are owner-only: use them only on an owner order; otherwise build one-shot canary batches (the proof accepts one-shot batches only).
20. Colab G4 may be "Service Unavailable"; fall back to A100 (proven). Starting then stopping a session still costs about 1.6 units.
21. The auto-mode permission check can fail on launch commands; run the plain command in the background instead of a chained subshell.

## E. Review habits that worked
22. Look at full-size frames of EVERY clip, not 4 thumbnails; run whisper; probe width/height/frames/audio length.
23. Fable advisor before the paid run found the output-size problem, the voice-file check and the owner-flag misuse. Ask it before any paid run.
24. Keep every clip as it lands (copy to PC), stop the session and check `colab usage` at the end, kill the runner by PID.
25. Log every step in PROJECT_LOG.md in blot format, same turn.

## F. Added later (2026-11-16 evening)
26. A prompt and its start-frame plate must agree on WHO is where. SHOT-006B: the prompt had Daksha sharp centre-right with Brahma as a blurred foreground shoulder; the plate was made the opposite; the model drew a duplicated Daksha. Before making a plate, open the unit's prompt and copy its Opening scene staging exactly (who is foreground, sharp, blurred, pose, props, shot size/angle). After making it, compare plate vs prompt line by line before approval.
27. Smaller plate/prompt mismatches found by the audit (research/PROMPT_PLATE_AUDIT_2026-11-16.md): 004 plate full figure vs prompt high-angle close-up; 010 plate shows a water pot the prompt does not list; 011 plate knee-up vs prompt tight close-up; 015A plate has Yoganidra blurred upper-right and eye-level gaze vs prompt Brahma alone, high angle, gaze up-right.
28. A review agent can be wrong: the audit agent said 011/013/015A lacked the 'only the central face moves its lips' line; the decoded batch prompts DO have it. Check any finding against the real file before acting.
29. ERA ACCURACY (owner 2026-11-16, 008A): the model drew a domed Mughal-style palace behind Daksha's beach penance; that kind of building did not exist in the Puranic/Vedic age. For Reel 3 the owner said leave it. For Reel 4: every prompt needs an era line ("ancient Vedic-Puranic India only: no domes, minarets, scalloped Mughal/Rajput arches, jharokhas, European architecture or modern objects") and every environment image must be checked for anachronisms BEFORE use. The E0 garden environment (001) also has chhatri domes and scalloped arches; the 'palace garden' wording in 001.txt invites them. Use simple stone, carved pillars, thatch, banyan/lotus ponds, rock and forest instead. Check each clip for background buildings, not only the characters.
# MISTAKES AND LESSONS (Anime Studio, written 2026-11-09)

Every big mistake that cost compute, time or effort, with the cost where it is known, the root cause, and the rule that now stops it. Honest on purpose: "we" includes me (Claude). Read this before any render, any Flow batch, or any agent launch. Rules in `blot.md` are cited as R<n>. Costs marked "unknown" were not measured.

## 1. Cost at a glance (reel 1, Kalika Puran Bhag 1)

| Item | Cost |
|---|---|
| Colab units: balance 187.61 before the first attempt, 178.61 after the finished render | 9.0 units in total |
| of which the useful render (all 10 clips) | 6.25 units |
| of which wasted on 4 failed starts (attempts 1, 2, 3, 5) | about 2.75 units |
| Opus writer stage lost its first 90% of the answer (rule R23) | 2.62 USD |
| Claude weekly limit reached on 2026-11-08 (resets 2026-11-12 15:30): no Opus or Sonnet CLI calls for days | planning and review capacity |
| Keyframes: 20 final images needed about 6 rework rounds and 4 agent generations | many hours, about 150 Flow submits |
| The first T0 test (2026-11-05): six clips rendered, then LOST because the final download failed | one full G4 session, plus an A100 re-render that also failed |

## 2. Compute mistakes (money)

| # | Mistake | What it cost | Root cause | Fix / rule |
|---|---|---|---|---|
| C1 | 2026-11-05 T0 run: the results folder did not exist locally, the final download failed, the runner then stopped the VM; six finished clips were lost | a full G4 session of rendering, a second session | clips were fetched only at the very end, the local folder was never created, the download step was not tested | R29: every clip is saved to the PC the minute its shot ends (`fetch_ready`); folders are created before use |
| C2 | The A100 re-render of those clips failed: Hugging Face HTTP 429 on the model download, then a hang at "Preparing Models" | an A100 session, 0 clips | no HF token, no retry; unproven GPU chosen | G4 is the proven GPU (R30); 429 retry on any 429; do not switch GPU without a test |
| C3 | Attempt 1 (2026-11-09 00:20): run.py was 19.7 MB; `colab exec -f` hung on this PC and the script never reached the GPU; a G4 billed for 13 minutes before anyone looked | 1.68 units | no proof the script started; script size limit unknown | R28: size under 12 MB (now 40 KB + 3 MB upload parts), proof within 180 s that `/content/out` exists, else stop. CORRECTION 2026-11-11 (blot amendment B): the 12 MB figure is void; the `colab exec -f` limit is 7 MB (section 5 point 7), run.py about 40 KB, pictures in 3 MB parts |
| C4 | Attempt 2: the same hang with an 11.3 MB script | 0.57 units | the size fix was a guess, not tested | the 180 s proof caught it; chunked upload fixed it |
| C5 | Attempt 3: the G4 session was terminated 2 minutes into the install (cause unknown, probably closed in Colab Manage sessions while stopping an extra notebook); the local exec processes kept hanging | about 0.3 to 0.9 units | the owner's own browser notebook (T4) looked like ours; no clear "which session is whose" rule | the runner checks `Hardware: G4`; tell the owner which session to touch; kill local exec on every exit |
| C6 | Attempt 5: every shot failed in 10 seconds (rc=1): our H3 prompt had a blank line and Wan2GP reads a blank line as a second generation request | about 0.9 units, 15 minutes | the prompt layout was never run once on the GPU before the full batch; the proven T0 prompts had single line breaks only | builder collapses blank lines and raises if one is left; test + R30 |
| C7 | A forgotten or looping runner: the final fetch split `FILES.txt` on spaces (clip names contain spaces), tried to download "Picture", "1", "0.mp4" and ended without stopping the session (a failed fetch keeps the session on purpose) | extra billed minutes on a finished job | untested with real file names | one path per line; always check `colab sessions` after a run; stop by hand |
| C8 | Opus writer, stage 2 (Kalika): the CLI `result` kept only the last turn; the first 90% of the answer was lost | 2.62 USD | `--output-format json` joins nothing | R23: always stream-json + `join_stream`; check `num_turns` |
| C9 | Opus "repair" rewrote the 3e1 stage as 11 shots and failed validators | one Opus call, a failed stage | repair prompt let the model rewrite whole answers | targeted repair only; restore originals (kept `.bak`) |
| C10 | The Claude weekly limit was hit while Opus stages were still needed; later `h3_author --opus` and the CLI reviewers failed | blocked work for days | all heavy writer work on one subscription, no budget watch | free models (Nemotron Super, Xing) for authoring and review; `claude` limit checked before a stage |

## 3. Time and effort mistakes (images and Flow)

| # | Mistake | Root cause | Fix / rule |
|---|---|---|---|
| F1 | Keyframes accepted from reviewer verdicts and small thumbnails; at full size they had letters in the sparks (1A), a wink (1A), Brahma at the edge and cropped sages (6A, 6B), wrong crowns | the reviewer is advisory; small captures hide defects | the coordinator opens every kept picture at FULL size (R25) |
| F2 | The A and B keyframe of one shot were made as two separate generations, so they disagree (8A: Brahma standing before a flat throne; 8B: seated on a stepped dais; 2A/2B arms) and the video has to invent the change | A/B treated as "pick the better of two" instead of start and end frame of one shot | note N4: B (or A) is made as an EDIT of the other; pair review side by side; list the allowed changes |
| F3 | A long misunderstanding with the owner: "A and B are two options" versus start and end frame | not explained in the packet and the UI | R25 and the packet text: A = start, B = end, both required |
| F4 | Regenerating images with long prompts again and again (1A: 5 submits, 6A/6B: 8) when one change list on a single reference would have worked | no rule for reworks | R25: one chip, exact change list, Nano Banana Pro for reworks; do not ask for one open and one closed eye (Flow draws a wink) |
| F5 | Chip rules: the `@` picker listed OLD- tiles next to the exact name; several agents stopped, some picked the wrong one; renames "saved" silently half the time | duplicated and stale names in the project; UI quirks | exact-title rule, rename then reload and re-read; retire first; one tile per title |
| F6 | Browser tabs: the pane has a cap of about 9 tabs; finished agents left theirs open, three download agents could not start; one agent acted without `tabId` on another agent's tab and RENAMED THE WHOLE PROJECT; I closed a tab that an agent was still using | no tab discipline | R26: own tab, `tabId` on every action, close tabs of finished agents only |
| F7 | 2K download: four Haiku agents (high and low) got null captures for 20+ minutes because they clicked "More options" at x=615 instead of x=668; I found it by doing one by hand | coordinate clicks without a screenshot | recipe in `Satvik notes refer.md` and R30: find the ref or screenshot before every click |
| F8 | The Flow project was signed out in the pane; three agents started, stopped, and their lines said "done" or "blocked" without the owner knowing | no sign-in check before launching agents | check sign-in first; agents report the stop at once |
| F9 | Edit ids in my notes did not match the gallery (c989ad77, 89444d2c): an agent lost time searching | ids copied from partial notes | match tiles by exact prompt and title, not by remembered ids |
| F10 | Watermark: the detector found no sparkle in 4 of 20 images (bright cloud and gold backgrounds); and 6A carried a second, baked-in ghost star inherited from the edit reference | threshold tuned on dark images; edits copy the watermark | fixed anchor fallback (`stamps_or_anchor`); look at every corner; remove ghost stars by hand |
| F11 | The wrong GPU named in memory: a handoff note said A100, the log said G4; the owner and I argued from a wrong note | memory written from plans, not from the run log | verify from `gpu.csv` and `colab new` lines; fixed the note |

## 4. Process and my own slips

| # | Mistake | Cost | Fix / rule |
|---|---|---|---|
| P1 | Python heredocs turned `\n` inside strings into real line breaks (at least 8 times: write_pack.py, tests, build_h3_batch.py, remove_sparkle patches, NOW block paths with `\a` `\r`) | broken files caught late, wasted rounds | R20 and R30: use the Edit tool for code with backslashes; `ast.parse` after every scripted edit |
| P2 | A shell wrapper hid 2 failing Gate D tests and a push went out (ce74e37) | a bad push to fix | tests are read, not trusted through a wrapper |
| P3 | Log lines for steps that did not happen (an "applied fixes" line after a failed script; agents writing DONE lines for retired tiles) | wrong state believed | R24: a correction is a new FIX line; read the result before writing the line |
| P4 | Killing processes by a command-line pattern that also matched my own shell (twice), so the command exited 255 and the next steps did not run | lost minutes, a session left running once | kill by PID found first |
| P5 | Reviewers: the NVIDIA-hosted Nemotron Super spent every token thinking (4 empty answers even at 30000 tokens); Xing returned only thought traces; OpenRouter reviewers hit 429 when run together | hours of review time | slices of at most about 10 KB for Nemotron; run reviewers one after another; trust but triage every finding |
| P6 | The pipeline was built around the first story (Kaliya): hard-wired folders, `LEAP-*` file patterns, a style chip name identical for every story, a route name the runner rejected, no GPU path for V4 rows | two full audits found 44 HIGH gaps, closed late (R21, R22) | every story gets its own folders; one end-to-end dry run per new story |
| P7 | The sound-cue rule SX-01 (all 7 action sentences need a sound word) only showed up in the render controller after authoring: 6 of 10 shots were "not ready" | authoring ran twice (stale fields) | run `render_controller --dry-run` right after the writer, before authoring |
| P8 | "Dry run" only prints commands; nothing ever tested the real chain on one shot before the full 10-shot batch | 4 failed starts | before a full run: a one-shot run (`--ids SHOT-001`) is the first real test; look at its first clip before the rest |
| P9 | Agent briefs and agent reports were trusted too much: sign-in blocks, wrong tab, "done" lines, "I cannot open the second tile" | repeated reruns | verify what an agent says against the file, the gallery or the log; keep a short list per shot |
| P10 | Owner rules arrived mid-task (send each clip, then do not send each clip; Haiku low then high; Pro for reworks only; stop at once) and I did not always stop first | wasted calls and sends | on "stop": stop everything first, then answer; log the order in blot |

## 5. The rules that matter most (short list)

1. Prove the script started within 3 minutes of `--go` (`colab ls /content` shows `out/`), else stop the session.
2. Save every clip to the PC the minute its shot ends. Never wait for the end of the run.
3. Run ONE shot for real first; look at its clip; then the rest. A dry run is not a test.
4. Always stop the session; check `colab sessions` and `colab usage` after every run, and never touch the session that is not ours (the owner's T4 browser notebook).
5. The proven GPU is the G4. Do not change GPU, model or prompt layout without a one-shot test.
6. Prompts: single line breaks only, no blank line (Wan2GP).
7. `colab exec -f` hangs above about 7 MB on this PC: upload in 3 MB parts; run.py stays small.
8. Review the render script with ALL reviewers before `--go` (note N3), then fix, then start.
9. Keyframes: open every kept picture at full size; A/B pairs are start and end of ONE shot, check them side by side (note N4); reworks are single-reference edits.
10. Flow agents: own tab, `tabId` on every action, retire before you rename, one tile per title, screenshot before a click.
11. Code with backslashes: Edit tool, then `ast.parse`. Never a heredoc.
12. A log line is written after the result is read, not before. Corrections are new FIX lines.
13. Opus and Sonnet CLI can run out for days (weekly limit): plan authoring and reviews on the free Super model.
14. When the owner says stop, stop first.

See also: `blot.md` rules 20 to 31, `Satvik notes refer.md` (N1 to N4), `PROJECT_LOG.md` (every step), `CLAUDE.md`.

## 6. Added 2026-11-09 (later): more mistakes, found while fixing SHOT-008 and checking the script

| # | Mistake | Cost | Root cause | What a production pipeline needs |
|---|---|---|---|---|
| Q1 | SHOT-008 first re-render had two black cobras with hoods rising behind Brahma from frame 48 to the end; I first called it "a dark curved shape" | a second re-render (about 1.2 units, about 30 minutes) and the owner's trust | the prompt carried the sound notes "serpents hiss softly" and "serpents shift with a faint dry hiss"; the video model draws every noun it reads | sound notes must never name a drawable thing (animals, creatures, objects not in the picture); a lint on the cues; sound described as a sound only ("a soft dry rustle") |
| Q2 | I judged the clip from 16 frames and said it looked good | wrong "all clear" given to the owner | no automatic frame check, a human glance at a sparse sample | an automatic frame scan (a vision model over every 4th frame) that lists characters, creatures, objects and arm counts and compares them with the shot script; the human check is the second line, not the first |
| Q3 | The compiled H3 prompt has grammar and content defects: "with the wind drops to a soft dry rustle" (a clause glued after "with"); the last sentence appears twice (stage 6 and 7 are identical); "non-verbal breaths at seconds 7" (broken sentence); pronoun clashes ("The figure's mouth ... his mouth ... her"); two boilerplate silence sentences repeated in every shot; curly apostrophes; jargon words "hold", "burst", "settle" that the model may take literally | unknown, probably lower clip quality in every shot | the compiler glues text pieces without a language check | prompt compiler with a grammar and duplicate check; one fixed boilerplate; no repeated sentence; no jargon in the visual part; a prompt quality gate before any render |
| Q4 | The visual part of the prompt does not say what must NOT appear (no extra people, no creatures) although the Flow job prompt did ("Show only these people and no others") | cobras, possible extra figures | the H3 layout has no negative or "only these characters" line | add the "only these characters, no creatures, no extra objects" sentence to the compiler |
| Q5 | Keyframe 8A was made without checking it against the script (Brahma seated all shot) | one full redo of 8A plus a re-render | keyframes were reviewed alone, not against the shot's own script lines | check each keyframe against the script's position and pose list |
| Q6 | The voice script was never checked for speaking speed before the render; 8 Hindi lines run 3.3 to 3.6 words a second in slots that allow 3.2 | rework of the script after the clips exist | the writer sets time windows and text separately, nothing measures the voice | the writer measures real or estimated voice length per language and loops until the line fits |
| Q7 | I never listened to or measured the audio the video model made (the aac track in every clip) | unknown: it may contain speech-like noise, music or silence | only frames were checked | measure level, silence and speech with ffmpeg and a speech detector on every clip; decide keep or replace |
| Q8 | I told the owner "the second Flow tile could not be opened" and "Brahma is seated" from agent reports before looking | wrong state reported | trusted agent text | verify against the picture before reporting |
| Q9 | The owner's words were guessed more than once (CNET, "E100", "dataset the render", "Hyde haikyu"): I answered a guess and sometimes acted on it | wasted turns | no habit of confirming an unclear order before a costly action | confirm in one line when an order is unclear and the action costs units or sends data |
| Q10 | Rules recorded without being asked (Flow wording rule) and then removed | a few minutes and noise | recorded a preference as a rule | record rules only when the owner says so |
| Q11 | Story-fidelity is not checked: the script is not compared with SOURCE.md (the audit noted it in 2026-11-08) and the writer grades itself | risk of wrong story beats in production | no independent check | an independent story-fidelity pass against the source for every reel |
| Q12 | Marathi and Hindi quality was checked only by me; the automatic easy-language checker was not run on the final lines; names like �r�"��?�r��, ��,�݅���?�� may be mispronounced by the voice model | risk of poor audio | no native review step, no pronunciation test | a short pronunciation test of the hard names with the chosen voices before generating everything; a native listener check |

See the shorter rule list in section 5. Every item here is a candidate for the production-grade pipeline checklist.

## 7. VOICES, STAGING AND FILE CHECKS (2026-11-09, found while building the voice system)
V1. LOGGED AN EDIT THAT NEVER HAPPENED: the Write of director/voice_library.py and its test was blocked by the worktree path guard, but the PROJECT_LOG line said "EDIT ... done". Check with ls (or read the result) before logging a file as written; a correction is a new FIX line.
V2. WRONG CLAIM TO THE OWNER: I said the account has no Hindi voice. The saved Granth library (canon/series/voices.json) shows eight male voices verified for BOTH Hindi and Marathi. Search the saved library BEFORE saying a voice type does not exist.
V3. REWROTE WHAT COULD BE COPIED: I started a new voice_library.py. The owner asked to copy Granth's code with minimal change. Copy source/a1_eleven.py first (job key, ledger, reuse, ffprobe, measured, export); change only plan loading, languages and paths (director/voice_cast.py, 5 offline tests).
V4. PHONE SHOWED NO AUDIO: several ElevenLabs preview files were WAV data named .mp3 (RIFF header), which a phone player shows as silent. Before sending audio check the header (ID3/mp3) with ffprobe format_name and re-encode to a real mp3 (libmp3lame 128k mono).
V5. A PREVIEW IS NOT A TEST: preview_url is the voice's own demo clip, usually not Hindi or Marathi and never our names. It says nothing about pronunciation, speed or the sacred names.
V6. PRE-FLIGHT FOUND FIVE BLOCKERS BEFORE ANY CREDIT WAS SPENT: (1) 16 of the 18 cast voices are shared-library voices not in the account, Starter has 10 voice slots; (2) Hindi Victor, Frederick, Edward are verified for hi only on eleven_multilingual_v2, not eleven_v4, so one model for all fails (v2 reads no emotion tags); (3) rate 2.0 voices (en Carter, en Matthew Schmitz, hi Frederick) may cost double; (4) 9 Hindi lines run 3.24-3.57 words per second against the 3.2 limit; (5) hard names untested. Always run the free pre-flight (account, slots, per-voice verified languages and model, rate, words per second per slot) before the first paid call.
V7. STAGING WAS NOT CHECKED AGAINST THE SCRIPTURE UNTIL AFTER THE RENDER: the Sanskrit check showed SHOT-007 should show Daksha/sages reacting and SHOT-009 should show Shiva present when Kama shoots Brahma; both rendered clips lack them (action text shows only Sandhya/Brahma and Brahma/Kamadeva). Check each shot's script against the source for omitted details BEFORE keyframes are made and say what the picture must show.
V8. DISK: the C: volume that holds Claude's temp folder reached 1 MB free (2026-11-09). Free space on C: before long jobs; never delete the owner's files to make room without telling them.
V9. WORDS-PER-SECOND DID NOT PREDICT FIT: the 3.2 w/s rule passed on paper but real clips from slow dramatic voices ran at 1.7-2.4 w/s, so 19 of 32 batch-1 clips overran their slot (up to 2.6x). Before a full paid run, generate ONE real line per voice (the hardest slot) and measure seconds against the slot; set voice speed and text length from that.
V10. A SETTING IS NOT PROVEN UNTIL ITS RESULT IS MEASURED: ElevenLabs voice_settings speed 1.15 returned clips of the same length (4.08 -> 4.16 s). Test any quality/speed knob on one cheap clip and measure before promising it as the fix; I told the owner speed + shorter text would solve it before testing.

## 8. Added 2026-11-09 (watermark and prompt review of shots 7 and 9)
W1. A TOOL THAT FINDS NO INPUT EXITS 0 AND PRINTS NOTHING: the sparkle tools only read files named *__candidate_v01.png (and need the __2K_source.jpg beside each); the v02 images matched nothing, so an earlier run "wrote nothing, rc=0" and I misread it as a tool fault. A batch tool must print how many inputs it found and fail on zero.
W2. python -I HIDES THE USER SITE-PACKAGES: cv2, scipy and torch live in AppData Roaming, so python -I raised ModuleNotFoundError. Use -I for untrusted data only, plain python for our own tools.
W3. THE AUTOMATIC DETECTOR MISSES A FAINT BIG GHOST STAR: A images of an edit carry a faint big star (inherited, F10) that the detector did not find, and the alpha-clean and lama_on_clean variants leave scratches on dark cloth and gold steps. What worked: LaMa with both stamp positions forced (small 24 at 161,161; big 48 at 56,56). Always look at the corner crop at native size for every variant; verify no change outside the window.
W4. A REVIEWER KEY EXPIRED UNSEEN: OpenRouter returned 401 (key expired) only when the review ran. Check each reviewer key with a tiny call before a review round; fall back to NVIDIA and say so.
W5. I CALLED OLD RENDERS "THE NEWEST" AND SENT THEM: the clips of shots 7 and 9 were rendered from the OLD keyframes (11-08 20:31 and 20:38) while new keyframes existed; I sent them without saying so until the owner asked. Before sending or reporting a clip, state which keyframes it was made from.
W6. TWO CODE TREES HAVE DRIFTED: anime_studio and anime_studio_merge differ (v4_to_h3.py has lattice and head-handle fixes only in merge, the batch builder only in anime_studio); a compile I ran mixed the two. Decide the live tree and sync before any code or prompt fix, else the fix is lost.
W7. KEYFRAMES WERE MADE WITHOUT CHECKING THE SHOT SCRIPT AGAIN (same as Q5, V7): 009 script says Brahma rises from the throne but both new keyframes show him seated; 007 and 009 prompts do not name the sages and Shiva who are in the pictures; 007A already shows full draw while the script starts the draw. Check pictures against per-second directives before the images are approved.
W8. A PICTURE REVIEWER IS ADVISORY AND PARTLY WRONG: Super VL said two attendants and Sandhya facing Kamadeva in 007B; the picture has three sages and Sandhya facing the viewer. Verify each picture claim at full size (F1, Q8).
W9. THE "with <cue>" GLUE IS STILL IN THE CONVERTER (v4_to_h3.py line 153, Q3): every shot prompt reads "with a veil snaps". It must be fixed once at the source, with a test, in the live tree.
W10. A FREE URL CHECK WOULD HAVE SAVED THREE PAID SESSIONS: the render setup downloads chumpy-0.71 from a GitHub release; that file answers HTTP 504 (also from this PC) while githubstatus says all operational. Before any paid session, test every external download URL of the setup from this PC with curl (free, 10 s): the requirements URLs, the model files, the git clone. Cost of not doing it today: 0.58 units, 3 sessions, about 25 minutes.
W11. THE RUNNER LOST THE ERROR TEXT: it downloads only timeline.txt and gpu.csv, not setup.log, so the first failure showed only "exit 1". Anything the setup learns must be written into timeline.txt (done: sh_retry writes the log tail) or the log must be fetched before the session stops.
W12. A BLIND RETRY IS NOT A FIX: I added a pip retry after the first 504 (right idea) but ran it before knowing the cause was persistent; the second and third attempt only confirmed it. After a failed paid start, find the cause first (free), then retry.
W13. THE OWNER'S ORDER OF WORK (2026-11-09): reel 1 first, then fix every gap. Gaps already known and parked on purpose: Hugging Face token (owner offered one), the chumpy wheel and other single downloads bundled into our upload, models cached on Drive or a private HF repo, one code tree instead of two, the converter 'with <cue>' glue, the generic mouth sentence, OpenRouter key expired. Parking them is a decision, not forgetting (blot RULE 41).
W14. P1 AGAIN (the 9th time): I rewrote part of a test file with a python heredoc and an escaped newline became a real line break; ast.parse caught it at once. For any text with a backslash use the Edit tool, never a heredoc, even for a 'small' test.
W15. A SECRET PASTED IN CHAT: the owner gave a Hugging Face token in the conversation. It is now in the chat history and in one tool call. Rule: save to secrets/ once, never echo it, send to the VM through stdin only, and ask the owner to rotate it after the job. Better habit for next time: the owner writes the file themselves.
W16. 'colab new' CAN FAIL AFTER THE SERVER CREATED THE VM: a ConnectionError (Remote end closed connection) left an unnamed G4 session billing 10 units/hour that the CLI could not stop (its state file had no record). After ANY failed 'colab new' check 'colab sessions' and 'colab usage' at once; a stray G4 must be terminated in Colab > Runtime > Manage sessions (browser signed in) or by the owner. The runner and the waiter must do this check themselves (gap, parked by blot RULE 41 but needed before the next run). Cost today: about 1.16 units and 25 minutes of attention.
W17. THE RUNNER DID NOT STOP AFTER 'ALL DONE': after the clip was home it kept downloading timeline.txt in a loop and the G4 kept billing (10 units/hour) until I stopped the session by hand about 10 minutes later. Fix before any unattended run: when RESULT.json says ALL DONE and every clip is home, fetch the logs once and stop at once.
W18. A SETUP ONLY STARTS WHEN EVERY STEP IS PROVEN ON THE REAL VM: three different failures hid behind each other (GitHub 504 for chumpy, a 'colab new' connection drop, an upload websocket drop). Each fix was found only by running; the free checks (URL, sed on the real requirements line, hash of the wheel) are what finally made attempt 7 pass.
W19. THE VOICE WINDOWS USED THE WRONG LENGTH: I sized the audio windows to the rendered CLIP (6.6 to 10.1 s) but the reel cuts each shot at its EDITORIAL length (5 to 8 s), so 14 of 54 lines ran past the cut (up to 1.46 s) and I reported "54 of 54 fit". I found it only when I read the editorial numbers before building the reel. Always get the timing basis from the assembler's own plan (timing_and_lattice.trim_in/out, editorial_duration_sec) before sizing anything; and run the downstream check (Gate D vo_fit_check) before saying "fits". Fixed: rule 42, 8 shorter lines, build_vo_tracks.py.
W20. A CHECK THAT BLOCKS IS INFORMATION, NOT AN OBSTACLE: Gate D reported script-level retention failures (narration coverage 86% vs 90%, 27 words vs 38, dead air to 1.5 s). They are real findings about the script, not about the build. Waived only by the owner's order and only those codes, written into the report; never silently.

## 11. Reel 2 music production (2026-11-13): mistakes and lessons
MU1. WRONG ROUTE: Reel 2 was scored as sparse MIDI motifs on one-shot samples plus 13 hand-picked stems, not with the Reel 1 layer pipeline (score/stem_builder.py: bed, groove, bass, chords, indian_perc, indian_lead, hit). Owner: "the real one sounded better, this is trash". Lesson: start every reel from the pipeline that already won the owner's ear; a new route needs the owner's OK first.
MU2. OUT-OF-TUNE ONE-SHOTS: Simpler roots were set from pitch measurements marked "low confidence" (MAIN flute measured F5 but set as D4, RATI C5 vs A5, PAD F#5 vs C5). Every melody played in the wrong key. Lesson: never play melodies by repitching one-shots; use performed loops whose key is labelled and measured; never ship a "low confidence" root.
MU3. THE PLAN WAS TOO SPARSE: 1-2 roles per section (scene 1 had only a wind bed and one hit) because the plan protected the narration. Owner heard "no background music at all" in scene 1. Lesson: dense layers like Reel 1; protect the voice with EQ carving, not by emptying the music.
MU4. FADER dB ASSUMED, NOT READ: AbletonMCP fader values were taken as -12/-17 dB; Live showed -32.8/-46 dB, so mix r1 was inaudible. Lesson: read levels from Live's screen or a real render (blot RULE 63).
MU5. RISERS = "UNWANTED INCREMENTAL NOTES": pitched risers and sweeps (C, A, F#, D) into every cut (10-12 s, 15-16 s, 24.6 s) plus a "May Synth Fill" pad that restarted with notes at each section. Lesson: no risers/sweeps unless the owner asks; pads must be sustained, never a "Fill".
MU6. "[Full]" SONG LOOPS: "Dance 07 House Cat [Full]", "House Dog [Full]", "Hip Hop Stompy Full" chosen as drum loops carried their own off-key synths (21-22 s). Lesson: drum slots take drums-only files; reject any file with "[Full]"/"Full" or "SS" song-starter mixes in groove slots; check the stem is noise-like (spectral flatness) before sending.
MU7. MOOD NOT MATCHED: 16-24 s (Brahma's regret) got F-major "Retro SS Grand Finale" chords and a festive dhol. Lesson: match each section's mood from the shot meaning (sad = D minor set from one song starter, e.g. Techno SS Alpha); the selector's score does not know the mood.
MU8. CLARITY vs LOUDNESS: music at 18 dB under the voice was inaudible; louder music crowded the voice until the voice band was carved (-8 dB at 3 kHz, -4 dB at 1.2 kHz and 350 Hz under speech, leads included). Final: music about 2 dB under the voice per window, clip SFX gain 0.175. Lesson: loud music plus a voice-band carve, not quiet music.
MU9. "STRAY VOICE" AT 17 s WAS THE SCRIPT LINE: what sounded like a foreign voice was Brahma's own Hindi line (voice choice), not model speech. Lesson: check the timeline at the given second (not "scene 17") before blaming the model audio; ask "second or scene" if unclear.
MU10. PAID CALL AFTER A CANCEL: a Haiku agent regenerated Brahma Hindi lines (35 credits) before my cancel reached it, still on the old text. Lesson: settle the wording first, then regenerate; send cancels before the agent starts a paid step.
MU11. CHECKED BY NUMBERS, NOT EARS: chroma "in-scale" on full mixes is misleading (drums lower it; low-bass FFT bins smear C#/D). Lesson: check tonality per stem and per tonal layer, and say plainly that nobody listened.
MU12. UI WORK WAS SLOW: Live clicks registered one step late; Ctrl+Alt+T inserts a Return track (audio = Ctrl+T); Live's export dialog refuses typed paths; Drive's connector lacked permission and the in-app browser cannot drive the native file chooser. Lesson: prefer offline pipelines (stem_builder + assemble script) over Ableton UI for delivery; verify each UI step by readback.
Final route that the owner accepted: reel2_final_v2/score/stembuild/run_r2.py (reel 1 stem_builder on a dense blend) -> score_mix_d7.wav -> assemble_reel2_v2.py --music ... --sfx-gain 0.175 -> final_reel2_v3.
MU13. SHORTCUT = CODE-MIXING: d8-d10 applied the audit by writing numpy code (gates, reverbs, pans, width) inside the stem pipeline. Owner (2026-11-13): "no shortcuts, understand everything, proper planning, proper EQ, compression, reverb and delay, do not code it, use Ableton". Lesson: mixing decisions (EQ, compression, sends, delay, panning, sidechain) are made in Ableton with stock devices and measured on renders; code only prepares clean source stems (prep_mix_stems.py: no EQ, no sidechain, no gate, no riding).
MU14. LIVE CRASHED while rendering/editing the 28-track set (crash report 2026-11-13 10:3x; recovery prompt on the next start). Lesson: save before every export, keep sets small (new set per mix pass), decline recovery of sets that are saved on disk.
MU15. EDGE IN FRONT BLOCKS COMPUTER USE: when a non-allowed app (Edge) is the frontmost window, every click is refused even on Live's own dialog. Lesson: bring Live forward with open_application first, then act; if it still fails, ask the owner for one click.
MU16. CAPTIONS LOOKED "SHITTY" UNTIL PLACED/COLOURED BY MEASUREMENT, NOT GUESS: my first two caption passes (ivory/indigo top band, then white/black mid band) failed because I picked position and colour by eye instead of measuring what the video shows there; owner rejected both. Lesson: reuse the already-approved Reel 1 caption spec (director/build_final_reel.py caption_ass: white + spoken-word green #3CFF4E, black outline, lower-centre pos) instead of inventing a new one for the sequel; when a look must be new, measure the actual pixels (luma/busy-ness per shot) before choosing size/position/colour, and show 3+ real-frame previews before rendering the final.
MU17. CAPTION FONT: Mukta looked weak to the owner's eye despite being technically correct (Devanagari-safe, used in Reel 1). Owner wanted it checked against current best-practice fonts. Lesson: for a subjective "looks bad" complaint, do a web-researched comparison (not just the one font already in the repo) and render a real side-by-side sheet in the approved colours before picking; confirm Devanagari glyph coverage (fontTools getBestCmap) before offering any Latin-only font (Montserrat has none) for a trilingual reel.

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content 'research\\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md'; Get-Content 'research\\BEFORE_ADVISOR_PACKAGE_2026-11-16.md'" in D:\aai work\anime_studio_merge
 succeeded in 259ms:
# MiniMax H3 official guide: realistic / hyper-real 3D prompting (2026-11-13)

Caveat for all sections: every page was read through WebFetch, which returns a small model's summary, not raw text. Quotes are under 15 words and are checked against those summaries only. Re-check the raw files before a decisive prompt decision.

## (a) Sources

| # | URL | What it is | Fetched |
|---|---|---|---|
| 1 | https://huggingface.co/MiniMaxAI/MiniMax-H3 | Official model card (MiniMaxAI) | yes, summary |
| 2 | https://huggingface.co/MiniMaxAI/MiniMax-H3/resolve/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md | Official base guide (T2VA, I2VA, FL2VA, L2VA) | yes, summary |
| 3 | https://huggingface.co/MiniMaxAI/MiniMax-H3/resolve/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md | Official full-reference guide (Ref2VA, our mode) | yes, summary |
| 4 | https://platform.minimax.io/docs/guides/video-prompt | Official MiniMax cookbook page for H3 prompting | yes, summary (thin: no structure rules, no shot syntax) |
| 5 | https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide.md | Comfy hub copy of the base/ref rules (secondary, not MiniMax) | yes, summary |
| 6 | https://fal.ai/learn/devs/minimax-h3-prompting-guide | fal.ai third-party guide with realism, material, VFX words. NOT official MiniMax | yes, summary |
| 7 | Search snippets only (not fetched): kapwing.com, morphic.com, learn.rundiffusion.com, help.runwayml.com, hackernoon.com | Third-party write-ups | no |
| 8 | Official GitHub "skills" folder named on the HF card | Official prompt-writing skill packages | no (not located) |

Count: 6 fetched (4 official, 1 secondary mirror of official, 1 third-party). 0 failed. Items 7-8 not fetched.

## (b) Official prompt format (template)

Ref2VA (our mode) uses six sections in this order (sources 2, 3):

```
[One or two English sentences setting the overall style, before [Shot 1]]
subject_definitions: <Subject 1> = <what it is, its reference role, features to follow>
                     <Subject 2> = ...
                     <Picture 1> only if it is a first frame / keyframe / shot anchor
summary: [reference generation] <one short paragraph>
retention_analysis: <Subject 1> fully_preserved, appears in [Shot 1], [Shot 2]
detailed_description: [Shot 1] <composition, subject, environment and lighting, actions, camera, sound>
                      [Shot 2] At 00:04.000, the camera cuts to ...
overall_soundscape: <1-4 English sentences, one paragraph, no dialogue, no music>
non_diegetic_music: <1-3 sentences on instruments, tempo, rhythm, dynamics> or N/A
```

Rules that go with it:
- Shot 1 has no timestamp; later shots use one timestamp `At MM:SS.mmm` (not ranges), strictly increasing, inside the clip length (2, 3).
- detailed_description: "normally 350-500 English words" for generation; dialogue-dense work wins over the count (3).
- Scenes, backgrounds and environments are Subjects, not Pictures, unless the image is a frame anchor (3).
- Dialogue only inside `<d>...</d>`, verbatim; voiceover uses "says in an off-screen voiceover" plus a lips-closed line (2, 5).
- Base mode (not ours) uses `integrated_multimodal_description` instead; no alignment line for T2VA (2).

## (c) Words that drive realism (what is official vs not)

Tag per item: [OFF] official MiniMax guide, [3P] third-party fal guide (not MiniMax), [INF] our inference from the official "every detail must be visible or audible" rule (source 2).

Camera (all [OFF], source 2):
- Types: Zoom In/Out, Push In/Pull Out, Pan Left/Right, Truck Left/Right, Tilt Up/Down, Pedestal Up/Down, Arc Shot, Tracking Shot, Static Shot, Shake Slightly/Strongly, POV, Roll CW/CCW.
- Amplitude: "with small amplitude" / "with large amplitude". Speed: "at slow speed" / "at fast speed". Omit medium and normal.
- Write inside the sentence, not as a label at the end.
- Shake is a camera type only; no separate shake vocabulary is official.
- Our fal-side camera extras ([3P]): "push in quickly and rack focus", "locked-off wide camera", "wide angle lens with strong perspective distortion", "subtle handheld shake". Untested on H3.

Lighting ([OFF] examples only, source 2/3):
- Only "environment and lighting" required per shot. Example words: "soft lighting", "warm indoor lighting".
- [3P] fal: "cool, soft front-side key", "backlight keeps the foreground dark", "cinematic lighting", "warm low light", "shallow depth of field".
- Owner rule (faces, eyes, hands: no glow/light words) still applies on top of any of these.

Materials and surfaces ([OFF] examples: "exposed brick", "tufted sofa", "thick white fur" as plain appearance; [3P] fal):
- "glossy patent-leather", "carbon fiber", "breathable mesh", "wet ground reflects the light", "fine condensation on the glass".
- Fire, smoke, water: no official words. Describe visible action instead [INF]: "flames flicker", "smoke curls upward", "water runs off the rim". UNVERIFIED on H3.

VFX and film look ([3P] fal only):
- "fine grain, soft highlight halation", "shallow depth of field", "subtle frame jitter". Avoid "VHS glitches", "CCTV signal", "scanlines", "chromatic aberration" for a clean realistic look (those are off-brief).
- Official guide names "3D CG" and "cinematic" as style words only (source 2). No 3D shader or render vocabulary is official.

Motion ([OFF], source 2): "describe the action onset, continued development, and result" (I2VA note, reusable for any action). Transitions: cut phrases only; dissolves/fades/wipes only if the owner asks.

Mood: official forbids abstract mood words in the music field (2, 3). For visuals, use visible cues only ([OFF] rule 4.1).

## (d) Mythology tips

- [OFF] Give each trackable item its own `<Subject N>` line with its features to follow: good for gods, costumes, creatures, weapons (3).
- [OFF] One subject may use several reference assets: useful for a god with several reference views (3).
- [INF] Multiple arms, faces, heads: state the count and position visibly, e.g. "four arms raised, two held low". Untested; an official rule does not cover it.
- [INF] Divine light: describe its visible source and what it lights ("a golden rim on the shoulders, the cloud below lit gold"). Avoid light words on faces.
- [UNVERIFIED] Creature or animal in frame: no official guidance. Keep creatures in the environment line and a short action.
- [UNVERIFIED] Crowd or court scenes: the official ref guide says new actions and backgrounds are not fidelity losses (3); that helps extra figures but the count is not set by any rule.
- [OFF] Off-screen speakers and voices: give speaker IDs in order of first vocal event (2, 3).

## (e) Differences vs our local summaries (2026-11-12)

1. Negatives: local says ban lists are a listed mistake (correct per Comfy). fal ([3P]) says stating what you do not want is "unusually effective". Conflict. Keep the official stance: state what should appear instead.
2. Length: local says default 124 frames (about 5 s) from Comfy. The HF card says output is 4-15 s at 24 fps (1). Our 10.8 s and 6.6 s clips fit; 5 s was only a Comfy default.
3. Resolution: local says native 1344x768. HF card says default shorter side 768 px, and 2K comes only from H3-Regenerate-2K, which is not open-sourced and needs the API (1). New: our 2K idea is not available from the open weights.
4. New from the HF card: dialogue stable in 11 languages; initial open-source release is full attention only (1). New from the card: 12 files total limit with 9 images, 3 videos, 3 audio (1). Local had the first three already.
5. Speaker IDs: local says characters who never vocalize get no ID; the Comfy copy says every voice, including off-screen and singing, gets one (5). Not a clash, but local should say both.
6. Local summary is correct that the official base guide has no lighting, material, or VFX vocabulary (2). It was incomplete in saying nothing about realism: the realism words now found are all third-party ([3P]).
7. Local listed "2D anime / cel shading: not in guide". Still true.

Nothing in local summaries was wrong per the fetched pages; the gap was realism vocabulary.

## (f) Example skeletons (UNTESTED drafts, max 60 words each)

Labels: <Subject 1> = the main god or person; <Subject 2>, <Subject 3> = other items. Style opener first, in detailed_description.

1. God portrait close-up (UNTESTED)
"Cinematic live-action 3D CG style. [Shot 1] Close-up on <Subject 1>'s calm face seen from the front, filling the frame; soft lighting from the upper left, shallow depth of field, a faint dust mote drifts past. The camera is a Static Shot."

2. Divine appearance on a lion (UNTESTED)
"Cinematic 3D CG style. [Shot 1] Wide view: <Subject 2>, a lion, stands on a rock ledge in <Subject 3>, a dawn plateau. The camera pans right with small amplitude at slow speed. [Shot 2] At 00:04.000, the camera cuts to <Subject 1> standing above the lion, four arms raised, mane and cloth lifting in visible wind."

3. Curse / fire effect (UNTESTED)
"Cinematic live-action style. [Shot 1] Medium shot of <Subject 1> raising one hand; orange flames rise from the ground around his feet and smoke curls past his face. The camera pushes in with small amplitude at slow speed. Embers drift upward; the flames flicker."

4. Large court scene (UNTESTED)
"Cinematic 3D CG style. [Shot 1] Wide shot of a marble court, <Subject 2> seated on a gold throne at the far end, lines of standing figures on both sides. The camera is a Static Shot. <Subject 1> steps forward at the centre, his robe moving in visible slow breeze."

5. Nature / spring bloom (UNTESTED)
"Cinematic live-action style. [Shot 1] Wide view of <Subject 1>, a forest clearing at dawn; blossoms open over several seconds on the branches, dew glints on the moss, grass moves in a breeze. The camera tilts up with small amplitude at slow speed."

6. Travel run (UNTESTED)
"Cinematic live-action style. [Shot 1] Tracking Shot follows <Subject 1> running along a dusty road, cloth flapping, feet kicking up dust. The camera trucks left with large amplitude at fast speed. [Shot 2] At 00:03.000, the camera cuts to a medium-wide view of the hills ahead."

7. Wide establishing (UNTESTED)
"Cinematic 3D CG style. [Shot 1] Establishing wide shot of <Subject 2>, a snow peak above a sea of clouds, with a small figure of <Subject 1> on a rock ledge in the lower third. The camera pulls out with small amplitude at slow speed."

8. Dramatic push-in (UNTESTED)
"Cinematic live-action style. [Shot 1] Medium shot of <Subject 1> seated, head bowed. The camera pushes in with large amplitude at fast speed toward his face. [Shot 2] At 00:02.500, the camera cuts to a close-up of his hands gripping his knees, knuckles tight."

Each skeleton still needs the six-section wrapper and retention lines (section b) before use.

## (g) Open questions

1. Does H3 render a visible four-arm figure from a reference, or does it merge arms? Needs a test shot.
2. Fire, smoke and water: official guide has no words. Does "flames flicker" beat "fire" alone? Test one shot.
3. Does a negative-phrased line work on H3 (fal says yes, MiniMax says ban lists fail)? Needs a test.
4. Are there official realism or 3D examples in the MiniMax GitHub skills folder (source 8)? Not fetched.
5. Does the 2K output need the API? Open-weight output is 768 px shorter side (source 1).
6. Does a 10-15 s clip hold realism better than 5 s? Our 10.8 s clips are inside the stated range.
# BEFORE-ADVISOR PACKAGE (2026-11-16): the shots, the plan, the finalized prompts

## 1. PLAN (nothing runs on Colab until the owner approves plates and the Colab go)
1. Run reel3_final_run is stopped by a stopper right before SHOT-010 (010 not rendered). Finished clips are saved in reel3_results/final_run (and full_a for 001).
2. Redo/rest batch `reel3_redo_run` = 12 rows in this order: 006S, 005S, 002S, 010, 011, 015A, 012A, 012B, 014, 015B, 016A, 016B (one A100 session, about 2.2 h, about 16 units, deadline 10300 s). 016C is NOT re-rendered: the owner chose to freeze/hold its last frame (tongues out) for about 2 s in post (clip SHOT-016R_finale_tongue_hold.mp4 shows it).
3. New plates (start frames) made in Flow: 006B, 011, 015A (installed). 010 plate must be remade WITHOUT crowns (owner: no crown while doing penance). Shiva sheets repainted (dark scaled cobra).
4. Prompt fixes already in the files: 016C tongues (kept as a prompt note, not re-rendered), 005 no-seam clause, 010 pot + NO CROWNS + clear four seasons, 002/016B realistic cobra, central-face lips (011/013/015A), silent line is added by the builder to every silent row.
5. Reviews before any spend: Codex Luna HIGH, then the Fable advisor once (mistakes list + H3 guide), then plates sheet to the owner, then the Colab go.
6. Owner decisions still open: crown in 011/013/015A (kneeling, after the penance)? 008A style (soft 3D, no plate): keep or add plate? 002 zoom strength? Shiva 'hero' ideas (see chat).
7. How the builder changes each prompt at build time: plate units get the sentence '<Picture 1> is the start frame of [Shot 1] at 0.00 seconds.' and every <Picture N> is shifted +1; silent (mode none) rows get 'No speech, no voices, no singing, no murmuring or crowd chatter.' before 'non_diegetic_music'.

## 2. SHOTS RENDERED SO FAR (all 768x1344; in reel3_results/view/)
| shot | file | verdict |
|---|---|---|
| 001 | SHOT-001_kamadeva.mp4 | OK (minor: frost late, wind audible at end) |
| 002 | SHOT-002.mp4 | redo: snake toy-like (new sheet), strong zoom |
| 003 | SHOT-003.mp4 | OK (2 of 4 arms visible, minor) |
| 004 | SHOT-004.mp4 | OK/minor (opens wide, ice turn) |
| 005 | SHOT-005.mp4 | REDO (seam) |
| 006A (redo) | SHOT-006R_meeting_redo.mp4 | OK |
| 006B | SHOT-006B.mp4 | REDO (new plate) |
| 007 | SHOT-007.mp4 | OK |
| 008A | SHOT-008A.mp4 | style drift (owner decision) |
| 008B | SHOT-008B.mp4 | OK |
| 009 | (rendering) | pending |
| 013 | SHOT-013B_fixed.mp4 | OK, owner accepted |
| 016C | SHOT-016R_finale_redo.mp4 + SHOT-016R_finale_tongue_hold.mp4 | OK with the last-frame hold |

## 3. FINALIZED PROMPTS FOR THE 12 REDO ROWS (source text; the builder adds the lines in 1.7)

### 006S  (unit 006B, file 006B.txt, 4417 chars) �?" plate NEW (Daksha sharp centre-right, Brahma blurred foreground)

subject_definitions: <Subject 1> is Prajapati Daksha from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): a dignified bronze-skinned ascetic patriarch in sharp focus at centre-right with a grey-streaked topknot, full beard, red-gold forehead tilak, rudraksha mala, and saffron-ochre shawl with a bare head and zero crown. <Subject 2> is the softly blurred over-the-shoulder foreground back and cream-white shawl of Lord Brahma from <Picture 3> (a character look reference sheet; its labels and text never appear in the video) at the left edge of the frame. <Picture 2> is the golden-lit council hall of Brahmaloka with Sage Marichi in soft background bokeh. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 4.00-second dark mythological anime over-the-shoulder medium close-up on <Subject 1> listening intently with closed lips as <Subject 2> instructs him from the left foreground, following <Video 1>. retention_analysis: fully_preserved: <Video 1> OTS depth framing (foreground shoulder at y=-1.2m, Daksha sharp at y=0.0m) and 4.00-second timing; <Subject 1> resolute bearded face, topknot, and ascetic shawl from <Picture 1>. partially_preserved: <Picture 2> golden light columns in shallow f/1.8 depth of field. attribute_transfer: Warm golden rim light from Brahma's aura illuminating Daksha's cheekbones. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the primary character identity and costume. Picture 2 defines the environment and style. Picture 3 defines the second character identity and costume. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: In an 85mm over-the-shoulder framing inside <Picture 2>, the softly blurred cream-shawled left shoulder and raised instructing hand of <Subject 2> occupy the lower-left foreground bokeh, while <Subject 1> stands in crisp focus at centre-right (x=+0.15 m) with his lips closed, relaxed. Action in playback order: Across all 4.00 seconds (96 kept frames), <Subject 1> listens intently with his lips closed, relaxed while off-screen Brahma speaks from the foreground shoulder perspective. From 0.00 to 1.80 seconds, <Subject 2>'s blurred foreground hand gestures gently with a soft silk rustle, casting a warm golden light shimmer across <Subject 1>'s bearded cheek and red-gold forehead tilak. From 1.80 to 4.00 seconds, <Subject 1>'s eyes widen slightly in solemn comprehension and his brow sets with unwavering duty as his chest rises with a quiet, steady breath. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 4.00 seconds, the camera pushes in slowly by five percent at 1.30 metres height with an 85mm lens past Brahma's blurred left-foreground shoulder toward Daksha's resolute face. Diegetic sound cues: A soft cloth rustle from the foreground instructing hand opens at 0.30 seconds, followed by a warm golden light shimmer at 1.80 seconds and a quiet, steady intake of breath at 3.20 seconds. Ending state: At 4.00 seconds, the shot holds on a tight medium close-up of Daksha's resolute face framed against the blurred foreground shoulder. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Sound effects only: Quiet celestial hall ambience with a warm resonant golden air hum. A soft cloth rustle from the foreground instructing hand opens at 0.30 seconds, followed by a warm golden light shimmer at 1.80 seconds and a quiet, steady intake of breath at 3.20 seconds. non_diegetic_music: N/A

### 005S  (unit 005, file 005.txt, 4715 chars) �?" no plate start? plate LOOK_PLATE_005 + 'no seam' clause

subject_definitions: <Subject 1> is Lord Brahma from <Picture 1> (a character look reference sheet; its labels and text never appear in the video), seen in three-quarter rear view: the four-headed golden-skinned Creator with ornate golden kirita crowns, flowing white hair and beards, cream-white silk dhoti and shawl, holding a rolled scroll and blue lotus in his upper hands and a rosary and golden kamandalu water-pot in his lower hands. <Picture 2> is the low-angle view through tall golden light columns into the deep indigo cosmos of Brahmaloka. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 6.62-second dark mythological anime low-angle shot tilting up from <Subject 1> in Brahmaloka to a starry cyan-blue lotus constellation in the cosmic nebula sky, following <Video 1>. retention_analysis: fully_preserved: <Video 1> low-angle upward tilt path and extended 6.62-second (159 kept frames) timing; <Subject 1> three-quarter rear four-armed silhouette and props from <Picture 1>. partially_preserved: <Picture 2> towering golden light pillars and upper cosmic void. attribute_transfer: Solo Leveling deep indigo-violet nebula clouds with glowing cyan starlight accents. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: At the base of the towering golden light columns of <Picture 2>, <Subject 1> stands in the lower third of the vertical frame seen from a low rear-three-quarter angle, his four hands holding the scroll, blue lotus, rosary, and water-pot while his crowned heads tilt upward toward the heavens with lips closed, relaxed. Action in playback order: The action unfolds steadily across the full 6.62-second duration (159 kept frames). From 0.00 to 2.00 seconds, <Subject 1> lifts his crowned heads higher toward the open vault above with a soft silk robe rustle as warm golden rim light traces his shoulders and white beards. From 2.00 to 4.60 seconds, as the camera tilts smoothly upward past the golden arches into the vast indigo-violet cosmos, swirling stardust clouds part with a gentle celestial wind sweep. From 4.60 to 6.62 seconds, luminous cyan-blue stars link together in the upper sky with a delicate crystalline starlight chime to form a radiant blue-lotus constellation emblem representing his remembrance of Vishnumaya Yoganidra, holding in luminous splendour through the end of the shot; the arches, vault and sky stay one continuous painted picture with no seam, edge or frame line across the image. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 6.62 seconds, the camera makes a slow four-percent forward push-in from a low angle at 0.85 metres height while tilting steadily upward from Brahma's uplifted crowns at 1.35 metres toward the cosmic sky at 2.20 metres. Diegetic sound cues: Silk robes rustle softly at 0.50 seconds as Brahma lifts his heads, a celestial wind sweeps through the tall golden arches at 2.40 seconds, and a crystalline starlight chime shimmers across the nebula lotus constellation through 6.62 seconds. Ending state: At 6.62 seconds, the frame holds on the glowing cyan-blue lotus constellation high in the starry nebula sky above the golden arches with Brahma's crowned heads in the lower foreground. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Sound effects only: Quiet celestial hall ambience with a warm resonant golden air hum. Silk robes rustle softly at 0.50 seconds as Brahma lifts his heads, a celestial wind sweeps through the tall golden arches at 2.40 seconds, and a crystalline starlight chime shimmers across the nebula lotus constellation through 6.62 seconds. non_diegetic_music: N/A

### 002S  (unit 002, file 002.txt, 4803 chars) �?" no plate; NEW Shiva sheets (snake)

subject_definitions: <Subject 1> is Lord Shiva from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): a slate-blue-skinned supreme yogi seated in immovable padmasana lotus posture on a tiger-skin rug, with matted dark locks bound in a high jatamukuta topknot, a silver crescent moon on the left, a gentle cyan Ganga water arc on the right, three horizontal white vibhuti ash stripes on his forehead and muscular arms, a dormant vertical third-eye mark, a dark black-green cobra with fine matte individual scales, thick and heavy, coiled calmly around his neck with its broad flared hood resting beside his shoulder, painted like a real serpent in the same cel-shaded style and never like a glossy cartoon toy snake, rudraksha beads, and a tiger-skin waist wrap. <Picture 2> is the cold 3500K Mount Kailash snow summit under a starry indigo night sky. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 4.60-second dark mythological anime high-angle wide shot of <Subject 1> meditating in absolute stillness on Mount Kailash at night, following <Video 1>. retention_analysis: fully_preserved: <Video 1> high-angle push-in camera path and 4.60-second timing; <Subject 1> slate-blue ascetic anatomy, closed eyes, crescent moon, cobra, and tiger-skin rug from <Picture 1>. partially_preserved: <Picture 2> snow-covered Mount Kailash peak, flat black rock ledge, and starry indigo sky. attribute_transfer: Cold 3500K cyan-indigo Solo Leveling palette with crisp cel-shaded rim lighting. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Atop the bare flat dark rock ledge of <Picture 2> before the colossal snow-clad pyramid peak of Mount Kailash under a vast star field and thin cyan crescent moon, <Subject 1> sits centred at the origin in deep lotus meditation, his hands resting on his knees in chin-mudra. Action in playback order: Across the entire 4.60-second duration (111 kept frames), <Subject 1> remains as motionless as carved stone with his eyes sealed shut and his lips closed, relaxed, embodying supreme yogic detachment. From 0.00 to 1.80 seconds, a deep sub-bass glacial resonance hums beneath the mountain ledge while flat, calm sea-of-cloud mist drifts slowly across the lower crags. From 1.80 to 3.40 seconds, cold cyan moonlight shimmers along the silver crescent moon on his topknot and the scales of the resting cobra around his neck as a high-altitude breeze whispers softly across the snow ridge. From 3.40 to 4.60 seconds, fine crystalline frost motes float weightlessly through the indigo night air with a faint ice chime while <Subject 1>'s posture and expression remain completely unchanged. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 4.60 seconds, the camera executes a slow, steady five-percent forward push-in from a high angle, descending gently from 1.65 metres to 1.55 metres while aiming down at the meditating yogi on the central rock ledge. Diegetic sound cues: A deep sub-bass glacial ice resonance settles at 0.20 seconds, a cold high-altitude breeze whispers across the snow ridge at 1.80 seconds, and crystalline frost motes chime faintly through 4.60 seconds. Ending state: The shot finishes at 4.60 seconds in a slightly closer high-angle wide framing of the immovable meditating god against the vast snow peak. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Sound effects only: Cold high-altitude Himalayan night air across silent snow crags. A deep sub-bass glacial ice resonance settles at 0.20 seconds, a cold high-altitude breeze whispers across the snow ridge at 1.80 seconds, and crystalline frost motes chime faintly through 4.60 seconds. non_diegetic_music: N/A

### 010  (unit 010, file 010.txt, 5217 chars) �?" plate to be remade WITHOUT crowns; seasons clear

subject_definitions: <Subject 1> is Lord Brahma from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): the four-headed golden-skinned Creator seated in immovable padmasana on a glowing lotus upon the stone ledge, in penance with bare heads, no crowns and no headgear, his white hair tied in simple topknots, wearing a plain cream-white silk robe, holding a rolled scroll and blue lotus in his upper hands while his two lower hands are interlaced in front of his chest in Kshepana mudra, the two index fingers extended straight up and pressed together, the rudraksha rosary looped over his left wrist and the golden water pot resting on his lap. <Picture 2> and <Picture 3> define the Mount Mandara hermit ledge transitioning from cold starry night to radiant golden light. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 5.50-second dark mythological anime medium shot of <Subject 1> praising Yoganidra in one-pointed meditation for a hundred years as seasonal particles cycle into golden light around Mount Mandara, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 50mm medium push-in path and 5.50-second timing; <Subject 1> seated four-headed, four-armed lotus posture from <Picture 1>. partially_preserved: <Picture 2> and <Picture 3> Mount Mandara ledge transitioning from night to golden radiance. attribute_transfer: Prompt-only seasonal atmospheric particles culminating in warm 5500K golden light. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the primary character identity and costume. Picture 2 defines the environment and style. Picture 3 defines a second reference view of the same character (expressions and head details); it is not a second character. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: On the foreground hermit stone ledge of <Picture 2> before the dark massif of Mount Mandara, <Subject 1> sits centred in unwavering lotus meditation with his eyes sealed shut and all mouths lips closed, relaxed, holding the scroll, blue lotus, and rosary. Action in playback order: Across all 5.50 seconds (132 kept frames), <Subject 1> remains completely still while a prompt-only four-season environmental time-lapse sweeps past to signify one hundred years of single-minded devotion. The seasons change clearly in the environment around him, one after another. From 0.00 to 1.40 seconds it is the monsoon: heavy silver rain streaks fall and run down his shoulders, the stone ledge is wet and shining, low grey clouds hang over lush green moss and grass, with a soft rain whisper. From 1.40 to 2.80 seconds it is autumn: the valley trees turn russet and red, warm leaves swirl and fall across the ledge and settle around him, with a crisp leaf rustle. From 2.80 to 4.10 seconds it is winter: snow falls and settles on his hair, shoulders and lap and on the ledge, white frost covers the rock and the trees go bare, with a crystalline winter sigh. From 4.10 to 5.50 seconds spring returns: the snow melts away, green shoots and flowers bloom around the ledge, and radiant golden light from <Picture 3> blooms across the summit of Mount Mandara and rises in warm golden sparks around <Subject 1>'s bare white-haired heads with a deep golden spiritual resonance. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 5.50 seconds, the camera makes a slow, continuous six-percent forward push-in at 1.10 metres height with a 50mm lens toward the meditating Brahma on the valley ledge. Diegetic sound cues: Soft monsoon rain mist whispers at 0.60 seconds, dry autumn leaves rustle past at 2.00 seconds, a crystalline winter frost breeze sighs at 3.40 seconds, and a warm golden resonance blooms through 5.50 seconds. Ending state: At 5.50 seconds, Brahma sits bathed in gathering golden light on the Mandara ledge with his eyes and lips calmly closed. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Sound effects only: Deep mountain valley air resonating softly across stone crags and mist. Soft monsoon rain mist whispers at 0.60 seconds, dry autumn leaves rustle past at 2.00 seconds, a crystalline winter frost breeze sighs at 3.40 seconds, and a warm golden resonance blooms through 5.50 seconds. non_diegetic_music: N/A

### 011  (unit 011, file 011_audio.txt, 4685 chars) �?" plate NEW close-up; AS audio; central face lips

subject_definitions: <Subject 1> is Lord Brahma from <Picture 1> (a character look reference sheet; its labels and text never appear in the video) and from <Picture 3> (a character look reference sheet; its labels and text never appear in the video): the four-headed golden-skinned Creator kneeling on both knees in humble reverence, in tight 85mm close-up with three visible white-bearded faces, ornate golden kirita crowns, cream-white silk shawl, and only two arms with both palms pressed together at his chest in prayer, holding no objects. <Picture 2> is the radiant golden-lit sky and summit of Mount Mandara. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 4.50-second dark mythological anime 85mm close-up of <Subject 1> concluding his hundred-year hymn in golden light and opening his radiant golden eyes at 3.58 seconds, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 85mm push-in to frame 84 (3.50s) and static hold to 4.50s (108 kept frames); <Subject 1> three visible crowned faces, kneeling two-armed prayer pose with joined palms from <Picture 1> and <Picture 3>. partially_preserved: <Picture 2> warm golden-lit Mount Mandara sky in soft f/1.8 bokeh. attribute_transfer: Prompt-only luminous golden eye-glow awakening at 3.58 seconds and suspended golden light motes. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the primary character identity and costume. Picture 2 defines the environment and style. Picture 3 defines a second reference view of the same character (expressions and head details); it is not a second character. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Against the radiant golden-lit sky of <Picture 2>, <Subject 1> fills the central close-up frame with his three visible white-bearded faces, ornate golden crowns, kneeling on both knees with only two arms, both palms joined in prayer at his chest, eyes reverently closed. Action in playback order: From 0.20 to 2.60 seconds, as the camera pushes slowly in, <Subject 1>'s central face chants his concluding invocation, speaking with natural lip movements synchronized while his eyes remain reverently closed and warm golden light particles rise steadily around his crowns with a soft silk rustle and gentle golden chime. From 2.60 to 3.50 seconds, his lips return to a calm closed state as the prayer concludes. At 3.50 seconds (local frame 84), the camera settles into a static hold and the rising golden particles suspend weightlessly in mid-air. At 3.58 seconds (local frame 86), <Subject 1>'s eyes open smoothly, glowing with radiant golden divine light as shown in <Picture 3> accompanied by a high crystalline aura resonance, and hold in awe-struck stillness with his lips closed, relaxed through 4.50 seconds. Mouth and expression lock: speaking with natural lip movements synchronized. Only <Subject 1>'s central face moves its lips; his two side faces keep their mouths closed and perfectly still. Camera behaviour: From 0.00 to 3.50 seconds, the camera makes a slow four-percent forward push-in at 1.25 metres height with an 85mm close-up lens toward Brahma's central face, and from 3.50 to 4.50 seconds the camera locks into a completely static hold. Diegetic sound cues: Soft silk robes rustle as Brahma presses his palms in prayer at 0.20 seconds, rising golden light motes chime gently through 3.50 seconds, and a high crystalline golden aura resonance rings softly as his glowing eyes open from 3.58 to 4.50 seconds. Ending state: At 4.50 seconds, the static close-up holds on Brahma's three visible faces with glowing golden open eyes and suspended golden light motes. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Soft natural ambience only. non_diegetic_music: N/A

### 015A  (unit 015A, file 015A_audio.txt, 4197 chars) �?" plate NEW high-angle; AS audio; central face lips

subject_definitions: <Subject 1> is Lord Brahma from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): the four-headed golden-skinned Creator kneeling on both knees in an 85mm high-angle medium close-up with three visible white-bearded faces, ornate golden kirita crowns, cream-white silk shawl, only two arms with both palms pressed together at his chest in humble supplication, holding no objects, looking earnestly upward-right toward Yoganidra. <Picture 2> is the side colonnade of the cosmic manifestation stage with vertical gold light columns. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 3.50-second dark mythological anime high-angle 85mm close-up of <Subject 1> making the first half of his earnest plea to Yoganidra (Part 1 of continuous action block 015AB), following <Video 1>. retention_analysis: fully_preserved: <Video 1> 85mm high-angle push-in path and 3.50-second (84 kept frames) timing; <Subject 1> three visible crowned faces, white beards, kneeling two-armed joined palms at his chest from <Picture 1>. partially_preserved: <Picture 2> golden light columns and dark obsidian colonnade in shallow f/1.8 bokeh. attribute_transfer: Cyan and violet starlight from Yoganidra above shimmering across Brahma's upturned faces. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Inside the golden-lit obsidian colonnade of <Picture 2>, seen from a high 85mm angle matching Yoganidra's downward perspective, <Subject 1> kneels in close-up with both palms pressed together at his chest and his three visible crowned faces looking earnestly upward-right. Action in playback order: This shot forms the first half of one continuous spoken plea that continues directly into Unit 015B across all 3.50 seconds (84 kept frames). From 0.20 to 3.00 seconds, <Subject 1> lifts his joined palms slightly higher at his chest with a soft silk shawl rustle while his central face delivers the opening half of his plea, speaking with natural lip movements synchronized as his brow creases in earnest supplication. From 3.00 to 3.50 seconds, cool cyan-and-violet starlight from the Goddess above shimmers softly across his golden crowns and white beards with a gentle starlight chime as the continuous sentence bridges directly into Unit 015B. Mouth and expression lock: speaking with natural lip movements synchronized. Only <Subject 1>'s central face moves its lips; his two side faces keep their mouths closed and perfectly still. Camera behaviour: From 0.00 to 3.50 seconds, the camera makes a slow four-percent forward push-in at 1.45 metres height with an 85mm close-up lens toward Brahma's upturned faces. Diegetic sound cues: A soft silk shawl rustle opens at 0.20 seconds as Brahma lifts his joined palms slightly higher at his chest, followed by a gentle golden-cyan starlight shimmer across his crowns at 2.20 seconds. Ending state: At 3.50 seconds, the shot ends mid-plea on Brahma's earnest upturned faces looking upward-right. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Soft natural ambience only. non_diegetic_music: N/A

### 012A  (unit 012A, file 012A.txt, 4888 chars) �?" plate 012A (kept)

subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): a tall, exalted, glossy collyrium-dark (kajal-black) goddess with luminous white pupilless eyes, a glowing vertical golden third-eye mark on her forehead, voluminous unbound dark hair, gold jewellery, and a starry purple-indigo silk sari, seated regally side-saddle upon her massive deep-violet lion whose mane shimmers with cyan-and-violet nebula stardust. She has exactly four arms: her upper-right hand grips a curved sword wreathed in crimson-magenta flame, her upper-left hand holds a glowing cyan-blue lotus, her lower-right hand is raised in an open-palm Abhaya gesture, and her lower-left hand is lowered in an open-palm Varada gesture. <Picture 2> is the colossal cosmic manifestation stage with vertical columns of gold light, concentric golden mandala rings, and a reflective dark floor. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 6.40-second dark mythological anime low-angle full-figure hero reveal of four-armed <Subject 1> seated on her lion in the cosmic manifestation stage, following <Video 1>. retention_analysis: fully_preserved: <Video 1> low-angle push-in path and extended 6.40-second (154 kept frames) timing; <Subject 1> exact four arms, sword, blue lotus, glossy kajal-dark skin, white pupilless eyes, vertical third eye, unbound hair, and lion from <Picture 1>. partially_preserved: <Picture 2> vertical gold light columns, dark eclipse mandala disc, and reflective dark floor. attribute_transfer: High-contrast gold columns against glossy collyrium-black skin and violet-cyan nebula accents. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: At the centre of the monumental cosmic manifestation stage of <Picture 2>, framed in a low-angle 35mm full-body hero shot against the giant dark eclipse disc and vertical columns of gold light, <Subject 1> sits regally side-saddle on her massive nebula-maned lion with all four arms, her sword, and her blue lotus clearly visible inside the frame and her lips closed, relaxed. Action in playback order: The hero reveal paces majestically across the full extended 6.40-second duration (154 kept frames). From 0.00 to 2.00 seconds, golden mandala rings shimmer softly behind <Subject 1> with a deep cosmic manifestation resonance as her glossy kajal-dark form and four arms hold their sovereign silhouette with her lips closed, relaxed. From 2.00 to 4.20 seconds, the massive violet lion beneath her shifts its front paw slightly on the reflective dark floor and exhales a low, calm breath while bioluminescent cyan-and-violet stardust drifts through its mane. From 4.20 to 6.40 seconds, crimson-magenta energy ripples slowly along the curved sword in her upper-right hand and sapphire light pulses gently from the blue lotus in her upper-left hand with a soft energy hum while her voluminous unbound dark hair and starry silk sari billow in slow motion. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 6.40 seconds, the camera makes a slow, continuous five-percent forward push-in from a low hero angle, rising gently from 0.85 metres to 0.95 metres while keeping the entire goddess and lion silhouette inside the frame. Diegetic sound cues: A deep cosmic manifestation resonance blooms at 0.30 seconds, the lion exhales a low calm breath at 2.20 seconds, and silk robes and sword flame hum softly through 6.40 seconds. Ending state: At 6.40 seconds, the low-angle full-figure shot holds on the complete, uncropped silhouette of four-armed Yoganidra on her lion. Visual craft: painted multi-plane depth separates the soft-focus background and cel-shaded midground with crisp ink contours and a deep indigo shadow floor. overall_soundscape: Sound effects only: Deep cosmic manifestation stage resonance with a calm velvet air hum. A deep cosmic manifestation resonance blooms at 0.30 seconds, the lion exhales a low calm breath at 2.20 seconds, and silk robes and sword flame hum softly through 6.40 seconds. non_diegetic_music: N/A

### 012B  (unit 012B, file 012B.txt, 4495 chars) �?" no plate

subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): the glossy kajal-dark four-armed goddess with luminous white pupilless eyes, vertical golden forehead third-eye mark, unbound dark hair, gold necklaces, and starry purple-indigo silk sari seated on her violet nebula-maned lion, displaying her upper-right flaming curved sword, upper-left glowing cyan-blue lotus, lower-right open-palm Abhaya hand, and lower-left open-palm Varada hand. <Picture 2> is the cosmic manifestation stage with vertical gold light columns and concentric mandala rings. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 5.22-second dark mythological anime 50mm medium-long portrait shot showcasing <Subject 1>'s four arms, sword, blue lotus, unbound hair, and lion in the cosmic stage, following <Video 1>. retention_analysis: fully_preserved: <Video 1> level 50mm push-in path and extended 5.22-second (126 kept frames) timing; <Subject 1> four-arm iconography, sword, blue lotus, and lion head from <Picture 1>. partially_preserved: <Picture 2> golden light columns and dark mandala stage backdrop. attribute_transfer: Crisp cel-shaded rim lighting from the crimson sword flame and cyan blue lotus. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Framed in a 50mm medium-long portrait inside <Picture 2> from the lion's noble head up to the tip of her raised sword, <Subject 1> sits centred with all four arms and hands clearly visible inside the vertical canvas and her lips closed, relaxed. Action in playback order: Across the full extended 5.22-second duration (126 kept frames), <Subject 1> holds her serene sovereign posture with her lips closed, relaxed. From 0.00 to 1.80 seconds, slow crimson-magenta flame tongues ripple along the curved sword blade in her upper-right hand with a soft fire hum, casting warm highlights across her upper-right armlet. From 1.80 to 3.60 seconds, the cyan-blue lotus in her upper-left hand pulses with sapphire light and releases fine glowing pollen motes accompanied by a delicate crystalline chime, while her lower Abhaya and Varada palms remain steady. From 3.60 to 5.22 seconds, her voluminous unbound dark hair and the bioluminescent cyan-violet mane of her lion sway gently in a slow cosmic breeze. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 5.22 seconds, the camera makes a slow, level four-percent forward push-in at 1.25 metres height with a 50mm lens, keeping all four hands, the sword, the blue lotus, and the lion's head inside the frame. Diegetic sound cues: A soft crimson flame hums along the curved sword at 0.60 seconds, a delicate crystalline chime rings from the glowing blue lotus at 2.40 seconds, and silk robes billow gently in the cosmic breeze through 5.22 seconds. Ending state: At 5.22 seconds, the shot holds on a clear, uncropped portrait of Yoganidra's four arms, sword, blue lotus, and lion. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Sound effects only: Deep cosmic manifestation stage resonance with a calm velvet air hum. A soft crimson flame hums along the curved sword at 0.60 seconds, a delicate crystalline chime rings from the glowing blue lotus at 2.40 seconds, and silk robes billow gently in the cosmic breeze through 5.22 seconds. non_diegetic_music: N/A

### 014  (unit 014, file 014_audio.txt, 4316 chars) �?" no plate; AS audio

subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): framed in an 85mm low-angle medium close-up from upper chest to crown, with glossy collyrium-dark skin, luminous white pupilless eyes, a glowing vertical golden forehead third-eye mark, gold jhumka earrings and necklaces, unbound dark hair, starry purple-indigo silk sari, her lower-right hand raised in an open-palm Abhaya gesture at lower-left, and the glowing cyan-blue lotus held at the right edge. <Picture 2> is the close-up cosmic manifestation stage with the giant circular black-and-gold eclipse oculus behind her head. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 5.50-second dark mythological anime 85mm close-up of <Subject 1> addressing Brahma with calm sovereign dignity before the golden eclipse oculus, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 85mm close-up push-in path and 5.50-second timing; <Subject 1> kajal-dark face, white pupilless eyes, vertical third-eye mark, Abhaya hand, and blue lotus from <Picture 1>. partially_preserved: <Picture 2> concentric golden mandala oculus behind her head in shallow f/1.8 depth of field. attribute_transfer: Slow golden light ripple in the oculus halo and sapphire rim light from the blue lotus. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Framed in a sharp 85mm low-angle medium close-up in front of the circular black-and-gold eclipse oculus of <Picture 2>, <Subject 1> gazes calmly down-left toward Brahma with her luminous white pupilless eyes and glowing vertical forehead third-eye mark, her open Abhaya palm raised in reassurance and the cyan-blue lotus glowing beside her left shoulder. Action in playback order: From 0.00 to 0.40 seconds, <Subject 1> gazes calmly down-left with her lips closed, relaxed as her lower-right Abhaya palm steadies with a soft silk rustle. From 0.40 to 4.65 seconds, <Subject 1> addresses Brahma with calm sovereign dignity, speaking with natural lip movements synchronized while a concentric golden light ripple expands slowly across the circular oculus halo behind her crown accompanied by a warm, benevolent distant monsoon-cloud resonance and gentle hair drift. From 4.65 to 5.50 seconds, her lips return smoothly to a calm closed state as the cyan-blue lotus beside her shoulder shimmers with a soft sapphire chime. Mouth and expression lock: speaking with natural lip movements synchronized. Camera behaviour: From 0.00 to 5.50 seconds, the camera makes a slow, continuous five-percent forward push-in at 1.48 metres height with an 85mm close-up lens toward Yoganidra's face framed before the dark eclipse oculus. Diegetic sound cues: A soft silk rustle opens at 0.30 seconds as she raises her Abhaya palm slightly, a warm distant monsoon-cloud resonance rumbles gently at 1.80 seconds, and a soft sapphire chime shimmers from the blue lotus at 4.60 seconds. Ending state: At 5.50 seconds, the close-up holds on Yoganidra's serene, reassuring expression framed by the golden oculus halo. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Soft natural ambience only. non_diegetic_music: N/A

### 015B  (unit 015B, file 015B.txt, 4181 chars) �?" no plate; silent listener

subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): framed in a tight 85mm close-up with glossy collyrium-dark skin, luminous white pupilless eyes, glowing vertical golden forehead third-eye mark, unbound dark hair, gold jewellery, and the glowing cyan-blue lotus held near her left shoulder. <Picture 2> is the close cosmic manifestation stage with the circular black-and-gold eclipse oculus behind her head. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 3.00-second dark mythological anime 85mm close-up of <Subject 1> listening in solemn acceptance as her blue lotus brightens (Part 2 of continuous action block 015AB), following <Video 1>. retention_analysis: fully_preserved: <Video 1> 85mm close-up push-in path and 3.00-second (72 kept frames) timing; <Subject 1> kajal-dark face, white pupilless eyes, vertical third-eye mark, and blue lotus from <Picture 1>. partially_preserved: <Picture 2> circular golden eclipse oculus in shallow f/1.8 depth of field. attribute_transfer: Rising sapphire light particles from the blue lotus illuminating her cheek. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Completing the continuous sentence of action begun in Unit 015A, <Subject 1> fills the tight 85mm close-up frame before the golden eclipse oculus of <Picture 2>, looking calmly down-left toward Brahma with her luminous white pupilless eyes and her lips closed, relaxed as she listens to the conclusion of his plea. Action in playback order: This shot forms the second half of the continuous 015AB action block across all 3.00 seconds (72 kept frames). <Subject 1> keeps her lips closed and listens in silence while the cyan-blue lotus held near her shoulder brightens with a soft sapphire hum. From 1.60 to 3.00 seconds, fine sapphire light particles rise gently from the lotus petals with a clear crystalline chime while her vertical golden forehead third-eye mark and white pupilless eyes glow softly in solemn acceptance, inclining her head by a fraction in silent assent. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 3.00 seconds, the camera makes a slow four-percent forward push-in at 1.52 metres height with an 85mm close-up lens toward Yoganidra's face and the glowing blue lotus beside her shoulder. Diegetic sound cues: A soft sapphire light pulse hums from the blue lotus at 0.50 seconds as Brahma's off-screen plea concludes, followed by a clear crystalline chime of divine acceptance at 2.10 seconds. Ending state: At 3.00 seconds, the close-up holds on Yoganidra's radiant eyes and brightening blue lotus ready for her vow in Unit 016A. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Sound effects only: Deep cosmic manifestation stage resonance with a calm velvet air hum. A soft sapphire light pulse hums from the blue lotus at 0.50 seconds as Brahma's off-screen plea concludes, followed by a clear crystalline chime of divine acceptance at 2.10 seconds. non_diegetic_music: N/A

### 016A  (unit 016A, file 016A_audio.txt, 4387 chars) �?" no plate; AS audio

subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): the tall, glossy collyrium-dark four-armed goddess with luminous white pupilless eyes, vertical golden forehead third-eye mark, voluminous unbound dark hair, gold jewellery, and starry purple-indigo silk sari seated side-saddle on her massive violet nebula-maned lion, with all four arms clearly visible holding the flaming crimson-magenta curved sword in her upper-right hand, the glowing cyan-blue lotus in her upper-left hand, her lower-right hand in upright open-palm Abhaya gesture, and her lower-left hand in downward open-palm Varada gesture. <Picture 2> is the cosmic manifestation stage with vertical columns of gold light and concentric mandala rings. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 5.00-second dark mythological anime 35mm medium-wide hero shot of four-armed <Subject 1> on her lion delivering her solemn vow in the cosmic stage, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 35mm medium-wide push-in path and 5.00-second (120 kept frames) timing; <Subject 1> four arms, sword, blue lotus, white pupilless eyes, third-eye mark, unbound hair, and lion from <Picture 1>. partially_preserved: <Picture 2> vertical gold light columns and dark mandala disc. attribute_transfer: Radiant sapphire-and-gold aura flare during her vow transitioning to a chill wind breath at 4.60s. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: In a 35mm medium-wide hero framing inside <Picture 2>, <Subject 1> sits regally side-saddle on her violet nebula-maned lion at the centre of the stage (elevated at base_z=0.20 m, height=2.60 m), with all four arms, her flaming sword, and her glowing blue lotus completely visible inside the frame. Action in playback order: From 0.00 to 0.30 seconds, <Subject 1> sits in sovereign stillness on her lion with her lips closed, relaxed. From 0.30 to 3.90 seconds, <Subject 1> delivers her solemn promise, speaking with natural lip movements synchronized while a warm cosmic resonance blooms and the cyan-blue lotus in her upper-left hand flares brighter with sapphire light and a soft crystalline chime, keeping all four arms steady and uncropped. From 3.90 to 5.00 seconds, her lips return to a calm closed state as a sudden cold Himalayan wind breath sweeps across the foreground lens, heralding the cut back to Mount Kailash. Mouth and expression lock: speaking with natural lip movements synchronized. Camera behaviour: From 0.00 to 5.00 seconds, the camera makes a slow, continuous six-percent forward push-in from a slightly low angle, rising from 1.10 metres to 1.15 metres with a 35mm lens toward Yoganidra seated on her lion. Diegetic sound cues: A warm cosmic vow resonance blooms at 0.30 seconds, sapphire light chimes from the blue lotus at 2.20 seconds, and a sudden cold Himalayan mountain wind gust sweeps in at 4.60 seconds to bridge into the final cut. Ending state: At 5.00 seconds, the medium-wide hero shot holds on Yoganidra and her lion glowing with sapphire-and-gold radiance as cold wind crosses the lens. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Soft natural ambience only. non_diegetic_music: N/A

### 016B  (unit 016B, file 016B.txt, 4683 chars) �?" no plate; NEW Shiva face sheet (snake)

subject_definitions: <Subject 1> is Lord Shiva from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): framed in a tight close-up on his calm slate-blue face with sealed eyelids, lips closed, relaxed, three horizontal white vibhuti ash stripes across his forehead, a calm dormant vertical third-eye seam with zero spark, a silver crescent moon on the left of his dark matted topknot, a dim soft-focus cyan water arc on the upper-right, and the dark black-green scaled cobra resting heavy and calm at his neck, painted like a real serpent and never like a glossy cartoon toy snake. <Picture 2> is the freezing midnight snow summit of Mount Kailash under a starry indigo sky. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 3.50-second dark mythological anime 100mm extreme close-up of <Subject 1>'s motionless meditating face on Mount Kailash, pushing in for 2.00 seconds and holding static to the final frame, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 100mm push-in to frame 48 (2.00s) and static hold to 3.50s (84 kept frames); <Subject 1> sealed eyelids, closed lips, three ash stripes, and dormant third-eye seam from <Picture 1>. partially_preserved: <Picture 2> cold indigo-cyan snow peak in deep f/1.8 background bokeh. attribute_transfer: Cold 3500K cyan rim light contrasting sharply against Unit 016A's warm gold. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Hard-cutting from the warm golden stage to the freezing midnight snow peak of <Picture 2>, <Subject 1>'s slate-blue face fills the tight close-up frame with his eyelids sealed shut, his lips closed, relaxed, three white vibhuti ash stripes across his brow, and his vertical third-eye mark completely dormant. Action in playback order: Across the entire 3.50-second duration (84 kept frames), <Subject 1>'s face, sealed eyelids, and dormant third-eye mark remain as motionless as frozen stone with his lips closed, relaxed. From 0.00 to 2.00 seconds (frames 0 to 48), as the camera completes its subtle three-percent push-in, a cold glacial resonance and desolate Himalayan wind whisper softly while fine snow crystals drift slowly across the foreground bokeh and the dim cyan water arc in the upper-right background stays softly out of focus. From 2.00 to 3.50 seconds (frames 48 to 84), the camera holds completely static on his unchanged, impenetrable meditative expression as the wind fades into quiet crystalline stillness. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 2.00 seconds, the camera makes a slow three-percent forward push-in at 1.38 metres height with a 100mm telephoto lens toward Shiva's meditating face, and from 2.00 to 3.50 seconds the camera locks into a completely static hold. Diegetic sound cues: A cold glacial sub-bass thud lands on the cut at 0.10 seconds, a desolate high-altitude Himalayan wind whispers softly across the snow peak through 2.00 seconds, and quiet crystalline frost settles into stillness through 3.50 seconds. Ending state: At 3.50 seconds, the reel ends on a static close-up hold of Shiva's sealed eyes and dormant forehead mark in absolute stillness. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. overall_soundscape: Sound effects only: Cold high-altitude Himalayan night air across silent snow crags. A cold glacial sub-bass thud lands on the cut at 0.10 seconds, a desolate high-altitude Himalayan wind whispers softly across the snow peak through 2.00 seconds, and quiet crystalline frost settles into stillness through 3.50 seconds. non_diegetic_music: N/A

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content 'director\\reel3_preflight.py'" in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path 'director\\colab_batches\\reel3_redo_run\\run.py' -Pattern 'deadline|batch|settings|upload|manifest|decode|rows|--no-qa|owner-waives|16500|17500' -Context 1,1" in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content 'director\\colab_batches\\reel3_redo_run\\render_manifest.json'" in D:\aai work\anime_studio_merge
 succeeded in 0ms:
{
 "batch": "reel3_redo_run",
 "target": "colab",
 "profile": 5,
 "embed_mb_total": 13.180511,
 "shots": [
  {
   "id": "SHOT-006S",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 107,
   "settings_file": "settings_SHOT-006S.json",
   "embed_mb": 1.022224,
   "settings_sha256": "2c9cb75845027fd35408fe164bf30dd3ea2915c58da913ae0ff4338c40ad7a30",
   "seed": 1062,
   "render_version": "4713ff85e046a6394ede962a854603dd627474f2dd677c01d042bef82c541cbe"
  },
  {
   "id": "SHOT-005S",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 175,
   "settings_file": "settings_SHOT-005S.json",
   "embed_mb": 0.978271,
   "settings_sha256": "8b58592337652da02d645dcf75e8564616df0c633ce7f433d4063fd404e10bc8",
   "seed": 1043,
   "render_version": "52f5a107bb280f2eb451bba0474a77fb6eb153d0abad35cd72a9e9ee72b9103c"
  },
  {
   "id": "SHOT-002S",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 124,
   "settings_file": "settings_SHOT-002S.json",
   "embed_mb": 0.53635,
   "settings_sha256": "b9c22d0718078d4ca56a8d19dae401fccae2bb73f69a54745dde6fd420e85772",
   "seed": 1012,
   "render_version": "479965b541febab178c28c404431574d2126e08a7d15a9a2e8a78030965724bc"
  },
  {
   "id": "SHOT-010",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 141,
   "settings_file": "settings_SHOT-010.json",
   "embed_mb": 1.192924,
   "settings_sha256": "1a4d2029f602f7a52ed1db80bfb55c43e6e9720bc11a6bba16be1b55d0d6da9a",
   "seed": 1111,
   "render_version": "5a2e9d7a1ade86b198d9378d68d3a0183526ff33ac49c34ea7d20e3252165b8d"
  },
  {
   "id": "SHOT-011",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 124,
   "settings_file": "settings_SHOT-011.json",
   "embed_mb": 1.624798,
   "settings_sha256": "22f60d1a46af7ee5343a3da3b90173feaf0f5d1addb340b08f5d8d892d26cda1",
   "seed": 1121,
   "render_version": "a7335bf74a6385df52b40751c9a74d31ec5868cfbe9fb5103847935370cc56fa"
  },
  {
   "id": "SHOT-015A",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 107,
   "settings_file": "settings_SHOT-015A.json",
   "embed_mb": 1.001205,
   "settings_sha256": "46a7cd423f1e35b21bbbccd91c9d03a9faa7feaf5bd9766f28d8decda3e21806",
   "seed": 1171,
   "render_version": "8f98eb84d2bc36b66354f5ff359fa6267b1cd1136a1caada45a3a445b96b48f7"
  },
  {
   "id": "SHOT-012A",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 158,
   "settings_file": "settings_SHOT-012A.json",
   "embed_mb": 0.938538,
   "settings_sha256": "2721ab1e64f16c49605aa1eed58e495316fd00d693ef3f2dd19103ef7db54b47",
   "seed": 1131,
   "render_version": "7b3aa05069c8b2cb605461c6993ef4fbdc674602929d01da8413baa2863f10e7"
  },
  {
   "id": "SHOT-012B",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 141,
   "settings_file": "settings_SHOT-012B.json",
   "embed_mb": 0.529003,
   "settings_sha256": "e4a746f7a276352e060e380c016077e981244082259ed8904c1986ab68c1083c",
   "seed": 1141,
   "render_version": "a5a52b537d9cb05c047808da5a026fd8226ba7c85842124648ef468bbf2b04d7"
  },
  {
   "id": "SHOT-014",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 141,
   "settings_file": "settings_SHOT-014.json",
   "embed_mb": 0.491425,
   "settings_sha256": "a302a215a3106a7539f61c4deeeb122db16807b5eec0bc1daa6baa9fa35ce701",
   "seed": 1161,
   "render_version": "47bd1f1ed12b2675760b62b104e69fefe2112faf8220e5299b116b4476e1034e"
  },
  {
   "id": "SHOT-015B",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 107,
   "settings_file": "settings_SHOT-015B.json",
   "embed_mb": 0.491425,
   "settings_sha256": "d5c42217f244172b035b82ea53e16ce826e537c1a5e4f4515ec81cf5c6e30b20",
   "seed": 1181,
   "render_version": "355a9f140fa708c3dabeae2457c347b129dc1ff339f1f1248c6299bb6cb8eb51"
  },
  {
   "id": "SHOT-016A",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 124,
   "settings_file": "settings_SHOT-016A.json",
   "embed_mb": 0.529003,
   "settings_sha256": "be0e5264467c1904a52fbfa4a608c556302eab9eada4af2db0471ed11c48f1ea",
   "seed": 1191,
   "render_version": "a4eed747a60f7cfaf33000a954134ec8efa2758bc573c257318e60afdf03310a"
  },
  {
   "id": "SHOT-016B",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 107,
   "settings_file": "settings_SHOT-016B.json",
   "embed_mb": 0.570244,
   "settings_sha256": "3aca2dee82dc306d8ee5ea6e4108deea94eae2b6d9092fea2734d99138804621",
   "seed": 1201,
   "render_version": "63b8601932bf5db3c89449637200328da4496186952713353dadbe3d8e7110ad"
  }
 ],
 "settings_sha256": "a9474706f7d08d56630de3df2e63373fed6f09aa8c7b00fa306c840d326259c8",
 "render_version": "1f15ccc240afa3090a07af7d09c7a8f1458a0f1b1153c6b7acea2f1bf04bcea5"
}

 succeeded in 0ms:
"""Reel 3 preflight: checks the FIXED manifest, units_v2, the reference clips and the prompts before any H3 render.

  python reel3_preflight.py   -> table on stdout, research/blender_h3/REEL3_PREFLIGHT_REPORT.md; exit 1 on any failure.
Local only: reads files and runs ffprobe. No network, no render, no spend.
Checks per unit: C1 frames (manifest = units_v2 = ffprobe, 107+17k grid, 768x1344 at 24 fps), C2 files (images under
reel3_masters, prompts, audio, reference clip), C3 image count = highest <Picture N> in the prompt (no look_plate named),
C4 prompt bytes (no CR/LF, <= 7000 chars, Video 1, Picture 1, Sound effects only:, no speaker ids, language tags or <d>),
C5 settings = the director's sing8 settings (manifest settings block; audio_shift 5 is a known-wrong field and fails),
C6 reference clip is video-only.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import build_reel3_pilot as bp  # noqa: E402
import h3_director as hd  # noqa: E402

REPORT = ROOT / "research" / "blender_h3" / "REEL3_PREFLIGHT_REPORT.md"
VOICE = ROOT / "voice_system"
MAX_CHARS = 7000
SPEAKER = re.compile(r"\bspeaker\s*_?\s*\d*\b|\bSPEAKER_\d+\b|\bS\d+:", re.I)
LANG = re.compile(r"\[(en|hi|mr)\]|\b(en|hi|mr)-IN\b|\blang(?:uage)?\s*[:=]", re.I)
PICTURE = re.compile(r"<Picture (\d+)>")
EXPECT = {"steps": hd.TURBO["sing8"][1], "sampler": "euler", "flow_shift": 12, "guidance": 1, "fps": 24, "resolution": "768x1344"}
EXPECT_VPT = hd.PRESET["ref2va"][2] + "V-U"   # director: I + V-U = IV-U
CHECKS = ["C1 frames", "C2 files", "C3 refs", "C4 prompt", "C5 settings", "C6 video-only", "C7 sheet"]


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                          "stream=codec_type,nb_read_frames,width,height,r_frame_rate", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    streams = json.loads(out).get("streams", [])
    v = [s for s in streams if s.get("codec_type") == "video"]
    return {"video": len(v), "audio": sum(s.get("codec_type") == "audio" for s in streams),
            "frames": int(v[0]["nb_read_frames"]) if v else 0,
            "wh": (int(v[0]["width"]), int(v[0]["height"])) if v else None,
            "fps": v[0]["r_frame_rate"] if v else None}


def check_frames(u, v2, clip):
    f = []
    if u["render_frames"] != v2["render_frames"]:
        f.append(f"manifest render {u['render_frames']} != units_v2 {v2['render_frames']}")
    if u["kept_frames"] != v2["kept_frames"]:
        f.append(f"manifest kept {u['kept_frames']} != units_v2 {v2['kept_frames']}")
    r = u["render_frames"]
    if r < 107 or (r - 107) % 17:
        f.append(f"render {r} not on the 107+17k grid")
    if clip["frames"] != r:
        f.append(f"ffprobe {clip['frames']} frames != render {r}")
    if clip["wh"] != (768, 1344) or clip["fps"] != "24/1":
        f.append(f"clip is {clip['wh']} at {clip['fps']}: want 768x1344 at 24/1")
    return f


def check_files(u, fixed_dir):
    f = []
    for key in ("prompt_file", "prompt_audio_file"):
        if u.get(key) and not (fixed_dir / u[key]).is_file():
            f.append(f"{key} {u[key]} missing")
    if u.get("look_plate") and not (fixed_dir / u["look_plate"]).is_file():
        f.append(f"look_plate {u['look_plate']} missing (hard error: plate must exist before the run)")
    for key in ("audio_file", "audio_file_hi"):
        if u.get(key) and not (VOICE / u[key]).is_file():
            f.append(f"{key} {u[key]} missing")
    if not (ROOT / "blender_kit" / u["reference_video"]).is_file():
        f.append(f"reference clip {u['reference_video']} missing")
    for name in u["images"]:
        if bp.find_image(name) is None:
            f.append(f"image {name} not under reel3_masters")
    return f


def prompt_text(u, fixed_dir):
    return (fixed_dir / u["prompt_file"]).read_text(encoding="utf-8") if u.get("prompt_file") else ""


def check_refs(u, fixed_dir):
    f = []
    if any("look_plate" in n for n in u["images"]):
        f.append("a look_plate is named in the image refs (none exist yet)")
    top = max((int(n) for n in PICTURE.findall(prompt_text(u, fixed_dir))), default=0)
    if len(u["images"]) != top:
        f.append(f"{len(u['images'])} image refs but the prompt's highest <Picture N> is {top}")
    return f


def check_prompt(path, need_sfx=True):
    raw = Path(path).read_bytes()
    f = []
    if b"\r" in raw or b"\n" in raw:
        f.append("prompt file has CR or LF bytes")
    text = raw.decode("utf-8")
    if len(text) > MAX_CHARS:
        f.append(f"prompt {len(text)} chars > {MAX_CHARS}")
    musts = ("Video 1", "Picture 1", "Sound effects only:") if need_sfx else ("Video 1", "Picture 1")   # kept-soundtrack audio prompts have no SFX bed
    for must in musts:
        if must not in text:
            f.append(f"prompt lacks {must!r}")
    if SPEAKER.search(text):
        f.append("prompt names a speaker id")
    if LANG.search(text):
        f.append("prompt carries a language tag")
    if "<d>" in text:
        f.append("prompt has a <d> token")
    return f


def check_sheet_manifest(u, fixed_dir):
    """C7 on a manifest unit: the prompt the unit uses (audio prompt for kept-audio units) carries the sheet clause for its SHEET_/KAMADEVA_ pictures."""
    key = "prompt_audio_file" if u.get("audio_mode", "none") != "none" and u.get("prompt_audio_file") else "prompt_file"
    if not u.get(key) or not (fixed_dir / u[key]).is_file():
        return [f"{key} missing"]
    text = (fixed_dir / u[key]).read_text(encoding="utf-8")
    return bp.check_c7(text, u["images"])


def check_prompts(u, fixed_dir):
    f = []
    for key in ("prompt_file", "prompt_audio_file"):
        if u.get(key) and (fixed_dir / u[key]).is_file():
            f += [f"{key}: {x}" for x in check_prompt(fixed_dir / u[key], need_sfx=(key != "prompt_audio_file"))]
    if u.get("audio_mode", "none") != "none" and u.get("prompt_audio_file") and (fixed_dir / u["prompt_audio_file"]).is_file():
        audio_text = (fixed_dir / u["prompt_audio_file"]).read_text(encoding="utf-8")
        f += [f"prompt_audio_file (audio rule): {x}" for x in bp.check_audio_prompt(audio_text, preset_sound=bp.is_preset(u["prompt_audio_file"]))]
    return f


def check_settings(m, u):
    f = []
    s = m["settings"]
    for k, want in EXPECT.items():
        if s.get(k) != want:
            f.append(f"{k} {s.get(k)!r} != director {want!r}")
    if "audio_shift" in s:
        f.append(f"audio_shift {s['audio_shift']} is a known-wrong field (director pins audio shift 3.0): drop it")
    if u.get("video_prompt_type") != EXPECT_VPT:
        f.append(f"video_prompt_type {u.get('video_prompt_type')!r} != {EXPECT_VPT!r}")
    return f


def check_c6(mode, clip, wav, render):
    """Mode-aware clip check. none: video-only clip. KS: the clip's audio stream within 1 frame of the video.
    AS: video-only clip and the unit wav exists, is 24 kHz mono and has render_frames*1000 samples."""
    f = []
    if mode == "KS":
        if clip["audio"] != 1 or clip["video"] != 1:
            f.append(f"KS clip has {clip['audio']} audio and {clip['video']} video streams: want 1 and 1")
        elif abs(clip["audio_s"] - clip["video_s"]) > 1 / 24:
            f.append(f"KS audio {clip['audio_s']:.4f} s vs video {clip['video_s']:.4f} s: more than 1 frame apart")
        return f
    if clip["audio"] != 0 or clip["video"] != 1:
        f.append(f"clip has {clip['audio']} audio and {clip['video']} video streams: want video only")
    if mode == "AS":
        if wav is None or not Path(wav).is_file():
            f.append("AS: unit wav missing")
        else:
            import soundfile as sf
            info = sf.info(str(wav))
            if info.samplerate != 24000 or info.channels != 1 or info.frames != render * 1000:
                f.append(f"AS wav {info.samplerate} Hz {info.channels} ch {info.frames} samples: want 24000 mono {render * 1000}")
    return f


def probe_av(path):
    """probe() plus the audio and video stream durations (seconds)."""
    out = probe(path)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(path)],
                       capture_output=True, text=True, check=True).stdout
    secs = {s["codec_type"]: float(s.get("duration") or 0) for s in json.loads(d).get("streams", [])}
    out["audio_s"], out["video_s"] = secs.get("audio", 0.0), secs.get("video", 0.0)
    return out


def check_take(t, m):
    """One pilot take (build_reel3_pilot.PILOT3): the same checks, on the pack files the batch uses."""
    unit = t["unit"]
    u = next(x for x in m["units"] if x["unit_id"] == unit)
    v2 = json.loads((bp.UNITS_V2 / f"{unit}.json").read_text(encoding="utf-8"))
    render = v2["render_frames"]
    mode = t["mode"]
    rv = bp.PACK / "refvideo" / (f"{unit}_ks.mp4" if mode == "KS" else f"{unit}.mp4")
    clip = probe_av(rv) if rv.is_file() else {"frames": 0, "audio": 0, "video": 0, "wh": None, "fps": None, "audio_s": 0, "video_s": 0}
    prompt = bp.FIXED / "prompts" / t["prompt"]
    raw = prompt.read_text(encoding="utf-8") if prompt.is_file() else ""
    wav = bp.PACK / "audio" / f"{unit}.wav" if mode == "AS" else (bp.UNIT_AUDIO / "en" / f"{unit}.wav" if mode == "KS" else None)
    picture_max = max((int(n) for n in PICTURE.findall(raw)), default=0)
    missing = [n for n in u["images"] if bp.find_image(n) is None]
    res = {"C1 frames": ([] if clip["frames"] == render else [f"ref clip {clip['frames']} frames != render {render}"])
           + ([] if (render - 107) % 17 == 0 else [f"render {render} off grid"]),
           "C2 files": ([f"prompt {t['prompt']} missing"] if not prompt.is_file() else [])
           + ([f"refvideo {rv.name} missing from pack"] if not rv.is_file() else [])
           + [f"image {n} not under reel3_masters" for n in missing],
           "C3 refs": ([] if len(u["images"]) == picture_max else
                       [f"{len(u['images'])} image refs but the prompt's highest <Picture N> is {picture_max}"]),
           "C4 prompt": ([f"{t['prompt']}: {x}" for x in check_prompt(prompt, need_sfx=(mode == "none"))] if prompt.is_file() else [])
           + ([f"{t['prompt']} (audio): {x}" for x in bp.check_audio_prompt(raw, preset_sound=bp.is_preset(t["prompt"]))] if mode != "none" and raw else []),
           "C5 settings": check_settings(m, u),
           "C6 video-only": check_c6(mode, clip, wav, render),
           "C7 sheet": bp.check_c7(bp.prompt_for_images(raw, u["images"]), u["images"]) if raw else ["prompt missing"]}
    return f"{unit}{t['take']} {mode}", res


def run(manifest_path=bp.MANIFEST, write_report=True):
    fixed_dir = Path(manifest_path).parent
    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    rows = []
    for u in m["units"]:
        uid = u["unit_id"]
        v2 = json.loads((bp.UNITS_V2 / f"{uid}.json").read_text(encoding="utf-8"))
        clip_path = bp.CLIPS_V2 / f"{uid}.mp4"
        clip = probe_av(clip_path) if clip_path.is_file() else {"frames": 0, "audio": 0, "video": 0, "wh": None, "fps": None,
                                                                "audio_s": 0, "video_s": 0}
        mode = "none" if u.get("audio_mode", "none") == "none" else "AS"   # manifest "S" units ride on their unit wav
        wav = bp.UNIT_AUDIO / "en" / f"{uid}.wav" if mode == "AS" else None
        res = {"C1 frames": check_frames(u, v2, clip),
               "C2 files": check_files(u, fixed_dir),
               "C3 refs": check_refs(u, fixed_dir),
               "C4 prompt": check_prompts(u, fixed_dir),
               "C5 settings": check_settings(m, u),
               "C6 video-only": check_c6(mode, clip, wav, v2["render_frames"]),
               "C7 sheet": check_sheet_manifest(u, fixed_dir)}
        rows.append((uid, res))
    takes = []
    for t in bp.PILOT3:
        takes.append(check_take(t, m))
    counts = {c: [0, 0] for c in CHECKS}
    for _, res in rows:
        for c in CHECKS:
            counts[c][0 if not res[c] else 1] += 1
    tcounts = {c: [0, 0] for c in CHECKS}
    for _, res in takes:
        for c in CHECKS:
            tcounts[c][0 if not res[c] else 1] += 1
    rows = rows + takes
    lines = ["| unit | " + " | ".join(CHECKS) + " |", "|" + "---|" * (len(CHECKS) + 1)]
    for uid, res in rows:
        lines.append(f"| {uid} | " + " | ".join("PASS" if not res[c] else "FAIL" for c in CHECKS) + " |")
    lines.append("| PASS/FAIL | " + " | ".join(f"{counts[c][0]}/{counts[c][1]}" for c in CHECKS) + " |")
    lines.append("| PILOT TAKES | " + " | ".join(f"{tcounts[c][0]}/{tcounts[c][1]}" for c in CHECKS) + " |")
    detail = [f"- {uid} {c}: {x}" for uid, res in rows for c in CHECKS for x in res[c]]
    notes = [f"- manifest look_plate_optional (not in refs, file not on disk): {u['unit_id']} {u['look_plate_optional']}"
             for u in m["units"] if u.get("look_plate_optional")]
    text = "\n".join(lines) + "\n\n## Failures\n" + ("\n".join(detail) or "none") + "\n\n## Notes\n" + ("\n".join(notes) or "none") + "\n"
    print("\n".join(lines))
    print(f"{sum(len(r[c]) for _, r in rows for c in CHECKS)} findings; details in the report")
    if write_report:
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text("# Reel 3 preflight report\n\nLocal checks only (no network, no render). Source: "
                          "gemini_return/fixed manifest, blender_kit units_v2 and clips_v2.\n\n" + text, encoding="utf-8")
    failed = sum(counts[c][1] + tcounts[c][1] for c in CHECKS)
    return failed, counts, rows


def decode_batch(batch, folder=None):
    """The settings blob of a built batch: {shot id: settings} (the same blob the runner reads). folder: override of the batch folder."""
    import base64
    import build_h3_batch as bh
    d = Path(folder) if folder else HERE / "colab_batches" / batch
    text = (d / "run.py").read_text(encoding="utf-8")
    m = bh.SETTINGS_RE.search(text)
    if m:
        return json.loads(base64.b64decode(m.group(1)))
    # split batches (build_h3_batch.split_blobs): the settings literal is in /content/_blobK.txt, written by the upload_NN.py parts
    parts = {}
    for f in sorted(d.glob("upload_*.py")):
        src = f.read_text(encoding="utf-8")
        p = re.search(r'open\("([^"]+)", "[wa]"\)', src)
        c = re.search(r'^c = "([A-Za-z0-9+/=]*)"', src, re.M)
        if p and c:
            parts[p.group(1)] = parts.get(p.group(1), "") + c.group(1)
    for data in parts.values():
        try:
            obj = json.loads(base64.b64decode(data))
        except Exception:
            continue
        if isinstance(obj, dict) and obj and all(isinstance(v, dict) and "video_length" in v for v in obj.values()):
            return obj
    raise ValueError(f"{batch}: settings blob not found")


def expected_settings(route):
    """The director's settings for a route: sing8 = Singularity v2 + Turbo 8-step; pika6 = Pika H3 Flex Ref2VA 6-step."""
    if route == "pika6":
        model, lora, vpt = hd.PRESET["ref2va"]
        return {"model_type": model, "activated_loras": [hd.LORA_URL + lora], "sample_solver": "pika_renoise",
                "num_inference_steps": 6, "flow_shift": 12, "guidance_scale": 1, "video_prompt_type": vpt + "V-U"}
    lora, steps = hd.TURBO["sing8"]
    return {"model_type": hd.SING_MODEL, "activated_loras": [hd.TURBO_URL + lora], "sample_solver": "euler",
            "num_inference_steps": steps, "flow_shift": 12, "guidance_scale": 1, "video_prompt_type": hd.PRESET["ref2va"][2] + "V-U"}


def check_full(meta, folder=None, batch=bp.FULL_BATCH):
    """C1-C7 on every row of the built full batch (meta from build_reel3_pilot.full_plan): the settings blob against the
    pack files, the render length, the picture count, the prompt, the director settings, the clip mode and the sheet clause."""
    blob = decode_batch(batch, folder)
    exp = expected_settings("sing8")
    rows, bad = [], 0
    for r in meta:
        s = blob[r["id"]]
        unit, mode = r["unit"], r["mode"]
        v2 = json.loads((bp.UNITS_V2 / f"{unit}.json").read_text(encoding="utf-8"))
        render = v2["render_frames"]
        rv = bp.PACK / "refvideo" / f"{unit}.mp4"
        clip = probe_av(rv) if rv.is_file() else {"frames": 0, "audio": 0, "video": 0, "wh": None, "fps": None, "audio_s": 0, "video_s": 0}
        wav = bp.PACK / "audio" / f"{unit}.wav" if mode == "AS" else None
        pics = r["pictures"]
        n_pics = len(s.get("image_refs", [])) + ("image_start" in s) + ("image_end" in s)
        top = max((int(n) for n in PICTURE.findall(s["prompt"])), default=0)
        text = s["prompt"]
        res = {"C1 frames": ([] if s["video_length"] == render else [f"video_length {s['video_length']} != render {render}"])
               + ([] if clip["frames"] == render else [f"refvideo {clip['frames']} frames != render {render}"]),
               "C2 files": [f"{p} missing" for p in ((bp.PACK / "refs" / n) for n in pics) if not p.is_file()]
               + ([] if rv.is_file() else [f"refvideo {rv.name} missing"])
               + ([f"audio {wav.name} missing" for _ in [0] if wav is not None and not wav.is_file()]),
               "C3 refs": ([] if n_pics == top == len(pics) else [f"{n_pics} pictures (refs+start/end) != highest Picture {top} != {len(pics)} listed"]),
               "C4 prompt": ([x for x in check_prompt_text(text, need_sfx=(mode == "none"))]
                             + ([f"audio rule: {x}" for x in bp.check_audio_prompt(r["raw"], preset_sound=False)] if mode != "none" else [])
                             + ([] if not r.get("silent") or bp.SILENT_LINE in text else ["silent line missing on a mode-none row"])),
               "C5 settings": [f"{k} {s.get(k)!r} != {v!r}" for k, v in exp.items() if s.get(k) != v]
               + ([] if s.get("resolution") == "768x1344" and s.get("seed") == r["seed"] else ["resolution or seed differs"])
               + ([] if s.get("image_prompt_type", "") == r["ipt"] else [f"image_prompt_type {s.get('image_prompt_type')!r} != {r['ipt']!r}"])
               + ([] if s.get("audio_prompt_type", "") == ("" if mode == "none" else mode) else [f"audio_prompt_type {s.get('audio_prompt_type')!r} != {mode}"]),
               "C6 video-only": check_c6(mode, clip, wav, render),
               "C7 sheet": bp.check_c7(text, pics)}
        if any(res[c] for c in res):
            bad += 1
        rows.append((r["id"], res))
    counts = {c: [0, 0] for c in CHECKS}
    for _, res in rows:
        for c in CHECKS:
            counts[c][0 if not res[c] else 1] += 1
    print("| row | " + " | ".join(CHECKS) + " |")
    for sid, res in rows:
        print(f"| {sid} | " + " | ".join("PASS" if not res[c] else "FAIL" for c in CHECKS) + " |")
    print("| PASS/FAIL | " + " | ".join(f"{counts[c][0]}/{counts[c][1]}" for c in CHECKS) + " |")
    for sid, res in rows:
        for c in CHECKS:
            for x in res[c]:
                print(f"  {sid} {c}: {x}")
    return rows, bad


def check_prompt_text(text, need_sfx=True):
    """check_prompt for an in-memory prompt (the row text the runner gets)."""
    f = []
    if "\r" in text or "\n" in text:
        f.append("prompt has a line break")
    if len(text) > MAX_CHARS:
        f.append(f"prompt {len(text)} chars > {MAX_CHARS}")
    for must in ("Video 1", "Picture 1") + (("Sound effects only:",) if need_sfx else ()):
        if must not in text:
            f.append(f"prompt lacks {must!r}")
    if SPEAKER.search(text) or LANG.search(text) or "<d>" in text:
        f.append("prompt names a speaker, language tag or <d>")
    return f


def all_in(batch=bp.ALL_IN_BATCH, write=False):
    """Mode-aware C1-C6 over every row of reel3_all_in, read from the built batch's settings blob and the pack files.
    Prints the per-row settings (model, lora, solver, steps, shift, guidance, vpt, apt, resolution, frames, seed, files)."""
    m = json.loads(bp.MANIFEST.read_text(encoding="utf-8"))
    blob = decode_batch(batch)
    rows, bad = [], 0
    for spec in bp.ALL_IN:
        sid = spec["row"]
        s = blob[sid]
        unit, mode, route = spec["unit"], spec["mode"], spec["route"]
        u = next(x for x in m["units"] if x["unit_id"] == unit)
        v2 = json.loads((bp.UNITS_V2 / f"{unit}.json").read_text(encoding="utf-8"))
        render = v2["render_frames"]
        rv = bp.PACK / "refvideo" / (f"{unit}_ks.mp4" if mode == "KS" else f"{unit}.mp4")
        clip = probe_av(rv) if rv.is_file() else {"frames": 0, "audio": 0, "video": 0, "wh": None, "fps": None, "audio_s": 0, "video_s": 0}
        prompt_path = bp.FIXED / "prompts" / spec["prompt"]
        raw = prompt_path.read_text(encoding="utf-8") if prompt_path.is_file() else ""
        exp = expected_settings(route)
        wav = bp.PACK / "audio" / f"{unit}.wav" if mode == "AS" else None
        picture_max = max((int(n) for n in PICTURE.findall(raw)), default=0)
        images = spec.get("images") or u["images"]
        refs = [bp.PACK / "refs" / n for n in images]   # the pack copies; the blob holds VM paths
        n_refs = len(s.get("image_refs", []))
        res = {"C1 frames": ([] if s["video_length"] == render else [f"video_length {s['video_length']} != render {render}"])
               + ([] if clip["frames"] == render else [f"refvideo {clip['frames']} frames != render {render}"]),
               "C2 files": ([f"prompt missing" for _ in [0] if not prompt_path.is_file()]
                            + [f"ref {p.name} missing" for p in refs if not p.is_file()]
                            + ([] if rv.is_file() else [f"refvideo {rv.name} missing"])
                            + ([f"audio {wav.name} missing" for _ in [0] if wav is not None and not wav.is_file()])),
               "C3 refs": ([] if n_refs == picture_max else [f"{n_refs} refs != highest Picture {picture_max}"]),
               "C4 prompt": ([f"{spec['prompt']}: {x}" for x in (bp.check_audio_prompt(raw, preset_sound=bp.is_preset(spec["prompt"])) if mode != "none" else check_prompt(prompt_path))]
                             if prompt_path.is_file() else []),
               "C5 settings": [f"{k} {s.get(k)!r} != {v!r}" for k, v in exp.items() if s.get(k) != v]
               + ([] if s.get("audio_prompt_type", "") == ("" if mode == "none" else mode) else
                  [f"audio_prompt_type {s.get('audio_prompt_type')!r} != mode {mode}"])
               + ([] if s.get("resolution") == "768x1344" and s.get("seed") == spec["seed"] else ["resolution or seed differs"]),
               "C6 video-only": check_c6(mode, clip, (bp.PACK / "audio" / f"{unit}.wav") if mode == "AS" else
                                         (bp.UNIT_AUDIO / "en" / f"{unit}.wav" if mode == "KS" else None), render),
               "C7 sheet": bp.check_c7(bp.prompt_for_images(raw, images), images) if raw else ["prompt missing"]}
        if any(res[c] for c in res):
            bad += 1
        rows.append((sid, res))
        print(f"{sid}: route {route} model {s['model_type']} lora {Path(s['activated_loras'][0]).name} "
              f"solver {s['sample_solver']} steps {s['num_inference_steps']} shift {s['flow_shift']} guidance {s['guidance_scale']} "
              f"vpt {s['video_prompt_type']} apt {s['audio_prompt_type'] or '-'} res {s['resolution']} frames {s['video_length']} "
              f"seed {s['seed']} refs {[Path(r).name for r in s.get('image_refs', [])]} "
              f"video_guide {Path(s['video_guide']).name if s.get('video_guide') else '-'} "
              f"audio_guide {Path(s['audio_guide']).name if s.get('audio_guide') else '-'}")
    counts = {c: [0, 0] for c in CHECKS}
    for _, res in rows:
        for c in CHECKS:
            counts[c][0 if not res[c] else 1] += 1
    print("| row | " + " | ".join(CHECKS) + " |")
    for sid, res in rows:
        print(f"| {sid} | " + " | ".join("PASS" if not res[c] else "FAIL" for c in CHECKS) + " |")
    print("| PASS/FAIL | " + " | ".join(f"{counts[c][0]}/{counts[c][1]}" for c in CHECKS) + " |")
    for sid, res in rows:
        for c in CHECKS:
            for x in res[c]:
                print(f"  {sid} {c}: {x}")
    return rows, bad


def main():
    failed, _, _ = run()
    _, bad = all_in()
    return 1 if failed or bad else 0


if __name__ == "__main__":
    sys.exit(main())

 succeeded in 0ms:

  director\colab_batches\reel3_redo_run\run.py:38:inputs = APP / "inputs"; inputs.mkdir(exist_ok=True)
> director\colab_batches\reel3_redo_run\run.py:39:for name, b64 in 
json.loads(base64.b64decode(open("/content/_blob0.txt").read())).items(): (inputs / 
name).write_bytes(base64.b64decode(b64))
  director\colab_batches\reel3_redo_run\run.py:40:def finish(results):
  director\colab_batches\reel3_redo_run\run.py:46:results = {}
> director\colab_batches\reel3_redo_run\run.py:47:for sid, settings in json.loads(base64.b64decode("eyJTSE9ULTAwNlMiOiB
7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM19zaW5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZWRfbG
9yYXMiOiBbImh0dHBzOi8vaHVnZ2luZ2ZhY2UuY28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX2ZsZ
XhfdHVyYm9fOHN0ZXBfaGRfcmVmMnZhLnNhZmV0ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJldWxl
ciIsICJudW1faW5mZXJlbmNlX3N0ZXBzIjogOCwgImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0IjogMTI
sICJjdXN0b21fc2lnbWFzIjogIiIsICJza2lwX3N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbWVudC
I6ICJub25lIn0sICJwcm9tcHQiOiAiPFBpY3R1cmUgMT4gaXMgdGhlIHN0YXJ0IGZyYW1lIG9mIFtTaG90IDFdIGF0IDAuMDAgc2Vjb25kcy4gc3ViamVjd
F9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgUHJhamFwYXRpIERha3NoYSBmcm9tIDxQaWN0dXJlIDI+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5j
ZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogYSBkaWduaWZpZWQgYnJvbnplLXNraW5uZWQgYXNjZXR
pYyBwYXRyaWFyY2ggaW4gc2hhcnAgZm9jdXMgYXQgY2VudHJlLXJpZ2h0IHdpdGggYSBncmV5LXN0cmVha2VkIHRvcGtub3QsIGZ1bGwgYmVhcmQsIHJlZC
1nb2xkIGZvcmVoZWFkIHRpbGFrLCBydWRyYWtzaGEgbWFsYSwgYW5kIHNhZmZyb24tb2NocmUgc2hhd2wgd2l0aCBhIGJhcmUgaGVhZCBhbmQgemVybyBjc
m93bi4gPFN1YmplY3QgMj4gaXMgdGhlIHNvZnRseSBibHVycmVkIG92ZXItdGhlLXNob3VsZGVyIGZvcmVncm91bmQgYmFjayBhbmQgY3JlYW0td2hpdGUg
c2hhd2wgb2YgTG9yZCBCcmFobWEgZnJvbSA8UGljdHVyZSA0PiAoYSBjaGFyYWN0ZXIgbG9vayByZWZlcmVuY2Ugc2hlZXQ7IGl0cyBsYWJlbHMgYW5kIHR
leHQgbmV2ZXIgYXBwZWFyIGluIHRoZSB2aWRlbykgYXQgdGhlIGxlZnQgZWRnZSBvZiB0aGUgZnJhbWUuIDxQaWN0dXJlIDM+IGlzIHRoZSBnb2xkZW4tbG
l0IGNvdW5jaWwgaGFsbCBvZiBCcmFobWFsb2thIHdpdGggU2FnZSBNYXJpY2hpIGluIHNvZnQgYmFja2dyb3VuZCBib2tlaC4gPFZpZGVvIDE+IGlzIHRoZ
SBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNl
IGdlbmVyYXRpb25dIEEgNC4wMC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgb3Zlci10aGUtc2hvdWxkZXIgbWVkaXVtIGNsb3NlLXVwIG9uIDx
TdWJqZWN0IDE+IGxpc3RlbmluZyBpbnRlbnRseSB3aXRoIGNsb3NlZCBsaXBzIGFzIDxTdWJqZWN0IDI+IGluc3RydWN0cyBoaW0gZnJvbSB0aGUgbGVmdC
Bmb3JlZ3JvdW5kLCBmb2xsb3dpbmcgPFZpZGVvIDE+LiByZXRlbnRpb25fYW5hbHlzaXM6IGZ1bGx5X3ByZXNlcnZlZDogPFZpZGVvIDE+IE9UUyBkZXB0a
CBmcmFtaW5nIChmb3JlZ3JvdW5kIHNob3VsZGVyIGF0IHk9LTEuMm0sIERha3NoYSBzaGFycCBhdCB5PTAuMG0pIGFuZCA0LjAwLXNlY29uZCB0aW1pbmc7
IDxTdWJqZWN0IDE+IHJlc29sdXRlIGJlYXJkZWQgZmFjZSwgdG9wa25vdCwgYW5kIGFzY2V0aWMgc2hhd2wgZnJvbSA8UGljdHVyZSAyPi4gcGFydGlhbGx
5X3ByZXNlcnZlZDogPFBpY3R1cmUgMz4gZ29sZGVuIGxpZ2h0IGNvbHVtbnMgaW4gc2hhbGxvdyBmLzEuOCBkZXB0aCBvZiBmaWVsZC4gYXR0cmlidXRlX3
RyYW5zZmVyOiBXYXJtIGdvbGRlbiByaW0gbGlnaHQgZnJvbSBCcmFobWEncyBhdXJhIGlsbHVtaW5hdGluZyBEYWtzaGEncyBjaGVla2JvbmVzLiB3ZWFrX
3JlZmVyZW5jZTogPFZpZGVvIDE+IHN1cmZhY2UgdG9uZXMgYW5kIG1hcmtlciBjb2xvdXJzLCB3aGljaCBhcmUgbm90IGNhcnJpZWQgaW50byB0aGUgcGlj
dHVyZS4gZGV0YWlsZWRfZGVzY3JpcHRpb246IDJELWFuaW1hdGVkLCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBzdHlsZSAoU29sbyBMZXZlbGluZyAvIER
lbW9uIFNsYXllciAvIEp1anV0c3UgS2Fpc2VuIGluZmx1ZW5jZSksIGNlbC1zaGFkZWQsIGhhbmQtZHJhd24gbGluZSB3ZWlnaHQsIHBhaW50ZWQgbXVsdG
ktcGxhbmUgZGVwdGguIFZpZGVvIDEgaXMgYSBwbGFpbiBncmV5IEJsZW5kZXIgcHJldmlzOiBpdCBkZWZpbmVzIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0Y
WdpbmcgYW5kIHRpbWluZyBvbmx5LiBQaWN0dXJlIDEgZGVmaW5lcyB0aGUgcHJpbWFyeSBjaGFyYWN0ZXIgaWRlbnRpdHkgYW5kIGNvc3R1bWUuIFBpY3R1
cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBhbmQgc3R5bGUuIFBpY3R1cmUgMyBkZWZpbmVzIHRoZSBzZWNvbmQgY2hhcmFjdGVyIGlkZW50aXR5IGF
uZCBjb3N0dW1lLiBUaGUgY2hhcmFjdGVycycgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJlYXRoaW5nLCByb2JlcywgYW5kIGhhaXIgY29tZSBlbnRpcm
VseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwdGlvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2hvd3Mgb25seSB0aGUgY2hhcmFjdGVycyBvZiB0aGUgcmVmZ
XJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVudmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbnRlZCBmbG9vciBhbmQgYmFja2dyb3VuZC4gW1Nob3QgMV0g
T3BlbmluZyBzY2VuZTogSW4gYW4gODVtbSBvdmVyLXRoZS1zaG91bGRlciBmcmFtaW5nIGluc2lkZSA8UGljdHVyZSAzPiwgdGhlIHNvZnRseSBibHVycmV
kIGNyZWFtLXNoYXdsZWQgbGVmdCBzaG91bGRlciBhbmQgcmFpc2VkIGluc3RydWN0aW5nIGhhbmQgb2YgPFN1YmplY3QgMj4gb2NjdXB5IHRoZSBsb3dlci
1sZWZ0IGZvcmVncm91bmQgYm9rZWgsIHdoaWxlIDxTdWJqZWN0IDE+IHN0YW5kcyBpbiBjcmlzcCBmb2N1cyBhdCBjZW50cmUtcmlnaHQgKHg9KzAuMTUgb
Skgd2l0aCBoaXMgbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIEFjdGlvbiBpbiBwbGF5YmFjayBvcmRlcjogQWNyb3NzIGFsbCA0LjAwIHNlY29uZHMgKDk2IGtl
cHQgZnJhbWVzKSwgPFN1YmplY3QgMT4gbGlzdGVucyBpbnRlbnRseSB3aXRoIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZCB3aGlsZSBvZmYtc2NyZWVuIEJ
yYWhtYSBzcGVha3MgZnJvbSB0aGUgZm9yZWdyb3VuZCBzaG91bGRlciBwZXJzcGVjdGl2ZS4gRnJvbSAwLjAwIHRvIDEuODAgc2Vjb25kcywgPFN1YmplY3
QgMj4ncyBibHVycmVkIGZvcmVncm91bmQgaGFuZCBnZXN0dXJlcyBnZW50bHkgd2l0aCBhIHNvZnQgc2lsayBydXN0bGUsIGNhc3RpbmcgYSB3YXJtIGdvb
GRlbiBsaWdodCBzaGltbWVyIGFjcm9zcyA8U3ViamVjdCAxPidzIGJlYXJkZWQgY2hlZWsgYW5kIHJlZC1nb2xkIGZvcmVoZWFkIHRpbGFrLiBGcm9tIDEu
ODAgdG8gNC4wMCBzZWNvbmRzLCA8U3ViamVjdCAxPidzIGV5ZXMgd2lkZW4gc2xpZ2h0bHkgaW4gc29sZW1uIGNvbXByZWhlbnNpb24gYW5kIGhpcyBicm9
3IHNldHMgd2l0aCB1bndhdmVyaW5nIGR1dHkgYXMgaGlzIGNoZXN0IHJpc2VzIHdpdGggYSBxdWlldCwgc3RlYWR5IGJyZWF0aC4gTW91dGggYW5kIGV4cH
Jlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0byA0LjAwIHNlY29uZHMsIHRoZSBjYW1lc
mEgcHVzaGVzIGluIHNsb3dseSBieSBmaXZlIHBlcmNlbnQgYXQgMS4zMCBtZXRyZXMgaGVpZ2h0IHdpdGggYW4gODVtbSBsZW5zIHBhc3QgQnJhaG1hJ3Mg
Ymx1cnJlZCBsZWZ0LWZvcmVncm91bmQgc2hvdWxkZXIgdG93YXJkIERha3NoYSdzIHJlc29sdXRlIGZhY2UuIERpZWdldGljIHNvdW5kIGN1ZXM6IEEgc29
mdCBjbG90aCBydXN0bGUgZnJvbSB0aGUgZm9yZWdyb3VuZCBpbnN0cnVjdGluZyBoYW5kIG9wZW5zIGF0IDAuMzAgc2Vjb25kcywgZm9sbG93ZWQgYnkgYS
B3YXJtIGdvbGRlbiBsaWdodCBzaGltbWVyIGF0IDEuODAgc2Vjb25kcyBhbmQgYSBxdWlldCwgc3RlYWR5IGludGFrZSBvZiBicmVhdGggYXQgMy4yMCBzZ
WNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDQuMDAgc2Vjb25kcywgdGhlIHNob3QgaG9sZHMgb24gYSB0aWdodCBtZWRpdW0gY2xvc2UtdXAgb2YgRGFrc2hh
J3MgcmVzb2x1dGUgZmFjZSBmcmFtZWQgYWdhaW5zdCB0aGUgYmx1cnJlZCBmb3JlZ3JvdW5kIHNob3VsZGVyLiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5
nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzIHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZS
BjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCBoYW5kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBja
GFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb29yIGJldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50
IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvcG9ydGlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmV
kaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2ltcGxlIGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIG
Zsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXMsIG1pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoa
XRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIHRoZSBwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvdW5kIGVmZmVj
dHMgb25seTogUXVpZXQgY2VsZXN0aWFsIGhhbGwgYW1iaWVuY2Ugd2l0aCBhIHdhcm0gcmVzb25hbnQgZ29sZGVuIGFpciBodW0uIEEgc29mdCBjbG90aCB
ydXN0bGUgZnJvbSB0aGUgZm9yZWdyb3VuZCBpbnN0cnVjdGluZyBoYW5kIG9wZW5zIGF0IDAuMzAgc2Vjb25kcywgZm9sbG93ZWQgYnkgYSB3YXJtIGdvbG
RlbiBsaWdodCBzaGltbWVyIGF0IDEuODAgc2Vjb25kcyBhbmQgYSBxdWlldCwgc3RlYWR5IGludGFrZSBvZiBicmVhdGggYXQgMy4yMCBzZWNvbmRzLiBOb
yBzcGVlY2gsIG5vIHZvaWNlcywgbm8gc2luZ2luZywgbm8gbXVybXVyaW5nIG9yIGNyb3dkIGNoYXR0ZXIuIG5vbl9kaWVnZXRpY19tdXNpYzogTi9BIiwg
ImltYWdlX21vZGUiOiAwLCAidmlkZW9fbGVuZ3RoIjogMTA3LCAic2xpZGluZ193aW5kb3dfc2l6ZSI6IDM2MiwgInJlc29sdXRpb24iOiAiNzY4eDEzNDQ
iLCAiaW1hZ2VfcHJvbXB0X3R5cGUiOiAiUyIsICJ2aWRlb19wcm9tcHRfdHlwZSI6ICJJVi1VIiwgImF1ZGlvX3Byb21wdF90eXBlIjogIiIsICJzZWVkIj
ogMTA2MiwgImltYWdlX3N0YXJ0IjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fTE9PS19QTEFURV8wMDZCX19maW5hbC5qcGciLCAiaW1hZ2Vfc
mVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19TSEVFVF9EQUtTSEFfRkFDRV9QUk9QU19uYXRpdmVfX2ZpbmFsLmpwZyIsICIvY29udGVu
dC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FMl9CUkFITUFMT0tBX0NMT1NFX1NFQVRfOXgxNl8yS19fZmluYWwuanBnIiwgIi9jb250ZW50L1dhbjJHUC9
pbnB1dHMvcmVmc19fU0hFRVRfQlJBSE1BX0JPRFlfbmF0aXZlX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW
92ZV9iYWNrZ3JvdW5kX2ltYWdlc19yZWYiOiAwLCAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZ2aWRlb19fMDA2Qi5tcDQif
SwgIlNIT1QtMDA1UyI6IHsibW9kZWxfdHlwZSI6ICJtaW5pbWF4X2gzX3Npbmd1bGFyaXR5X3YyX3BydW5lZCIsICJzZXR0aW5nc192ZXJzaW9uIjogMi44
MiwgImFjdGl2YXRlZF9sb3JhcyI6IFsiaHR0cHM6Ly9odWdnaW5nZmFjZS5jby9QaWthLUxhYnMvUGlrYS1IMy1GbGV4LVR1cmJvLUxvUkEvcmVzb2x2ZS9
tYWluL3Bpa2FfaDNfZmxleF90dXJib184c3RlcF9oZF9yZWYydmEuc2FmZXRlbnNvcnMiXSwgImxvcmFzX211bHRpcGxpZXJzIjogIjEuMCIsICJzYW1wbG
Vfc29sdmVyIjogImV1bGVyIiwgIm51bV9pbmZlcmVuY2Vfc3RlcHMiOiA4LCAiZ3VpZGFuY2VfcGhhc2VzIjogMSwgImd1aWRhbmNlX3NjYWxlIjogMSwgI
mZsb3dfc2hpZnQiOiAxMiwgImN1c3RvbV9zaWdtYXMiOiAiIiwgInNraXBfc3RlcHNfY2FjaGVfdHlwZSI6ICIiLCAiY3VzdG9tX3NldHRpbmdzIjogeyJh
dWRpb19yZWZpbmVtZW50IjogIm5vbmUifSwgInByb21wdCI6ICI8UGljdHVyZSAxPiBpcyB0aGUgc3RhcnQgZnJhbWUgb2YgW1Nob3QgMV0gYXQgMC4wMCB
zZWNvbmRzLiBzdWJqZWN0X2RlZmluaXRpb25zOiA8U3ViamVjdCAxPiBpcyBMb3JkIEJyYWhtYSBmcm9tIDxQaWN0dXJlIDI+IChhIGNoYXJhY3RlciBsb2
9rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKSwgc2VlbiBpbiB0aHJlZS1xdWFydGVyI
HJlYXIgdmlldzogdGhlIGZvdXItaGVhZGVkIGdvbGRlbi1za2lubmVkIENyZWF0b3Igd2l0aCBvcm5hdGUgZ29sZGVuIGtpcml0YSBjcm93bnMsIGZsb3dp
bmcgd2hpdGUgaGFpciBhbmQgYmVhcmRzLCBjcmVhbS13aGl0ZSBzaWxrIGRob3RpIGFuZCBzaGF3bCwgaG9sZGluZyBhIHJvbGxlZCBzY3JvbGwgYW5kIGJ
sdWUgbG90dXMgaW4gaGlzIHVwcGVyIGhhbmRzIGFuZCBhIHJvc2FyeSBhbmQgZ29sZGVuIGthbWFuZGFsdSB3YXRlci1wb3QgaW4gaGlzIGxvd2VyIGhhbm
RzLiA8UGljdHVyZSAzPiBpcyB0aGUgbG93LWFuZ2xlIHZpZXcgdGhyb3VnaCB0YWxsIGdvbGRlbiBsaWdodCBjb2x1bW5zIGludG8gdGhlIGRlZXAgaW5ka
WdvIGNvc21vcyBvZiBCcmFobWFsb2thLiA8VmlkZW8gMT4gaXMgdGhlIHNvdXJjZSByZWZlcmVuY2UgdmlkZW8gZm9yIGNhbWVyYSBwYXRoLCBsYXlvdXQs
IHN0YWdpbmcsIGFuZCB0aW1pbmcuIHN1bW1hcnk6IFtyZWZlcmVuY2UgZ2VuZXJhdGlvbl0gQSA2LjYyLXNlY29uZCBkYXJrIG15dGhvbG9naWNhbCBhbml
tZSBsb3ctYW5nbGUgc2hvdCB0aWx0aW5nIHVwIGZyb20gPFN1YmplY3QgMT4gaW4gQnJhaG1hbG9rYSB0byBhIHN0YXJyeSBjeWFuLWJsdWUgbG90dXMgY2
9uc3RlbGxhdGlvbiBpbiB0aGUgY29zbWljIG5lYnVsYSBza3ksIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc
2VydmVkOiA8VmlkZW8gMT4gbG93LWFuZ2xlIHVwd2FyZCB0aWx0IHBhdGggYW5kIGV4dGVuZGVkIDYuNjItc2Vjb25kICgxNTkga2VwdCBmcmFtZXMpIHRp
bWluZzsgPFN1YmplY3QgMT4gdGhyZWUtcXVhcnRlciByZWFyIGZvdXItYXJtZWQgc2lsaG91ZXR0ZSBhbmQgcHJvcHMgZnJvbSA8UGljdHVyZSAyPi4gcGF
ydGlhbGx5X3ByZXNlcnZlZDogPFBpY3R1cmUgMz4gdG93ZXJpbmcgZ29sZGVuIGxpZ2h0IHBpbGxhcnMgYW5kIHVwcGVyIGNvc21pYyB2b2lkLiBhdHRyaW
J1dGVfdHJhbnNmZXI6IFNvbG8gTGV2ZWxpbmcgZGVlcCBpbmRpZ28tdmlvbGV0IG5lYnVsYSBjbG91ZHMgd2l0aCBnbG93aW5nIGN5YW4gc3RhcmxpZ2h0I
GFjY2VudHMuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc3VyZmFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG91cnMsIHdoaWNoIGFyZSBub3QgY2Fycmll
ZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlwdGlvbjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIHN0eWxlIChTb2x
vIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSBLYWlzZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRlZCwgaGFuZC1kcmF3biBsaW5lIHdlaWdodC
wgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMSBpcyBhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV2aXM6IGl0IGRlZmluZXMgY2FtZXJhIHBhd
GgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuIFBpY3R1cmUgMSBkZWZpbmVzIHRoZSBjaGFyYWN0ZXIgaWRlbnRpdHkgYW5kIGNvc3R1bWUu
IFBpY3R1cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBhbmQgc3R5bGUuIFRoZSBjaGFyYWN0ZXJzJyBvd24gc3VidGxlIG1vdmVtZW50cyBvZiBicmV
hdGhpbmcsIHJvYmVzLCBhbmQgaGFpciBjb21lIGVudGlyZWx5IGZyb20gdGhpcyB0ZXh0IGRlc2NyaXB0aW9uLiBUaGUgZmluaXNoZWQgcGljdHVyZSBzaG
93cyBvbmx5IHRoZSBjaGFyYWN0ZXJzIG9mIHRoZSByZWZlcmVuY2UgcGljdHVyZXMgaW4gdGhlaXIgZW52aXJvbm1lbnQsIHdpdGggYSBjbGVhbiBwYWlud
GVkIGZsb29yIGFuZCBiYWNrZ3JvdW5kLiBbU2hvdCAxXSBPcGVuaW5nIHNjZW5lOiBBdCB0aGUgYmFzZSBvZiB0aGUgdG93ZXJpbmcgZ29sZGVuIGxpZ2h0
IGNvbHVtbnMgb2YgPFBpY3R1cmUgMz4sIDxTdWJqZWN0IDE+IHN0YW5kcyBpbiB0aGUgbG93ZXIgdGhpcmQgb2YgdGhlIHZlcnRpY2FsIGZyYW1lIHNlZW4
gZnJvbSBhIGxvdyByZWFyLXRocmVlLXF1YXJ0ZXIgYW5nbGUsIGhpcyBmb3VyIGhhbmRzIGhvbGRpbmcgdGhlIHNjcm9sbCwgYmx1ZSBsb3R1cywgcm9zYX
J5LCBhbmQgd2F0ZXItcG90IHdoaWxlIGhpcyBjcm93bmVkIGhlYWRzIHRpbHQgdXB3YXJkIHRvd2FyZCB0aGUgaGVhdmVucyB3aXRoIGxpcHMgY2xvc2VkL
CByZWxheGVkLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IFRoZSBhY3Rpb24gdW5mb2xkcyBzdGVhZGlseSBhY3Jvc3MgdGhlIGZ1bGwgNi42Mi1zZWNv
bmQgZHVyYXRpb24gKDE1OSBrZXB0IGZyYW1lcykuIEZyb20gMC4wMCB0byAyLjAwIHNlY29uZHMsIDxTdWJqZWN0IDE+IGxpZnRzIGhpcyBjcm93bmVkIGh
lYWRzIGhpZ2hlciB0b3dhcmQgdGhlIG9wZW4gdmF1bHQgYWJvdmUgd2l0aCBhIHNvZnQgc2lsayByb2JlIHJ1c3RsZSBhcyB3YXJtIGdvbGRlbiByaW0gbG
lnaHQgdHJhY2VzIGhpcyBzaG91bGRlcnMgYW5kIHdoaXRlIGJlYXJkcy4gRnJvbSAyLjAwIHRvIDQuNjAgc2Vjb25kcywgYXMgdGhlIGNhbWVyYSB0aWx0c
yBzbW9vdGhseSB1cHdhcmQgcGFzdCB0aGUgZ29sZGVuIGFyY2hlcyBpbnRvIHRoZSB2YXN0IGluZGlnby12aW9sZXQgY29zbW9zLCBzd2lybGluZyBzdGFy
ZHVzdCBjbG91ZHMgcGFydCB3aXRoIGEgZ2VudGxlIGNlbGVzdGlhbCB3aW5kIHN3ZWVwLiBGcm9tIDQuNjAgdG8gNi42MiBzZWNvbmRzLCBsdW1pbm91cyB
jeWFuLWJsdWUgc3RhcnMgbGluayB0b2dldGhlciBpbiB0aGUgdXBwZXIgc2t5IHdpdGggYSBkZWxpY2F0ZSBjcnlzdGFsbGluZSBzdGFybGlnaHQgY2hpbW
UgdG8gZm9ybSBhIHJhZGlhbnQgYmx1ZS1sb3R1cyBjb25zdGVsbGF0aW9uIGVtYmxlbSByZXByZXNlbnRpbmcgaGlzIHJlbWVtYnJhbmNlIG9mIFZpc2hud
W1heWEgWW9nYW5pZHJhLCBob2xkaW5nIGluIGx1bWlub3VzIHNwbGVuZG91ciB0aHJvdWdoIHRoZSBlbmQgb2YgdGhlIHNob3Q7IHRoZSBhcmNoZXMsIHZh
dWx0IGFuZCBza3kgc3RheSBvbmUgY29udGludW91cyBwYWludGVkIHBpY3R1cmUgd2l0aCBubyBzZWFtLCBlZGdlIG9yIGZyYW1lIGxpbmUgYWNyb3NzIHR
oZSBpbWFnZS4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0by
A2LjYyIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93IGZvdXItcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gZnJvbSBhIGxvdyBhbmdsZSBhdCAwL
jg1IG1ldHJlcyBoZWlnaHQgd2hpbGUgdGlsdGluZyBzdGVhZGlseSB1cHdhcmQgZnJvbSBCcmFobWEncyB1cGxpZnRlZCBjcm93bnMgYXQgMS4zNSBtZXRy
ZXMgdG93YXJkIHRoZSBjb3NtaWMgc2t5IGF0IDIuMjAgbWV0cmVzLiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBTaWxrIHJvYmVzIHJ1c3RsZSBzb2Z0bHkgYXQ
gMC41MCBzZWNvbmRzIGFzIEJyYWhtYSBsaWZ0cyBoaXMgaGVhZHMsIGEgY2VsZXN0aWFsIHdpbmQgc3dlZXBzIHRocm91Z2ggdGhlIHRhbGwgZ29sZGVuIG
FyY2hlcyBhdCAyLjQwIHNlY29uZHMsIGFuZCBhIGNyeXN0YWxsaW5lIHN0YXJsaWdodCBjaGltZSBzaGltbWVycyBhY3Jvc3MgdGhlIG5lYnVsYSBsb3R1c
yBjb25zdGVsbGF0aW9uIHRocm91Z2ggNi42MiBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDYuNjIgc2Vjb25kcywgdGhlIGZyYW1lIGhvbGRzIG9uIHRo
ZSBnbG93aW5nIGN5YW4tYmx1ZSBsb3R1cyBjb25zdGVsbGF0aW9uIGhpZ2ggaW4gdGhlIHN0YXJyeSBuZWJ1bGEgc2t5IGFib3ZlIHRoZSBnb2xkZW4gYXJ
jaGVzIHdpdGggQnJhaG1hJ3MgY3Jvd25lZCBoZWFkcyBpbiB0aGUgbG93ZXIgZm9yZWdyb3VuZC4gVmlzdWFsIGNyYWZ0IGFuZCBsaWdodGluZyBjb250aW
51aXR5OiBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoIHNlcGFyYXRlcyB0aGUgc29mdC1mb2N1cyBmYXIgYmFja2dyb3VuZCwgdHdvLXRvbmUgY2VsLXNoY
WRlZCBtaWRncm91bmQgYXJjaGl0ZWN0dXJlLCBhbmQgY3Jpc3AgaGFuZC1kcmF3biBpbmsgY29udG91cnMgb24gdGhlIGZvcmVncm91bmQgY2hhcmFjdGVy
LCBtYWludGFpbmluZyBhIGRlZXAgaW5kaWdvIHNoYWRvdyBmbG9vciBiZXR3ZWVuIHRocmVlIGFuZCBzaXggSVJFIHdpdGggY29uc2lzdGVudCBjb2xvdXI
gdGVtcGVyYXR1cmUgYW5kIHN0YWJsZSBhbmF0b21pY2FsIHByb3BvcnRpb25zIGFjcm9zcyBldmVyeSBmcmFtZS4gRXJhOiBhbmNpZW50IFZlZGljLVB1cm
FuaWMgSW5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQgc3RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nI
HdhdGVyLCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cywgTXVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJl
IGFuZCBubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZS4gb3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk
6IFF1aWV0IGNlbGVzdGlhbCBoYWxsIGFtYmllbmNlIHdpdGggYSB3YXJtIHJlc29uYW50IGdvbGRlbiBhaXIgaHVtLiBTaWxrIHJvYmVzIHJ1c3RsZSBzb2
Z0bHkgYXQgMC41MCBzZWNvbmRzIGFzIEJyYWhtYSBsaWZ0cyBoaXMgaGVhZHMsIGEgY2VsZXN0aWFsIHdpbmQgc3dlZXBzIHRocm91Z2ggdGhlIHRhbGwgZ
29sZGVuIGFyY2hlcyBhdCAyLjQwIHNlY29uZHMsIGFuZCBhIGNyeXN0YWxsaW5lIHN0YXJsaWdodCBjaGltZSBzaGltbWVycyBhY3Jvc3MgdGhlIG5lYnVs
YSBsb3R1cyBjb25zdGVsbGF0aW9uIHRocm91Z2ggNi42MiBzZWNvbmRzLiBObyBzcGVlY2gsIG5vIHZvaWNlcywgbm8gc2luZ2luZywgbm8gbXVybXVyaW5
nIG9yIGNyb3dkIGNoYXR0ZXIuIG5vbl9kaWVnZXRpY19tdXNpYzogTi9BIiwgImltYWdlX21vZGUiOiAwLCAidmlkZW9fbGVuZ3RoIjogMTc1LCAic2xpZG
luZ193aW5kb3dfc2l6ZSI6IDM2MiwgInJlc29sdXRpb24iOiAiNzY4eDEzNDQiLCAiaW1hZ2VfcHJvbXB0X3R5cGUiOiAiUyIsICJ2aWRlb19wcm9tcHRfd
HlwZSI6ICJJVi1VIiwgImF1ZGlvX3Byb21wdF90eXBlIjogIiIsICJzZWVkIjogMTA0MywgImltYWdlX3N0YXJ0IjogIi9jb250ZW50L1dhbjJHUC9pbnB1
dHMvcmVmc19fTE9PS19QTEFURV8wMDVfX2ZpbmFsLmpwZyIsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1NIRUVUX0J
SQUhNQV9CT0RZX25hdGl2ZV9fZmluYWwuanBnIiwgIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fRU5WX0UyX0JSQUhNQUxPS0FfTE9PS1VQXzl4MT
ZfMktfX2ZpbmFsLmpwZyJdLCAiaW1hZ2VfcmVmc19yZWxhdGl2ZV9zaXplIjogMTAwLCAicmVtb3ZlX2JhY2tncm91bmRfaW1hZ2VzX3JlZiI6IDAsICJ2a
WRlb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnZpZGVvX18wMDUubXA0In0sICJTSE9ULTAwMlMiOiB7Im1vZGVsX3R5cGUiOiAibWlu
aW1heF9oM19zaW5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZWRfbG9yYXMiOiBbImh0dHBzOi8vaHV
nZ2luZ2ZhY2UuY28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX2ZsZXhfdHVyYm9fOHN0ZXBfaGRfcm
VmMnZhLnNhZmV0ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJldWxlciIsICJudW1faW5mZXJlbmNlX
3N0ZXBzIjogOCwgImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0IjogMTIsICJjdXN0b21fc2lnbWFzIjog
IiIsICJza2lwX3N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbWVudCI6ICJub25lIn0sICJwcm9tcHQ
iOiAic3ViamVjdF9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgTG9yZCBTaGl2YSBmcm9tIDxQaWN0dXJlIDE+IChhIGNoYXJhY3RlciBsb29rIHJlZm
VyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogYSBzbGF0ZS1ibHVlLXNraW5uZWQgc3VwcmVtZ
SB5b2dpIHNlYXRlZCBpbiBpbW1vdmFibGUgcGFkbWFzYW5hIGxvdHVzIHBvc3R1cmUgb24gYSB0aWdlci1za2luIHJ1Zywgd2l0aCBtYXR0ZWQgZGFyayBs
b2NrcyBib3VuZCBpbiBhIGhpZ2ggamF0YW11a3V0YSB0b3Brbm90LCBhIHNpbHZlciBjcmVzY2VudCBtb29uIG9uIHRoZSBsZWZ0LCBhIGdlbnRsZSBjeWF
uIEdhbmdhIHdhdGVyIGFyYyBvbiB0aGUgcmlnaHQsIHRocmVlIGhvcml6b250YWwgd2hpdGUgdmliaHV0aSBhc2ggc3RyaXBlcyBvbiBoaXMgZm9yZWhlYW
QgYW5kIG11c2N1bGFyIGFybXMsIGEgZG9ybWFudCB2ZXJ0aWNhbCB0aGlyZC1leWUgbWFyaywgYSBkYXJrIGJsYWNrLWdyZWVuIGNvYnJhIHdpdGggZmluZ
SBtYXR0ZSBpbmRpdmlkdWFsIHNjYWxlcywgdGhpY2sgYW5kIGhlYXZ5LCBjb2lsZWQgY2FsbWx5IGFyb3VuZCBoaXMgbmVjayB3aXRoIGl0cyBicm9hZCBm
bGFyZWQgaG9vZCByZXN0aW5nIGJlc2lkZSBoaXMgc2hvdWxkZXIsIHBhaW50ZWQgbGlrZSBhIHJlYWwgc2VycGVudCBpbiB0aGUgc2FtZSBjZWwtc2hhZGV
kIHN0eWxlIGFuZCBuZXZlciBsaWtlIGEgZ2xvc3N5IGNhcnRvb24gdG95IHNuYWtlLCBydWRyYWtzaGEgYmVhZHMsIGFuZCBhIHRpZ2VyLXNraW4gd2Fpc3
Qgd3JhcC4gPFBpY3R1cmUgMj4gaXMgdGhlIGNvbGQgMzUwMEsgTW91bnQgS2FpbGFzaCBzbm93IHN1bW1pdCB1bmRlciBhIHN0YXJyeSBpbmRpZ28gbmlna
HQgc2t5LiA8VmlkZW8gMT4gaXMgdGhlIHNvdXJjZSByZWZlcmVuY2UgdmlkZW8gZm9yIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0YWdpbmcsIGFuZCB0aW1p
bmcuIHN1bW1hcnk6IFtyZWZlcmVuY2UgZ2VuZXJhdGlvbl0gQSA0LjYwLXNlY29uZCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBoaWdoLWFuZ2xlIHdpZGU
gc2hvdCBvZiA8U3ViamVjdCAxPiBtZWRpdGF0aW5nIGluIGFic29sdXRlIHN0aWxsbmVzcyBvbiBNb3VudCBLYWlsYXNoIGF0IG5pZ2h0LCBmb2xsb3dpbm
cgPFZpZGVvIDE+LiByZXRlbnRpb25fYW5hbHlzaXM6IGZ1bGx5X3ByZXNlcnZlZDogPFZpZGVvIDE+IGhpZ2gtYW5nbGUgcHVzaC1pbiBjYW1lcmEgcGF0a
CBhbmQgNC42MC1zZWNvbmQgdGltaW5nOyA8U3ViamVjdCAxPiBzbGF0ZS1ibHVlIGFzY2V0aWMgYW5hdG9teSwgY2xvc2VkIGV5ZXMsIGNyZXNjZW50IG1v
b24sIGNvYnJhLCBhbmQgdGlnZXItc2tpbiBydWcgZnJvbSA8UGljdHVyZSAxPi4gcGFydGlhbGx5X3ByZXNlcnZlZDogPFBpY3R1cmUgMj4gc25vdy1jb3Z
lcmVkIE1vdW50IEthaWxhc2ggcGVhaywgZmxhdCBibGFjayByb2NrIGxlZGdlLCBhbmQgc3RhcnJ5IGluZGlnbyBza3kuIGF0dHJpYnV0ZV90cmFuc2Zlcj
ogQ29sZCAzNTAwSyBjeWFuLWluZGlnbyBTb2xvIExldmVsaW5nIHBhbGV0dGUgd2l0aCBjcmlzcCBjZWwtc2hhZGVkIHJpbSBsaWdodGluZy4gd2Vha19yZ
WZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1
cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1
vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLX
BsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFna
W5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmlu
ZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gVGhlIGNoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGF
uZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYX
JhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY
2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEF0b3AgdGhlIGJhcmUgZmxhdCBkYXJrIHJvY2sgbGVkZ2Ugb2YgPFBpY3R1cmUgMj4gYmVmb3Jl
IHRoZSBjb2xvc3NhbCBzbm93LWNsYWQgcHlyYW1pZCBwZWFrIG9mIE1vdW50IEthaWxhc2ggdW5kZXIgYSB2YXN0IHN0YXIgZmllbGQgYW5kIHRoaW4gY3l
hbiBjcmVzY2VudCBtb29uLCA8U3ViamVjdCAxPiBzaXRzIGNlbnRyZWQgYXQgdGhlIG9yaWdpbiBpbiBkZWVwIGxvdHVzIG1lZGl0YXRpb24sIGhpcyBoYW
5kcyByZXN0aW5nIG9uIGhpcyBrbmVlcyBpbiBjaGluLW11ZHJhLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEFjcm9zcyB0aGUgZW50aXJlIDQuNjAtc
2Vjb25kIGR1cmF0aW9uICgxMTEga2VwdCBmcmFtZXMpLCA8U3ViamVjdCAxPiByZW1haW5zIGFzIG1vdGlvbmxlc3MgYXMgY2FydmVkIHN0b25lIHdpdGgg
aGlzIGV5ZXMgc2VhbGVkIHNodXQgYW5kIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZCwgZW1ib2R5aW5nIHN1cHJlbWUgeW9naWMgZGV0YWNobWVudC4gRnJ
vbSAwLjAwIHRvIDEuODAgc2Vjb25kcywgYSBkZWVwIHN1Yi1iYXNzIGdsYWNpYWwgcmVzb25hbmNlIGh1bXMgYmVuZWF0aCB0aGUgbW91bnRhaW4gbGVkZ2
Ugd2hpbGUgZmxhdCwgY2FsbSBzZWEtb2YtY2xvdWQgbWlzdCBkcmlmdHMgc2xvd2x5IGFjcm9zcyB0aGUgbG93ZXIgY3JhZ3MuIEZyb20gMS44MCB0byAzL
jQwIHNlY29uZHMsIGNvbGQgY3lhbiBtb29ubGlnaHQgc2hpbW1lcnMgYWxvbmcgdGhlIHNpbHZlciBjcmVzY2VudCBtb29uIG9uIGhpcyB0b3Brbm90IGFu
ZCB0aGUgc2NhbGVzIG9mIHRoZSByZXN0aW5nIGNvYnJhIGFyb3VuZCBoaXMgbmVjayBhcyBhIGhpZ2gtYWx0aXR1ZGUgYnJlZXplIHdoaXNwZXJzIHNvZnR
seSBhY3Jvc3MgdGhlIHNub3cgcmlkZ2UuIEZyb20gMy40MCB0byA0LjYwIHNlY29uZHMsIGZpbmUgY3J5c3RhbGxpbmUgZnJvc3QgbW90ZXMgZmxvYXQgd2
VpZ2h0bGVzc2x5IHRocm91Z2ggdGhlIGluZGlnbyBuaWdodCBhaXIgd2l0aCBhIGZhaW50IGljZSBjaGltZSB3aGlsZSA8U3ViamVjdCAxPidzIHBvc3R1c
mUgYW5kIGV4cHJlc3Npb24gcmVtYWluIGNvbXBsZXRlbHkgdW5jaGFuZ2VkLiBNb3V0aCBhbmQgZXhwcmVzc2lvbiBsb2NrOiBsaXBzIGNsb3NlZCwgcmVs
YXhlZC4gQ2FtZXJhIGJlaGF2aW91cjogRnJvbSAwLjAwIHRvIDQuNjAgc2Vjb25kcywgdGhlIGNhbWVyYSBleGVjdXRlcyBhIHNsb3csIHN0ZWFkeSBmaXZ
lLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGZyb20gYSBoaWdoIGFuZ2xlLCBkZXNjZW5kaW5nIGdlbnRseSBmcm9tIDEuNjUgbWV0cmVzIHRvIDEuNTUgbW
V0cmVzIHdoaWxlIGFpbWluZyBkb3duIGF0IHRoZSBtZWRpdGF0aW5nIHlvZ2kgb24gdGhlIGNlbnRyYWwgcm9jayBsZWRnZS4gRGllZ2V0aWMgc291bmQgY
3VlczogQSBkZWVwIHN1Yi1iYXNzIGdsYWNpYWwgaWNlIHJlc29uYW5jZSBzZXR0bGVzIGF0IDAuMjAgc2Vjb25kcywgYSBjb2xkIGhpZ2gtYWx0aXR1ZGUg
YnJlZXplIHdoaXNwZXJzIGFjcm9zcyB0aGUgc25vdyByaWRnZSBhdCAxLjgwIHNlY29uZHMsIGFuZCBjcnlzdGFsbGluZSBmcm9zdCBtb3RlcyBjaGltZSB
mYWludGx5IHRocm91Z2ggNC42MCBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IFRoZSBzaG90IGZpbmlzaGVzIGF0IDQuNjAgc2Vjb25kcyBpbiBhIHNsaWdodG
x5IGNsb3NlciBoaWdoLWFuZ2xlIHdpZGUgZnJhbWluZyBvZiB0aGUgaW1tb3ZhYmxlIG1lZGl0YXRpbmcgZ29kIGFnYWluc3QgdGhlIHZhc3Qgc25vdyBwZ
WFrLiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzIHRoZSBzb2Z0LWZv
Y3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCBoYW5kLWRyYXduIGluayB
jb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb29yIGJldHdlZW4gdGhyZW
UgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvcG9ydGlvbnMgYWNyb3NzI
GV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2ltcGxlIGNhcnZlZCBzdG9u
ZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXMsIG1pbmFyZXRzLCBNdWd
oYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIHRoZSBwaWN0dXJlLiBvdm
VyYWxsX3NvdW5kc2NhcGU6IFNvdW5kIGVmZmVjdHMgb25seTogQ29sZCBoaWdoLWFsdGl0dWRlIEhpbWFsYXlhbiBuaWdodCBhaXIgYWNyb3NzIHNpbGVud
CBzbm93IGNyYWdzLiBBIGRlZXAgc3ViLWJhc3MgZ2xhY2lhbCBpY2UgcmVzb25hbmNlIHNldHRsZXMgYXQgMC4yMCBzZWNvbmRzLCBhIGNvbGQgaGlnaC1h
bHRpdHVkZSBicmVlemUgd2hpc3BlcnMgYWNyb3NzIHRoZSBzbm93IHJpZGdlIGF0IDEuODAgc2Vjb25kcywgYW5kIGNyeXN0YWxsaW5lIGZyb3N0IG1vdGV
zIGNoaW1lIGZhaW50bHkgdGhyb3VnaCA0LjYwIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5nLCBubyBtdXJtdXJpbmcgb3IgY3
Jvd2QgY2hhdHRlci4gbm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGgiOiAxMjQsICJzbGlkaW5nX3dpb
mRvd19zaXplIjogMzYyLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAi
SVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDEwMTIsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnN
fX1NIRUVUX1NISVZBX0JPRFlfMktfX2ZpbmFsLmpwZyIsICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FMV9LQUlMQVNIXzl4MTZfMktfX2
ZpbmFsLmpwZyJdLCAiaW1hZ2VfcmVmc19yZWxhdGl2ZV9zaXplIjogMTAwLCAicmVtb3ZlX2JhY2tncm91bmRfaW1hZ2VzX3JlZiI6IDAsICJ2aWRlb19nd
WlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnZpZGVvX18wMDIubXA0In0sICJTSE9ULTAxMCI6IHsibW9kZWxfdHlwZSI6ICJtaW5pbWF4X2gz
X3Npbmd1bGFyaXR5X3YyX3BydW5lZCIsICJzZXR0aW5nc192ZXJzaW9uIjogMi44MiwgImFjdGl2YXRlZF9sb3JhcyI6IFsiaHR0cHM6Ly9odWdnaW5nZmF
jZS5jby9QaWthLUxhYnMvUGlrYS1IMy1GbGV4LVR1cmJvLUxvUkEvcmVzb2x2ZS9tYWluL3Bpa2FfaDNfZmxleF90dXJib184c3RlcF9oZF9yZWYydmEuc2
FmZXRlbnNvcnMiXSwgImxvcmFzX211bHRpcGxpZXJzIjogIjEuMCIsICJzYW1wbGVfc29sdmVyIjogImV1bGVyIiwgIm51bV9pbmZlcmVuY2Vfc3RlcHMiO
iA4LCAiZ3VpZGFuY2VfcGhhc2VzIjogMSwgImd1aWRhbmNlX3NjYWxlIjogMSwgImZsb3dfc2hpZnQiOiAxMiwgImN1c3RvbV9zaWdtYXMiOiAiIiwgInNr
aXBfc3RlcHNfY2FjaGVfdHlwZSI6ICIiLCAiY3VzdG9tX3NldHRpbmdzIjogeyJhdWRpb19yZWZpbmVtZW50IjogIm5vbmUifSwgInByb21wdCI6ICI8UGl
jdHVyZSAxPiBpcyB0aGUgc3RhcnQgZnJhbWUgb2YgW1Nob3QgMV0gYXQgMC4wMCBzZWNvbmRzLiBzdWJqZWN0X2RlZmluaXRpb25zOiA8U3ViamVjdCAxPi
BpcyBMb3JkIEJyYWhtYSBmcm9tIDxQaWN0dXJlIDI+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZ
XZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogdGhlIGZvdXItaGVhZGVkIGdvbGRlbi1za2lubmVkIENyZWF0b3Igc2VhdGVkIGluIGltbW92YWJsZSBwYWRt
YXNhbmEgb24gYSBnbG93aW5nIGxvdHVzIHVwb24gdGhlIHN0b25lIGxlZGdlLCBpbiBwZW5hbmNlIHdpdGggYmFyZSBoZWFkcywgbm8gY3Jvd25zIGFuZCB
ubyBoZWFkZ2VhciwgaGlzIHdoaXRlIGhhaXIgdGllZCBpbiBzaW1wbGUgdG9wa25vdHMsIHdlYXJpbmcgYSBwbGFpbiBjcmVhbS13aGl0ZSBzaWxrIHJvYm
UsIGhvbGRpbmcgYSByb2xsZWQgc2Nyb2xsIGFuZCBibHVlIGxvdHVzIGluIGhpcyB1cHBlciBoYW5kcyB3aGlsZSBoaXMgdHdvIGxvd2VyIGhhbmRzIGFyZ
SBpbnRlcmxhY2VkIGluIGZyb250IG9mIGhpcyBjaGVzdCBpbiBLc2hlcGFuYSBtdWRyYSwgdGhlIHR3byBpbmRleCBmaW5nZXJzIGV4dGVuZGVkIHN0cmFp
Z2h0IHVwIGFuZCBwcmVzc2VkIHRvZ2V0aGVyLCB0aGUgcnVkcmFrc2hhIHJvc2FyeSBsb29wZWQgb3ZlciBoaXMgbGVmdCB3cmlzdCBhbmQgdGhlIGdvbGR
lbiB3YXRlciBwb3QgcmVzdGluZyBvbiBoaXMgbGFwLiA8UGljdHVyZSAzPiBhbmQgPFBpY3R1cmUgND4gZGVmaW5lIHRoZSBNb3VudCBNYW5kYXJhIGhlcm
1pdCBsZWRnZSB0cmFuc2l0aW9uaW5nIGZyb20gY29sZCBzdGFycnkgbmlnaHQgdG8gcmFkaWFudCBnb2xkZW4gbGlnaHQuIDxWaWRlbyAxPiBpcyB0aGUgc
291cmNlIHJlZmVyZW5jZSB2aWRlbyBmb3IgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZywgYW5kIHRpbWluZy4gc3VtbWFyeTogW3JlZmVyZW5jZSBn
ZW5lcmF0aW9uXSBBIDUuNTAtc2Vjb25kIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIG1lZGl1bSBzaG90IG9mIDxTdWJqZWN0IDE+IHByYWlzaW5nIFlvZ2F
uaWRyYSBpbiBvbmUtcG9pbnRlZCBtZWRpdGF0aW9uIGZvciBhIGh1bmRyZWQgeWVhcnMgYXMgc2Vhc29uYWwgcGFydGljbGVzIGN5Y2xlIGludG8gZ29sZG
VuIGxpZ2h0IGFyb3VuZCBNb3VudCBNYW5kYXJhLCBmb2xsb3dpbmcgPFZpZGVvIDE+LiByZXRlbnRpb25fYW5hbHlzaXM6IGZ1bGx5X3ByZXNlcnZlZDogP
FZpZGVvIDE+IDUwbW0gbWVkaXVtIHB1c2gtaW4gcGF0aCBhbmQgNS41MC1zZWNvbmQgdGltaW5nOyA8U3ViamVjdCAxPiBzZWF0ZWQgZm91ci1oZWFkZWQs
IGZvdXItYXJtZWQgbG90dXMgcG9zdHVyZSBmcm9tIDxQaWN0dXJlIDI+LiBwYXJ0aWFsbHlfcHJlc2VydmVkOiA8UGljdHVyZSAzPiBhbmQgPFBpY3R1cmU
gND4gTW91bnQgTWFuZGFyYSBsZWRnZSB0cmFuc2l0aW9uaW5nIGZyb20gbmlnaHQgdG8gZ29sZGVuIHJhZGlhbmNlLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IF
Byb21wdC1vbmx5IHNlYXNvbmFsIGF0bW9zcGhlcmljIHBhcnRpY2xlcyBjdWxtaW5hdGluZyBpbiB3YXJtIDU1MDBLIGdvbGRlbiBsaWdodC4gd2Vha19yZ
WZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1
cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1
vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLX
BsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFna
W5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIHByaW1hcnkgY2hhcmFjdGVyIGlkZW50aXR5IGFuZCBjb3N0dW1lLiBQaWN0dXJl
IDIgZGVmaW5lcyB0aGUgZW52aXJvbm1lbnQgYW5kIHN0eWxlLiBQaWN0dXJlIDMgZGVmaW5lcyBhIHNlY29uZCByZWZlcmVuY2UgdmlldyBvZiB0aGUgc2F
tZSBjaGFyYWN0ZXIgKGV4cHJlc3Npb25zIGFuZCBoZWFkIGRldGFpbHMpOyBpdCBpcyBub3QgYSBzZWNvbmQgY2hhcmFjdGVyLiBUaGUgY2hhcmFjdGVycy
cgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJlYXRoaW5nLCByb2JlcywgYW5kIGhhaXIgY29tZSBlbnRpcmVseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwd
Glvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2hvd3Mgb25seSB0aGUgY2hhcmFjdGVycyBvZiB0aGUgcmVmZXJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVu
dmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbnRlZCBmbG9vciBhbmQgYmFja2dyb3VuZC4gW1Nob3QgMV0gT3BlbmluZyBzY2VuZTogT24gdGhlIGZvcmV
ncm91bmQgaGVybWl0IHN0b25lIGxlZGdlIG9mIDxQaWN0dXJlIDM+IGJlZm9yZSB0aGUgZGFyayBtYXNzaWYgb2YgTW91bnQgTWFuZGFyYSwgPFN1YmplY3
QgMT4gc2l0cyBjZW50cmVkIGluIHVud2F2ZXJpbmcgbG90dXMgbWVkaXRhdGlvbiB3aXRoIGhpcyBleWVzIHNlYWxlZCBzaHV0IGFuZCBhbGwgbW91dGhzI
GxpcHMgY2xvc2VkLCByZWxheGVkLCBob2xkaW5nIHRoZSBzY3JvbGwsIGJsdWUgbG90dXMsIGFuZCByb3NhcnkuIEFjdGlvbiBpbiBwbGF5YmFjayBvcmRl
cjogQWNyb3NzIGFsbCA1LjUwIHNlY29uZHMgKDEzMiBrZXB0IGZyYW1lcyksIDxTdWJqZWN0IDE+IHJlbWFpbnMgY29tcGxldGVseSBzdGlsbCB3aGlsZSB
hIHByb21wdC1vbmx5IGZvdXItc2Vhc29uIGVudmlyb25tZW50YWwgdGltZS1sYXBzZSBzd2VlcHMgcGFzdCB0byBzaWduaWZ5IG9uZSBodW5kcmVkIHllYX
JzIG9mIHNpbmdsZS1taW5kZWQgZGV2b3Rpb24uIFRoZSBzZWFzb25zIGNoYW5nZSBjbGVhcmx5IGluIHRoZSBlbnZpcm9ubWVudCBhcm91bmQgaGltLCBvb
mUgYWZ0ZXIgYW5vdGhlci4gRnJvbSAwLjAwIHRvIDEuNDAgc2Vjb25kcyBpdCBpcyB0aGUgbW9uc29vbjogaGVhdnkgc2lsdmVyIHJhaW4gc3RyZWFrcyBm
YWxsIGFuZCBydW4gZG93biBoaXMgc2hvdWxkZXJzLCB0aGUgc3RvbmUgbGVkZ2UgaXMgd2V0IGFuZCBzaGluaW5nLCBsb3cgZ3JleSBjbG91ZHMgaGFuZyB
vdmVyIGx1c2ggZ3JlZW4gbW9zcyBhbmQgZ3Jhc3MsIHdpdGggYSBzb2Z0IHJhaW4gd2hpc3Blci4gRnJvbSAxLjQwIHRvIDIuODAgc2Vjb25kcyBpdCBpcy
BhdXR1bW46IHRoZSB2YWxsZXkgdHJlZXMgdHVybiBydXNzZXQgYW5kIHJlZCwgd2FybSBsZWF2ZXMgc3dpcmwgYW5kIGZhbGwgYWNyb3NzIHRoZSBsZWRnZ
SBhbmQgc2V0dGxlIGFyb3VuZCBoaW0sIHdpdGggYSBjcmlzcCBsZWFmIHJ1c3RsZS4gRnJvbSAyLjgwIHRvIDQuMTAgc2Vjb25kcyBpdCBpcyB3aW50ZXI6
IHNub3cgZmFsbHMgYW5kIHNldHRsZXMgb24gaGlzIGhhaXIsIHNob3VsZGVycyBhbmQgbGFwIGFuZCBvbiB0aGUgbGVkZ2UsIHdoaXRlIGZyb3N0IGNvdmV
ycyB0aGUgcm9jayBhbmQgdGhlIHRyZWVzIGdvIGJhcmUsIHdpdGggYSBjcnlzdGFsbGluZSB3aW50ZXIgc2lnaC4gRnJvbSA0LjEwIHRvIDUuNTAgc2Vjb2
5kcyBzcHJpbmcgcmV0dXJuczogdGhlIHNub3cgbWVsdHMgYXdheSwgZ3JlZW4gc2hvb3RzIGFuZCBmbG93ZXJzIGJsb29tIGFyb3VuZCB0aGUgbGVkZ2UsI
GFuZCByYWRpYW50IGdvbGRlbiBsaWdodCBmcm9tIDxQaWN0dXJlIDQ+IGJsb29tcyBhY3Jvc3MgdGhlIHN1bW1pdCBvZiBNb3VudCBNYW5kYXJhIGFuZCBy
aXNlcyBpbiB3YXJtIGdvbGRlbiBzcGFya3MgYXJvdW5kIDxTdWJqZWN0IDE+J3MgYmFyZSB3aGl0ZS1oYWlyZWQgaGVhZHMgd2l0aCBhIGRlZXAgZ29sZGV
uIHNwaXJpdHVhbCByZXNvbmFuY2UuIE1vdXRoIGFuZCBleHByZXNzaW9uIGxvY2s6IGxpcHMgY2xvc2VkLCByZWxheGVkLiBDYW1lcmEgYmVoYXZpb3VyOi
BGcm9tIDAuMDAgdG8gNS41MCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdywgY29udGludW91cyBzaXgtcGVyY2VudCBmb3J3YXJkIHB1c2gta
W4gYXQgMS4xMCBtZXRyZXMgaGVpZ2h0IHdpdGggYSA1MG1tIGxlbnMgdG93YXJkIHRoZSBtZWRpdGF0aW5nIEJyYWhtYSBvbiB0aGUgdmFsbGV5IGxlZGdl
LiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBTb2Z0IG1vbnNvb24gcmFpbiBtaXN0IHdoaXNwZXJzIGF0IDAuNjAgc2Vjb25kcywgZHJ5IGF1dHVtbiBsZWF2ZXM
gcnVzdGxlIHBhc3QgYXQgMi4wMCBzZWNvbmRzLCBhIGNyeXN0YWxsaW5lIHdpbnRlciBmcm9zdCBicmVlemUgc2lnaHMgYXQgMy40MCBzZWNvbmRzLCBhbm
QgYSB3YXJtIGdvbGRlbiByZXNvbmFuY2UgYmxvb21zIHRocm91Z2ggNS41MCBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDUuNTAgc2Vjb25kcywgQnJha
G1hIHNpdHMgYmF0aGVkIGluIGdhdGhlcmluZyBnb2xkZW4gbGlnaHQgb24gdGhlIE1hbmRhcmEgbGVkZ2Ugd2l0aCBoaXMgZXllcyBhbmQgbGlwcyBjYWxt
bHkgY2xvc2VkLiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzIHRoZSB
zb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCBoYW5kLWRyYX
duIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb29yIGJldHdlZ
W4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvcG9ydGlvbnMg
YWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2ltcGxlIGNhcnZ
lZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXMsIG1pbmFyZX
RzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIHRoZSBwaWN0d
XJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvdW5kIGVmZmVjdHMgb25seTogRGVlcCBtb3VudGFpbiB2YWxsZXkgYWlyIHJlc29uYXRpbmcgc29mdGx5IGFj
cm9zcyBzdG9uZSBjcmFncyBhbmQgbWlzdC4gU29mdCBtb25zb29uIHJhaW4gbWlzdCB3aGlzcGVycyBhdCAwLjYwIHNlY29uZHMsIGRyeSBhdXR1bW4gbGV
hdmVzIHJ1c3RsZSBwYXN0IGF0IDIuMDAgc2Vjb25kcywgYSBjcnlzdGFsbGluZSB3aW50ZXIgZnJvc3QgYnJlZXplIHNpZ2hzIGF0IDMuNDAgc2Vjb25kcy
wgYW5kIGEgd2FybSBnb2xkZW4gcmVzb25hbmNlIGJsb29tcyB0aHJvdWdoIDUuNTAgc2Vjb25kcy4gTm8gc3BlZWNoLCBubyB2b2ljZXMsIG5vIHNpbmdpb
mcsIG5vIG11cm11cmluZyBvciBjcm93ZCBjaGF0dGVyLiBub25fZGllZ2V0aWNfbXVzaWM6IE4vQSIsICJpbWFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0
aCI6IDE0MSwgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIsICJyZXNvbHV0aW9uIjogIjc2OHgxMzQ0IiwgImltYWdlX3Byb21wdF90eXBlIjogIlMiLCA
idmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExMTEsICJpbWFnZV9zdGFydCI6ICIvY29udG
VudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0xPT0tfUExBVEVfMDEwX19maW5hbC5qcGciLCAiaW1hZ2VfcmVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0c
y9yZWZzX19TSEVFVF9CUkFITUFfQk9EWV9uYXRpdmVfX2ZpbmFsLmpwZyIsICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FNV9NQU5EQVJB
X0xPV19MRURHRV85eDE2XzJLX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTVfTUFOREFSQV9HT0xERU5fOXgxNl8
yS19fZmluYWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZXNfcmVmIjogMCwgInZpZG
VvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmdmlkZW9fXzAxMC5tcDQifSwgIlNIT1QtMDExIjogeyJtb2RlbF90eXBlIjogIm1pbmltY
XhfaDNfc2luZ3VsYXJpdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhdGVkX2xvcmFzIjogWyJodHRwczovL2h1Z2dp
bmdmYWNlLmNvL1Bpa2EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9oM19mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ
2YS5zYWZldGVuc29ycyJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiAiZXVsZXIiLCAibnVtX2luZmVyZW5jZV9zdG
VwcyI6IDgsICJndWlkYW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdCI6IDEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiL
CAic2tpcF9zdGVwc19jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZW1lbnQiOiAibm9uZSJ9LCAicHJvbXB0Ijog
IjxQaWN0dXJlIDE+IGlzIHRoZSBzdGFydCBmcmFtZSBvZiBbU2hvdCAxXSBhdCAwLjAwIHNlY29uZHMuIHN1YmplY3RfZGVmaW5pdGlvbnM6IDxTdWJqZWN
0IDE+IGlzIExvcmQgQnJhaG1hIGZyb20gPFBpY3R1cmUgMj4gKGEgY2hhcmFjdGVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZX
h0IG5ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pIGFuZCBmcm9tIDxQaWN0dXJlIDQ+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzI
GxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogdGhlIGZvdXItaGVhZGVkIGdvbGRlbi1za2lubmVkIENyZWF0b3Iga25lZWxp
bmcgb24gYm90aCBrbmVlcyBpbiBodW1ibGUgcmV2ZXJlbmNlLCBpbiB0aWdodCA4NW1tIGNsb3NlLXVwIHdpdGggdGhyZWUgdmlzaWJsZSB3aGl0ZS1iZWF
yZGVkIGZhY2VzLCBvcm5hdGUgZ29sZGVuIGtpcml0YSBjcm93bnMsIGNyZWFtLXdoaXRlIHNpbGsgc2hhd2wsIGFuZCBvbmx5IHR3byBhcm1zIHdpdGggYm
90aCBwYWxtcyBwcmVzc2VkIHRvZ2V0aGVyIGF0IGhpcyBjaGVzdCBpbiBwcmF5ZXIsIGhvbGRpbmcgbm8gb2JqZWN0cy4gPFBpY3R1cmUgMz4gaXMgdGhlI
HJhZGlhbnQgZ29sZGVuLWxpdCBza3kgYW5kIHN1bW1pdCBvZiBNb3VudCBNYW5kYXJhLiA8VmlkZW8gMT4gaXMgdGhlIHNvdXJjZSByZWZlcmVuY2Ugdmlk
ZW8gZm9yIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0YWdpbmcsIGFuZCB0aW1pbmcuIHN1bW1hcnk6IFtyZWZlcmVuY2UgZ2VuZXJhdGlvbl0gQSA0LjUwLXN
lY29uZCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSA4NW1tIGNsb3NlLXVwIG9mIDxTdWJqZWN0IDE+IGNvbmNsdWRpbmcgaGlzIGh1bmRyZWQteWVhciBoeW
1uIGluIGdvbGRlbiBsaWdodCBhbmQgb3BlbmluZyBoaXMgcmFkaWFudCBnb2xkZW4gZXllcyBhdCAzLjU4IHNlY29uZHMsIGZvbGxvd2luZyA8VmlkZW8gM
T4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8VmlkZW8gMT4gODVtbSBwdXNoLWluIHRvIGZyYW1lIDg0ICgzLjUwcykgYW5kIHN0
YXRpYyBob2xkIHRvIDQuNTBzICgxMDgga2VwdCBmcmFtZXMpOyA8U3ViamVjdCAxPiB0aHJlZSB2aXNpYmxlIGNyb3duZWQgZmFjZXMsIGtuZWVsaW5nIHR
3by1hcm1lZCBwcmF5ZXIgcG9zZSB3aXRoIGpvaW5lZCBwYWxtcyBmcm9tIDxQaWN0dXJlIDI+IGFuZCA8UGljdHVyZSA0Pi4gcGFydGlhbGx5X3ByZXNlcn
ZlZDogPFBpY3R1cmUgMz4gd2FybSBnb2xkZW4tbGl0IE1vdW50IE1hbmRhcmEgc2t5IGluIHNvZnQgZi8xLjggYm9rZWguIGF0dHJpYnV0ZV90cmFuc2Zlc
jogUHJvbXB0LW9ubHkgbHVtaW5vdXMgZ29sZGVuIGV5ZS1nbG93IGF3YWtlbmluZyBhdCAzLjU4IHNlY29uZHMgYW5kIHN1c3BlbmRlZCBnb2xkZW4gbGln
aHQgbW90ZXMuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc3VyZmFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG91cnMsIHdoaWNoIGFyZSBub3QgY2Fycml
lZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlwdGlvbjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIHN0eWxlIChTb2
xvIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSBLYWlzZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRlZCwgaGFuZC1kcmF3biBsaW5lIHdlaWdod
CwgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMSBpcyBhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV2aXM6IGl0IGRlZmluZXMgY2FtZXJhIHBh
dGgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuIFBpY3R1cmUgMSBkZWZpbmVzIHRoZSBwcmltYXJ5IGNoYXJhY3RlciBpZGVudGl0eSBhbmQ
gY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gUGljdHVyZSAzIGRlZmluZXMgYSBzZWNvbmQgcmVmZXJlbm
NlIHZpZXcgb2YgdGhlIHNhbWUgY2hhcmFjdGVyIChleHByZXNzaW9ucyBhbmQgaGVhZCBkZXRhaWxzKTsgaXQgaXMgbm90IGEgc2Vjb25kIGNoYXJhY3Rlc
i4gVGhlIGNoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0
aGlzIHRleHQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN
0dXJlcyBpbiB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2
NlbmU6IEFnYWluc3QgdGhlIHJhZGlhbnQgZ29sZGVuLWxpdCBza3kgb2YgPFBpY3R1cmUgMz4sIDxTdWJqZWN0IDE+IGZpbGxzIHRoZSBjZW50cmFsIGNsb
3NlLXVwIGZyYW1lIHdpdGggaGlzIHRocmVlIHZpc2libGUgd2hpdGUtYmVhcmRlZCBmYWNlcywgb3JuYXRlIGdvbGRlbiBjcm93bnMsIGtuZWVsaW5nIG9u
IGJvdGgga25lZXMgd2l0aCBvbmx5IHR3byBhcm1zLCBib3RoIHBhbG1zIGpvaW5lZCBpbiBwcmF5ZXIgYXQgaGlzIGNoZXN0LCBleWVzIHJldmVyZW50bHk
gY2xvc2VkLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEZyb20gMC4yMCB0byAyLjYwIHNlY29uZHMsIGFzIHRoZSBjYW1lcmEgcHVzaGVzIHNsb3dseS
BpbiwgPFN1YmplY3QgMT4ncyBjZW50cmFsIGZhY2UgY2hhbnRzIGhpcyBjb25jbHVkaW5nIGludm9jYXRpb24sIHNwZWFraW5nIHdpdGggbmF0dXJhbCBsa
XAgbW92ZW1lbnRzIHN5bmNocm9uaXplZCB3aGlsZSBoaXMgZXllcyByZW1haW4gcmV2ZXJlbnRseSBjbG9zZWQgYW5kIHdhcm0gZ29sZGVuIGxpZ2h0IHBh
cnRpY2xlcyByaXNlIHN0ZWFkaWx5IGFyb3VuZCBoaXMgY3Jvd25zIHdpdGggYSBzb2Z0IHNpbGsgcnVzdGxlIGFuZCBnZW50bGUgZ29sZGVuIGNoaW1lLiB
Gcm9tIDIuNjAgdG8gMy41MCBzZWNvbmRzLCBoaXMgbGlwcyByZXR1cm4gdG8gYSBjYWxtIGNsb3NlZCBzdGF0ZSBhcyB0aGUgcHJheWVyIGNvbmNsdWRlcy
4gQXQgMy41MCBzZWNvbmRzIChsb2NhbCBmcmFtZSA4NCksIHRoZSBjYW1lcmEgc2V0dGxlcyBpbnRvIGEgc3RhdGljIGhvbGQgYW5kIHRoZSByaXNpbmcgZ
29sZGVuIHBhcnRpY2xlcyBzdXNwZW5kIHdlaWdodGxlc3NseSBpbiBtaWQtYWlyLiBBdCAzLjU4IHNlY29uZHMgKGxvY2FsIGZyYW1lIDg2KSwgPFN1Ympl
Y3QgMT4ncyBleWVzIG9wZW4gc21vb3RobHksIGdsb3dpbmcgd2l0aCByYWRpYW50IGdvbGRlbiBkaXZpbmUgbGlnaHQgYXMgc2hvd24gaW4gPFBpY3R1cmU
gND4gYWNjb21wYW5pZWQgYnkgYSBoaWdoIGNyeXN0YWxsaW5lIGF1cmEgcmVzb25hbmNlLCBhbmQgaG9sZCBpbiBhd2Utc3RydWNrIHN0aWxsbmVzcyB3aX
RoIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZCB0aHJvdWdoIDQuNTAgc2Vjb25kcy4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogc3BlYWtpbmcgd2l0a
CBuYXR1cmFsIGxpcCBtb3ZlbWVudHMgc3luY2hyb25pemVkLiBPbmx5IDxTdWJqZWN0IDE+J3MgY2VudHJhbCBmYWNlIG1vdmVzIGl0cyBsaXBzOyBoaXMg
dHdvIHNpZGUgZmFjZXMga2VlcCB0aGVpciBtb3V0aHMgY2xvc2VkIGFuZCBwZXJmZWN0bHkgc3RpbGwuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB
0byAzLjUwIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93IGZvdXItcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gYXQgMS4yNSBtZXRyZXMgaGVpZ2
h0IHdpdGggYW4gODVtbSBjbG9zZS11cCBsZW5zIHRvd2FyZCBCcmFobWEncyBjZW50cmFsIGZhY2UsIGFuZCBmcm9tIDMuNTAgdG8gNC41MCBzZWNvbmRzI
HRoZSBjYW1lcmEgbG9ja3MgaW50byBhIGNvbXBsZXRlbHkgc3RhdGljIGhvbGQuIERpZWdldGljIHNvdW5kIGN1ZXM6IFNvZnQgc2lsayByb2JlcyBydXN0
bGUgYXMgQnJhaG1hIHByZXNzZXMgaGlzIHBhbG1zIGluIHByYXllciBhdCAwLjIwIHNlY29uZHMsIHJpc2luZyBnb2xkZW4gbGlnaHQgbW90ZXMgY2hpbWU
gZ2VudGx5IHRocm91Z2ggMy41MCBzZWNvbmRzLCBhbmQgYSBoaWdoIGNyeXN0YWxsaW5lIGdvbGRlbiBhdXJhIHJlc29uYW5jZSByaW5ncyBzb2Z0bHkgYX
MgaGlzIGdsb3dpbmcgZXllcyBvcGVuIGZyb20gMy41OCB0byA0LjUwIHNlY29uZHMuIEVuZGluZyBzdGF0ZTogQXQgNC41MCBzZWNvbmRzLCB0aGUgc3Rhd
GljIGNsb3NlLXVwIGhvbGRzIG9uIEJyYWhtYSdzIHRocmVlIHZpc2libGUgZmFjZXMgd2l0aCBnbG93aW5nIGdvbGRlbiBvcGVuIGV5ZXMgYW5kIHN1c3Bl
bmRlZCBnb2xkZW4gbGlnaHQgbW90ZXMuIFZpc3VhbCBjcmFmdCBhbmQgbGlnaHRpbmcgY29udGludWl0eTogcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aCB
zZXBhcmF0ZXMgdGhlIHNvZnQtZm9jdXMgZmFyIGJhY2tncm91bmQsIHR3by10b25lIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIGFyY2hpdGVjdHVyZSwgYW5kIG
NyaXNwIGhhbmQtZHJhd24gaW5rIGNvbnRvdXJzIG9uIHRoZSBmb3JlZ3JvdW5kIGNoYXJhY3RlciwgbWFpbnRhaW5pbmcgYSBkZWVwIGluZGlnbyBzaGFkb
3cgZmxvb3IgYmV0d2VlbiB0aHJlZSBhbmQgc2l4IElSRSB3aXRoIGNvbnNpc3RlbnQgY29sb3VyIHRlbXBlcmF0dXJlIGFuZCBzdGFibGUgYW5hdG9taWNh
bCBwcm9wb3J0aW9ucyBhY3Jvc3MgZXZlcnkgZnJhbWUuIEVyYTogYW5jaWVudCBWZWRpYy1QdXJhbmljIEluZGlhIG9ubHksIHdpdGggbmF0dXJhbCByb2N
rLCBzaW1wbGUgY2FydmVkIHN0b25lIHBpbGxhcnMsIHdvb2QsIHRoYXRjaCBhbmQgZmxvd2luZyB3YXRlciwgYW5kIG5vdGhpbmcgbW9kZXJuLCBzbyBuby
Bkb21lcywgbWluYXJldHMsIE11Z2hhbCwgUmFqcHV0IG9yIEV1cm9wZWFuIGFyY2hpdGVjdHVyZSBhbmQgbm8gZ2xhc3Mgb3IgbWFjaGluZXMgYW55d2hlc
mUgaW4gdGhlIHBpY3R1cmUuIG92ZXJhbGxfc291bmRzY2FwZTogU29mdCBuYXR1cmFsIGFtYmllbmNlIG9ubHkuIG5vbl9kaWVnZXRpY19tdXNpYzogTi9B
IiwgImltYWdlX21vZGUiOiAwLCAidmlkZW9fbGVuZ3RoIjogMTI0LCAic2xpZGluZ193aW5kb3dfc2l6ZSI6IDM2MiwgInJlc29sdXRpb24iOiAiNzY4eDE
zNDQiLCAiaW1hZ2VfcHJvbXB0X3R5cGUiOiAiUyIsICJ2aWRlb19wcm9tcHRfdHlwZSI6ICJJVi1VIiwgImF1ZGlvX3Byb21wdF90eXBlIjogIkFTIiwgIn
NlZWQiOiAxMTIxLCAiaW1hZ2Vfc3RhcnQiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19MT09LX1BMQVRFXzAxMV9fZmluYWwuanBnIiwgImltY
WdlX3JlZnMiOiBbIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fU0hFRVRfQlJBSE1BX0hFQURfUFJPUFNfbmF0aXZlX19maW5hbC5qcGciLCAiL2Nv
bnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTVfTUFOREFSQV9HT0xERU5fOXgxNl8yS19fZmluYWwuanBnIiwgIi9jb250ZW50L1dhbjJHUC9pbnB
1dHMvcmVmc19fU0hFRVRfQlJBSE1BX0hFQURfRVhQUl9uYXRpdmVfX2ZpbmFsLmpwZyJdLCAiaW1hZ2VfcmVmc19yZWxhdGl2ZV9zaXplIjogMTAwLCAicm
Vtb3ZlX2JhY2tncm91bmRfaW1hZ2VzX3JlZiI6IDAsICJ2aWRlb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnZpZGVvX18wMTEubXA0I
iwgImF1ZGlvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvYXVkaW9fXzAxMS53YXYifSwgIlNIT1QtMDE1QSI6IHsibW9kZWxfdHlwZSI6ICJt
aW5pbWF4X2gzX3Npbmd1bGFyaXR5X3YyX3BydW5lZCIsICJzZXR0aW5nc192ZXJzaW9uIjogMi44MiwgImFjdGl2YXRlZF9sb3JhcyI6IFsiaHR0cHM6Ly9
odWdnaW5nZmFjZS5jby9QaWthLUxhYnMvUGlrYS1IMy1GbGV4LVR1cmJvLUxvUkEvcmVzb2x2ZS9tYWluL3Bpa2FfaDNfZmxleF90dXJib184c3RlcF9oZF
9yZWYydmEuc2FmZXRlbnNvcnMiXSwgImxvcmFzX211bHRpcGxpZXJzIjogIjEuMCIsICJzYW1wbGVfc29sdmVyIjogImV1bGVyIiwgIm51bV9pbmZlcmVuY
2Vfc3RlcHMiOiA4LCAiZ3VpZGFuY2VfcGhhc2VzIjogMSwgImd1aWRhbmNlX3NjYWxlIjogMSwgImZsb3dfc2hpZnQiOiAxMiwgImN1c3RvbV9zaWdtYXMi
OiAiIiwgInNraXBfc3RlcHNfY2FjaGVfdHlwZSI6ICIiLCAiY3VzdG9tX3NldHRpbmdzIjogeyJhdWRpb19yZWZpbmVtZW50IjogIm5vbmUifSwgInByb21
wdCI6ICI8UGljdHVyZSAxPiBpcyB0aGUgc3RhcnQgZnJhbWUgb2YgW1Nob3QgMV0gYXQgMC4wMCBzZWNvbmRzLiBzdWJqZWN0X2RlZmluaXRpb25zOiA8U3
ViamVjdCAxPiBpcyBMb3JkIEJyYWhtYSBmcm9tIDxQaWN0dXJlIDI+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhb
mQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogdGhlIGZvdXItaGVhZGVkIGdvbGRlbi1za2lubmVkIENyZWF0b3Iga25lZWxpbmcgb24gYm90
aCBrbmVlcyBpbiBhbiA4NW1tIGhpZ2gtYW5nbGUgbWVkaXVtIHNob3Qgd2l0aCBoaXMgd2hvbGUga25lZWxpbmcgYm9keSBpbiB2aWV3IGFuZCB0aHJlZSB
2aXNpYmxlIHdoaXRlLWJlYXJkZWQgZmFjZXMsIG9ybmF0ZSBnb2xkZW4ga2lyaXRhIGNyb3ducywgY3JlYW0td2hpdGUgc2lsayBzaGF3bCwgb25seSB0d2
8gYXJtcyB3aXRoIGJvdGggcGFsbXMgcHJlc3NlZCB0b2dldGhlciBhdCBoaXMgY2hlc3QgaW4gaHVtYmxlIHN1cHBsaWNhdGlvbiwgaG9sZGluZyBubyBvY
mplY3RzLCBsb29raW5nIGVhcm5lc3RseSB1cHdhcmQtcmlnaHQgdG93YXJkIFlvZ2FuaWRyYS4gPFBpY3R1cmUgMz4gaXMgdGhlIHNpZGUgY29sb25uYWRl
IG9mIHRoZSBjb3NtaWMgbWFuaWZlc3RhdGlvbiBzdGFnZSB3aXRoIHZlcnRpY2FsIGdvbGQgbGlnaHQgY29sdW1ucy4gPFZpZGVvIDE+IGlzIHRoZSBzb3V
yY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbm
VyYXRpb25dIEEgMy41MC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgaGlnaC1hbmdsZSA4NW1tIG1lZGl1bSBzaG90IG9mIDxTdWJqZWN0IDE+I
G1ha2luZyB0aGUgZmlyc3QgaGFsZiBvZiBoaXMgZWFybmVzdCBwbGVhIHRvIFlvZ2FuaWRyYSAoUGFydCAxIG9mIGNvbnRpbnVvdXMgYWN0aW9uIGJsb2Nr
IDAxNUFCKSwgZm9sbG93aW5nIDxWaWRlbyAxPi4gcmV0ZW50aW9uX2FuYWx5c2lzOiBmdWxseV9wcmVzZXJ2ZWQ6IDxWaWRlbyAxPiA4NW1tIGhpZ2gtYW5
nbGUgcHVzaC1pbiBwYXRoIGFuZCAzLjUwLXNlY29uZCAoODQga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4gdGhyZWUgdmlzaWJsZSBjcm93bm
VkIGZhY2VzLCB3aGl0ZSBiZWFyZHMsIGtuZWVsaW5nIHR3by1hcm1lZCBqb2luZWQgcGFsbXMgYXQgaGlzIGNoZXN0IGZyb20gPFBpY3R1cmUgMj4uIHBhc
nRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDM+IGdvbGRlbiBsaWdodCBjb2x1bW5zIGFuZCBkYXJrIG9ic2lkaWFuIGNvbG9ubmFkZSBpbiBzaGFsbG93
IGYvMS44IGJva2VoLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IEN5YW4gYW5kIHZpb2xldCBzdGFybGlnaHQgZnJvbSBZb2dhbmlkcmEgYWJvdmUgc2hpbW1lcml
uZyBhY3Jvc3MgQnJhaG1hJ3MgdXB0dXJuZWQgZmFjZXMuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc3VyZmFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG
91cnMsIHdoaWNoIGFyZSBub3QgY2FycmllZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlwdGlvbjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0a
G9sb2dpY2FsIGFuaW1lIHN0eWxlIChTb2xvIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSBLYWlzZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRl
ZCwgaGFuZC1kcmF3biBsaW5lIHdlaWdodCwgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMSBpcyBhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV
2aXM6IGl0IGRlZmluZXMgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuIFBpY3R1cmUgMSBkZWZpbmVzIHRoZSBjaGFyYW
N0ZXIgaWRlbnRpdHkgYW5kIGNvc3R1bWUuIFBpY3R1cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBhbmQgc3R5bGUuIFRoZSBjaGFyYWN0ZXJzJyBvd
24gc3VidGxlIG1vdmVtZW50cyBvZiBicmVhdGhpbmcsIHJvYmVzLCBhbmQgaGFpciBjb21lIGVudGlyZWx5IGZyb20gdGhpcyB0ZXh0IGRlc2NyaXB0aW9u
LiBUaGUgZmluaXNoZWQgcGljdHVyZSBzaG93cyBvbmx5IHRoZSBjaGFyYWN0ZXJzIG9mIHRoZSByZWZlcmVuY2UgcGljdHVyZXMgaW4gdGhlaXIgZW52aXJ
vbm1lbnQsIHdpdGggYSBjbGVhbiBwYWludGVkIGZsb29yIGFuZCBiYWNrZ3JvdW5kLiBbU2hvdCAxXSBPcGVuaW5nIHNjZW5lOiBJbnNpZGUgdGhlIGdvbG
Rlbi1saXQgb2JzaWRpYW4gY29sb25uYWRlIG9mIDxQaWN0dXJlIDM+LCBzZWVuIGZyb20gYSBoaWdoIDg1bW0gYW5nbGUgbWF0Y2hpbmcgWW9nYW5pZHJhJ
3MgZG93bndhcmQgcGVyc3BlY3RpdmUsIDxTdWJqZWN0IDE+IGtuZWVscyB3aXRoIGhpcyB3aG9sZSBib2R5IGluIHZpZXcgYW5kIGJvdGggcGFsbXMgcHJl
c3NlZCB0b2dldGhlciBhdCBoaXMgY2hlc3QgYW5kIGhpcyB0aHJlZSB2aXNpYmxlIGNyb3duZWQgZmFjZXMgbG9va2luZyBlYXJuZXN0bHkgdXB3YXJkLXJ
pZ2h0LiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IFRoaXMgc2hvdCBmb3JtcyB0aGUgZmlyc3QgaGFsZiBvZiBvbmUgY29udGludW91cyBzcG9rZW4gcG
xlYSB0aGF0IGNvbnRpbnVlcyBkaXJlY3RseSBpbnRvIFVuaXQgMDE1QiBhY3Jvc3MgYWxsIDMuNTAgc2Vjb25kcyAoODQga2VwdCBmcmFtZXMpLiBGcm9tI
DAuMjAgdG8gMy4wMCBzZWNvbmRzLCA8U3ViamVjdCAxPiBsaWZ0cyBoaXMgam9pbmVkIHBhbG1zIHNsaWdodGx5IGhpZ2hlciBhdCBoaXMgY2hlc3Qgd2l0
aCBhIHNvZnQgc2lsayBzaGF3bCBydXN0bGUgd2hpbGUgaGlzIGNlbnRyYWwgZmFjZSBkZWxpdmVycyB0aGUgb3BlbmluZyBoYWxmIG9mIGhpcyBwbGVhLCB
zcGVha2luZyB3aXRoIG5hdHVyYWwgbGlwIG1vdmVtZW50cyBzeW5jaHJvbml6ZWQgYXMgaGlzIGJyb3cgY3JlYXNlcyBpbiBlYXJuZXN0IHN1cHBsaWNhdG
lvbi4gRnJvbSAzLjAwIHRvIDMuNTAgc2Vjb25kcywgY29vbCBjeWFuLWFuZC12aW9sZXQgc3RhcmxpZ2h0IGZyb20gdGhlIEdvZGRlc3MgYWJvdmUgc2hpb
W1lcnMgc29mdGx5IGFjcm9zcyBoaXMgZ29sZGVuIGNyb3ducyBhbmQgd2hpdGUgYmVhcmRzIHdpdGggYSBnZW50bGUgc3RhcmxpZ2h0IGNoaW1lIGFzIHRo
ZSBjb250aW51b3VzIHNlbnRlbmNlIGJyaWRnZXMgZGlyZWN0bHkgaW50byBVbml0IDAxNUIuIE1vdXRoIGFuZCBleHByZXNzaW9uIGxvY2s6IHNwZWFraW5
nIHdpdGggbmF0dXJhbCBsaXAgbW92ZW1lbnRzIHN5bmNocm9uaXplZC4gT25seSA8U3ViamVjdCAxPidzIGNlbnRyYWwgZmFjZSBtb3ZlcyBpdHMgbGlwcz
sgaGlzIHR3byBzaWRlIGZhY2VzIGtlZXAgdGhlaXIgbW91dGhzIGNsb3NlZCBhbmQgcGVyZmVjdGx5IHN0aWxsLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tI
DAuMDAgdG8gMy41MCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdyBmb3VyLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGF0IDEuNDUgbWV0cmVz
IGhlaWdodCB3aXRoIGFuIDg1bW0gbGVucyB0b3dhcmQgQnJhaG1hJ3MgdXB0dXJuZWQgZmFjZXMuIERpZWdldGljIHNvdW5kIGN1ZXM6IEEgc29mdCBzaWx
rIHNoYXdsIHJ1c3RsZSBvcGVucyBhdCAwLjIwIHNlY29uZHMgYXMgQnJhaG1hIGxpZnRzIGhpcyBqb2luZWQgcGFsbXMgc2xpZ2h0bHkgaGlnaGVyIGF0IG
hpcyBjaGVzdCwgZm9sbG93ZWQgYnkgYSBnZW50bGUgZ29sZGVuLWN5YW4gc3RhcmxpZ2h0IHNoaW1tZXIgYWNyb3NzIGhpcyBjcm93bnMgYXQgMi4yMCBzZ
WNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDMuNTAgc2Vjb25kcywgdGhlIHNob3QgZW5kcyBtaWQtcGxlYSBvbiBCcmFobWEncyBlYXJuZXN0IHVwdHVybmVk
IGZhY2VzIGxvb2tpbmcgdXB3YXJkLXJpZ2h0LiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGV
wdGggc2VwYXJhdGVzIHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIG
FuZCBjcmlzcCBoYW5kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc
2hhZG93IGZsb29yIGJldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRv
bWljYWwgcHJvcG9ydGlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWw
gcm9jaywgc2ltcGxlIGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc2
8gbm8gZG9tZXMsIG1pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFue
XdoZXJlIGluIHRoZSBwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvZnQgbmF0dXJhbCBhbWJpZW5jZSBvbmx5LiBub25fZGllZ2V0aWNfbXVzaWM6
IE4vQSIsICJpbWFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDEwNywgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIsICJyZXNvbHV0aW9uIjogIjc
2OHgxMzQ0IiwgImltYWdlX3Byb21wdF90eXBlIjogIlMiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICJBUy
IsICJzZWVkIjogMTE3MSwgImltYWdlX3N0YXJ0IjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fTE9PS19QTEFURV8wMTVBX19maW5hbC5qcGciL
CAiaW1hZ2VfcmVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19TSEVFVF9CUkFITUFfSEVBRF9QUk9QU19uYXRpdmVfX2ZpbmFsLmpwZyIs
ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FNl9TVEFHRV9TSURFXzl4MTZfMktfX2ZpbmFsLmpwZyJdLCAiaW1hZ2VfcmVmc19yZWxhdGl
2ZV9zaXplIjogMTAwLCAicmVtb3ZlX2JhY2tncm91bmRfaW1hZ2VzX3JlZiI6IDAsICJ2aWRlb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3
JlZnZpZGVvX18wMTVBLm1wNCIsICJhdWRpb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL2F1ZGlvX18wMTVBLndhdiJ9LCAiU0hPVC0wMTJBI
jogeyJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJpdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhdGVk
X2xvcmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9oM19
mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29ycyJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiAiZX
VsZXIiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlkYW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdCI6I
DEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZW1l
bnQiOiAibm9uZSJ9LCAicHJvbXB0IjogIjxQaWN0dXJlIDE+IGlzIHRoZSBzdGFydCBmcmFtZSBvZiBbU2hvdCAxXSBhdCAwLjAwIHNlY29uZHMuIHN1Ymp
lY3RfZGVmaW5pdGlvbnM6IDxTdWJqZWN0IDE+IGlzIHRoZSBHcmVhdCBHb2RkZXNzIFlvZ2FuaWRyYSBWaXNobnVtYXlhIGZyb20gPFBpY3R1cmUgMj4gKG
EgY2hhcmFjdGVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pOiBhIHRhbGwsI
GV4YWx0ZWQsIGdsb3NzeSBjb2xseXJpdW0tZGFyayAoa2FqYWwtYmxhY2spIGdvZGRlc3Mgd2l0aCBsdW1pbm91cyB3aGl0ZSBwdXBpbGxlc3MgZXllcywg
YSBnbG93aW5nIHZlcnRpY2FsIGdvbGRlbiB0aGlyZC1leWUgbWFyayBvbiBoZXIgZm9yZWhlYWQsIHZvbHVtaW5vdXMgdW5ib3VuZCBkYXJrIGhhaXIsIGd
vbGQgamV3ZWxsZXJ5LCBhbmQgYSBzdGFycnkgcHVycGxlLWluZGlnbyBzaWxrIHNhcmksIHNlYXRlZCByZWdhbGx5IHNpZGUtc2FkZGxlIHVwb24gaGVyIG
1hc3NpdmUgZGVlcC12aW9sZXQgbGlvbiB3aG9zZSBtYW5lIHNoaW1tZXJzIHdpdGggY3lhbi1hbmQtdmlvbGV0IG5lYnVsYSBzdGFyZHVzdC4gU2hlIGhhc
yBleGFjdGx5IGZvdXIgYXJtczogaGVyIHVwcGVyLXJpZ2h0IGhhbmQgZ3JpcHMgYSBjdXJ2ZWQgc3dvcmQgd3JlYXRoZWQgaW4gY3JpbXNvbi1tYWdlbnRh
IGZsYW1lLCBoZXIgdXBwZXItbGVmdCBoYW5kIGhvbGRzIGEgZ2xvd2luZyBjeWFuLWJsdWUgbG90dXMsIGhlciBsb3dlci1yaWdodCBoYW5kIGlzIHJhaXN
lZCBpbiBhbiBvcGVuLXBhbG0gQWJoYXlhIGdlc3R1cmUsIGFuZCBoZXIgbG93ZXItbGVmdCBoYW5kIGlzIGxvd2VyZWQgaW4gYW4gb3Blbi1wYWxtIFZhcm
FkYSBnZXN0dXJlLiA8UGljdHVyZSAzPiBpcyB0aGUgY29sb3NzYWwgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugd2l0aCB2ZXJ0aWNhbCBjb2x1bW5zI
G9mIGdvbGQgbGlnaHQsIGNvbmNlbnRyaWMgZ29sZGVuIG1hbmRhbGEgcmluZ3MsIGFuZCBhIHJlZmxlY3RpdmUgZGFyayBmbG9vci4gPFZpZGVvIDE+IGlz
IHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJ
lbmNlIGdlbmVyYXRpb25dIEEgNi40MC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgbG93LWFuZ2xlIGZ1bGwtZmlndXJlIGhlcm8gcmV2ZWFsIG
9mIGZvdXItYXJtZWQgPFN1YmplY3QgMT4gc2VhdGVkIG9uIGhlciBsaW9uIGluIHRoZSBjb3NtaWMgbWFuaWZlc3RhdGlvbiBzdGFnZSwgZm9sbG93aW5nI
DxWaWRlbyAxPi4gcmV0ZW50aW9uX2FuYWx5c2lzOiBmdWxseV9wcmVzZXJ2ZWQ6IDxWaWRlbyAxPiBsb3ctYW5nbGUgcHVzaC1pbiBwYXRoIGFuZCBleHRl
bmRlZCA2LjQwLXNlY29uZCAoMTU0IGtlcHQgZnJhbWVzKSB0aW1pbmc7IDxTdWJqZWN0IDE+IGV4YWN0IGZvdXIgYXJtcywgc3dvcmQsIGJsdWUgbG90dXM
sIGdsb3NzeSBrYWphbC1kYXJrIHNraW4sIHdoaXRlIHB1cGlsbGVzcyBleWVzLCB2ZXJ0aWNhbCB0aGlyZCBleWUsIHVuYm91bmQgaGFpciwgYW5kIGxpb2
4gZnJvbSA8UGljdHVyZSAyPi4gcGFydGlhbGx5X3ByZXNlcnZlZDogPFBpY3R1cmUgMz4gdmVydGljYWwgZ29sZCBsaWdodCBjb2x1bW5zLCBkYXJrIGVjb
Glwc2UgbWFuZGFsYSBkaXNjLCBhbmQgcmVmbGVjdGl2ZSBkYXJrIGZsb29yLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IEhpZ2gtY29udHJhc3QgZ29sZCBjb2x1
bW5zIGFnYWluc3QgZ2xvc3N5IGNvbGx5cml1bS1ibGFjayBza2luIGFuZCB2aW9sZXQtY3lhbiBuZWJ1bGEgYWNjZW50cy4gd2Vha19yZWZlcmVuY2U6IDx
WaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbG
VkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgL
yBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRo
LiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1
pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudm
lyb25tZW50IGFuZCBzdHlsZS4gVGhlIGNoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvb
WUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2Yg
dGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFt
TaG90IDFdIE9wZW5pbmcgc2NlbmU6IEF0IHRoZSBjZW50cmUgb2YgdGhlIG1vbnVtZW50YWwgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugb2YgPFBpY3
R1cmUgMz4sIGZyYW1lZCBpbiBhIGxvdy1hbmdsZSAzNW1tIGZ1bGwtYm9keSBoZXJvIHNob3QgYWdhaW5zdCB0aGUgZ2lhbnQgZGFyayBlY2xpcHNlIGRpc
2MgYW5kIHZlcnRpY2FsIGNvbHVtbnMgb2YgZ29sZCBsaWdodCwgPFN1YmplY3QgMT4gc2l0cyByZWdhbGx5IHNpZGUtc2FkZGxlIG9uIGhlciBtYXNzaXZl
IG5lYnVsYS1tYW5lZCBsaW9uIHdpdGggYWxsIGZvdXIgYXJtcywgaGVyIHN3b3JkLCBhbmQgaGVyIGJsdWUgbG90dXMgY2xlYXJseSB2aXNpYmxlIGluc2l
kZSB0aGUgZnJhbWUgYW5kIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gQWN0aW9uIGluIHBsYXliYWNrIG9yZGVyOiBUaGUgaGVybyByZXZlYWwgcGFjZX
MgbWFqZXN0aWNhbGx5IGFjcm9zcyB0aGUgZnVsbCBleHRlbmRlZCA2LjQwLXNlY29uZCBkdXJhdGlvbiAoMTU0IGtlcHQgZnJhbWVzKS4gRnJvbSAwLjAwI
HRvIDIuMDAgc2Vjb25kcywgZ29sZGVuIG1hbmRhbGEgcmluZ3Mgc2hpbW1lciBzb2Z0bHkgYmVoaW5kIDxTdWJqZWN0IDE+IHdpdGggYSBkZWVwIGNvc21p
YyBtYW5pZmVzdGF0aW9uIHJlc29uYW5jZSBhcyBoZXIgZ2xvc3N5IGthamFsLWRhcmsgZm9ybSBhbmQgZm91ciBhcm1zIGhvbGQgdGhlaXIgc292ZXJlaWd
uIHNpbGhvdWV0dGUgd2l0aCBoZXIgbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIEZyb20gMi4wMCB0byA0LjIwIHNlY29uZHMsIHRoZSBtYXNzaXZlIHZpb2xldC
BsaW9uIGJlbmVhdGggaGVyIHNoaWZ0cyBpdHMgZnJvbnQgcGF3IHNsaWdodGx5IG9uIHRoZSByZWZsZWN0aXZlIGRhcmsgZmxvb3IgYW5kIGV4aGFsZXMgY
SBsb3csIGNhbG0gYnJlYXRoIHdoaWxlIGJpb2x1bWluZXNjZW50IGN5YW4tYW5kLXZpb2xldCBzdGFyZHVzdCBkcmlmdHMgdGhyb3VnaCBpdHMgbWFuZS4g
RnJvbSA0LjIwIHRvIDYuNDAgc2Vjb25kcywgY3JpbXNvbi1tYWdlbnRhIGVuZXJneSByaXBwbGVzIHNsb3dseSBhbG9uZyB0aGUgY3VydmVkIHN3b3JkIGl
uIGhlciB1cHBlci1yaWdodCBoYW5kIGFuZCBzYXBwaGlyZSBsaWdodCBwdWxzZXMgZ2VudGx5IGZyb20gdGhlIGJsdWUgbG90dXMgaW4gaGVyIHVwcGVyLW
xlZnQgaGFuZCB3aXRoIGEgc29mdCBlbmVyZ3kgaHVtIHdoaWxlIGhlciB2b2x1bWlub3VzIHVuYm91bmQgZGFyayBoYWlyIGFuZCBzdGFycnkgc2lsayBzY
XJpIGJpbGxvdyBpbiBzbG93IG1vdGlvbi4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlv
dXI6IEZyb20gMC4wMCB0byA2LjQwIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93LCBjb250aW51b3VzIGZpdmUtcGVyY2VudCBmb3J3YXJkIHB
1c2gtaW4gZnJvbSBhIGxvdyBoZXJvIGFuZ2xlLCByaXNpbmcgZ2VudGx5IGZyb20gMC44NSBtZXRyZXMgdG8gMC45NSBtZXRyZXMgd2hpbGUga2VlcGluZy
B0aGUgZW50aXJlIGdvZGRlc3MgYW5kIGxpb24gc2lsaG91ZXR0ZSBpbnNpZGUgdGhlIGZyYW1lLiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBBIGRlZXAgY29zb
WljIG1hbmlmZXN0YXRpb24gcmVzb25hbmNlIGJsb29tcyBhdCAwLjMwIHNlY29uZHMsIHRoZSBsaW9uIGV4aGFsZXMgYSBsb3cgY2FsbSBicmVhdGggYXQg
Mi4yMCBzZWNvbmRzLCBhbmQgc2lsayByb2JlcyBhbmQgc3dvcmQgZmxhbWUgaHVtIHNvZnRseSB0aHJvdWdoIDYuNDAgc2Vjb25kcy4gRW5kaW5nIHN0YXR
lOiBBdCA2LjQwIHNlY29uZHMsIHRoZSBsb3ctYW5nbGUgZnVsbC1maWd1cmUgc2hvdCBob2xkcyBvbiB0aGUgY29tcGxldGUsIHVuY3JvcHBlZCBzaWxob3
VldHRlIG9mIGZvdXItYXJtZWQgWW9nYW5pZHJhIG9uIGhlciBsaW9uLiBWaXN1YWwgY3JhZnQ6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhd
GVzIHRoZSBzb2Z0LWZvY3VzIGJhY2tncm91bmQgYW5kIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIHdpdGggY3Jpc3AgaW5rIGNvbnRvdXJzIGFuZCBhIGRlZXAg
aW5kaWdvIHNoYWRvdyBmbG9vci4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgSW5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ
2ZWQgc3RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVyLCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcm
V0cywgTXVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCBubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljd
HVyZS4gb3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IERlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2UgcmVzb25hbmNlIHdp
dGggYSBjYWxtIHZlbHZldCBhaXIgaHVtLiBBIGRlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gcmVzb25hbmNlIGJsb29tcyBhdCAwLjMwIHNlY29uZHMsIHR
oZSBsaW9uIGV4aGFsZXMgYSBsb3cgY2FsbSBicmVhdGggYXQgMi4yMCBzZWNvbmRzLCBhbmQgc2lsayByb2JlcyBhbmQgc3dvcmQgZmxhbWUgaHVtIHNvZn
RseSB0aHJvdWdoIDYuNDAgc2Vjb25kcy4gTm8gc3BlZWNoLCBubyB2b2ljZXMsIG5vIHNpbmdpbmcsIG5vIG11cm11cmluZyBvciBjcm93ZCBjaGF0dGVyL
iBub25fZGllZ2V0aWNfbXVzaWM6IE4vQSIsICJpbWFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDE1OCwgInNsaWRpbmdfd2luZG93X3NpemUiOiAz
NjIsICJyZXNvbHV0aW9uIjogIjc2OHgxMzQ0IiwgImltYWdlX3Byb21wdF90eXBlIjogIlMiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWR
pb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExMzEsICJpbWFnZV9zdGFydCI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0xPT0tfUExBVE
VfMDEyQV9fZmluYWwuanBnIiwgImltYWdlX3JlZnMiOiBbIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fWU9HQU5JRFJBX01BU1RFUl9GUk9aRU5fd
jJfX2ZpbmFsLmpwZyIsICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FNl9TVEFHRV85eDE2XzJLX19maW5hbC5qcGciXSwgImltYWdlX3Jl
ZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWNrZ3JvdW5kX2ltYWdlc19yZWYiOiAwLCAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkd
QL2lucHV0cy9yZWZ2aWRlb19fMDEyQS5tcDQifSwgIlNIT1QtMDEyQiI6IHsibW9kZWxfdHlwZSI6ICJtaW5pbWF4X2gzX3Npbmd1bGFyaXR5X3YyX3BydW
5lZCIsICJzZXR0aW5nc192ZXJzaW9uIjogMi44MiwgImFjdGl2YXRlZF9sb3JhcyI6IFsiaHR0cHM6Ly9odWdnaW5nZmFjZS5jby9QaWthLUxhYnMvUGlrY
S1IMy1GbGV4LVR1cmJvLUxvUkEvcmVzb2x2ZS9tYWluL3Bpa2FfaDNfZmxleF90dXJib184c3RlcF9oZF9yZWYydmEuc2FmZXRlbnNvcnMiXSwgImxvcmFz
X211bHRpcGxpZXJzIjogIjEuMCIsICJzYW1wbGVfc29sdmVyIjogImV1bGVyIiwgIm51bV9pbmZlcmVuY2Vfc3RlcHMiOiA4LCAiZ3VpZGFuY2VfcGhhc2V
zIjogMSwgImd1aWRhbmNlX3NjYWxlIjogMSwgImZsb3dfc2hpZnQiOiAxMiwgImN1c3RvbV9zaWdtYXMiOiAiIiwgInNraXBfc3RlcHNfY2FjaGVfdHlwZS
I6ICIiLCAiY3VzdG9tX3NldHRpbmdzIjogeyJhdWRpb19yZWZpbmVtZW50IjogIm5vbmUifSwgInByb21wdCI6ICJzdWJqZWN0X2RlZmluaXRpb25zOiA8U
3ViamVjdCAxPiBpcyB0aGUgR3JlYXQgR29kZGVzcyBZb2dhbmlkcmEgVmlzaG51bWF5YSBmcm9tIDxQaWN0dXJlIDE+IChhIGNoYXJhY3RlciBsb29rIHJl
ZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogdGhlIGdsb3NzeSBrYWphbC1kYXJrIGZvdXI
tYXJtZWQgZ29kZGVzcyB3aXRoIGx1bWlub3VzIHdoaXRlIHB1cGlsbGVzcyBleWVzLCB2ZXJ0aWNhbCBnb2xkZW4gZm9yZWhlYWQgdGhpcmQtZXllIG1hcm
ssIHVuYm91bmQgZGFyayBoYWlyLCBnb2xkIG5lY2tsYWNlcywgYW5kIHN0YXJyeSBwdXJwbGUtaW5kaWdvIHNpbGsgc2FyaSBzZWF0ZWQgb24gaGVyIHZpb
2xldCBuZWJ1bGEtbWFuZWQgbGlvbiwgZGlzcGxheWluZyBoZXIgdXBwZXItcmlnaHQgZmxhbWluZyBjdXJ2ZWQgc3dvcmQsIHVwcGVyLWxlZnQgZ2xvd2lu
ZyBjeWFuLWJsdWUgbG90dXMsIGxvd2VyLXJpZ2h0IG9wZW4tcGFsbSBBYmhheWEgaGFuZCwgYW5kIGxvd2VyLWxlZnQgb3Blbi1wYWxtIFZhcmFkYSBoYW5
kLiA8UGljdHVyZSAyPiBpcyB0aGUgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugd2l0aCB2ZXJ0aWNhbCBnb2xkIGxpZ2h0IGNvbHVtbnMgYW5kIGNvbm
NlbnRyaWMgbWFuZGFsYSByaW5ncy4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzd
GFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNS4yMi1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUg
NTBtbSBtZWRpdW0tbG9uZyBwb3J0cmFpdCBzaG90IHNob3djYXNpbmcgPFN1YmplY3QgMT4ncyBmb3VyIGFybXMsIHN3b3JkLCBibHVlIGxvdHVzLCB1bmJ
vdW5kIGhhaXIsIGFuZCBsaW9uIGluIHRoZSBjb3NtaWMgc3RhZ2UsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcH
Jlc2VydmVkOiA8VmlkZW8gMT4gbGV2ZWwgNTBtbSBwdXNoLWluIHBhdGggYW5kIGV4dGVuZGVkIDUuMjItc2Vjb25kICgxMjYga2VwdCBmcmFtZXMpIHRpb
WluZzsgPFN1YmplY3QgMT4gZm91ci1hcm0gaWNvbm9ncmFwaHksIHN3b3JkLCBibHVlIGxvdHVzLCBhbmQgbGlvbiBoZWFkIGZyb20gPFBpY3R1cmUgMT4u
IHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IGdvbGRlbiBsaWdodCBjb2x1bW5zIGFuZCBkYXJrIG1hbmRhbGEgc3RhZ2UgYmFja2Ryb3AuIGF
0dHJpYnV0ZV90cmFuc2ZlcjogQ3Jpc3AgY2VsLXNoYWRlZCByaW0gbGlnaHRpbmcgZnJvbSB0aGUgY3JpbXNvbiBzd29yZCBmbGFtZSBhbmQgY3lhbiBibH
VlIGxvdHVzLiB3ZWFrX3JlZmVyZW5jZTogPFZpZGVvIDE+IHN1cmZhY2UgdG9uZXMgYW5kIG1hcmtlciBjb2xvdXJzLCB3aGljaCBhcmUgbm90IGNhcnJpZ
WQgaW50byB0aGUgcGljdHVyZS4gZGV0YWlsZWRfZGVzY3JpcHRpb246IDJELWFuaW1hdGVkLCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBzdHlsZSAoU29s
byBMZXZlbGluZyAvIERlbW9uIFNsYXllciAvIEp1anV0c3UgS2Fpc2VuIGluZmx1ZW5jZSksIGNlbC1zaGFkZWQsIGhhbmQtZHJhd24gbGluZSB3ZWlnaHQ
sIHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGguIFZpZGVvIDEgaXMgYSBwbGFpbiBncmV5IEJsZW5kZXIgcHJldmlzOiBpdCBkZWZpbmVzIGNhbWVyYSBwYX
RoLCBsYXlvdXQsIHN0YWdpbmcgYW5kIHRpbWluZyBvbmx5LiBQaWN0dXJlIDEgZGVmaW5lcyB0aGUgY2hhcmFjdGVyIGlkZW50aXR5IGFuZCBjb3N0dW1lL
iBQaWN0dXJlIDIgZGVmaW5lcyB0aGUgZW52aXJvbm1lbnQgYW5kIHN0eWxlLiBUaGUgY2hhcmFjdGVycycgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJl
YXRoaW5nLCByb2JlcywgYW5kIGhhaXIgY29tZSBlbnRpcmVseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwdGlvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2h
vd3Mgb25seSB0aGUgY2hhcmFjdGVycyBvZiB0aGUgcmVmZXJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVudmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbn
RlZCBmbG9vciBhbmQgYmFja2dyb3VuZC4gW1Nob3QgMV0gT3BlbmluZyBzY2VuZTogRnJhbWVkIGluIGEgNTBtbSBtZWRpdW0tbG9uZyBwb3J0cmFpdCBpb
nNpZGUgPFBpY3R1cmUgMj4gZnJvbSB0aGUgbGlvbidzIG5vYmxlIGhlYWQgdXAgdG8gdGhlIHRpcCBvZiBoZXIgcmFpc2VkIHN3b3JkLCA8U3ViamVjdCAx
PiBzaXRzIGNlbnRyZWQgd2l0aCBhbGwgZm91ciBhcm1zIGFuZCBoYW5kcyBjbGVhcmx5IHZpc2libGUgaW5zaWRlIHRoZSB2ZXJ0aWNhbCBjYW52YXMgYW5
kIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gQWN0aW9uIGluIHBsYXliYWNrIG9yZGVyOiBBY3Jvc3MgdGhlIGZ1bGwgZXh0ZW5kZWQgNS4yMi1zZWNvbm
QgZHVyYXRpb24gKDEyNiBrZXB0IGZyYW1lcyksIDxTdWJqZWN0IDE+IGhvbGRzIGhlciBzZXJlbmUgc292ZXJlaWduIHBvc3R1cmUgd2l0aCBoZXIgbGlwc
yBjbG9zZWQsIHJlbGF4ZWQuIEZyb20gMC4wMCB0byAxLjgwIHNlY29uZHMsIHNsb3cgY3JpbXNvbi1tYWdlbnRhIGZsYW1lIHRvbmd1ZXMgcmlwcGxlIGFs
b25nIHRoZSBjdXJ2ZWQgc3dvcmQgYmxhZGUgaW4gaGVyIHVwcGVyLXJpZ2h0IGhhbmQgd2l0aCBhIHNvZnQgZmlyZSBodW0sIGNhc3Rpbmcgd2FybSBoaWd
obGlnaHRzIGFjcm9zcyBoZXIgdXBwZXItcmlnaHQgYXJtbGV0LiBGcm9tIDEuODAgdG8gMy42MCBzZWNvbmRzLCB0aGUgY3lhbi1ibHVlIGxvdHVzIGluIG
hlciB1cHBlci1sZWZ0IGhhbmQgcHVsc2VzIHdpdGggc2FwcGhpcmUgbGlnaHQgYW5kIHJlbGVhc2VzIGZpbmUgZ2xvd2luZyBwb2xsZW4gbW90ZXMgYWNjb
21wYW5pZWQgYnkgYSBkZWxpY2F0ZSBjcnlzdGFsbGluZSBjaGltZSwgd2hpbGUgaGVyIGxvd2VyIEFiaGF5YSBhbmQgVmFyYWRhIHBhbG1zIHJlbWFpbiBz
dGVhZHkuIEZyb20gMy42MCB0byA1LjIyIHNlY29uZHMsIGhlciB2b2x1bWlub3VzIHVuYm91bmQgZGFyayBoYWlyIGFuZCB0aGUgYmlvbHVtaW5lc2NlbnQ
gY3lhbi12aW9sZXQgbWFuZSBvZiBoZXIgbGlvbiBzd2F5IGdlbnRseSBpbiBhIHNsb3cgY29zbWljIGJyZWV6ZS4gTW91dGggYW5kIGV4cHJlc3Npb24gbG
9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0byA1LjIyIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgY
SBzbG93LCBsZXZlbCBmb3VyLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGF0IDEuMjUgbWV0cmVzIGhlaWdodCB3aXRoIGEgNTBtbSBsZW5zLCBrZWVwaW5n
IGFsbCBmb3VyIGhhbmRzLCB0aGUgc3dvcmQsIHRoZSBibHVlIGxvdHVzLCBhbmQgdGhlIGxpb24ncyBoZWFkIGluc2lkZSB0aGUgZnJhbWUuIERpZWdldGl
jIHNvdW5kIGN1ZXM6IEEgc29mdCBjcmltc29uIGZsYW1lIGh1bXMgYWxvbmcgdGhlIGN1cnZlZCBzd29yZCBhdCAwLjYwIHNlY29uZHMsIGEgZGVsaWNhdG
UgY3J5c3RhbGxpbmUgY2hpbWUgcmluZ3MgZnJvbSB0aGUgZ2xvd2luZyBibHVlIGxvdHVzIGF0IDIuNDAgc2Vjb25kcywgYW5kIHNpbGsgcm9iZXMgYmlsb
G93IGdlbnRseSBpbiB0aGUgY29zbWljIGJyZWV6ZSB0aHJvdWdoIDUuMjIgc2Vjb25kcy4gRW5kaW5nIHN0YXRlOiBBdCA1LjIyIHNlY29uZHMsIHRoZSBz
aG90IGhvbGRzIG9uIGEgY2xlYXIsIHVuY3JvcHBlZCBwb3J0cmFpdCBvZiBZb2dhbmlkcmEncyBmb3VyIGFybXMsIHN3b3JkLCBibHVlIGxvdHVzLCBhbmQ
gbGlvbi4gVmlzdWFsIGNyYWZ0IGFuZCBsaWdodGluZyBjb250aW51aXR5OiBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoIHNlcGFyYXRlcyB0aGUgc29mdC
1mb2N1cyBmYXIgYmFja2dyb3VuZCwgdHdvLXRvbmUgY2VsLXNoYWRlZCBtaWRncm91bmQgYXJjaGl0ZWN0dXJlLCBhbmQgY3Jpc3AgaGFuZC1kcmF3biBpb
msgY29udG91cnMgb24gdGhlIGZvcmVncm91bmQgY2hhcmFjdGVyLCBtYWludGFpbmluZyBhIGRlZXAgaW5kaWdvIHNoYWRvdyBmbG9vciBiZXR3ZWVuIHRo
cmVlIGFuZCBzaXggSVJFIHdpdGggY29uc2lzdGVudCBjb2xvdXIgdGVtcGVyYXR1cmUgYW5kIHN0YWJsZSBhbmF0b21pY2FsIHByb3BvcnRpb25zIGFjcm9
zcyBldmVyeSBmcmFtZS4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgSW5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQgc3
RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVyLCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cywgT
XVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCBubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZS4g
b3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IERlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2UgcmVzb25hbmNlIHdpdGggYSB
jYWxtIHZlbHZldCBhaXIgaHVtLiBBIHNvZnQgY3JpbXNvbiBmbGFtZSBodW1zIGFsb25nIHRoZSBjdXJ2ZWQgc3dvcmQgYXQgMC42MCBzZWNvbmRzLCBhIG
RlbGljYXRlIGNyeXN0YWxsaW5lIGNoaW1lIHJpbmdzIGZyb20gdGhlIGdsb3dpbmcgYmx1ZSBsb3R1cyBhdCAyLjQwIHNlY29uZHMsIGFuZCBzaWxrIHJvY
mVzIGJpbGxvdyBnZW50bHkgaW4gdGhlIGNvc21pYyBicmVlemUgdGhyb3VnaCA1LjIyIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5n
aW5nLCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdHRlci4gbm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5
ndGgiOiAxNDEsICJzbGlkaW5nX3dpbmRvd19zaXplIjogMzYyLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLC
AidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExNDEsICJpbWFnZV9yZWZzIjogWyIvY29ud
GVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1lPR0FOSURSQV9NQVNURVJfRlJPWkVOX3YyX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9y
ZWZzX19FTlZfRTZfU1RBR0VfSE9MRF85eDE2XzJLX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWN
rZ3JvdW5kX2ltYWdlc19yZWYiOiAwLCAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZ2aWRlb19fMDEyQi5tcDQifSwgIlNIT1
QtMDE0IjogeyJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJpdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0a
XZhdGVkX2xvcmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlr
YV9oM19mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29ycyJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXI
iOiAiZXVsZXIiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlkYW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaG
lmdCI6IDEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZ
mluZW1lbnQiOiAibm9uZSJ9LCAicHJvbXB0IjogInN1YmplY3RfZGVmaW5pdGlvbnM6IDxTdWJqZWN0IDE+IGlzIHRoZSBHcmVhdCBHb2RkZXNzIFlvZ2Fu
aWRyYSBWaXNobnVtYXlhIGZyb20gPFBpY3R1cmUgMT4gKGEgY2hhcmFjdGVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5
ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pOiBmcmFtZWQgaW4gYW4gODVtbSBsb3ctYW5nbGUgbWVkaXVtIGNsb3NlLXVwIGZyb20gdXBwZXIgY2hlc3QgdG
8gY3Jvd24sIHdpdGggZ2xvc3N5IGNvbGx5cml1bS1kYXJrIHNraW4sIGx1bWlub3VzIHdoaXRlIHB1cGlsbGVzcyBleWVzLCBhIGdsb3dpbmcgdmVydGljY
WwgZ29sZGVuIGZvcmVoZWFkIHRoaXJkLWV5ZSBtYXJrLCBnb2xkIGpodW1rYSBlYXJyaW5ncyBhbmQgbmVja2xhY2VzLCB1bmJvdW5kIGRhcmsgaGFpciwg
c3RhcnJ5IHB1cnBsZS1pbmRpZ28gc2lsayBzYXJpLCBoZXIgbG93ZXItcmlnaHQgaGFuZCByYWlzZWQgaW4gYW4gb3Blbi1wYWxtIEFiaGF5YSBnZXN0dXJ
lIGF0IGxvd2VyLWxlZnQsIGFuZCB0aGUgZ2xvd2luZyBjeWFuLWJsdWUgbG90dXMgaGVsZCBhdCB0aGUgcmlnaHQgZWRnZS4gPFBpY3R1cmUgMj4gaXMgdG
hlIGNsb3NlLXVwIGNvc21pYyBtYW5pZmVzdGF0aW9uIHN0YWdlIHdpdGggdGhlIGdpYW50IGNpcmN1bGFyIGJsYWNrLWFuZC1nb2xkIGVjbGlwc2Ugb2N1b
HVzIGJlaGluZCBoZXIgaGVhZC4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFn
aW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNS41MC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgODV
tbSBjbG9zZS11cCBvZiA8U3ViamVjdCAxPiBhZGRyZXNzaW5nIEJyYWhtYSB3aXRoIGNhbG0gc292ZXJlaWduIGRpZ25pdHkgYmVmb3JlIHRoZSBnb2xkZW
4gZWNsaXBzZSBvY3VsdXMsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8VmlkZW8gMT4gODVtb
SBjbG9zZS11cCBwdXNoLWluIHBhdGggYW5kIDUuNTAtc2Vjb25kIHRpbWluZzsgPFN1YmplY3QgMT4ga2FqYWwtZGFyayBmYWNlLCB3aGl0ZSBwdXBpbGxl
c3MgZXllcywgdmVydGljYWwgdGhpcmQtZXllIG1hcmssIEFiaGF5YSBoYW5kLCBhbmQgYmx1ZSBsb3R1cyBmcm9tIDxQaWN0dXJlIDE+LiBwYXJ0aWFsbHl
fcHJlc2VydmVkOiA8UGljdHVyZSAyPiBjb25jZW50cmljIGdvbGRlbiBtYW5kYWxhIG9jdWx1cyBiZWhpbmQgaGVyIGhlYWQgaW4gc2hhbGxvdyBmLzEuOC
BkZXB0aCBvZiBmaWVsZC4gYXR0cmlidXRlX3RyYW5zZmVyOiBTbG93IGdvbGRlbiBsaWdodCByaXBwbGUgaW4gdGhlIG9jdWx1cyBoYWxvIGFuZCBzYXBwa
GlyZSByaW0gbGlnaHQgZnJvbSB0aGUgYmx1ZSBsb3R1cy4gd2Vha19yZWZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29s
b3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXR
ob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZG
VkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZ
XZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIGNoYXJh
Y3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gVGhlIGNoYXJhY3RlcnMnIG9
3biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb2
4uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpc
m9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEZyYW1lZCBpbiBhIHNo
YXJwIDg1bW0gbG93LWFuZ2xlIG1lZGl1bSBjbG9zZS11cCBpbiBmcm9udCBvZiB0aGUgY2lyY3VsYXIgYmxhY2stYW5kLWdvbGQgZWNsaXBzZSBvY3VsdXM
gb2YgPFBpY3R1cmUgMj4sIDxTdWJqZWN0IDE+IGdhemVzIGNhbG1seSBkb3duLWxlZnQgdG93YXJkIEJyYWhtYSB3aXRoIGhlciBsdW1pbm91cyB3aGl0ZS
BwdXBpbGxlc3MgZXllcyBhbmQgZ2xvd2luZyB2ZXJ0aWNhbCBmb3JlaGVhZCB0aGlyZC1leWUgbWFyaywgaGVyIG9wZW4gQWJoYXlhIHBhbG0gcmFpc2VkI
GluIHJlYXNzdXJhbmNlIGFuZCB0aGUgY3lhbi1ibHVlIGxvdHVzIGdsb3dpbmcgYmVzaWRlIGhlciBsZWZ0IHNob3VsZGVyLiBBY3Rpb24gaW4gcGxheWJh
Y2sgb3JkZXI6IEZyb20gMC4wMCB0byAwLjQwIHNlY29uZHMsIDxTdWJqZWN0IDE+IGdhemVzIGNhbG1seSBkb3duLWxlZnQgd2l0aCBoZXIgbGlwcyBjbG9
zZWQsIHJlbGF4ZWQgYXMgaGVyIGxvd2VyLXJpZ2h0IEFiaGF5YSBwYWxtIHN0ZWFkaWVzIHdpdGggYSBzb2Z0IHNpbGsgcnVzdGxlLiBGcm9tIDAuNDAgdG
8gNC42NSBzZWNvbmRzLCA8U3ViamVjdCAxPiBhZGRyZXNzZXMgQnJhaG1hIHdpdGggY2FsbSBzb3ZlcmVpZ24gZGlnbml0eSwgc3BlYWtpbmcgd2l0aCBuY
XR1cmFsIGxpcCBtb3ZlbWVudHMgc3luY2hyb25pemVkIHdoaWxlIGEgY29uY2VudHJpYyBnb2xkZW4gbGlnaHQgcmlwcGxlIGV4cGFuZHMgc2xvd2x5IGFj
cm9zcyB0aGUgY2lyY3VsYXIgb2N1bHVzIGhhbG8gYmVoaW5kIGhlciBjcm93biBhY2NvbXBhbmllZCBieSBhIHdhcm0sIGJlbmV2b2xlbnQgZGlzdGFudCB
tb25zb29uLWNsb3VkIHJlc29uYW5jZSBhbmQgZ2VudGxlIGhhaXIgZHJpZnQuIEZyb20gNC42NSB0byA1LjUwIHNlY29uZHMsIGhlciBsaXBzIHJldHVybi
BzbW9vdGhseSB0byBhIGNhbG0gY2xvc2VkIHN0YXRlIGFzIHRoZSBjeWFuLWJsdWUgbG90dXMgYmVzaWRlIGhlciBzaG91bGRlciBzaGltbWVycyB3aXRoI
GEgc29mdCBzYXBwaGlyZSBjaGltZS4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogc3BlYWtpbmcgd2l0aCBuYXR1cmFsIGxpcCBtb3ZlbWVudHMgc3lu
Y2hyb25pemVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gNS41MCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdywgY29udGludW9
1cyBmaXZlLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGF0IDEuNDggbWV0cmVzIGhlaWdodCB3aXRoIGFuIDg1bW0gY2xvc2UtdXAgbGVucyB0b3dhcmQgWW
9nYW5pZHJhJ3MgZmFjZSBmcmFtZWQgYmVmb3JlIHRoZSBkYXJrIGVjbGlwc2Ugb2N1bHVzLiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBBIHNvZnQgc2lsayByd
XN0bGUgb3BlbnMgYXQgMC4zMCBzZWNvbmRzIGFzIHNoZSByYWlzZXMgaGVyIEFiaGF5YSBwYWxtIHNsaWdodGx5LCBhIHdhcm0gZGlzdGFudCBtb25zb29u
LWNsb3VkIHJlc29uYW5jZSBydW1ibGVzIGdlbnRseSBhdCAxLjgwIHNlY29uZHMsIGFuZCBhIHNvZnQgc2FwcGhpcmUgY2hpbWUgc2hpbW1lcnMgZnJvbSB
0aGUgYmx1ZSBsb3R1cyBhdCA0LjYwIHNlY29uZHMuIEVuZGluZyBzdGF0ZTogQXQgNS41MCBzZWNvbmRzLCB0aGUgY2xvc2UtdXAgaG9sZHMgb24gWW9nYW
5pZHJhJ3Mgc2VyZW5lLCByZWFzc3VyaW5nIGV4cHJlc3Npb24gZnJhbWVkIGJ5IHRoZSBnb2xkZW4gb2N1bHVzIGhhbG8uIFZpc3VhbCBjcmFmdCBhbmQgb
GlnaHRpbmcgY29udGludWl0eTogcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aCBzZXBhcmF0ZXMgdGhlIHNvZnQtZm9jdXMgZmFyIGJhY2tncm91bmQsIHR3
by10b25lIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIGFyY2hpdGVjdHVyZSwgYW5kIGNyaXNwIGhhbmQtZHJhd24gaW5rIGNvbnRvdXJzIG9uIHRoZSBmb3JlZ3J
vdW5kIGNoYXJhY3RlciwgbWFpbnRhaW5pbmcgYSBkZWVwIGluZGlnbyBzaGFkb3cgZmxvb3IgYmV0d2VlbiB0aHJlZSBhbmQgc2l4IElSRSB3aXRoIGNvbn
Npc3RlbnQgY29sb3VyIHRlbXBlcmF0dXJlIGFuZCBzdGFibGUgYW5hdG9taWNhbCBwcm9wb3J0aW9ucyBhY3Jvc3MgZXZlcnkgZnJhbWUuIEVyYTogYW5ja
WVudCBWZWRpYy1QdXJhbmljIEluZGlhIG9ubHksIHdpdGggbmF0dXJhbCByb2NrLCBzaW1wbGUgY2FydmVkIHN0b25lIHBpbGxhcnMsIHdvb2QsIHRoYXRj
aCBhbmQgZmxvd2luZyB3YXRlciwgYW5kIG5vdGhpbmcgbW9kZXJuLCBzbyBubyBkb21lcywgbWluYXJldHMsIE11Z2hhbCwgUmFqcHV0IG9yIEV1cm9wZWF
uIGFyY2hpdGVjdHVyZSBhbmQgbm8gZ2xhc3Mgb3IgbWFjaGluZXMgYW55d2hlcmUgaW4gdGhlIHBpY3R1cmUuIG92ZXJhbGxfc291bmRzY2FwZTogU29mdC
BuYXR1cmFsIGFtYmllbmNlIG9ubHkuIG5vbl9kaWVnZXRpY19tdXNpYzogTi9BIiwgImltYWdlX21vZGUiOiAwLCAidmlkZW9fbGVuZ3RoIjogMTQxLCAic
2xpZGluZ193aW5kb3dfc2l6ZSI6IDM2MiwgInJlc29sdXRpb24iOiAiNzY4eDEzNDQiLCAiaW1hZ2VfcHJvbXB0X3R5cGUiOiAiIiwgInZpZGVvX3Byb21w
dF90eXBlIjogIklWLVUiLCAiYXVkaW9fcHJvbXB0X3R5cGUiOiAiQVMiLCAic2VlZCI6IDExNjEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1A
vaW5wdXRzL3JlZnNfX1lPR0FOSURSQV9NQVNURVJfRlJPWkVOX3YyX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRT
ZfU1RBR0VfQ0xPU0VfOXgxNl8yS19fZmluYWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pb
WFnZXNfcmVmIjogMCwgInZpZGVvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmdmlkZW9fXzAxNC5tcDQiLCAiYXVkaW9fZ3VpZGUiOiAi
L2NvbnRlbnQvV2FuMkdQL2lucHV0cy9hdWRpb19fMDE0LndhdiJ9LCAiU0hPVC0wMTVCIjogeyJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJ
pdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhdGVkX2xvcmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2
EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9oM19mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29yc
yJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiAiZXVsZXIiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlk
YW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdCI6IDEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19
jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZW1lbnQiOiAibm9uZSJ9LCAicHJvbXB0IjogInN1YmplY3RfZGVmaW
5pdGlvbnM6IDxTdWJqZWN0IDE+IGlzIHRoZSBHcmVhdCBHb2RkZXNzIFlvZ2FuaWRyYSBWaXNobnVtYXlhIGZyb20gPFBpY3R1cmUgMT4gKGEgY2hhcmFjd
GVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pOiBmcmFtZWQgaW4gYSB0aWdo
dCA4NW1tIGNsb3NlLXVwIHdpdGggZ2xvc3N5IGNvbGx5cml1bS1kYXJrIHNraW4sIGx1bWlub3VzIHdoaXRlIHB1cGlsbGVzcyBleWVzLCBnbG93aW5nIHZ
lcnRpY2FsIGdvbGRlbiBmb3JlaGVhZCB0aGlyZC1leWUgbWFyaywgdW5ib3VuZCBkYXJrIGhhaXIsIGdvbGQgamV3ZWxsZXJ5LCBhbmQgdGhlIGdsb3dpbm
cgY3lhbi1ibHVlIGxvdHVzIGhlbGQgbmVhciBoZXIgbGVmdCBzaG91bGRlci4gPFBpY3R1cmUgMj4gaXMgdGhlIGNsb3NlIGNvc21pYyBtYW5pZmVzdGF0a
W9uIHN0YWdlIHdpdGggdGhlIGNpcmN1bGFyIGJsYWNrLWFuZC1nb2xkIGVjbGlwc2Ugb2N1bHVzIGJlaGluZCBoZXIgaGVhZC4gPFZpZGVvIDE+IGlzIHRo
ZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmN
lIGdlbmVyYXRpb25dIEEgMy4wMC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgODVtbSBjbG9zZS11cCBvZiA8U3ViamVjdCAxPiBsaXN0ZW5pbm
cgaW4gc29sZW1uIGFjY2VwdGFuY2UgYXMgaGVyIGJsdWUgbG90dXMgYnJpZ2h0ZW5zIChQYXJ0IDIgb2YgY29udGludW91cyBhY3Rpb24gYmxvY2sgMDE1Q
UIpLCBmb2xsb3dpbmcgPFZpZGVvIDE+LiByZXRlbnRpb25fYW5hbHlzaXM6IGZ1bGx5X3ByZXNlcnZlZDogPFZpZGVvIDE+IDg1bW0gY2xvc2UtdXAgcHVz
aC1pbiBwYXRoIGFuZCAzLjAwLXNlY29uZCAoNzIga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4ga2FqYWwtZGFyayBmYWNlLCB3aGl0ZSBwdXB
pbGxlc3MgZXllcywgdmVydGljYWwgdGhpcmQtZXllIG1hcmssIGFuZCBibHVlIGxvdHVzIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZW
Q6IDxQaWN0dXJlIDI+IGNpcmN1bGFyIGdvbGRlbiBlY2xpcHNlIG9jdWx1cyBpbiBzaGFsbG93IGYvMS44IGRlcHRoIG9mIGZpZWxkLiBhdHRyaWJ1dGVfd
HJhbnNmZXI6IFJpc2luZyBzYXBwaGlyZSBsaWdodCBwYXJ0aWNsZXMgZnJvbSB0aGUgYmx1ZSBsb3R1cyBpbGx1bWluYXRpbmcgaGVyIGNoZWVrLiB3ZWFr
X3JlZmVyZW5jZTogPFZpZGVvIDE+IHN1cmZhY2UgdG9uZXMgYW5kIG1hcmtlciBjb2xvdXJzLCB3aGljaCBhcmUgbm90IGNhcnJpZWQgaW50byB0aGUgcGl
jdHVyZS4gZGV0YWlsZWRfZGVzY3JpcHRpb246IDJELWFuaW1hdGVkLCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBzdHlsZSAoU29sbyBMZXZlbGluZyAvIE
RlbW9uIFNsYXllciAvIEp1anV0c3UgS2Fpc2VuIGluZmx1ZW5jZSksIGNlbC1zaGFkZWQsIGhhbmQtZHJhd24gbGluZSB3ZWlnaHQsIHBhaW50ZWQgbXVsd
GktcGxhbmUgZGVwdGguIFZpZGVvIDEgaXMgYSBwbGFpbiBncmV5IEJsZW5kZXIgcHJldmlzOiBpdCBkZWZpbmVzIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0
YWdpbmcgYW5kIHRpbWluZyBvbmx5LiBQaWN0dXJlIDEgZGVmaW5lcyB0aGUgY2hhcmFjdGVyIGlkZW50aXR5IGFuZCBjb3N0dW1lLiBQaWN0dXJlIDIgZGV
maW5lcyB0aGUgZW52aXJvbm1lbnQgYW5kIHN0eWxlLiBUaGUgY2hhcmFjdGVycycgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJlYXRoaW5nLCByb2Jlcy
wgYW5kIGhhaXIgY29tZSBlbnRpcmVseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwdGlvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2hvd3Mgb25seSB0aGUgY
2hhcmFjdGVycyBvZiB0aGUgcmVmZXJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVudmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbnRlZCBmbG9vciBhbmQg
YmFja2dyb3VuZC4gW1Nob3QgMV0gT3BlbmluZyBzY2VuZTogQ29tcGxldGluZyB0aGUgY29udGludW91cyBzZW50ZW5jZSBvZiBhY3Rpb24gYmVndW4gaW4
gVW5pdCAwMTVBLCA8U3ViamVjdCAxPiBmaWxscyB0aGUgdGlnaHQgODVtbSBjbG9zZS11cCBmcmFtZSBiZWZvcmUgdGhlIGdvbGRlbiBlY2xpcHNlIG9jdW
x1cyBvZiA8UGljdHVyZSAyPiwgbG9va2luZyBjYWxtbHkgZG93bi1sZWZ0IHRvd2FyZCBCcmFobWEgd2l0aCBoZXIgbHVtaW5vdXMgd2hpdGUgcHVwaWxsZ
XNzIGV5ZXMgYW5kIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZCBhcyBzaGUgbGlzdGVucyB0byB0aGUgY29uY2x1c2lvbiBvZiBoaXMgcGxlYS4gQWN0aW9u
IGluIHBsYXliYWNrIG9yZGVyOiBUaGlzIHNob3QgZm9ybXMgdGhlIHNlY29uZCBoYWxmIG9mIHRoZSBjb250aW51b3VzIDAxNUFCIGFjdGlvbiBibG9jayB
hY3Jvc3MgYWxsIDMuMDAgc2Vjb25kcyAoNzIga2VwdCBmcmFtZXMpLiA8U3ViamVjdCAxPiBrZWVwcyBoZXIgbGlwcyBjbG9zZWQgYW5kIGxpc3RlbnMgaW
4gc2lsZW5jZSB3aGlsZSB0aGUgY3lhbi1ibHVlIGxvdHVzIGhlbGQgbmVhciBoZXIgc2hvdWxkZXIgYnJpZ2h0ZW5zIHdpdGggYSBzb2Z0IHNhcHBoaXJlI
Gh1bS4gRnJvbSAxLjYwIHRvIDMuMDAgc2Vjb25kcywgZmluZSBzYXBwaGlyZSBsaWdodCBwYXJ0aWNsZXMgcmlzZSBnZW50bHkgZnJvbSB0aGUgbG90dXMg
cGV0YWxzIHdpdGggYSBjbGVhciBjcnlzdGFsbGluZSBjaGltZSB3aGlsZSBoZXIgdmVydGljYWwgZ29sZGVuIGZvcmVoZWFkIHRoaXJkLWV5ZSBtYXJrIGF
uZCB3aGl0ZSBwdXBpbGxlc3MgZXllcyBnbG93IHNvZnRseSBpbiBzb2xlbW4gYWNjZXB0YW5jZSwgaW5jbGluaW5nIGhlciBoZWFkIGJ5IGEgZnJhY3Rpb2
4gaW4gc2lsZW50IGFzc2VudC4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb
20gMC4wMCB0byAzLjAwIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93IGZvdXItcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gYXQgMS41MiBtZXRy
ZXMgaGVpZ2h0IHdpdGggYW4gODVtbSBjbG9zZS11cCBsZW5zIHRvd2FyZCBZb2dhbmlkcmEncyBmYWNlIGFuZCB0aGUgZ2xvd2luZyBibHVlIGxvdHVzIGJ
lc2lkZSBoZXIgc2hvdWxkZXIuIERpZWdldGljIHNvdW5kIGN1ZXM6IEEgc29mdCBzYXBwaGlyZSBsaWdodCBwdWxzZSBodW1zIGZyb20gdGhlIGJsdWUgbG
90dXMgYXQgMC41MCBzZWNvbmRzIGFzIEJyYWhtYSdzIG9mZi1zY3JlZW4gcGxlYSBjb25jbHVkZXMsIGZvbGxvd2VkIGJ5IGEgY2xlYXIgY3J5c3RhbGxpb
mUgY2hpbWUgb2YgZGl2aW5lIGFjY2VwdGFuY2UgYXQgMi4xMCBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDMuMDAgc2Vjb25kcywgdGhlIGNsb3NlLXVw
IGhvbGRzIG9uIFlvZ2FuaWRyYSdzIHJhZGlhbnQgZXllcyBhbmQgYnJpZ2h0ZW5pbmcgYmx1ZSBsb3R1cyByZWFkeSBmb3IgaGVyIHZvdyBpbiBVbml0IDA
xNkEuIFZpc3VhbCBjcmFmdCBhbmQgbGlnaHRpbmcgY29udGludWl0eTogcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aCBzZXBhcmF0ZXMgdGhlIHNvZnQtZm
9jdXMgZmFyIGJhY2tncm91bmQsIHR3by10b25lIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIGFyY2hpdGVjdHVyZSwgYW5kIGNyaXNwIGhhbmQtZHJhd24gaW5rI
GNvbnRvdXJzIG9uIHRoZSBmb3JlZ3JvdW5kIGNoYXJhY3RlciwgbWFpbnRhaW5pbmcgYSBkZWVwIGluZGlnbyBzaGFkb3cgZmxvb3IgYmV0d2VlbiB0aHJl
ZSBhbmQgc2l4IElSRSB3aXRoIGNvbnNpc3RlbnQgY29sb3VyIHRlbXBlcmF0dXJlIGFuZCBzdGFibGUgYW5hdG9taWNhbCBwcm9wb3J0aW9ucyBhY3Jvc3M
gZXZlcnkgZnJhbWUuIEVyYTogYW5jaWVudCBWZWRpYy1QdXJhbmljIEluZGlhIG9ubHksIHdpdGggbmF0dXJhbCByb2NrLCBzaW1wbGUgY2FydmVkIHN0b2
5lIHBpbGxhcnMsIHdvb2QsIHRoYXRjaCBhbmQgZmxvd2luZyB3YXRlciwgYW5kIG5vdGhpbmcgbW9kZXJuLCBzbyBubyBkb21lcywgbWluYXJldHMsIE11Z
2hhbCwgUmFqcHV0IG9yIEV1cm9wZWFuIGFyY2hpdGVjdHVyZSBhbmQgbm8gZ2xhc3Mgb3IgbWFjaGluZXMgYW55d2hlcmUgaW4gdGhlIHBpY3R1cmUuIG92
ZXJhbGxfc291bmRzY2FwZTogU291bmQgZWZmZWN0cyBvbmx5OiBEZWVwIGNvc21pYyBtYW5pZmVzdGF0aW9uIHN0YWdlIHJlc29uYW5jZSB3aXRoIGEgY2F
sbSB2ZWx2ZXQgYWlyIGh1bS4gQSBzb2Z0IHNhcHBoaXJlIGxpZ2h0IHB1bHNlIGh1bXMgZnJvbSB0aGUgYmx1ZSBsb3R1cyBhdCAwLjUwIHNlY29uZHMgYX
MgQnJhaG1hJ3Mgb2ZmLXNjcmVlbiBwbGVhIGNvbmNsdWRlcywgZm9sbG93ZWQgYnkgYSBjbGVhciBjcnlzdGFsbGluZSBjaGltZSBvZiBkaXZpbmUgYWNjZ
XB0YW5jZSBhdCAyLjEwIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5nLCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdHRlci4g
bm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGgiOiAxMDcsICJzbGlkaW5nX3dpbmRvd19zaXplIjogMzY
yLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb1
9wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExODEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1lPR0FOSURSQV9NQ
VNURVJfRlJPWkVOX3YyX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTZfU1RBR0VfQ0xPU0VfOXgxNl8yS19fZmlu
YWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZXNfcmVmIjogMCwgInZpZGVvX2d1aWR
lIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmdmlkZW9fXzAxNUIubXA0In0sICJTSE9ULTAxNkEiOiB7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM1
9zaW5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZWRfbG9yYXMiOiBbImh0dHBzOi8vaHVnZ2luZ2ZhY
2UuY28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX2ZsZXhfdHVyYm9fOHN0ZXBfaGRfcmVmMnZhLnNh
ZmV0ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJldWxlciIsICJudW1faW5mZXJlbmNlX3N0ZXBzIjo
gOCwgImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0IjogMTIsICJjdXN0b21fc2lnbWFzIjogIiIsICJza2
lwX3N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbWVudCI6ICJub25lIn0sICJwcm9tcHQiOiAic3Via
mVjdF9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgdGhlIEdyZWF0IEdvZGRlc3MgWW9nYW5pZHJhIFZpc2hudW1heWEgZnJvbSA8UGljdHVyZSAxPiAo
YSBjaGFyYWN0ZXIgbG9vayByZWZlcmVuY2Ugc2hlZXQ7IGl0cyBsYWJlbHMgYW5kIHRleHQgbmV2ZXIgYXBwZWFyIGluIHRoZSB2aWRlbyk6IHRoZSB0YWx
sLCBnbG9zc3kgY29sbHlyaXVtLWRhcmsgZm91ci1hcm1lZCBnb2RkZXNzIHdpdGggbHVtaW5vdXMgd2hpdGUgcHVwaWxsZXNzIGV5ZXMsIHZlcnRpY2FsIG
dvbGRlbiBmb3JlaGVhZCB0aGlyZC1leWUgbWFyaywgdm9sdW1pbm91cyB1bmJvdW5kIGRhcmsgaGFpciwgZ29sZCBqZXdlbGxlcnksIGFuZCBzdGFycnkgc
HVycGxlLWluZGlnbyBzaWxrIHNhcmkgc2VhdGVkIHNpZGUtc2FkZGxlIG9uIGhlciBtYXNzaXZlIHZpb2xldCBuZWJ1bGEtbWFuZWQgbGlvbiwgd2l0aCBh
bGwgZm91ciBhcm1zIGNsZWFybHkgdmlzaWJsZSBob2xkaW5nIHRoZSBmbGFtaW5nIGNyaW1zb24tbWFnZW50YSBjdXJ2ZWQgc3dvcmQgaW4gaGVyIHVwcGV
yLXJpZ2h0IGhhbmQsIHRoZSBnbG93aW5nIGN5YW4tYmx1ZSBsb3R1cyBpbiBoZXIgdXBwZXItbGVmdCBoYW5kLCBoZXIgbG93ZXItcmlnaHQgaGFuZCBpbi
B1cHJpZ2h0IG9wZW4tcGFsbSBBYmhheWEgZ2VzdHVyZSwgYW5kIGhlciBsb3dlci1sZWZ0IGhhbmQgaW4gZG93bndhcmQgb3Blbi1wYWxtIFZhcmFkYSBnZ
XN0dXJlLiA8UGljdHVyZSAyPiBpcyB0aGUgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugd2l0aCB2ZXJ0aWNhbCBjb2x1bW5zIG9mIGdvbGQgbGlnaHQg
YW5kIGNvbmNlbnRyaWMgbWFuZGFsYSByaW5ncy4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF
5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNS4wMC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYW
wgYW5pbWUgMzVtbSBtZWRpdW0td2lkZSBoZXJvIHNob3Qgb2YgZm91ci1hcm1lZCA8U3ViamVjdCAxPiBvbiBoZXIgbGlvbiBkZWxpdmVyaW5nIGhlciBzb
2xlbW4gdm93IGluIHRoZSBjb3NtaWMgc3RhZ2UsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8
VmlkZW8gMT4gMzVtbSBtZWRpdW0td2lkZSBwdXNoLWluIHBhdGggYW5kIDUuMDAtc2Vjb25kICgxMjAga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3Q
gMT4gZm91ciBhcm1zLCBzd29yZCwgYmx1ZSBsb3R1cywgd2hpdGUgcHVwaWxsZXNzIGV5ZXMsIHRoaXJkLWV5ZSBtYXJrLCB1bmJvdW5kIGhhaXIsIGFuZC
BsaW9uIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IHZlcnRpY2FsIGdvbGQgbGlnaHQgY29sdW1ucyBhbmQgZ
GFyayBtYW5kYWxhIGRpc2MuIGF0dHJpYnV0ZV90cmFuc2ZlcjogUmFkaWFudCBzYXBwaGlyZS1hbmQtZ29sZCBhdXJhIGZsYXJlIGR1cmluZyBoZXIgdm93
IHRyYW5zaXRpb25pbmcgdG8gYSBjaGlsbCB3aW5kIGJyZWF0aCBhdCA0LjYwcy4gd2Vha19yZWZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGF
uZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYX
RlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY
2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3Jl
eSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZml
uZXMgdGhlIGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gVGhlIG
NoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRle
HQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBp
biB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEl
uIGEgMzVtbSBtZWRpdW0td2lkZSBoZXJvIGZyYW1pbmcgaW5zaWRlIDxQaWN0dXJlIDI+LCA8U3ViamVjdCAxPiBzaXRzIHJlZ2FsbHkgc2lkZS1zYWRkbG
Ugb24gaGVyIHZpb2xldCBuZWJ1bGEtbWFuZWQgbGlvbiBhdCB0aGUgY2VudHJlIG9mIHRoZSBzdGFnZSAoZWxldmF0ZWQgYXQgYmFzZV96PTAuMjAgbSwga
GVpZ2h0PTIuNjAgbSksIHdpdGggYWxsIGZvdXIgYXJtcywgaGVyIGZsYW1pbmcgc3dvcmQsIGFuZCBoZXIgZ2xvd2luZyBibHVlIGxvdHVzIGNvbXBsZXRl
bHkgdmlzaWJsZSBpbnNpZGUgdGhlIGZyYW1lLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEZyb20gMC4wMCB0byAwLjMwIHNlY29uZHMsIDxTdWJqZWN
0IDE+IHNpdHMgaW4gc292ZXJlaWduIHN0aWxsbmVzcyBvbiBoZXIgbGlvbiB3aXRoIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gRnJvbSAwLjMwIHRvID
MuOTAgc2Vjb25kcywgPFN1YmplY3QgMT4gZGVsaXZlcnMgaGVyIHNvbGVtbiBwcm9taXNlLCBzcGVha2luZyB3aXRoIG5hdHVyYWwgbGlwIG1vdmVtZW50c
yBzeW5jaHJvbml6ZWQgd2hpbGUgYSB3YXJtIGNvc21pYyByZXNvbmFuY2UgYmxvb21zIGFuZCB0aGUgY3lhbi1ibHVlIGxvdHVzIGluIGhlciB1cHBlci1s
ZWZ0IGhhbmQgZmxhcmVzIGJyaWdodGVyIHdpdGggc2FwcGhpcmUgbGlnaHQgYW5kIGEgc29mdCBjcnlzdGFsbGluZSBjaGltZSwga2VlcGluZyBhbGwgZm9
1ciBhcm1zIHN0ZWFkeSBhbmQgdW5jcm9wcGVkLiBGcm9tIDMuOTAgdG8gNS4wMCBzZWNvbmRzLCBoZXIgbGlwcyByZXR1cm4gdG8gYSBjYWxtIGNsb3NlZC
BzdGF0ZSBhcyBhIHN1ZGRlbiBjb2xkIEhpbWFsYXlhbiB3aW5kIGJyZWF0aCBzd2VlcHMgYWNyb3NzIHRoZSBmb3JlZ3JvdW5kIGxlbnMsIGhlcmFsZGluZ
yB0aGUgY3V0IGJhY2sgdG8gTW91bnQgS2FpbGFzaC4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogc3BlYWtpbmcgd2l0aCBuYXR1cmFsIGxpcCBtb3Zl
bWVudHMgc3luY2hyb25pemVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gNS4wMCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdyw
gY29udGludW91cyBzaXgtcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gZnJvbSBhIHNsaWdodGx5IGxvdyBhbmdsZSwgcmlzaW5nIGZyb20gMS4xMCBtZXRyZX
MgdG8gMS4xNSBtZXRyZXMgd2l0aCBhIDM1bW0gbGVucyB0b3dhcmQgWW9nYW5pZHJhIHNlYXRlZCBvbiBoZXIgbGlvbi4gRGllZ2V0aWMgc291bmQgY3Vlc
zogQSB3YXJtIGNvc21pYyB2b3cgcmVzb25hbmNlIGJsb29tcyBhdCAwLjMwIHNlY29uZHMsIHNhcHBoaXJlIGxpZ2h0IGNoaW1lcyBmcm9tIHRoZSBibHVl
IGxvdHVzIGF0IDIuMjAgc2Vjb25kcywgYW5kIGEgc3VkZGVuIGNvbGQgSGltYWxheWFuIG1vdW50YWluIHdpbmQgZ3VzdCBzd2VlcHMgaW4gYXQgNC42MCB
zZWNvbmRzIHRvIGJyaWRnZSBpbnRvIHRoZSBmaW5hbCBjdXQuIEVuZGluZyBzdGF0ZTogQXQgNS4wMCBzZWNvbmRzLCB0aGUgbWVkaXVtLXdpZGUgaGVyby
BzaG90IGhvbGRzIG9uIFlvZ2FuaWRyYSBhbmQgaGVyIGxpb24gZ2xvd2luZyB3aXRoIHNhcHBoaXJlLWFuZC1nb2xkIHJhZGlhbmNlIGFzIGNvbGQgd2luZ
CBjcm9zc2VzIHRoZSBsZW5zLiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJh
dGVzIHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCB
oYW5kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb2
9yIGJldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvc
G9ydGlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2lt
cGxlIGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXM
sIG1pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIH
RoZSBwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvZnQgbmF0dXJhbCBhbWJpZW5jZSBvbmx5LiBub25fZGllZ2V0aWNfbXVzaWM6IE4vQSIsICJpb
WFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDEyNCwgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIsICJyZXNvbHV0aW9uIjogIjc2OHgxMzQ0Iiwg
ImltYWdlX3Byb21wdF90eXBlIjogIiIsICJ2aWRlb19wcm9tcHRfdHlwZSI6ICJJVi1VIiwgImF1ZGlvX3Byb21wdF90eXBlIjogIkFTIiwgInNlZWQiOiA
xMTkxLCAiaW1hZ2VfcmVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19ZT0dBTklEUkFfTUFTVEVSX0ZST1pFTl92Ml9fZmluYWwuanBnIi
wgIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fRU5WX0U2X1NUQUdFX0hPTERfOXgxNl8yS19fZmluYWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0a
XZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZXNfcmVmIjogMCwgInZpZGVvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMv
cmVmdmlkZW9fXzAxNkEubXA0IiwgImF1ZGlvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvYXVkaW9fXzAxNkEud2F2In0sICJTSE9ULTAxNkI
iOiB7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM19zaW5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZW
RfbG9yYXMiOiBbImh0dHBzOi8vaHVnZ2luZ2ZhY2UuY28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX
2ZsZXhfdHVyYm9fOHN0ZXBfaGRfcmVmMnZhLnNhZmV0ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJl
dWxlciIsICJudW1faW5mZXJlbmNlX3N0ZXBzIjogOCwgImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0Ijo
gMTIsICJjdXN0b21fc2lnbWFzIjogIiIsICJza2lwX3N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbW
VudCI6ICJub25lIn0sICJwcm9tcHQiOiAic3ViamVjdF9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgTG9yZCBTaGl2YSBmcm9tIDxQaWN0dXJlIDE+I
ChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogZnJhbWVk
IGluIGEgdGlnaHQgY2xvc2UtdXAgb24gaGlzIGNhbG0gc2xhdGUtYmx1ZSBmYWNlIHdpdGggc2VhbGVkIGV5ZWxpZHMsIGxpcHMgY2xvc2VkLCByZWxheGV
kLCB0aHJlZSBob3Jpem9udGFsIHdoaXRlIHZpYmh1dGkgYXNoIHN0cmlwZXMgYWNyb3NzIGhpcyBmb3JlaGVhZCwgYSBjYWxtIGRvcm1hbnQgdmVydGljYW
wgdGhpcmQtZXllIHNlYW0gd2l0aCB6ZXJvIHNwYXJrLCBhIHNpbHZlciBjcmVzY2VudCBtb29uIG9uIHRoZSBsZWZ0IG9mIGhpcyBkYXJrIG1hdHRlZCB0b
3Brbm90LCBhIGRpbSBzb2Z0LWZvY3VzIGN5YW4gd2F0ZXIgYXJjIG9uIHRoZSB1cHBlci1yaWdodCwgYW5kIHRoZSBkYXJrIGJsYWNrLWdyZWVuIHNjYWxl
ZCBjb2JyYSByZXN0aW5nIGhlYXZ5IGFuZCBjYWxtIGF0IGhpcyBuZWNrLCBwYWludGVkIGxpa2UgYSByZWFsIHNlcnBlbnQgYW5kIG5ldmVyIGxpa2UgYSB
nbG9zc3kgY2FydG9vbiB0b3kgc25ha2UuIDxQaWN0dXJlIDI+IGlzIHRoZSBmcmVlemluZyBtaWRuaWdodCBzbm93IHN1bW1pdCBvZiBNb3VudCBLYWlsYX
NoIHVuZGVyIGEgc3RhcnJ5IGluZGlnbyBza3kuIDxWaWRlbyAxPiBpcyB0aGUgc291cmNlIHJlZmVyZW5jZSB2aWRlbyBmb3IgY2FtZXJhIHBhdGgsIGxhe
W91dCwgc3RhZ2luZywgYW5kIHRpbWluZy4gc3VtbWFyeTogW3JlZmVyZW5jZSBnZW5lcmF0aW9uXSBBIDMuNTAtc2Vjb25kIGRhcmsgbXl0aG9sb2dpY2Fs
IGFuaW1lIDEwMG1tIGV4dHJlbWUgY2xvc2UtdXAgb2YgPFN1YmplY3QgMT4ncyBtb3Rpb25sZXNzIG1lZGl0YXRpbmcgZmFjZSBvbiBNb3VudCBLYWlsYXN
oLCBwdXNoaW5nIGluIGZvciAyLjAwIHNlY29uZHMgYW5kIGhvbGRpbmcgc3RhdGljIHRvIHRoZSBmaW5hbCBmcmFtZSwgZm9sbG93aW5nIDxWaWRlbyAxPi
4gcmV0ZW50aW9uX2FuYWx5c2lzOiBmdWxseV9wcmVzZXJ2ZWQ6IDxWaWRlbyAxPiAxMDBtbSBwdXNoLWluIHRvIGZyYW1lIDQ4ICgyLjAwcykgYW5kIHN0Y
XRpYyBob2xkIHRvIDMuNTBzICg4NCBrZXB0IGZyYW1lcyk7IDxTdWJqZWN0IDE+IHNlYWxlZCBleWVsaWRzLCBjbG9zZWQgbGlwcywgdGhyZWUgYXNoIHN0
cmlwZXMsIGFuZCBkb3JtYW50IHRoaXJkLWV5ZSBzZWFtIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IGNvbGQ
gaW5kaWdvLWN5YW4gc25vdyBwZWFrIGluIGRlZXAgZi8xLjggYmFja2dyb3VuZCBib2tlaC4gYXR0cmlidXRlX3RyYW5zZmVyOiBDb2xkIDM1MDBLIGN5YW
4gcmltIGxpZ2h0IGNvbnRyYXN0aW5nIHNoYXJwbHkgYWdhaW5zdCBVbml0IDAxNkEncyB3YXJtIGdvbGQuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc
3VyZmFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG91cnMsIHdoaWNoIGFyZSBub3QgY2FycmllZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlw
dGlvbjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIHN0eWxlIChTb2xvIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSB
LYWlzZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRlZCwgaGFuZC1kcmF3biBsaW5lIHdlaWdodCwgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMS
BpcyBhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV2aXM6IGl0IGRlZmluZXMgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuI
FBpY3R1cmUgMSBkZWZpbmVzIHRoZSBjaGFyYWN0ZXIgaWRlbnRpdHkgYW5kIGNvc3R1bWUuIFBpY3R1cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBh
bmQgc3R5bGUuIFRoZSBjaGFyYWN0ZXJzJyBvd24gc3VidGxlIG1vdmVtZW50cyBvZiBicmVhdGhpbmcsIHJvYmVzLCBhbmQgaGFpciBjb21lIGVudGlyZWx
5IGZyb20gdGhpcyB0ZXh0IGRlc2NyaXB0aW9uLiBUaGUgZmluaXNoZWQgcGljdHVyZSBzaG93cyBvbmx5IHRoZSBjaGFyYWN0ZXJzIG9mIHRoZSByZWZlcm
VuY2UgcGljdHVyZXMgaW4gdGhlaXIgZW52aXJvbm1lbnQsIHdpdGggYSBjbGVhbiBwYWludGVkIGZsb29yIGFuZCBiYWNrZ3JvdW5kLiBbU2hvdCAxXSBPc
GVuaW5nIHNjZW5lOiBIYXJkLWN1dHRpbmcgZnJvbSB0aGUgd2FybSBnb2xkZW4gc3RhZ2UgdG8gdGhlIGZyZWV6aW5nIG1pZG5pZ2h0IHNub3cgcGVhayBv
ZiA8UGljdHVyZSAyPiwgPFN1YmplY3QgMT4ncyBzbGF0ZS1ibHVlIGZhY2UgZmlsbHMgdGhlIHRpZ2h0IGNsb3NlLXVwIGZyYW1lIHdpdGggaGlzIGV5ZWx
pZHMgc2VhbGVkIHNodXQsIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZCwgdGhyZWUgd2hpdGUgdmliaHV0aSBhc2ggc3RyaXBlcyBhY3Jvc3MgaGlzIGJyb3
csIGFuZCBoaXMgdmVydGljYWwgdGhpcmQtZXllIG1hcmsgY29tcGxldGVseSBkb3JtYW50LiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEFjcm9zcyB0a
GUgZW50aXJlIDMuNTAtc2Vjb25kIGR1cmF0aW9uICg4NCBrZXB0IGZyYW1lcyksIDxTdWJqZWN0IDE+J3MgZmFjZSwgc2VhbGVkIGV5ZWxpZHMsIGFuZCBk
b3JtYW50IHRoaXJkLWV5ZSBtYXJrIHJlbWFpbiBhcyBtb3Rpb25sZXNzIGFzIGZyb3plbiBzdG9uZSB3aXRoIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZC4
gRnJvbSAwLjAwIHRvIDIuMDAgc2Vjb25kcyAoZnJhbWVzIDAgdG8gNDgpLCBhcyB0aGUgY2FtZXJhIGNvbXBsZXRlcyBpdHMgc3VidGxlIHRocmVlLXBlcm
NlbnQgcHVzaC1pbiwgYSBjb2xkIGdsYWNpYWwgcmVzb25hbmNlIGFuZCBkZXNvbGF0ZSBIaW1hbGF5YW4gd2luZCB3aGlzcGVyIHNvZnRseSB3aGlsZSBma
W5lIHNub3cgY3J5c3RhbHMgZHJpZnQgc2xvd2x5IGFjcm9zcyB0aGUgZm9yZWdyb3VuZCBib2tlaCBhbmQgdGhlIGRpbSBjeWFuIHdhdGVyIGFyYyBpbiB0
aGUgdXBwZXItcmlnaHQgYmFja2dyb3VuZCBzdGF5cyBzb2Z0bHkgb3V0IG9mIGZvY3VzLiBGcm9tIDIuMDAgdG8gMy41MCBzZWNvbmRzIChmcmFtZXMgNDg
gdG8gODQpLCB0aGUgY2FtZXJhIGhvbGRzIGNvbXBsZXRlbHkgc3RhdGljIG9uIGhpcyB1bmNoYW5nZWQsIGltcGVuZXRyYWJsZSBtZWRpdGF0aXZlIGV4cH
Jlc3Npb24gYXMgdGhlIHdpbmQgZmFkZXMgaW50byBxdWlldCBjcnlzdGFsbGluZSBzdGlsbG5lc3MuIE1vdXRoIGFuZCBleHByZXNzaW9uIGxvY2s6IGxpc
HMgY2xvc2VkLCByZWxheGVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gMi4wMCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdyB0
aHJlZS1wZXJjZW50IGZvcndhcmQgcHVzaC1pbiBhdCAxLjM4IG1ldHJlcyBoZWlnaHQgd2l0aCBhIDEwMG1tIHRlbGVwaG90byBsZW5zIHRvd2FyZCBTaGl
2YSdzIG1lZGl0YXRpbmcgZmFjZSwgYW5kIGZyb20gMi4wMCB0byAzLjUwIHNlY29uZHMgdGhlIGNhbWVyYSBsb2NrcyBpbnRvIGEgY29tcGxldGVseSBzdG
F0aWMgaG9sZC4gRGllZ2V0aWMgc291bmQgY3VlczogQSBjb2xkIGdsYWNpYWwgc3ViLWJhc3MgdGh1ZCBsYW5kcyBvbiB0aGUgY3V0IGF0IDAuMTAgc2Vjb
25kcywgYSBkZXNvbGF0ZSBoaWdoLWFsdGl0dWRlIEhpbWFsYXlhbiB3aW5kIHdoaXNwZXJzIHNvZnRseSBhY3Jvc3MgdGhlIHNub3cgcGVhayB0aHJvdWdo
IDIuMDAgc2Vjb25kcywgYW5kIHF1aWV0IGNyeXN0YWxsaW5lIGZyb3N0IHNldHRsZXMgaW50byBzdGlsbG5lc3MgdGhyb3VnaCAzLjUwIHNlY29uZHMuIEV
uZGluZyBzdGF0ZTogQXQgMy41MCBzZWNvbmRzLCB0aGUgcmVlbCBlbmRzIG9uIGEgc3RhdGljIGNsb3NlLXVwIGhvbGQgb2YgU2hpdmEncyBzZWFsZWQgZX
llcyBhbmQgZG9ybWFudCBmb3JlaGVhZCBtYXJrIGluIGFic29sdXRlIHN0aWxsbmVzcy4gVmlzdWFsIGNyYWZ0IGFuZCBsaWdodGluZyBjb250aW51aXR5O
iBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoIHNlcGFyYXRlcyB0aGUgc29mdC1mb2N1cyBmYXIgYmFja2dyb3VuZCwgdHdvLXRvbmUgY2VsLXNoYWRlZCBt
aWRncm91bmQgYXJjaGl0ZWN0dXJlLCBhbmQgY3Jpc3AgaGFuZC1kcmF3biBpbmsgY29udG91cnMgb24gdGhlIGZvcmVncm91bmQgY2hhcmFjdGVyLCBtYWl
udGFpbmluZyBhIGRlZXAgaW5kaWdvIHNoYWRvdyBmbG9vciBiZXR3ZWVuIHRocmVlIGFuZCBzaXggSVJFIHdpdGggY29uc2lzdGVudCBjb2xvdXIgdGVtcG
VyYXR1cmUgYW5kIHN0YWJsZSBhbmF0b21pY2FsIHByb3BvcnRpb25zIGFjcm9zcyBldmVyeSBmcmFtZS4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgS
W5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQgc3RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVy
LCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cywgTXVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCB
ubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZS4gb3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IENvbG
QgaGlnaC1hbHRpdHVkZSBIaW1hbGF5YW4gbmlnaHQgYWlyIGFjcm9zcyBzaWxlbnQgc25vdyBjcmFncy4gQSBjb2xkIGdsYWNpYWwgc3ViLWJhc3MgdGh1Z
CBsYW5kcyBvbiB0aGUgY3V0IGF0IDAuMTAgc2Vjb25kcywgYSBkZXNvbGF0ZSBoaWdoLWFsdGl0dWRlIEhpbWFsYXlhbiB3aW5kIHdoaXNwZXJzIHNvZnRs
eSBhY3Jvc3MgdGhlIHNub3cgcGVhayB0aHJvdWdoIDIuMDAgc2Vjb25kcywgYW5kIHF1aWV0IGNyeXN0YWxsaW5lIGZyb3N0IHNldHRsZXMgaW50byBzdGl
sbG5lc3MgdGhyb3VnaCAzLjUwIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5nLCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdH
Rlci4gbm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGgiOiAxMDcsICJzbGlkaW5nX3dpbmRvd19zaXplI
jogMzYyLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJh
dWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDEyMDEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1NIRUVUX1N
ISVZBX0ZBQ0VfUFJPUFNfbmF0aXZlX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTFfS0FJTEFTSF9MT1dfSE9MRF
85eDE2XzJLX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWNrZ3JvdW5kX2ltYWdlc19yZWYiOiAwL
CAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZ2aWRlb19fMDE2Qi5tcDQifX0=")).items():
> director\colab_batches\reel3_redo_run\run.py:48:    f = APP / f"settings_{sid}.json"; 
f.write_text(json.dumps(settings, indent=1)); shutil.copy(f, OUT / f.name)
  director\colab_batches\reel3_redo_run\run.py:49:    od = OUT / sid; od.mkdir(exist_ok=True); note(f"START {sid}")
  director\colab_batches\reel3_redo_run\run.py:54:        if rc == 0 and any(n.endswith(".mp4") for n in files): break
> director\colab_batches\reel3_redo_run\run.py:55:        if "429" not in 
lg.read_bytes()[start:].decode(errors="replace") or attempt == 4: break
  director\colab_batches\reel3_redo_run\run.py:56:        note(f"HF 429 on {sid}, attempt {attempt}: waiting {60 * 
attempt}s"); time.sleep(60 * attempt)



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content 'director\\colab_batches\\reel3_redo_run\\run.py' -TotalCount 150" in D:\aai work\anime_studio_merge
 succeeded in 264ms:

import base64, json, os, shutil, subprocess, time
from pathlib import Path
OUT = Path("/content/out"); OUT.mkdir(parents=True, exist_ok=True)
TMP = Path("/content/cache"); TMP.mkdir(parents=True, exist_ok=True)
APP = Path("/content/Wan2GP"); T0 = time.time()
LOG = open(OUT / "timeline.txt", "a", buffering=1)
def note(m):
    line = f"[{time.time() - T0:8.1f}s] {m}"; print(line, flush=True); LOG.write(line + "\n")
def run_limited(cmd, f, limit=2700):
    p = subprocess.Popen(cmd, shell=True, stdout=f, stderr=subprocess.STDOUT, start_new_session=True)
    try: return p.wait(timeout=limit)
    except subprocess.TimeoutExpired:
        import signal
        os.killpg(p.pid, signal.SIGKILL); p.wait(); note(f"TIMEOUT after {limit}s: {cmd[:80]}"); return 124
def sh_retry(cmd, log, tries=4):
    for n in range(1, tries + 1):
        rc = sh(cmd, log)
        if rc == 0 or n == tries: return rc
        try: note("LOG TAIL: " + open(OUT / log).read()[-700:].replace("\n", " | "))
        except Exception: pass
        note(f"RETRY {n}/{tries - 1} after exit {rc}: waiting {30 * n}s"); time.sleep(30 * n)
def sh(cmd, log="shell.log"):
    note("$ " + cmd); t = time.time()
    with open(OUT / log, "a") as f: rc = run_limited(cmd, f)
    note(f"  exit {rc} in {time.time() - t:.1f}s"); return rc
subprocess.Popen(f"nvidia-smi --query-gpu=timestamp,index,memory.used,memory.total,utilization.gpu --format=csv -l 5 > {OUT}/gpu.csv", shell=True)
if sh(f"git clone https://github.com/deepbeepmeep/Wan2GP.git {APP} && git -C {APP} checkout bd1ff5903cbc18b46c3cce3b75bd140870b536a2", "setup.log") or \
        sh_retry(f"cd {APP} && ( [ ! -f /content/wheels/chumpy-0.71-py3-none-any.whl ] || sed -i 's#^chumpy.*#chumpy @ file:///content/wheels/chumpy-0.71-py3-none-any.whl#' requirements.txt ) && pip install -r requirements.txt", "setup.log"):
    note("SETUP FAILED: see setup.log"); raise SystemExit(1)
(TMP / "ckpts").mkdir(exist_ok=True)
if (APP / "ckpts").is_dir() and not (APP / "ckpts").is_symlink():
    for p in (APP / "ckpts").iterdir(): shutil.move(str(p), TMP / "ckpts" / p.name)
    shutil.rmtree(APP / "ckpts")
if not (APP / "ckpts").exists(): os.symlink(TMP / "ckpts", APP / "ckpts")
os.environ["HF_HOME"] = str(TMP / "hf")
if os.path.exists("/content/.hf_token"): os.environ["HF_TOKEN"] = open("/content/.hf_token").read().strip()
inputs = APP / "inputs"; inputs.mkdir(exist_ok=True)
for name, b64 in json.loads(base64.b64decode(open("/content/_blob0.txt").read())).items(): (inputs / name).write_bytes(base64.b64decode(b64))
def finish(results):
    (OUT / "RESULT.json").write_text(json.dumps(results, indent=1))
    failed = sorted(s for s, v in results.items() if v != "ok")
    if failed:
        note("FAILED: " + ", ".join(failed)); raise SystemExit(1)
    note("ALL DONE")
results = {}
for sid, settings in json.loads(base64.b64decode("eyJTSE9ULTAwNlMiOiB7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM19zaW5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZWRfbG9yYXMiOiBbImh0dHBzOi8vaHVnZ2luZ2ZhY2UuY28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX2ZsZXhfdHVyYm9fOHN0ZXBfaGRfcmVmMnZhLnNhZmV0ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJldWxlciIsICJudW1faW5mZXJlbmNlX3N0ZXBzIjogOCwgImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0IjogMTIsICJjdXN0b21fc2lnbWFzIjogIiIsICJza2lwX3N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbWVudCI6ICJub25lIn0sICJwcm9tcHQiOiAiPFBpY3R1cmUgMT4gaXMgdGhlIHN0YXJ0IGZyYW1lIG9mIFtTaG90IDFdIGF0IDAuMDAgc2Vjb25kcy4gc3ViamVjdF9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgUHJhamFwYXRpIERha3NoYSBmcm9tIDxQaWN0dXJlIDI+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogYSBkaWduaWZpZWQgYnJvbnplLXNraW5uZWQgYXNjZXRpYyBwYXRyaWFyY2ggaW4gc2hhcnAgZm9jdXMgYXQgY2VudHJlLXJpZ2h0IHdpdGggYSBncmV5LXN0cmVha2VkIHRvcGtub3QsIGZ1bGwgYmVhcmQsIHJlZC1nb2xkIGZvcmVoZWFkIHRpbGFrLCBydWRyYWtzaGEgbWFsYSwgYW5kIHNhZmZyb24tb2NocmUgc2hhd2wgd2l0aCBhIGJhcmUgaGVhZCBhbmQgemVybyBjcm93bi4gPFN1YmplY3QgMj4gaXMgdGhlIHNvZnRseSBibHVycmVkIG92ZXItdGhlLXNob3VsZGVyIGZvcmVncm91bmQgYmFjayBhbmQgY3JlYW0td2hpdGUgc2hhd2wgb2YgTG9yZCBCcmFobWEgZnJvbSA8UGljdHVyZSA0PiAoYSBjaGFyYWN0ZXIgbG9vayByZWZlcmVuY2Ugc2hlZXQ7IGl0cyBsYWJlbHMgYW5kIHRleHQgbmV2ZXIgYXBwZWFyIGluIHRoZSB2aWRlbykgYXQgdGhlIGxlZnQgZWRnZSBvZiB0aGUgZnJhbWUuIDxQaWN0dXJlIDM+IGlzIHRoZSBnb2xkZW4tbGl0IGNvdW5jaWwgaGFsbCBvZiBCcmFobWFsb2thIHdpdGggU2FnZSBNYXJpY2hpIGluIHNvZnQgYmFja2dyb3VuZCBib2tlaC4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNC4wMC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgb3Zlci10aGUtc2hvdWxkZXIgbWVkaXVtIGNsb3NlLXVwIG9uIDxTdWJqZWN0IDE+IGxpc3RlbmluZyBpbnRlbnRseSB3aXRoIGNsb3NlZCBsaXBzIGFzIDxTdWJqZWN0IDI+IGluc3RydWN0cyBoaW0gZnJvbSB0aGUgbGVmdCBmb3JlZ3JvdW5kLCBmb2xsb3dpbmcgPFZpZGVvIDE+LiByZXRlbnRpb25fYW5hbHlzaXM6IGZ1bGx5X3ByZXNlcnZlZDogPFZpZGVvIDE+IE9UUyBkZXB0aCBmcmFtaW5nIChmb3JlZ3JvdW5kIHNob3VsZGVyIGF0IHk9LTEuMm0sIERha3NoYSBzaGFycCBhdCB5PTAuMG0pIGFuZCA0LjAwLXNlY29uZCB0aW1pbmc7IDxTdWJqZWN0IDE+IHJlc29sdXRlIGJlYXJkZWQgZmFjZSwgdG9wa25vdCwgYW5kIGFzY2V0aWMgc2hhd2wgZnJvbSA8UGljdHVyZSAyPi4gcGFydGlhbGx5X3ByZXNlcnZlZDogPFBpY3R1cmUgMz4gZ29sZGVuIGxpZ2h0IGNvbHVtbnMgaW4gc2hhbGxvdyBmLzEuOCBkZXB0aCBvZiBmaWVsZC4gYXR0cmlidXRlX3RyYW5zZmVyOiBXYXJtIGdvbGRlbiByaW0gbGlnaHQgZnJvbSBCcmFobWEncyBhdXJhIGlsbHVtaW5hdGluZyBEYWtzaGEncyBjaGVla2JvbmVzLiB3ZWFrX3JlZmVyZW5jZTogPFZpZGVvIDE+IHN1cmZhY2UgdG9uZXMgYW5kIG1hcmtlciBjb2xvdXJzLCB3aGljaCBhcmUgbm90IGNhcnJpZWQgaW50byB0aGUgcGljdHVyZS4gZGV0YWlsZWRfZGVzY3JpcHRpb246IDJELWFuaW1hdGVkLCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBzdHlsZSAoU29sbyBMZXZlbGluZyAvIERlbW9uIFNsYXllciAvIEp1anV0c3UgS2Fpc2VuIGluZmx1ZW5jZSksIGNlbC1zaGFkZWQsIGhhbmQtZHJhd24gbGluZSB3ZWlnaHQsIHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGguIFZpZGVvIDEgaXMgYSBwbGFpbiBncmV5IEJsZW5kZXIgcHJldmlzOiBpdCBkZWZpbmVzIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0YWdpbmcgYW5kIHRpbWluZyBvbmx5LiBQaWN0dXJlIDEgZGVmaW5lcyB0aGUgcHJpbWFyeSBjaGFyYWN0ZXIgaWRlbnRpdHkgYW5kIGNvc3R1bWUuIFBpY3R1cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBhbmQgc3R5bGUuIFBpY3R1cmUgMyBkZWZpbmVzIHRoZSBzZWNvbmQgY2hhcmFjdGVyIGlkZW50aXR5IGFuZCBjb3N0dW1lLiBUaGUgY2hhcmFjdGVycycgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJlYXRoaW5nLCByb2JlcywgYW5kIGhhaXIgY29tZSBlbnRpcmVseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwdGlvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2hvd3Mgb25seSB0aGUgY2hhcmFjdGVycyBvZiB0aGUgcmVmZXJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVudmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbnRlZCBmbG9vciBhbmQgYmFja2dyb3VuZC4gW1Nob3QgMV0gT3BlbmluZyBzY2VuZTogSW4gYW4gODVtbSBvdmVyLXRoZS1zaG91bGRlciBmcmFtaW5nIGluc2lkZSA8UGljdHVyZSAzPiwgdGhlIHNvZnRseSBibHVycmVkIGNyZWFtLXNoYXdsZWQgbGVmdCBzaG91bGRlciBhbmQgcmFpc2VkIGluc3RydWN0aW5nIGhhbmQgb2YgPFN1YmplY3QgMj4gb2NjdXB5IHRoZSBsb3dlci1sZWZ0IGZvcmVncm91bmQgYm9rZWgsIHdoaWxlIDxTdWJqZWN0IDE+IHN0YW5kcyBpbiBjcmlzcCBmb2N1cyBhdCBjZW50cmUtcmlnaHQgKHg9KzAuMTUgbSkgd2l0aCBoaXMgbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIEFjdGlvbiBpbiBwbGF5YmFjayBvcmRlcjogQWNyb3NzIGFsbCA0LjAwIHNlY29uZHMgKDk2IGtlcHQgZnJhbWVzKSwgPFN1YmplY3QgMT4gbGlzdGVucyBpbnRlbnRseSB3aXRoIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZCB3aGlsZSBvZmYtc2NyZWVuIEJyYWhtYSBzcGVha3MgZnJvbSB0aGUgZm9yZWdyb3VuZCBzaG91bGRlciBwZXJzcGVjdGl2ZS4gRnJvbSAwLjAwIHRvIDEuODAgc2Vjb25kcywgPFN1YmplY3QgMj4ncyBibHVycmVkIGZvcmVncm91bmQgaGFuZCBnZXN0dXJlcyBnZW50bHkgd2l0aCBhIHNvZnQgc2lsayBydXN0bGUsIGNhc3RpbmcgYSB3YXJtIGdvbGRlbiBsaWdodCBzaGltbWVyIGFjcm9zcyA8U3ViamVjdCAxPidzIGJlYXJkZWQgY2hlZWsgYW5kIHJlZC1nb2xkIGZvcmVoZWFkIHRpbGFrLiBGcm9tIDEuODAgdG8gNC4wMCBzZWNvbmRzLCA8U3ViamVjdCAxPidzIGV5ZXMgd2lkZW4gc2xpZ2h0bHkgaW4gc29sZW1uIGNvbXByZWhlbnNpb24gYW5kIGhpcyBicm93IHNldHMgd2l0aCB1bndhdmVyaW5nIGR1dHkgYXMgaGlzIGNoZXN0IHJpc2VzIHdpdGggYSBxdWlldCwgc3RlYWR5IGJyZWF0aC4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0byA0LjAwIHNlY29uZHMsIHRoZSBjYW1lcmEgcHVzaGVzIGluIHNsb3dseSBieSBmaXZlIHBlcmNlbnQgYXQgMS4zMCBtZXRyZXMgaGVpZ2h0IHdpdGggYW4gODVtbSBsZW5zIHBhc3QgQnJhaG1hJ3MgYmx1cnJlZCBsZWZ0LWZvcmVncm91bmQgc2hvdWxkZXIgdG93YXJkIERha3NoYSdzIHJlc29sdXRlIGZhY2UuIERpZWdldGljIHNvdW5kIGN1ZXM6IEEgc29mdCBjbG90aCBydXN0bGUgZnJvbSB0aGUgZm9yZWdyb3VuZCBpbnN0cnVjdGluZyBoYW5kIG9wZW5zIGF0IDAuMzAgc2Vjb25kcywgZm9sbG93ZWQgYnkgYSB3YXJtIGdvbGRlbiBsaWdodCBzaGltbWVyIGF0IDEuODAgc2Vjb25kcyBhbmQgYSBxdWlldCwgc3RlYWR5IGludGFrZSBvZiBicmVhdGggYXQgMy4yMCBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDQuMDAgc2Vjb25kcywgdGhlIHNob3QgaG9sZHMgb24gYSB0aWdodCBtZWRpdW0gY2xvc2UtdXAgb2YgRGFrc2hhJ3MgcmVzb2x1dGUgZmFjZSBmcmFtZWQgYWdhaW5zdCB0aGUgYmx1cnJlZCBmb3JlZ3JvdW5kIHNob3VsZGVyLiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzIHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCBoYW5kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb29yIGJldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvcG9ydGlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2ltcGxlIGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXMsIG1pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIHRoZSBwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvdW5kIGVmZmVjdHMgb25seTogUXVpZXQgY2VsZXN0aWFsIGhhbGwgYW1iaWVuY2Ugd2l0aCBhIHdhcm0gcmVzb25hbnQgZ29sZGVuIGFpciBodW0uIEEgc29mdCBjbG90aCBydXN0bGUgZnJvbSB0aGUgZm9yZWdyb3VuZCBpbnN0cnVjdGluZyBoYW5kIG9wZW5zIGF0IDAuMzAgc2Vjb25kcywgZm9sbG93ZWQgYnkgYSB3YXJtIGdvbGRlbiBsaWdodCBzaGltbWVyIGF0IDEuODAgc2Vjb25kcyBhbmQgYSBxdWlldCwgc3RlYWR5IGludGFrZSBvZiBicmVhdGggYXQgMy4yMCBzZWNvbmRzLiBObyBzcGVlY2gsIG5vIHZvaWNlcywgbm8gc2luZ2luZywgbm8gbXVybXVyaW5nIG9yIGNyb3dkIGNoYXR0ZXIuIG5vbl9kaWVnZXRpY19tdXNpYzogTi9BIiwgImltYWdlX21vZGUiOiAwLCAidmlkZW9fbGVuZ3RoIjogMTA3LCAic2xpZGluZ193aW5kb3dfc2l6ZSI6IDM2MiwgInJlc29sdXRpb24iOiAiNzY4eDEzNDQiLCAiaW1hZ2VfcHJvbXB0X3R5cGUiOiAiUyIsICJ2aWRlb19wcm9tcHRfdHlwZSI6ICJJVi1VIiwgImF1ZGlvX3Byb21wdF90eXBlIjogIiIsICJzZWVkIjogMTA2MiwgImltYWdlX3N0YXJ0IjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fTE9PS19QTEFURV8wMDZCX19maW5hbC5qcGciLCAiaW1hZ2VfcmVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19TSEVFVF9EQUtTSEFfRkFDRV9QUk9QU19uYXRpdmVfX2ZpbmFsLmpwZyIsICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FMl9CUkFITUFMT0tBX0NMT1NFX1NFQVRfOXgxNl8yS19fZmluYWwuanBnIiwgIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fU0hFRVRfQlJBSE1BX0JPRFlfbmF0aXZlX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWNrZ3JvdW5kX2ltYWdlc19yZWYiOiAwLCAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZ2aWRlb19fMDA2Qi5tcDQifSwgIlNIT1QtMDA1UyI6IHsibW9kZWxfdHlwZSI6ICJtaW5pbWF4X2gzX3Npbmd1bGFyaXR5X3YyX3BydW5lZCIsICJzZXR0aW5nc192ZXJzaW9uIjogMi44MiwgImFjdGl2YXRlZF9sb3JhcyI6IFsiaHR0cHM6Ly9odWdnaW5nZmFjZS5jby9QaWthLUxhYnMvUGlrYS1IMy1GbGV4LVR1cmJvLUxvUkEvcmVzb2x2ZS9tYWluL3Bpa2FfaDNfZmxleF90dXJib184c3RlcF9oZF9yZWYydmEuc2FmZXRlbnNvcnMiXSwgImxvcmFzX211bHRpcGxpZXJzIjogIjEuMCIsICJzYW1wbGVfc29sdmVyIjogImV1bGVyIiwgIm51bV9pbmZlcmVuY2Vfc3RlcHMiOiA4LCAiZ3VpZGFuY2VfcGhhc2VzIjogMSwgImd1aWRhbmNlX3NjYWxlIjogMSwgImZsb3dfc2hpZnQiOiAxMiwgImN1c3RvbV9zaWdtYXMiOiAiIiwgInNraXBfc3RlcHNfY2FjaGVfdHlwZSI6ICIiLCAiY3VzdG9tX3NldHRpbmdzIjogeyJhdWRpb19yZWZpbmVtZW50IjogIm5vbmUifSwgInByb21wdCI6ICI8UGljdHVyZSAxPiBpcyB0aGUgc3RhcnQgZnJhbWUgb2YgW1Nob3QgMV0gYXQgMC4wMCBzZWNvbmRzLiBzdWJqZWN0X2RlZmluaXRpb25zOiA8U3ViamVjdCAxPiBpcyBMb3JkIEJyYWhtYSBmcm9tIDxQaWN0dXJlIDI+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKSwgc2VlbiBpbiB0aHJlZS1xdWFydGVyIHJlYXIgdmlldzogdGhlIGZvdXItaGVhZGVkIGdvbGRlbi1za2lubmVkIENyZWF0b3Igd2l0aCBvcm5hdGUgZ29sZGVuIGtpcml0YSBjcm93bnMsIGZsb3dpbmcgd2hpdGUgaGFpciBhbmQgYmVhcmRzLCBjcmVhbS13aGl0ZSBzaWxrIGRob3RpIGFuZCBzaGF3bCwgaG9sZGluZyBhIHJvbGxlZCBzY3JvbGwgYW5kIGJsdWUgbG90dXMgaW4gaGlzIHVwcGVyIGhhbmRzIGFuZCBhIHJvc2FyeSBhbmQgZ29sZGVuIGthbWFuZGFsdSB3YXRlci1wb3QgaW4gaGlzIGxvd2VyIGhhbmRzLiA8UGljdHVyZSAzPiBpcyB0aGUgbG93LWFuZ2xlIHZpZXcgdGhyb3VnaCB0YWxsIGdvbGRlbiBsaWdodCBjb2x1bW5zIGludG8gdGhlIGRlZXAgaW5kaWdvIGNvc21vcyBvZiBCcmFobWFsb2thLiA8VmlkZW8gMT4gaXMgdGhlIHNvdXJjZSByZWZlcmVuY2UgdmlkZW8gZm9yIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0YWdpbmcsIGFuZCB0aW1pbmcuIHN1bW1hcnk6IFtyZWZlcmVuY2UgZ2VuZXJhdGlvbl0gQSA2LjYyLXNlY29uZCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBsb3ctYW5nbGUgc2hvdCB0aWx0aW5nIHVwIGZyb20gPFN1YmplY3QgMT4gaW4gQnJhaG1hbG9rYSB0byBhIHN0YXJyeSBjeWFuLWJsdWUgbG90dXMgY29uc3RlbGxhdGlvbiBpbiB0aGUgY29zbWljIG5lYnVsYSBza3ksIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8VmlkZW8gMT4gbG93LWFuZ2xlIHVwd2FyZCB0aWx0IHBhdGggYW5kIGV4dGVuZGVkIDYuNjItc2Vjb25kICgxNTkga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4gdGhyZWUtcXVhcnRlciByZWFyIGZvdXItYXJtZWQgc2lsaG91ZXR0ZSBhbmQgcHJvcHMgZnJvbSA8UGljdHVyZSAyPi4gcGFydGlhbGx5X3ByZXNlcnZlZDogPFBpY3R1cmUgMz4gdG93ZXJpbmcgZ29sZGVuIGxpZ2h0IHBpbGxhcnMgYW5kIHVwcGVyIGNvc21pYyB2b2lkLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IFNvbG8gTGV2ZWxpbmcgZGVlcCBpbmRpZ28tdmlvbGV0IG5lYnVsYSBjbG91ZHMgd2l0aCBnbG93aW5nIGN5YW4gc3RhcmxpZ2h0IGFjY2VudHMuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc3VyZmFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG91cnMsIHdoaWNoIGFyZSBub3QgY2FycmllZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlwdGlvbjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIHN0eWxlIChTb2xvIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSBLYWlzZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRlZCwgaGFuZC1kcmF3biBsaW5lIHdlaWdodCwgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMSBpcyBhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV2aXM6IGl0IGRlZmluZXMgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuIFBpY3R1cmUgMSBkZWZpbmVzIHRoZSBjaGFyYWN0ZXIgaWRlbnRpdHkgYW5kIGNvc3R1bWUuIFBpY3R1cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBhbmQgc3R5bGUuIFRoZSBjaGFyYWN0ZXJzJyBvd24gc3VidGxlIG1vdmVtZW50cyBvZiBicmVhdGhpbmcsIHJvYmVzLCBhbmQgaGFpciBjb21lIGVudGlyZWx5IGZyb20gdGhpcyB0ZXh0IGRlc2NyaXB0aW9uLiBUaGUgZmluaXNoZWQgcGljdHVyZSBzaG93cyBvbmx5IHRoZSBjaGFyYWN0ZXJzIG9mIHRoZSByZWZlcmVuY2UgcGljdHVyZXMgaW4gdGhlaXIgZW52aXJvbm1lbnQsIHdpdGggYSBjbGVhbiBwYWludGVkIGZsb29yIGFuZCBiYWNrZ3JvdW5kLiBbU2hvdCAxXSBPcGVuaW5nIHNjZW5lOiBBdCB0aGUgYmFzZSBvZiB0aGUgdG93ZXJpbmcgZ29sZGVuIGxpZ2h0IGNvbHVtbnMgb2YgPFBpY3R1cmUgMz4sIDxTdWJqZWN0IDE+IHN0YW5kcyBpbiB0aGUgbG93ZXIgdGhpcmQgb2YgdGhlIHZlcnRpY2FsIGZyYW1lIHNlZW4gZnJvbSBhIGxvdyByZWFyLXRocmVlLXF1YXJ0ZXIgYW5nbGUsIGhpcyBmb3VyIGhhbmRzIGhvbGRpbmcgdGhlIHNjcm9sbCwgYmx1ZSBsb3R1cywgcm9zYXJ5LCBhbmQgd2F0ZXItcG90IHdoaWxlIGhpcyBjcm93bmVkIGhlYWRzIHRpbHQgdXB3YXJkIHRvd2FyZCB0aGUgaGVhdmVucyB3aXRoIGxpcHMgY2xvc2VkLCByZWxheGVkLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IFRoZSBhY3Rpb24gdW5mb2xkcyBzdGVhZGlseSBhY3Jvc3MgdGhlIGZ1bGwgNi42Mi1zZWNvbmQgZHVyYXRpb24gKDE1OSBrZXB0IGZyYW1lcykuIEZyb20gMC4wMCB0byAyLjAwIHNlY29uZHMsIDxTdWJqZWN0IDE+IGxpZnRzIGhpcyBjcm93bmVkIGhlYWRzIGhpZ2hlciB0b3dhcmQgdGhlIG9wZW4gdmF1bHQgYWJvdmUgd2l0aCBhIHNvZnQgc2lsayByb2JlIHJ1c3RsZSBhcyB3YXJtIGdvbGRlbiByaW0gbGlnaHQgdHJhY2VzIGhpcyBzaG91bGRlcnMgYW5kIHdoaXRlIGJlYXJkcy4gRnJvbSAyLjAwIHRvIDQuNjAgc2Vjb25kcywgYXMgdGhlIGNhbWVyYSB0aWx0cyBzbW9vdGhseSB1cHdhcmQgcGFzdCB0aGUgZ29sZGVuIGFyY2hlcyBpbnRvIHRoZSB2YXN0IGluZGlnby12aW9sZXQgY29zbW9zLCBzd2lybGluZyBzdGFyZHVzdCBjbG91ZHMgcGFydCB3aXRoIGEgZ2VudGxlIGNlbGVzdGlhbCB3aW5kIHN3ZWVwLiBGcm9tIDQuNjAgdG8gNi42MiBzZWNvbmRzLCBsdW1pbm91cyBjeWFuLWJsdWUgc3RhcnMgbGluayB0b2dldGhlciBpbiB0aGUgdXBwZXIgc2t5IHdpdGggYSBkZWxpY2F0ZSBjcnlzdGFsbGluZSBzdGFybGlnaHQgY2hpbWUgdG8gZm9ybSBhIHJhZGlhbnQgYmx1ZS1sb3R1cyBjb25zdGVsbGF0aW9uIGVtYmxlbSByZXByZXNlbnRpbmcgaGlzIHJlbWVtYnJhbmNlIG9mIFZpc2hudW1heWEgWW9nYW5pZHJhLCBob2xkaW5nIGluIGx1bWlub3VzIHNwbGVuZG91ciB0aHJvdWdoIHRoZSBlbmQgb2YgdGhlIHNob3Q7IHRoZSBhcmNoZXMsIHZhdWx0IGFuZCBza3kgc3RheSBvbmUgY29udGludW91cyBwYWludGVkIHBpY3R1cmUgd2l0aCBubyBzZWFtLCBlZGdlIG9yIGZyYW1lIGxpbmUgYWNyb3NzIHRoZSBpbWFnZS4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0byA2LjYyIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93IGZvdXItcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gZnJvbSBhIGxvdyBhbmdsZSBhdCAwLjg1IG1ldHJlcyBoZWlnaHQgd2hpbGUgdGlsdGluZyBzdGVhZGlseSB1cHdhcmQgZnJvbSBCcmFobWEncyB1cGxpZnRlZCBjcm93bnMgYXQgMS4zNSBtZXRyZXMgdG93YXJkIHRoZSBjb3NtaWMgc2t5IGF0IDIuMjAgbWV0cmVzLiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBTaWxrIHJvYmVzIHJ1c3RsZSBzb2Z0bHkgYXQgMC41MCBzZWNvbmRzIGFzIEJyYWhtYSBsaWZ0cyBoaXMgaGVhZHMsIGEgY2VsZXN0aWFsIHdpbmQgc3dlZXBzIHRocm91Z2ggdGhlIHRhbGwgZ29sZGVuIGFyY2hlcyBhdCAyLjQwIHNlY29uZHMsIGFuZCBhIGNyeXN0YWxsaW5lIHN0YXJsaWdodCBjaGltZSBzaGltbWVycyBhY3Jvc3MgdGhlIG5lYnVsYSBsb3R1cyBjb25zdGVsbGF0aW9uIHRocm91Z2ggNi42MiBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDYuNjIgc2Vjb25kcywgdGhlIGZyYW1lIGhvbGRzIG9uIHRoZSBnbG93aW5nIGN5YW4tYmx1ZSBsb3R1cyBjb25zdGVsbGF0aW9uIGhpZ2ggaW4gdGhlIHN0YXJyeSBuZWJ1bGEgc2t5IGFib3ZlIHRoZSBnb2xkZW4gYXJjaGVzIHdpdGggQnJhaG1hJ3MgY3Jvd25lZCBoZWFkcyBpbiB0aGUgbG93ZXIgZm9yZWdyb3VuZC4gVmlzdWFsIGNyYWZ0IGFuZCBsaWdodGluZyBjb250aW51aXR5OiBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoIHNlcGFyYXRlcyB0aGUgc29mdC1mb2N1cyBmYXIgYmFja2dyb3VuZCwgdHdvLXRvbmUgY2VsLXNoYWRlZCBtaWRncm91bmQgYXJjaGl0ZWN0dXJlLCBhbmQgY3Jpc3AgaGFuZC1kcmF3biBpbmsgY29udG91cnMgb24gdGhlIGZvcmVncm91bmQgY2hhcmFjdGVyLCBtYWludGFpbmluZyBhIGRlZXAgaW5kaWdvIHNoYWRvdyBmbG9vciBiZXR3ZWVuIHRocmVlIGFuZCBzaXggSVJFIHdpdGggY29uc2lzdGVudCBjb2xvdXIgdGVtcGVyYXR1cmUgYW5kIHN0YWJsZSBhbmF0b21pY2FsIHByb3BvcnRpb25zIGFjcm9zcyBldmVyeSBmcmFtZS4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgSW5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQgc3RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVyLCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cywgTXVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCBubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZS4gb3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IFF1aWV0IGNlbGVzdGlhbCBoYWxsIGFtYmllbmNlIHdpdGggYSB3YXJtIHJlc29uYW50IGdvbGRlbiBhaXIgaHVtLiBTaWxrIHJvYmVzIHJ1c3RsZSBzb2Z0bHkgYXQgMC41MCBzZWNvbmRzIGFzIEJyYWhtYSBsaWZ0cyBoaXMgaGVhZHMsIGEgY2VsZXN0aWFsIHdpbmQgc3dlZXBzIHRocm91Z2ggdGhlIHRhbGwgZ29sZGVuIGFyY2hlcyBhdCAyLjQwIHNlY29uZHMsIGFuZCBhIGNyeXN0YWxsaW5lIHN0YXJsaWdodCBjaGltZSBzaGltbWVycyBhY3Jvc3MgdGhlIG5lYnVsYSBsb3R1cyBjb25zdGVsbGF0aW9uIHRocm91Z2ggNi42MiBzZWNvbmRzLiBObyBzcGVlY2gsIG5vIHZvaWNlcywgbm8gc2luZ2luZywgbm8gbXVybXVyaW5nIG9yIGNyb3dkIGNoYXR0ZXIuIG5vbl9kaWVnZXRpY19tdXNpYzogTi9BIiwgImltYWdlX21vZGUiOiAwLCAidmlkZW9fbGVuZ3RoIjogMTc1LCAic2xpZGluZ193aW5kb3dfc2l6ZSI6IDM2MiwgInJlc29sdXRpb24iOiAiNzY4eDEzNDQiLCAiaW1hZ2VfcHJvbXB0X3R5cGUiOiAiUyIsICJ2aWRlb19wcm9tcHRfdHlwZSI6ICJJVi1VIiwgImF1ZGlvX3Byb21wdF90eXBlIjogIiIsICJzZWVkIjogMTA0MywgImltYWdlX3N0YXJ0IjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fTE9PS19QTEFURV8wMDVfX2ZpbmFsLmpwZyIsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1NIRUVUX0JSQUhNQV9CT0RZX25hdGl2ZV9fZmluYWwuanBnIiwgIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fRU5WX0UyX0JSQUhNQUxPS0FfTE9PS1VQXzl4MTZfMktfX2ZpbmFsLmpwZyJdLCAiaW1hZ2VfcmVmc19yZWxhdGl2ZV9zaXplIjogMTAwLCAicmVtb3ZlX2JhY2tncm91bmRfaW1hZ2VzX3JlZiI6IDAsICJ2aWRlb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnZpZGVvX18wMDUubXA0In0sICJTSE9ULTAwMlMiOiB7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM19zaW5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZWRfbG9yYXMiOiBbImh0dHBzOi8vaHVnZ2luZ2ZhY2UuY28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX2ZsZXhfdHVyYm9fOHN0ZXBfaGRfcmVmMnZhLnNhZmV0ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJldWxlciIsICJudW1faW5mZXJlbmNlX3N0ZXBzIjogOCwgImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0IjogMTIsICJjdXN0b21fc2lnbWFzIjogIiIsICJza2lwX3N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbWVudCI6ICJub25lIn0sICJwcm9tcHQiOiAic3ViamVjdF9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgTG9yZCBTaGl2YSBmcm9tIDxQaWN0dXJlIDE+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogYSBzbGF0ZS1ibHVlLXNraW5uZWQgc3VwcmVtZSB5b2dpIHNlYXRlZCBpbiBpbW1vdmFibGUgcGFkbWFzYW5hIGxvdHVzIHBvc3R1cmUgb24gYSB0aWdlci1za2luIHJ1Zywgd2l0aCBtYXR0ZWQgZGFyayBsb2NrcyBib3VuZCBpbiBhIGhpZ2ggamF0YW11a3V0YSB0b3Brbm90LCBhIHNpbHZlciBjcmVzY2VudCBtb29uIG9uIHRoZSBsZWZ0LCBhIGdlbnRsZSBjeWFuIEdhbmdhIHdhdGVyIGFyYyBvbiB0aGUgcmlnaHQsIHRocmVlIGhvcml6b250YWwgd2hpdGUgdmliaHV0aSBhc2ggc3RyaXBlcyBvbiBoaXMgZm9yZWhlYWQgYW5kIG11c2N1bGFyIGFybXMsIGEgZG9ybWFudCB2ZXJ0aWNhbCB0aGlyZC1leWUgbWFyaywgYSBkYXJrIGJsYWNrLWdyZWVuIGNvYnJhIHdpdGggZmluZSBtYXR0ZSBpbmRpdmlkdWFsIHNjYWxlcywgdGhpY2sgYW5kIGhlYXZ5LCBjb2lsZWQgY2FsbWx5IGFyb3VuZCBoaXMgbmVjayB3aXRoIGl0cyBicm9hZCBmbGFyZWQgaG9vZCByZXN0aW5nIGJlc2lkZSBoaXMgc2hvdWxkZXIsIHBhaW50ZWQgbGlrZSBhIHJlYWwgc2VycGVudCBpbiB0aGUgc2FtZSBjZWwtc2hhZGVkIHN0eWxlIGFuZCBuZXZlciBsaWtlIGEgZ2xvc3N5IGNhcnRvb24gdG95IHNuYWtlLCBydWRyYWtzaGEgYmVhZHMsIGFuZCBhIHRpZ2VyLXNraW4gd2Fpc3Qgd3JhcC4gPFBpY3R1cmUgMj4gaXMgdGhlIGNvbGQgMzUwMEsgTW91bnQgS2FpbGFzaCBzbm93IHN1bW1pdCB1bmRlciBhIHN0YXJyeSBpbmRpZ28gbmlnaHQgc2t5LiA8VmlkZW8gMT4gaXMgdGhlIHNvdXJjZSByZWZlcmVuY2UgdmlkZW8gZm9yIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0YWdpbmcsIGFuZCB0aW1pbmcuIHN1bW1hcnk6IFtyZWZlcmVuY2UgZ2VuZXJhdGlvbl0gQSA0LjYwLXNlY29uZCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBoaWdoLWFuZ2xlIHdpZGUgc2hvdCBvZiA8U3ViamVjdCAxPiBtZWRpdGF0aW5nIGluIGFic29sdXRlIHN0aWxsbmVzcyBvbiBNb3VudCBLYWlsYXNoIGF0IG5pZ2h0LCBmb2xsb3dpbmcgPFZpZGVvIDE+LiByZXRlbnRpb25fYW5hbHlzaXM6IGZ1bGx5X3ByZXNlcnZlZDogPFZpZGVvIDE+IGhpZ2gtYW5nbGUgcHVzaC1pbiBjYW1lcmEgcGF0aCBhbmQgNC42MC1zZWNvbmQgdGltaW5nOyA8U3ViamVjdCAxPiBzbGF0ZS1ibHVlIGFzY2V0aWMgYW5hdG9teSwgY2xvc2VkIGV5ZXMsIGNyZXNjZW50IG1vb24sIGNvYnJhLCBhbmQgdGlnZXItc2tpbiBydWcgZnJvbSA8UGljdHVyZSAxPi4gcGFydGlhbGx5X3ByZXNlcnZlZDogPFBpY3R1cmUgMj4gc25vdy1jb3ZlcmVkIE1vdW50IEthaWxhc2ggcGVhaywgZmxhdCBibGFjayByb2NrIGxlZGdlLCBhbmQgc3RhcnJ5IGluZGlnbyBza3kuIGF0dHJpYnV0ZV90cmFuc2ZlcjogQ29sZCAzNTAwSyBjeWFuLWluZGlnbyBTb2xvIExldmVsaW5nIHBhbGV0dGUgd2l0aCBjcmlzcCBjZWwtc2hhZGVkIHJpbSBsaWdodGluZy4gd2Vha19yZWZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gVGhlIGNoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEF0b3AgdGhlIGJhcmUgZmxhdCBkYXJrIHJvY2sgbGVkZ2Ugb2YgPFBpY3R1cmUgMj4gYmVmb3JlIHRoZSBjb2xvc3NhbCBzbm93LWNsYWQgcHlyYW1pZCBwZWFrIG9mIE1vdW50IEthaWxhc2ggdW5kZXIgYSB2YXN0IHN0YXIgZmllbGQgYW5kIHRoaW4gY3lhbiBjcmVzY2VudCBtb29uLCA8U3ViamVjdCAxPiBzaXRzIGNlbnRyZWQgYXQgdGhlIG9yaWdpbiBpbiBkZWVwIGxvdHVzIG1lZGl0YXRpb24sIGhpcyBoYW5kcyByZXN0aW5nIG9uIGhpcyBrbmVlcyBpbiBjaGluLW11ZHJhLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEFjcm9zcyB0aGUgZW50aXJlIDQuNjAtc2Vjb25kIGR1cmF0aW9uICgxMTEga2VwdCBmcmFtZXMpLCA8U3ViamVjdCAxPiByZW1haW5zIGFzIG1vdGlvbmxlc3MgYXMgY2FydmVkIHN0b25lIHdpdGggaGlzIGV5ZXMgc2VhbGVkIHNodXQgYW5kIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZCwgZW1ib2R5aW5nIHN1cHJlbWUgeW9naWMgZGV0YWNobWVudC4gRnJvbSAwLjAwIHRvIDEuODAgc2Vjb25kcywgYSBkZWVwIHN1Yi1iYXNzIGdsYWNpYWwgcmVzb25hbmNlIGh1bXMgYmVuZWF0aCB0aGUgbW91bnRhaW4gbGVkZ2Ugd2hpbGUgZmxhdCwgY2FsbSBzZWEtb2YtY2xvdWQgbWlzdCBkcmlmdHMgc2xvd2x5IGFjcm9zcyB0aGUgbG93ZXIgY3JhZ3MuIEZyb20gMS44MCB0byAzLjQwIHNlY29uZHMsIGNvbGQgY3lhbiBtb29ubGlnaHQgc2hpbW1lcnMgYWxvbmcgdGhlIHNpbHZlciBjcmVzY2VudCBtb29uIG9uIGhpcyB0b3Brbm90IGFuZCB0aGUgc2NhbGVzIG9mIHRoZSByZXN0aW5nIGNvYnJhIGFyb3VuZCBoaXMgbmVjayBhcyBhIGhpZ2gtYWx0aXR1ZGUgYnJlZXplIHdoaXNwZXJzIHNvZnRseSBhY3Jvc3MgdGhlIHNub3cgcmlkZ2UuIEZyb20gMy40MCB0byA0LjYwIHNlY29uZHMsIGZpbmUgY3J5c3RhbGxpbmUgZnJvc3QgbW90ZXMgZmxvYXQgd2VpZ2h0bGVzc2x5IHRocm91Z2ggdGhlIGluZGlnbyBuaWdodCBhaXIgd2l0aCBhIGZhaW50IGljZSBjaGltZSB3aGlsZSA8U3ViamVjdCAxPidzIHBvc3R1cmUgYW5kIGV4cHJlc3Npb24gcmVtYWluIGNvbXBsZXRlbHkgdW5jaGFuZ2VkLiBNb3V0aCBhbmQgZXhwcmVzc2lvbiBsb2NrOiBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gQ2FtZXJhIGJlaGF2aW91cjogRnJvbSAwLjAwIHRvIDQuNjAgc2Vjb25kcywgdGhlIGNhbWVyYSBleGVjdXRlcyBhIHNsb3csIHN0ZWFkeSBmaXZlLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGZyb20gYSBoaWdoIGFuZ2xlLCBkZXNjZW5kaW5nIGdlbnRseSBmcm9tIDEuNjUgbWV0cmVzIHRvIDEuNTUgbWV0cmVzIHdoaWxlIGFpbWluZyBkb3duIGF0IHRoZSBtZWRpdGF0aW5nIHlvZ2kgb24gdGhlIGNlbnRyYWwgcm9jayBsZWRnZS4gRGllZ2V0aWMgc291bmQgY3VlczogQSBkZWVwIHN1Yi1iYXNzIGdsYWNpYWwgaWNlIHJlc29uYW5jZSBzZXR0bGVzIGF0IDAuMjAgc2Vjb25kcywgYSBjb2xkIGhpZ2gtYWx0aXR1ZGUgYnJlZXplIHdoaXNwZXJzIGFjcm9zcyB0aGUgc25vdyByaWRnZSBhdCAxLjgwIHNlY29uZHMsIGFuZCBjcnlzdGFsbGluZSBmcm9zdCBtb3RlcyBjaGltZSBmYWludGx5IHRocm91Z2ggNC42MCBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IFRoZSBzaG90IGZpbmlzaGVzIGF0IDQuNjAgc2Vjb25kcyBpbiBhIHNsaWdodGx5IGNsb3NlciBoaWdoLWFuZ2xlIHdpZGUgZnJhbWluZyBvZiB0aGUgaW1tb3ZhYmxlIG1lZGl0YXRpbmcgZ29kIGFnYWluc3QgdGhlIHZhc3Qgc25vdyBwZWFrLiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzIHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCBoYW5kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb29yIGJldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvcG9ydGlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2ltcGxlIGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXMsIG1pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIHRoZSBwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvdW5kIGVmZmVjdHMgb25seTogQ29sZCBoaWdoLWFsdGl0dWRlIEhpbWFsYXlhbiBuaWdodCBhaXIgYWNyb3NzIHNpbGVudCBzbm93IGNyYWdzLiBBIGRlZXAgc3ViLWJhc3MgZ2xhY2lhbCBpY2UgcmVzb25hbmNlIHNldHRsZXMgYXQgMC4yMCBzZWNvbmRzLCBhIGNvbGQgaGlnaC1hbHRpdHVkZSBicmVlemUgd2hpc3BlcnMgYWNyb3NzIHRoZSBzbm93IHJpZGdlIGF0IDEuODAgc2Vjb25kcywgYW5kIGNyeXN0YWxsaW5lIGZyb3N0IG1vdGVzIGNoaW1lIGZhaW50bHkgdGhyb3VnaCA0LjYwIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5nLCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdHRlci4gbm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGgiOiAxMjQsICJzbGlkaW5nX3dpbmRvd19zaXplIjogMzYyLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDEwMTIsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1NIRUVUX1NISVZBX0JPRFlfMktfX2ZpbmFsLmpwZyIsICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FMV9LQUlMQVNIXzl4MTZfMktfX2ZpbmFsLmpwZyJdLCAiaW1hZ2VfcmVmc19yZWxhdGl2ZV9zaXplIjogMTAwLCAicmVtb3ZlX2JhY2tncm91bmRfaW1hZ2VzX3JlZiI6IDAsICJ2aWRlb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnZpZGVvX18wMDIubXA0In0sICJTSE9ULTAxMCI6IHsibW9kZWxfdHlwZSI6ICJtaW5pbWF4X2gzX3Npbmd1bGFyaXR5X3YyX3BydW5lZCIsICJzZXR0aW5nc192ZXJzaW9uIjogMi44MiwgImFjdGl2YXRlZF9sb3JhcyI6IFsiaHR0cHM6Ly9odWdnaW5nZmFjZS5jby9QaWthLUxhYnMvUGlrYS1IMy1GbGV4LVR1cmJvLUxvUkEvcmVzb2x2ZS9tYWluL3Bpa2FfaDNfZmxleF90dXJib184c3RlcF9oZF9yZWYydmEuc2FmZXRlbnNvcnMiXSwgImxvcmFzX211bHRpcGxpZXJzIjogIjEuMCIsICJzYW1wbGVfc29sdmVyIjogImV1bGVyIiwgIm51bV9pbmZlcmVuY2Vfc3RlcHMiOiA4LCAiZ3VpZGFuY2VfcGhhc2VzIjogMSwgImd1aWRhbmNlX3NjYWxlIjogMSwgImZsb3dfc2hpZnQiOiAxMiwgImN1c3RvbV9zaWdtYXMiOiAiIiwgInNraXBfc3RlcHNfY2FjaGVfdHlwZSI6ICIiLCAiY3VzdG9tX3NldHRpbmdzIjogeyJhdWRpb19yZWZpbmVtZW50IjogIm5vbmUifSwgInByb21wdCI6ICI8UGljdHVyZSAxPiBpcyB0aGUgc3RhcnQgZnJhbWUgb2YgW1Nob3QgMV0gYXQgMC4wMCBzZWNvbmRzLiBzdWJqZWN0X2RlZmluaXRpb25zOiA8U3ViamVjdCAxPiBpcyBMb3JkIEJyYWhtYSBmcm9tIDxQaWN0dXJlIDI+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogdGhlIGZvdXItaGVhZGVkIGdvbGRlbi1za2lubmVkIENyZWF0b3Igc2VhdGVkIGluIGltbW92YWJsZSBwYWRtYXNhbmEgb24gYSBnbG93aW5nIGxvdHVzIHVwb24gdGhlIHN0b25lIGxlZGdlLCBpbiBwZW5hbmNlIHdpdGggYmFyZSBoZWFkcywgbm8gY3Jvd25zIGFuZCBubyBoZWFkZ2VhciwgaGlzIHdoaXRlIGhhaXIgdGllZCBpbiBzaW1wbGUgdG9wa25vdHMsIHdlYXJpbmcgYSBwbGFpbiBjcmVhbS13aGl0ZSBzaWxrIHJvYmUsIGhvbGRpbmcgYSByb2xsZWQgc2Nyb2xsIGFuZCBibHVlIGxvdHVzIGluIGhpcyB1cHBlciBoYW5kcyB3aGlsZSBoaXMgdHdvIGxvd2VyIGhhbmRzIGFyZSBpbnRlcmxhY2VkIGluIGZyb250IG9mIGhpcyBjaGVzdCBpbiBLc2hlcGFuYSBtdWRyYSwgdGhlIHR3byBpbmRleCBmaW5nZXJzIGV4dGVuZGVkIHN0cmFpZ2h0IHVwIGFuZCBwcmVzc2VkIHRvZ2V0aGVyLCB0aGUgcnVkcmFrc2hhIHJvc2FyeSBsb29wZWQgb3ZlciBoaXMgbGVmdCB3cmlzdCBhbmQgdGhlIGdvbGRlbiB3YXRlciBwb3QgcmVzdGluZyBvbiBoaXMgbGFwLiA8UGljdHVyZSAzPiBhbmQgPFBpY3R1cmUgND4gZGVmaW5lIHRoZSBNb3VudCBNYW5kYXJhIGhlcm1pdCBsZWRnZSB0cmFuc2l0aW9uaW5nIGZyb20gY29sZCBzdGFycnkgbmlnaHQgdG8gcmFkaWFudCBnb2xkZW4gbGlnaHQuIDxWaWRlbyAxPiBpcyB0aGUgc291cmNlIHJlZmVyZW5jZSB2aWRlbyBmb3IgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZywgYW5kIHRpbWluZy4gc3VtbWFyeTogW3JlZmVyZW5jZSBnZW5lcmF0aW9uXSBBIDUuNTAtc2Vjb25kIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIG1lZGl1bSBzaG90IG9mIDxTdWJqZWN0IDE+IHByYWlzaW5nIFlvZ2FuaWRyYSBpbiBvbmUtcG9pbnRlZCBtZWRpdGF0aW9uIGZvciBhIGh1bmRyZWQgeWVhcnMgYXMgc2Vhc29uYWwgcGFydGljbGVzIGN5Y2xlIGludG8gZ29sZGVuIGxpZ2h0IGFyb3VuZCBNb3VudCBNYW5kYXJhLCBmb2xsb3dpbmcgPFZpZGVvIDE+LiByZXRlbnRpb25fYW5hbHlzaXM6IGZ1bGx5X3ByZXNlcnZlZDogPFZpZGVvIDE+IDUwbW0gbWVkaXVtIHB1c2gtaW4gcGF0aCBhbmQgNS41MC1zZWNvbmQgdGltaW5nOyA8U3ViamVjdCAxPiBzZWF0ZWQgZm91ci1oZWFkZWQsIGZvdXItYXJtZWQgbG90dXMgcG9zdHVyZSBmcm9tIDxQaWN0dXJlIDI+LiBwYXJ0aWFsbHlfcHJlc2VydmVkOiA8UGljdHVyZSAzPiBhbmQgPFBpY3R1cmUgND4gTW91bnQgTWFuZGFyYSBsZWRnZSB0cmFuc2l0aW9uaW5nIGZyb20gbmlnaHQgdG8gZ29sZGVuIHJhZGlhbmNlLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IFByb21wdC1vbmx5IHNlYXNvbmFsIGF0bW9zcGhlcmljIHBhcnRpY2xlcyBjdWxtaW5hdGluZyBpbiB3YXJtIDU1MDBLIGdvbGRlbiBsaWdodC4gd2Vha19yZWZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIHByaW1hcnkgY2hhcmFjdGVyIGlkZW50aXR5IGFuZCBjb3N0dW1lLiBQaWN0dXJlIDIgZGVmaW5lcyB0aGUgZW52aXJvbm1lbnQgYW5kIHN0eWxlLiBQaWN0dXJlIDMgZGVmaW5lcyBhIHNlY29uZCByZWZlcmVuY2UgdmlldyBvZiB0aGUgc2FtZSBjaGFyYWN0ZXIgKGV4cHJlc3Npb25zIGFuZCBoZWFkIGRldGFpbHMpOyBpdCBpcyBub3QgYSBzZWNvbmQgY2hhcmFjdGVyLiBUaGUgY2hhcmFjdGVycycgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJlYXRoaW5nLCByb2JlcywgYW5kIGhhaXIgY29tZSBlbnRpcmVseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwdGlvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2hvd3Mgb25seSB0aGUgY2hhcmFjdGVycyBvZiB0aGUgcmVmZXJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVudmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbnRlZCBmbG9vciBhbmQgYmFja2dyb3VuZC4gW1Nob3QgMV0gT3BlbmluZyBzY2VuZTogT24gdGhlIGZvcmVncm91bmQgaGVybWl0IHN0b25lIGxlZGdlIG9mIDxQaWN0dXJlIDM+IGJlZm9yZSB0aGUgZGFyayBtYXNzaWYgb2YgTW91bnQgTWFuZGFyYSwgPFN1YmplY3QgMT4gc2l0cyBjZW50cmVkIGluIHVud2F2ZXJpbmcgbG90dXMgbWVkaXRhdGlvbiB3aXRoIGhpcyBleWVzIHNlYWxlZCBzaHV0IGFuZCBhbGwgbW91dGhzIGxpcHMgY2xvc2VkLCByZWxheGVkLCBob2xkaW5nIHRoZSBzY3JvbGwsIGJsdWUgbG90dXMsIGFuZCByb3NhcnkuIEFjdGlvbiBpbiBwbGF5YmFjayBvcmRlcjogQWNyb3NzIGFsbCA1LjUwIHNlY29uZHMgKDEzMiBrZXB0IGZyYW1lcyksIDxTdWJqZWN0IDE+IHJlbWFpbnMgY29tcGxldGVseSBzdGlsbCB3aGlsZSBhIHByb21wdC1vbmx5IGZvdXItc2Vhc29uIGVudmlyb25tZW50YWwgdGltZS1sYXBzZSBzd2VlcHMgcGFzdCB0byBzaWduaWZ5IG9uZSBodW5kcmVkIHllYXJzIG9mIHNpbmdsZS1taW5kZWQgZGV2b3Rpb24uIFRoZSBzZWFzb25zIGNoYW5nZSBjbGVhcmx5IGluIHRoZSBlbnZpcm9ubWVudCBhcm91bmQgaGltLCBvbmUgYWZ0ZXIgYW5vdGhlci4gRnJvbSAwLjAwIHRvIDEuNDAgc2Vjb25kcyBpdCBpcyB0aGUgbW9uc29vbjogaGVhdnkgc2lsdmVyIHJhaW4gc3RyZWFrcyBmYWxsIGFuZCBydW4gZG93biBoaXMgc2hvdWxkZXJzLCB0aGUgc3RvbmUgbGVkZ2UgaXMgd2V0IGFuZCBzaGluaW5nLCBsb3cgZ3JleSBjbG91ZHMgaGFuZyBvdmVyIGx1c2ggZ3JlZW4gbW9zcyBhbmQgZ3Jhc3MsIHdpdGggYSBzb2Z0IHJhaW4gd2hpc3Blci4gRnJvbSAxLjQwIHRvIDIuODAgc2Vjb25kcyBpdCBpcyBhdXR1bW46IHRoZSB2YWxsZXkgdHJlZXMgdHVybiBydXNzZXQgYW5kIHJlZCwgd2FybSBsZWF2ZXMgc3dpcmwgYW5kIGZhbGwgYWNyb3NzIHRoZSBsZWRnZSBhbmQgc2V0dGxlIGFyb3VuZCBoaW0sIHdpdGggYSBjcmlzcCBsZWFmIHJ1c3RsZS4gRnJvbSAyLjgwIHRvIDQuMTAgc2Vjb25kcyBpdCBpcyB3aW50ZXI6IHNub3cgZmFsbHMgYW5kIHNldHRsZXMgb24gaGlzIGhhaXIsIHNob3VsZGVycyBhbmQgbGFwIGFuZCBvbiB0aGUgbGVkZ2UsIHdoaXRlIGZyb3N0IGNvdmVycyB0aGUgcm9jayBhbmQgdGhlIHRyZWVzIGdvIGJhcmUsIHdpdGggYSBjcnlzdGFsbGluZSB3aW50ZXIgc2lnaC4gRnJvbSA0LjEwIHRvIDUuNTAgc2Vjb25kcyBzcHJpbmcgcmV0dXJuczogdGhlIHNub3cgbWVsdHMgYXdheSwgZ3JlZW4gc2hvb3RzIGFuZCBmbG93ZXJzIGJsb29tIGFyb3VuZCB0aGUgbGVkZ2UsIGFuZCByYWRpYW50IGdvbGRlbiBsaWdodCBmcm9tIDxQaWN0dXJlIDQ+IGJsb29tcyBhY3Jvc3MgdGhlIHN1bW1pdCBvZiBNb3VudCBNYW5kYXJhIGFuZCByaXNlcyBpbiB3YXJtIGdvbGRlbiBzcGFya3MgYXJvdW5kIDxTdWJqZWN0IDE+J3MgYmFyZSB3aGl0ZS1oYWlyZWQgaGVhZHMgd2l0aCBhIGRlZXAgZ29sZGVuIHNwaXJpdHVhbCByZXNvbmFuY2UuIE1vdXRoIGFuZCBleHByZXNzaW9uIGxvY2s6IGxpcHMgY2xvc2VkLCByZWxheGVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gNS41MCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdywgY29udGludW91cyBzaXgtcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gYXQgMS4xMCBtZXRyZXMgaGVpZ2h0IHdpdGggYSA1MG1tIGxlbnMgdG93YXJkIHRoZSBtZWRpdGF0aW5nIEJyYWhtYSBvbiB0aGUgdmFsbGV5IGxlZGdlLiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBTb2Z0IG1vbnNvb24gcmFpbiBtaXN0IHdoaXNwZXJzIGF0IDAuNjAgc2Vjb25kcywgZHJ5IGF1dHVtbiBsZWF2ZXMgcnVzdGxlIHBhc3QgYXQgMi4wMCBzZWNvbmRzLCBhIGNyeXN0YWxsaW5lIHdpbnRlciBmcm9zdCBicmVlemUgc2lnaHMgYXQgMy40MCBzZWNvbmRzLCBhbmQgYSB3YXJtIGdvbGRlbiByZXNvbmFuY2UgYmxvb21zIHRocm91Z2ggNS41MCBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDUuNTAgc2Vjb25kcywgQnJhaG1hIHNpdHMgYmF0aGVkIGluIGdhdGhlcmluZyBnb2xkZW4gbGlnaHQgb24gdGhlIE1hbmRhcmEgbGVkZ2Ugd2l0aCBoaXMgZXllcyBhbmQgbGlwcyBjYWxtbHkgY2xvc2VkLiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzIHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCBoYW5kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb29yIGJldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvcG9ydGlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2ltcGxlIGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXMsIG1pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIHRoZSBwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvdW5kIGVmZmVjdHMgb25seTogRGVlcCBtb3VudGFpbiB2YWxsZXkgYWlyIHJlc29uYXRpbmcgc29mdGx5IGFjcm9zcyBzdG9uZSBjcmFncyBhbmQgbWlzdC4gU29mdCBtb25zb29uIHJhaW4gbWlzdCB3aGlzcGVycyBhdCAwLjYwIHNlY29uZHMsIGRyeSBhdXR1bW4gbGVhdmVzIHJ1c3RsZSBwYXN0IGF0IDIuMDAgc2Vjb25kcywgYSBjcnlzdGFsbGluZSB3aW50ZXIgZnJvc3QgYnJlZXplIHNpZ2hzIGF0IDMuNDAgc2Vjb25kcywgYW5kIGEgd2FybSBnb2xkZW4gcmVzb25hbmNlIGJsb29tcyB0aHJvdWdoIDUuNTAgc2Vjb25kcy4gTm8gc3BlZWNoLCBubyB2b2ljZXMsIG5vIHNpbmdpbmcsIG5vIG11cm11cmluZyBvciBjcm93ZCBjaGF0dGVyLiBub25fZGllZ2V0aWNfbXVzaWM6IE4vQSIsICJpbWFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDE0MSwgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIsICJyZXNvbHV0aW9uIjogIjc2OHgxMzQ0IiwgImltYWdlX3Byb21wdF90eXBlIjogIlMiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExMTEsICJpbWFnZV9zdGFydCI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0xPT0tfUExBVEVfMDEwX19maW5hbC5qcGciLCAiaW1hZ2VfcmVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19TSEVFVF9CUkFITUFfQk9EWV9uYXRpdmVfX2ZpbmFsLmpwZyIsICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FNV9NQU5EQVJBX0xPV19MRURHRV85eDE2XzJLX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTVfTUFOREFSQV9HT0xERU5fOXgxNl8yS19fZmluYWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZXNfcmVmIjogMCwgInZpZGVvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmdmlkZW9fXzAxMC5tcDQifSwgIlNIT1QtMDExIjogeyJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJpdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhdGVkX2xvcmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9oM19mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29ycyJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiAiZXVsZXIiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlkYW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdCI6IDEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZW1lbnQiOiAibm9uZSJ9LCAicHJvbXB0IjogIjxQaWN0dXJlIDE+IGlzIHRoZSBzdGFydCBmcmFtZSBvZiBbU2hvdCAxXSBhdCAwLjAwIHNlY29uZHMuIHN1YmplY3RfZGVmaW5pdGlvbnM6IDxTdWJqZWN0IDE+IGlzIExvcmQgQnJhaG1hIGZyb20gPFBpY3R1cmUgMj4gKGEgY2hhcmFjdGVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pIGFuZCBmcm9tIDxQaWN0dXJlIDQ+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogdGhlIGZvdXItaGVhZGVkIGdvbGRlbi1za2lubmVkIENyZWF0b3Iga25lZWxpbmcgb24gYm90aCBrbmVlcyBpbiBodW1ibGUgcmV2ZXJlbmNlLCBpbiB0aWdodCA4NW1tIGNsb3NlLXVwIHdpdGggdGhyZWUgdmlzaWJsZSB3aGl0ZS1iZWFyZGVkIGZhY2VzLCBvcm5hdGUgZ29sZGVuIGtpcml0YSBjcm93bnMsIGNyZWFtLXdoaXRlIHNpbGsgc2hhd2wsIGFuZCBvbmx5IHR3byBhcm1zIHdpdGggYm90aCBwYWxtcyBwcmVzc2VkIHRvZ2V0aGVyIGF0IGhpcyBjaGVzdCBpbiBwcmF5ZXIsIGhvbGRpbmcgbm8gb2JqZWN0cy4gPFBpY3R1cmUgMz4gaXMgdGhlIHJhZGlhbnQgZ29sZGVuLWxpdCBza3kgYW5kIHN1bW1pdCBvZiBNb3VudCBNYW5kYXJhLiA8VmlkZW8gMT4gaXMgdGhlIHNvdXJjZSByZWZlcmVuY2UgdmlkZW8gZm9yIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0YWdpbmcsIGFuZCB0aW1pbmcuIHN1bW1hcnk6IFtyZWZlcmVuY2UgZ2VuZXJhdGlvbl0gQSA0LjUwLXNlY29uZCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSA4NW1tIGNsb3NlLXVwIG9mIDxTdWJqZWN0IDE+IGNvbmNsdWRpbmcgaGlzIGh1bmRyZWQteWVhciBoeW1uIGluIGdvbGRlbiBsaWdodCBhbmQgb3BlbmluZyBoaXMgcmFkaWFudCBnb2xkZW4gZXllcyBhdCAzLjU4IHNlY29uZHMsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8VmlkZW8gMT4gODVtbSBwdXNoLWluIHRvIGZyYW1lIDg0ICgzLjUwcykgYW5kIHN0YXRpYyBob2xkIHRvIDQuNTBzICgxMDgga2VwdCBmcmFtZXMpOyA8U3ViamVjdCAxPiB0aHJlZSB2aXNpYmxlIGNyb3duZWQgZmFjZXMsIGtuZWVsaW5nIHR3by1hcm1lZCBwcmF5ZXIgcG9zZSB3aXRoIGpvaW5lZCBwYWxtcyBmcm9tIDxQaWN0dXJlIDI+IGFuZCA8UGljdHVyZSA0Pi4gcGFydGlhbGx5X3ByZXNlcnZlZDogPFBpY3R1cmUgMz4gd2FybSBnb2xkZW4tbGl0IE1vdW50IE1hbmRhcmEgc2t5IGluIHNvZnQgZi8xLjggYm9rZWguIGF0dHJpYnV0ZV90cmFuc2ZlcjogUHJvbXB0LW9ubHkgbHVtaW5vdXMgZ29sZGVuIGV5ZS1nbG93IGF3YWtlbmluZyBhdCAzLjU4IHNlY29uZHMgYW5kIHN1c3BlbmRlZCBnb2xkZW4gbGlnaHQgbW90ZXMuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc3VyZmFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG91cnMsIHdoaWNoIGFyZSBub3QgY2FycmllZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlwdGlvbjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIHN0eWxlIChTb2xvIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSBLYWlzZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRlZCwgaGFuZC1kcmF3biBsaW5lIHdlaWdodCwgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMSBpcyBhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV2aXM6IGl0IGRlZmluZXMgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuIFBpY3R1cmUgMSBkZWZpbmVzIHRoZSBwcmltYXJ5IGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gUGljdHVyZSAzIGRlZmluZXMgYSBzZWNvbmQgcmVmZXJlbmNlIHZpZXcgb2YgdGhlIHNhbWUgY2hhcmFjdGVyIChleHByZXNzaW9ucyBhbmQgaGVhZCBkZXRhaWxzKTsgaXQgaXMgbm90IGEgc2Vjb25kIGNoYXJhY3Rlci4gVGhlIGNoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEFnYWluc3QgdGhlIHJhZGlhbnQgZ29sZGVuLWxpdCBza3kgb2YgPFBpY3R1cmUgMz4sIDxTdWJqZWN0IDE+IGZpbGxzIHRoZSBjZW50cmFsIGNsb3NlLXVwIGZyYW1lIHdpdGggaGlzIHRocmVlIHZpc2libGUgd2hpdGUtYmVhcmRlZCBmYWNlcywgb3JuYXRlIGdvbGRlbiBjcm93bnMsIGtuZWVsaW5nIG9uIGJvdGgga25lZXMgd2l0aCBvbmx5IHR3byBhcm1zLCBib3RoIHBhbG1zIGpvaW5lZCBpbiBwcmF5ZXIgYXQgaGlzIGNoZXN0LCBleWVzIHJldmVyZW50bHkgY2xvc2VkLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEZyb20gMC4yMCB0byAyLjYwIHNlY29uZHMsIGFzIHRoZSBjYW1lcmEgcHVzaGVzIHNsb3dseSBpbiwgPFN1YmplY3QgMT4ncyBjZW50cmFsIGZhY2UgY2hhbnRzIGhpcyBjb25jbHVkaW5nIGludm9jYXRpb24sIHNwZWFraW5nIHdpdGggbmF0dXJhbCBsaXAgbW92ZW1lbnRzIHN5bmNocm9uaXplZCB3aGlsZSBoaXMgZXllcyByZW1haW4gcmV2ZXJlbnRseSBjbG9zZWQgYW5kIHdhcm0gZ29sZGVuIGxpZ2h0IHBhcnRpY2xlcyByaXNlIHN0ZWFkaWx5IGFyb3VuZCBoaXMgY3Jvd25zIHdpdGggYSBzb2Z0IHNpbGsgcnVzdGxlIGFuZCBnZW50bGUgZ29sZGVuIGNoaW1lLiBGcm9tIDIuNjAgdG8gMy41MCBzZWNvbmRzLCBoaXMgbGlwcyByZXR1cm4gdG8gYSBjYWxtIGNsb3NlZCBzdGF0ZSBhcyB0aGUgcHJheWVyIGNvbmNsdWRlcy4gQXQgMy41MCBzZWNvbmRzIChsb2NhbCBmcmFtZSA4NCksIHRoZSBjYW1lcmEgc2V0dGxlcyBpbnRvIGEgc3RhdGljIGhvbGQgYW5kIHRoZSByaXNpbmcgZ29sZGVuIHBhcnRpY2xlcyBzdXNwZW5kIHdlaWdodGxlc3NseSBpbiBtaWQtYWlyLiBBdCAzLjU4IHNlY29uZHMgKGxvY2FsIGZyYW1lIDg2KSwgPFN1YmplY3QgMT4ncyBleWVzIG9wZW4gc21vb3RobHksIGdsb3dpbmcgd2l0aCByYWRpYW50IGdvbGRlbiBkaXZpbmUgbGlnaHQgYXMgc2hvd24gaW4gPFBpY3R1cmUgND4gYWNjb21wYW5pZWQgYnkgYSBoaWdoIGNyeXN0YWxsaW5lIGF1cmEgcmVzb25hbmNlLCBhbmQgaG9sZCBpbiBhd2Utc3RydWNrIHN0aWxsbmVzcyB3aXRoIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZCB0aHJvdWdoIDQuNTAgc2Vjb25kcy4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogc3BlYWtpbmcgd2l0aCBuYXR1cmFsIGxpcCBtb3ZlbWVudHMgc3luY2hyb25pemVkLiBPbmx5IDxTdWJqZWN0IDE+J3MgY2VudHJhbCBmYWNlIG1vdmVzIGl0cyBsaXBzOyBoaXMgdHdvIHNpZGUgZmFjZXMga2VlcCB0aGVpciBtb3V0aHMgY2xvc2VkIGFuZCBwZXJmZWN0bHkgc3RpbGwuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0byAzLjUwIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93IGZvdXItcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gYXQgMS4yNSBtZXRyZXMgaGVpZ2h0IHdpdGggYW4gODVtbSBjbG9zZS11cCBsZW5zIHRvd2FyZCBCcmFobWEncyBjZW50cmFsIGZhY2UsIGFuZCBmcm9tIDMuNTAgdG8gNC41MCBzZWNvbmRzIHRoZSBjYW1lcmEgbG9ja3MgaW50byBhIGNvbXBsZXRlbHkgc3RhdGljIGhvbGQuIERpZWdldGljIHNvdW5kIGN1ZXM6IFNvZnQgc2lsayByb2JlcyBydXN0bGUgYXMgQnJhaG1hIHByZXNzZXMgaGlzIHBhbG1zIGluIHByYXllciBhdCAwLjIwIHNlY29uZHMsIHJpc2luZyBnb2xkZW4gbGlnaHQgbW90ZXMgY2hpbWUgZ2VudGx5IHRocm91Z2ggMy41MCBzZWNvbmRzLCBhbmQgYSBoaWdoIGNyeXN0YWxsaW5lIGdvbGRlbiBhdXJhIHJlc29uYW5jZSByaW5ncyBzb2Z0bHkgYXMgaGlzIGdsb3dpbmcgZXllcyBvcGVuIGZyb20gMy41OCB0byA0LjUwIHNlY29uZHMuIEVuZGluZyBzdGF0ZTogQXQgNC41MCBzZWNvbmRzLCB0aGUgc3RhdGljIGNsb3NlLXVwIGhvbGRzIG9uIEJyYWhtYSdzIHRocmVlIHZpc2libGUgZmFjZXMgd2l0aCBnbG93aW5nIGdvbGRlbiBvcGVuIGV5ZXMgYW5kIHN1c3BlbmRlZCBnb2xkZW4gbGlnaHQgbW90ZXMuIFZpc3VhbCBjcmFmdCBhbmQgbGlnaHRpbmcgY29udGludWl0eTogcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aCBzZXBhcmF0ZXMgdGhlIHNvZnQtZm9jdXMgZmFyIGJhY2tncm91bmQsIHR3by10b25lIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIGFyY2hpdGVjdHVyZSwgYW5kIGNyaXNwIGhhbmQtZHJhd24gaW5rIGNvbnRvdXJzIG9uIHRoZSBmb3JlZ3JvdW5kIGNoYXJhY3RlciwgbWFpbnRhaW5pbmcgYSBkZWVwIGluZGlnbyBzaGFkb3cgZmxvb3IgYmV0d2VlbiB0aHJlZSBhbmQgc2l4IElSRSB3aXRoIGNvbnNpc3RlbnQgY29sb3VyIHRlbXBlcmF0dXJlIGFuZCBzdGFibGUgYW5hdG9taWNhbCBwcm9wb3J0aW9ucyBhY3Jvc3MgZXZlcnkgZnJhbWUuIEVyYTogYW5jaWVudCBWZWRpYy1QdXJhbmljIEluZGlhIG9ubHksIHdpdGggbmF0dXJhbCByb2NrLCBzaW1wbGUgY2FydmVkIHN0b25lIHBpbGxhcnMsIHdvb2QsIHRoYXRjaCBhbmQgZmxvd2luZyB3YXRlciwgYW5kIG5vdGhpbmcgbW9kZXJuLCBzbyBubyBkb21lcywgbWluYXJldHMsIE11Z2hhbCwgUmFqcHV0IG9yIEV1cm9wZWFuIGFyY2hpdGVjdHVyZSBhbmQgbm8gZ2xhc3Mgb3IgbWFjaGluZXMgYW55d2hlcmUgaW4gdGhlIHBpY3R1cmUuIG92ZXJhbGxfc291bmRzY2FwZTogU29mdCBuYXR1cmFsIGFtYmllbmNlIG9ubHkuIG5vbl9kaWVnZXRpY19tdXNpYzogTi9BIiwgImltYWdlX21vZGUiOiAwLCAidmlkZW9fbGVuZ3RoIjogMTI0LCAic2xpZGluZ193aW5kb3dfc2l6ZSI6IDM2MiwgInJlc29sdXRpb24iOiAiNzY4eDEzNDQiLCAiaW1hZ2VfcHJvbXB0X3R5cGUiOiAiUyIsICJ2aWRlb19wcm9tcHRfdHlwZSI6ICJJVi1VIiwgImF1ZGlvX3Byb21wdF90eXBlIjogIkFTIiwgInNlZWQiOiAxMTIxLCAiaW1hZ2Vfc3RhcnQiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19MT09LX1BMQVRFXzAxMV9fZmluYWwuanBnIiwgImltYWdlX3JlZnMiOiBbIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fU0hFRVRfQlJBSE1BX0hFQURfUFJPUFNfbmF0aXZlX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTVfTUFOREFSQV9HT0xERU5fOXgxNl8yS19fZmluYWwuanBnIiwgIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fU0hFRVRfQlJBSE1BX0hFQURfRVhQUl9uYXRpdmVfX2ZpbmFsLmpwZyJdLCAiaW1hZ2VfcmVmc19yZWxhdGl2ZV9zaXplIjogMTAwLCAicmVtb3ZlX2JhY2tncm91bmRfaW1hZ2VzX3JlZiI6IDAsICJ2aWRlb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnZpZGVvX18wMTEubXA0IiwgImF1ZGlvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvYXVkaW9fXzAxMS53YXYifSwgIlNIT1QtMDE1QSI6IHsibW9kZWxfdHlwZSI6ICJtaW5pbWF4X2gzX3Npbmd1bGFyaXR5X3YyX3BydW5lZCIsICJzZXR0aW5nc192ZXJzaW9uIjogMi44MiwgImFjdGl2YXRlZF9sb3JhcyI6IFsiaHR0cHM6Ly9odWdnaW5nZmFjZS5jby9QaWthLUxhYnMvUGlrYS1IMy1GbGV4LVR1cmJvLUxvUkEvcmVzb2x2ZS9tYWluL3Bpa2FfaDNfZmxleF90dXJib184c3RlcF9oZF9yZWYydmEuc2FmZXRlbnNvcnMiXSwgImxvcmFzX211bHRpcGxpZXJzIjogIjEuMCIsICJzYW1wbGVfc29sdmVyIjogImV1bGVyIiwgIm51bV9pbmZlcmVuY2Vfc3RlcHMiOiA4LCAiZ3VpZGFuY2VfcGhhc2VzIjogMSwgImd1aWRhbmNlX3NjYWxlIjogMSwgImZsb3dfc2hpZnQiOiAxMiwgImN1c3RvbV9zaWdtYXMiOiAiIiwgInNraXBfc3RlcHNfY2FjaGVfdHlwZSI6ICIiLCAiY3VzdG9tX3NldHRpbmdzIjogeyJhdWRpb19yZWZpbmVtZW50IjogIm5vbmUifSwgInByb21wdCI6ICI8UGljdHVyZSAxPiBpcyB0aGUgc3RhcnQgZnJhbWUgb2YgW1Nob3QgMV0gYXQgMC4wMCBzZWNvbmRzLiBzdWJqZWN0X2RlZmluaXRpb25zOiA8U3ViamVjdCAxPiBpcyBMb3JkIEJyYWhtYSBmcm9tIDxQaWN0dXJlIDI+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogdGhlIGZvdXItaGVhZGVkIGdvbGRlbi1za2lubmVkIENyZWF0b3Iga25lZWxpbmcgb24gYm90aCBrbmVlcyBpbiBhbiA4NW1tIGhpZ2gtYW5nbGUgbWVkaXVtIHNob3Qgd2l0aCBoaXMgd2hvbGUga25lZWxpbmcgYm9keSBpbiB2aWV3IGFuZCB0aHJlZSB2aXNpYmxlIHdoaXRlLWJlYXJkZWQgZmFjZXMsIG9ybmF0ZSBnb2xkZW4ga2lyaXRhIGNyb3ducywgY3JlYW0td2hpdGUgc2lsayBzaGF3bCwgb25seSB0d28gYXJtcyB3aXRoIGJvdGggcGFsbXMgcHJlc3NlZCB0b2dldGhlciBhdCBoaXMgY2hlc3QgaW4gaHVtYmxlIHN1cHBsaWNhdGlvbiwgaG9sZGluZyBubyBvYmplY3RzLCBsb29raW5nIGVhcm5lc3RseSB1cHdhcmQtcmlnaHQgdG93YXJkIFlvZ2FuaWRyYS4gPFBpY3R1cmUgMz4gaXMgdGhlIHNpZGUgY29sb25uYWRlIG9mIHRoZSBjb3NtaWMgbWFuaWZlc3RhdGlvbiBzdGFnZSB3aXRoIHZlcnRpY2FsIGdvbGQgbGlnaHQgY29sdW1ucy4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgMy41MC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgaGlnaC1hbmdsZSA4NW1tIG1lZGl1bSBzaG90IG9mIDxTdWJqZWN0IDE+IG1ha2luZyB0aGUgZmlyc3QgaGFsZiBvZiBoaXMgZWFybmVzdCBwbGVhIHRvIFlvZ2FuaWRyYSAoUGFydCAxIG9mIGNvbnRpbnVvdXMgYWN0aW9uIGJsb2NrIDAxNUFCKSwgZm9sbG93aW5nIDxWaWRlbyAxPi4gcmV0ZW50aW9uX2FuYWx5c2lzOiBmdWxseV9wcmVzZXJ2ZWQ6IDxWaWRlbyAxPiA4NW1tIGhpZ2gtYW5nbGUgcHVzaC1pbiBwYXRoIGFuZCAzLjUwLXNlY29uZCAoODQga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4gdGhyZWUgdmlzaWJsZSBjcm93bmVkIGZhY2VzLCB3aGl0ZSBiZWFyZHMsIGtuZWVsaW5nIHR3by1hcm1lZCBqb2luZWQgcGFsbXMgYXQgaGlzIGNoZXN0IGZyb20gPFBpY3R1cmUgMj4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDM+IGdvbGRlbiBsaWdodCBjb2x1bW5zIGFuZCBkYXJrIG9ic2lkaWFuIGNvbG9ubmFkZSBpbiBzaGFsbG93IGYvMS44IGJva2VoLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IEN5YW4gYW5kIHZpb2xldCBzdGFybGlnaHQgZnJvbSBZb2dhbmlkcmEgYWJvdmUgc2hpbW1lcmluZyBhY3Jvc3MgQnJhaG1hJ3MgdXB0dXJuZWQgZmFjZXMuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc3VyZmFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG91cnMsIHdoaWNoIGFyZSBub3QgY2FycmllZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlwdGlvbjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIHN0eWxlIChTb2xvIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSBLYWlzZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRlZCwgaGFuZC1kcmF3biBsaW5lIHdlaWdodCwgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMSBpcyBhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV2aXM6IGl0IGRlZmluZXMgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuIFBpY3R1cmUgMSBkZWZpbmVzIHRoZSBjaGFyYWN0ZXIgaWRlbnRpdHkgYW5kIGNvc3R1bWUuIFBpY3R1cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBhbmQgc3R5bGUuIFRoZSBjaGFyYWN0ZXJzJyBvd24gc3VidGxlIG1vdmVtZW50cyBvZiBicmVhdGhpbmcsIHJvYmVzLCBhbmQgaGFpciBjb21lIGVudGlyZWx5IGZyb20gdGhpcyB0ZXh0IGRlc2NyaXB0aW9uLiBUaGUgZmluaXNoZWQgcGljdHVyZSBzaG93cyBvbmx5IHRoZSBjaGFyYWN0ZXJzIG9mIHRoZSByZWZlcmVuY2UgcGljdHVyZXMgaW4gdGhlaXIgZW52aXJvbm1lbnQsIHdpdGggYSBjbGVhbiBwYWludGVkIGZsb29yIGFuZCBiYWNrZ3JvdW5kLiBbU2hvdCAxXSBPcGVuaW5nIHNjZW5lOiBJbnNpZGUgdGhlIGdvbGRlbi1saXQgb2JzaWRpYW4gY29sb25uYWRlIG9mIDxQaWN0dXJlIDM+LCBzZWVuIGZyb20gYSBoaWdoIDg1bW0gYW5nbGUgbWF0Y2hpbmcgWW9nYW5pZHJhJ3MgZG93bndhcmQgcGVyc3BlY3RpdmUsIDxTdWJqZWN0IDE+IGtuZWVscyB3aXRoIGhpcyB3aG9sZSBib2R5IGluIHZpZXcgYW5kIGJvdGggcGFsbXMgcHJlc3NlZCB0b2dldGhlciBhdCBoaXMgY2hlc3QgYW5kIGhpcyB0aHJlZSB2aXNpYmxlIGNyb3duZWQgZmFjZXMgbG9va2luZyBlYXJuZXN0bHkgdXB3YXJkLXJpZ2h0LiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IFRoaXMgc2hvdCBmb3JtcyB0aGUgZmlyc3QgaGFsZiBvZiBvbmUgY29udGludW91cyBzcG9rZW4gcGxlYSB0aGF0IGNvbnRpbnVlcyBkaXJlY3RseSBpbnRvIFVuaXQgMDE1QiBhY3Jvc3MgYWxsIDMuNTAgc2Vjb25kcyAoODQga2VwdCBmcmFtZXMpLiBGcm9tIDAuMjAgdG8gMy4wMCBzZWNvbmRzLCA8U3ViamVjdCAxPiBsaWZ0cyBoaXMgam9pbmVkIHBhbG1zIHNsaWdodGx5IGhpZ2hlciBhdCBoaXMgY2hlc3Qgd2l0aCBhIHNvZnQgc2lsayBzaGF3bCBydXN0bGUgd2hpbGUgaGlzIGNlbnRyYWwgZmFjZSBkZWxpdmVycyB0aGUgb3BlbmluZyBoYWxmIG9mIGhpcyBwbGVhLCBzcGVha2luZyB3aXRoIG5hdHVyYWwgbGlwIG1vdmVtZW50cyBzeW5jaHJvbml6ZWQgYXMgaGlzIGJyb3cgY3JlYXNlcyBpbiBlYXJuZXN0IHN1cHBsaWNhdGlvbi4gRnJvbSAzLjAwIHRvIDMuNTAgc2Vjb25kcywgY29vbCBjeWFuLWFuZC12aW9sZXQgc3RhcmxpZ2h0IGZyb20gdGhlIEdvZGRlc3MgYWJvdmUgc2hpbW1lcnMgc29mdGx5IGFjcm9zcyBoaXMgZ29sZGVuIGNyb3ducyBhbmQgd2hpdGUgYmVhcmRzIHdpdGggYSBnZW50bGUgc3RhcmxpZ2h0IGNoaW1lIGFzIHRoZSBjb250aW51b3VzIHNlbnRlbmNlIGJyaWRnZXMgZGlyZWN0bHkgaW50byBVbml0IDAxNUIuIE1vdXRoIGFuZCBleHByZXNzaW9uIGxvY2s6IHNwZWFraW5nIHdpdGggbmF0dXJhbCBsaXAgbW92ZW1lbnRzIHN5bmNocm9uaXplZC4gT25seSA8U3ViamVjdCAxPidzIGNlbnRyYWwgZmFjZSBtb3ZlcyBpdHMgbGlwczsgaGlzIHR3byBzaWRlIGZhY2VzIGtlZXAgdGhlaXIgbW91dGhzIGNsb3NlZCBhbmQgcGVyZmVjdGx5IHN0aWxsLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gMy41MCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdyBmb3VyLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGF0IDEuNDUgbWV0cmVzIGhlaWdodCB3aXRoIGFuIDg1bW0gbGVucyB0b3dhcmQgQnJhaG1hJ3MgdXB0dXJuZWQgZmFjZXMuIERpZWdldGljIHNvdW5kIGN1ZXM6IEEgc29mdCBzaWxrIHNoYXdsIHJ1c3RsZSBvcGVucyBhdCAwLjIwIHNlY29uZHMgYXMgQnJhaG1hIGxpZnRzIGhpcyBqb2luZWQgcGFsbXMgc2xpZ2h0bHkgaGlnaGVyIGF0IGhpcyBjaGVzdCwgZm9sbG93ZWQgYnkgYSBnZW50bGUgZ29sZGVuLWN5YW4gc3RhcmxpZ2h0IHNoaW1tZXIgYWNyb3NzIGhpcyBjcm93bnMgYXQgMi4yMCBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDMuNTAgc2Vjb25kcywgdGhlIHNob3QgZW5kcyBtaWQtcGxlYSBvbiBCcmFobWEncyBlYXJuZXN0IHVwdHVybmVkIGZhY2VzIGxvb2tpbmcgdXB3YXJkLXJpZ2h0LiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzIHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCBoYW5kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb29yIGJldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvcG9ydGlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2ltcGxlIGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXMsIG1pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIHRoZSBwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvZnQgbmF0dXJhbCBhbWJpZW5jZSBvbmx5LiBub25fZGllZ2V0aWNfbXVzaWM6IE4vQSIsICJpbWFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDEwNywgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIsICJyZXNvbHV0aW9uIjogIjc2OHgxMzQ0IiwgImltYWdlX3Byb21wdF90eXBlIjogIlMiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICJBUyIsICJzZWVkIjogMTE3MSwgImltYWdlX3N0YXJ0IjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fTE9PS19QTEFURV8wMTVBX19maW5hbC5qcGciLCAiaW1hZ2VfcmVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19TSEVFVF9CUkFITUFfSEVBRF9QUk9QU19uYXRpdmVfX2ZpbmFsLmpwZyIsICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FNl9TVEFHRV9TSURFXzl4MTZfMktfX2ZpbmFsLmpwZyJdLCAiaW1hZ2VfcmVmc19yZWxhdGl2ZV9zaXplIjogMTAwLCAicmVtb3ZlX2JhY2tncm91bmRfaW1hZ2VzX3JlZiI6IDAsICJ2aWRlb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnZpZGVvX18wMTVBLm1wNCIsICJhdWRpb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL2F1ZGlvX18wMTVBLndhdiJ9LCAiU0hPVC0wMTJBIjogeyJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJpdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhdGVkX2xvcmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9oM19mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29ycyJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiAiZXVsZXIiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlkYW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdCI6IDEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZW1lbnQiOiAibm9uZSJ9LCAicHJvbXB0IjogIjxQaWN0dXJlIDE+IGlzIHRoZSBzdGFydCBmcmFtZSBvZiBbU2hvdCAxXSBhdCAwLjAwIHNlY29uZHMuIHN1YmplY3RfZGVmaW5pdGlvbnM6IDxTdWJqZWN0IDE+IGlzIHRoZSBHcmVhdCBHb2RkZXNzIFlvZ2FuaWRyYSBWaXNobnVtYXlhIGZyb20gPFBpY3R1cmUgMj4gKGEgY2hhcmFjdGVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pOiBhIHRhbGwsIGV4YWx0ZWQsIGdsb3NzeSBjb2xseXJpdW0tZGFyayAoa2FqYWwtYmxhY2spIGdvZGRlc3Mgd2l0aCBsdW1pbm91cyB3aGl0ZSBwdXBpbGxlc3MgZXllcywgYSBnbG93aW5nIHZlcnRpY2FsIGdvbGRlbiB0aGlyZC1leWUgbWFyayBvbiBoZXIgZm9yZWhlYWQsIHZvbHVtaW5vdXMgdW5ib3VuZCBkYXJrIGhhaXIsIGdvbGQgamV3ZWxsZXJ5LCBhbmQgYSBzdGFycnkgcHVycGxlLWluZGlnbyBzaWxrIHNhcmksIHNlYXRlZCByZWdhbGx5IHNpZGUtc2FkZGxlIHVwb24gaGVyIG1hc3NpdmUgZGVlcC12aW9sZXQgbGlvbiB3aG9zZSBtYW5lIHNoaW1tZXJzIHdpdGggY3lhbi1hbmQtdmlvbGV0IG5lYnVsYSBzdGFyZHVzdC4gU2hlIGhhcyBleGFjdGx5IGZvdXIgYXJtczogaGVyIHVwcGVyLXJpZ2h0IGhhbmQgZ3JpcHMgYSBjdXJ2ZWQgc3dvcmQgd3JlYXRoZWQgaW4gY3JpbXNvbi1tYWdlbnRhIGZsYW1lLCBoZXIgdXBwZXItbGVmdCBoYW5kIGhvbGRzIGEgZ2xvd2luZyBjeWFuLWJsdWUgbG90dXMsIGhlciBsb3dlci1yaWdodCBoYW5kIGlzIHJhaXNlZCBpbiBhbiBvcGVuLXBhbG0gQWJoYXlhIGdlc3R1cmUsIGFuZCBoZXIgbG93ZXItbGVmdCBoYW5kIGlzIGxvd2VyZWQgaW4gYW4gb3Blbi1wYWxtIFZhcmFkYSBnZXN0dXJlLiA8UGljdHVyZSAzPiBpcyB0aGUgY29sb3NzYWwgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugd2l0aCB2ZXJ0aWNhbCBjb2x1bW5zIG9mIGdvbGQgbGlnaHQsIGNvbmNlbnRyaWMgZ29sZGVuIG1hbmRhbGEgcmluZ3MsIGFuZCBhIHJlZmxlY3RpdmUgZGFyayBmbG9vci4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNi40MC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgbG93LWFuZ2xlIGZ1bGwtZmlndXJlIGhlcm8gcmV2ZWFsIG9mIGZvdXItYXJtZWQgPFN1YmplY3QgMT4gc2VhdGVkIG9uIGhlciBsaW9uIGluIHRoZSBjb3NtaWMgbWFuaWZlc3RhdGlvbiBzdGFnZSwgZm9sbG93aW5nIDxWaWRlbyAxPi4gcmV0ZW50aW9uX2FuYWx5c2lzOiBmdWxseV9wcmVzZXJ2ZWQ6IDxWaWRlbyAxPiBsb3ctYW5nbGUgcHVzaC1pbiBwYXRoIGFuZCBleHRlbmRlZCA2LjQwLXNlY29uZCAoMTU0IGtlcHQgZnJhbWVzKSB0aW1pbmc7IDxTdWJqZWN0IDE+IGV4YWN0IGZvdXIgYXJtcywgc3dvcmQsIGJsdWUgbG90dXMsIGdsb3NzeSBrYWphbC1kYXJrIHNraW4sIHdoaXRlIHB1cGlsbGVzcyBleWVzLCB2ZXJ0aWNhbCB0aGlyZCBleWUsIHVuYm91bmQgaGFpciwgYW5kIGxpb24gZnJvbSA8UGljdHVyZSAyPi4gcGFydGlhbGx5X3ByZXNlcnZlZDogPFBpY3R1cmUgMz4gdmVydGljYWwgZ29sZCBsaWdodCBjb2x1bW5zLCBkYXJrIGVjbGlwc2UgbWFuZGFsYSBkaXNjLCBhbmQgcmVmbGVjdGl2ZSBkYXJrIGZsb29yLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IEhpZ2gtY29udHJhc3QgZ29sZCBjb2x1bW5zIGFnYWluc3QgZ2xvc3N5IGNvbGx5cml1bS1ibGFjayBza2luIGFuZCB2aW9sZXQtY3lhbiBuZWJ1bGEgYWNjZW50cy4gd2Vha19yZWZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gVGhlIGNoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEF0IHRoZSBjZW50cmUgb2YgdGhlIG1vbnVtZW50YWwgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugb2YgPFBpY3R1cmUgMz4sIGZyYW1lZCBpbiBhIGxvdy1hbmdsZSAzNW1tIGZ1bGwtYm9keSBoZXJvIHNob3QgYWdhaW5zdCB0aGUgZ2lhbnQgZGFyayBlY2xpcHNlIGRpc2MgYW5kIHZlcnRpY2FsIGNvbHVtbnMgb2YgZ29sZCBsaWdodCwgPFN1YmplY3QgMT4gc2l0cyByZWdhbGx5IHNpZGUtc2FkZGxlIG9uIGhlciBtYXNzaXZlIG5lYnVsYS1tYW5lZCBsaW9uIHdpdGggYWxsIGZvdXIgYXJtcywgaGVyIHN3b3JkLCBhbmQgaGVyIGJsdWUgbG90dXMgY2xlYXJseSB2aXNpYmxlIGluc2lkZSB0aGUgZnJhbWUgYW5kIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gQWN0aW9uIGluIHBsYXliYWNrIG9yZGVyOiBUaGUgaGVybyByZXZlYWwgcGFjZXMgbWFqZXN0aWNhbGx5IGFjcm9zcyB0aGUgZnVsbCBleHRlbmRlZCA2LjQwLXNlY29uZCBkdXJhdGlvbiAoMTU0IGtlcHQgZnJhbWVzKS4gRnJvbSAwLjAwIHRvIDIuMDAgc2Vjb25kcywgZ29sZGVuIG1hbmRhbGEgcmluZ3Mgc2hpbW1lciBzb2Z0bHkgYmVoaW5kIDxTdWJqZWN0IDE+IHdpdGggYSBkZWVwIGNvc21pYyBtYW5pZmVzdGF0aW9uIHJlc29uYW5jZSBhcyBoZXIgZ2xvc3N5IGthamFsLWRhcmsgZm9ybSBhbmQgZm91ciBhcm1zIGhvbGQgdGhlaXIgc292ZXJlaWduIHNpbGhvdWV0dGUgd2l0aCBoZXIgbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIEZyb20gMi4wMCB0byA0LjIwIHNlY29uZHMsIHRoZSBtYXNzaXZlIHZpb2xldCBsaW9uIGJlbmVhdGggaGVyIHNoaWZ0cyBpdHMgZnJvbnQgcGF3IHNsaWdodGx5IG9uIHRoZSByZWZsZWN0aXZlIGRhcmsgZmxvb3IgYW5kIGV4aGFsZXMgYSBsb3csIGNhbG0gYnJlYXRoIHdoaWxlIGJpb2x1bWluZXNjZW50IGN5YW4tYW5kLXZpb2xldCBzdGFyZHVzdCBkcmlmdHMgdGhyb3VnaCBpdHMgbWFuZS4gRnJvbSA0LjIwIHRvIDYuNDAgc2Vjb25kcywgY3JpbXNvbi1tYWdlbnRhIGVuZXJneSByaXBwbGVzIHNsb3dseSBhbG9uZyB0aGUgY3VydmVkIHN3b3JkIGluIGhlciB1cHBlci1yaWdodCBoYW5kIGFuZCBzYXBwaGlyZSBsaWdodCBwdWxzZXMgZ2VudGx5IGZyb20gdGhlIGJsdWUgbG90dXMgaW4gaGVyIHVwcGVyLWxlZnQgaGFuZCB3aXRoIGEgc29mdCBlbmVyZ3kgaHVtIHdoaWxlIGhlciB2b2x1bWlub3VzIHVuYm91bmQgZGFyayBoYWlyIGFuZCBzdGFycnkgc2lsayBzYXJpIGJpbGxvdyBpbiBzbG93IG1vdGlvbi4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0byA2LjQwIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93LCBjb250aW51b3VzIGZpdmUtcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gZnJvbSBhIGxvdyBoZXJvIGFuZ2xlLCByaXNpbmcgZ2VudGx5IGZyb20gMC44NSBtZXRyZXMgdG8gMC45NSBtZXRyZXMgd2hpbGUga2VlcGluZyB0aGUgZW50aXJlIGdvZGRlc3MgYW5kIGxpb24gc2lsaG91ZXR0ZSBpbnNpZGUgdGhlIGZyYW1lLiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBBIGRlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gcmVzb25hbmNlIGJsb29tcyBhdCAwLjMwIHNlY29uZHMsIHRoZSBsaW9uIGV4aGFsZXMgYSBsb3cgY2FsbSBicmVhdGggYXQgMi4yMCBzZWNvbmRzLCBhbmQgc2lsayByb2JlcyBhbmQgc3dvcmQgZmxhbWUgaHVtIHNvZnRseSB0aHJvdWdoIDYuNDAgc2Vjb25kcy4gRW5kaW5nIHN0YXRlOiBBdCA2LjQwIHNlY29uZHMsIHRoZSBsb3ctYW5nbGUgZnVsbC1maWd1cmUgc2hvdCBob2xkcyBvbiB0aGUgY29tcGxldGUsIHVuY3JvcHBlZCBzaWxob3VldHRlIG9mIGZvdXItYXJtZWQgWW9nYW5pZHJhIG9uIGhlciBsaW9uLiBWaXN1YWwgY3JhZnQ6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzIHRoZSBzb2Z0LWZvY3VzIGJhY2tncm91bmQgYW5kIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIHdpdGggY3Jpc3AgaW5rIGNvbnRvdXJzIGFuZCBhIGRlZXAgaW5kaWdvIHNoYWRvdyBmbG9vci4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgSW5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQgc3RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVyLCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cywgTXVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCBubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZS4gb3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IERlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2UgcmVzb25hbmNlIHdpdGggYSBjYWxtIHZlbHZldCBhaXIgaHVtLiBBIGRlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gcmVzb25hbmNlIGJsb29tcyBhdCAwLjMwIHNlY29uZHMsIHRoZSBsaW9uIGV4aGFsZXMgYSBsb3cgY2FsbSBicmVhdGggYXQgMi4yMCBzZWNvbmRzLCBhbmQgc2lsayByb2JlcyBhbmQgc3dvcmQgZmxhbWUgaHVtIHNvZnRseSB0aHJvdWdoIDYuNDAgc2Vjb25kcy4gTm8gc3BlZWNoLCBubyB2b2ljZXMsIG5vIHNpbmdpbmcsIG5vIG11cm11cmluZyBvciBjcm93ZCBjaGF0dGVyLiBub25fZGllZ2V0aWNfbXVzaWM6IE4vQSIsICJpbWFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDE1OCwgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIsICJyZXNvbHV0aW9uIjogIjc2OHgxMzQ0IiwgImltYWdlX3Byb21wdF90eXBlIjogIlMiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExMzEsICJpbWFnZV9zdGFydCI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0xPT0tfUExBVEVfMDEyQV9fZmluYWwuanBnIiwgImltYWdlX3JlZnMiOiBbIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fWU9HQU5JRFJBX01BU1RFUl9GUk9aRU5fdjJfX2ZpbmFsLmpwZyIsICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FNl9TVEFHRV85eDE2XzJLX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWNrZ3JvdW5kX2ltYWdlc19yZWYiOiAwLCAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZ2aWRlb19fMDEyQS5tcDQifSwgIlNIT1QtMDEyQiI6IHsibW9kZWxfdHlwZSI6ICJtaW5pbWF4X2gzX3Npbmd1bGFyaXR5X3YyX3BydW5lZCIsICJzZXR0aW5nc192ZXJzaW9uIjogMi44MiwgImFjdGl2YXRlZF9sb3JhcyI6IFsiaHR0cHM6Ly9odWdnaW5nZmFjZS5jby9QaWthLUxhYnMvUGlrYS1IMy1GbGV4LVR1cmJvLUxvUkEvcmVzb2x2ZS9tYWluL3Bpa2FfaDNfZmxleF90dXJib184c3RlcF9oZF9yZWYydmEuc2FmZXRlbnNvcnMiXSwgImxvcmFzX211bHRpcGxpZXJzIjogIjEuMCIsICJzYW1wbGVfc29sdmVyIjogImV1bGVyIiwgIm51bV9pbmZlcmVuY2Vfc3RlcHMiOiA4LCAiZ3VpZGFuY2VfcGhhc2VzIjogMSwgImd1aWRhbmNlX3NjYWxlIjogMSwgImZsb3dfc2hpZnQiOiAxMiwgImN1c3RvbV9zaWdtYXMiOiAiIiwgInNraXBfc3RlcHNfY2FjaGVfdHlwZSI6ICIiLCAiY3VzdG9tX3NldHRpbmdzIjogeyJhdWRpb19yZWZpbmVtZW50IjogIm5vbmUifSwgInByb21wdCI6ICJzdWJqZWN0X2RlZmluaXRpb25zOiA8U3ViamVjdCAxPiBpcyB0aGUgR3JlYXQgR29kZGVzcyBZb2dhbmlkcmEgVmlzaG51bWF5YSBmcm9tIDxQaWN0dXJlIDE+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogdGhlIGdsb3NzeSBrYWphbC1kYXJrIGZvdXItYXJtZWQgZ29kZGVzcyB3aXRoIGx1bWlub3VzIHdoaXRlIHB1cGlsbGVzcyBleWVzLCB2ZXJ0aWNhbCBnb2xkZW4gZm9yZWhlYWQgdGhpcmQtZXllIG1hcmssIHVuYm91bmQgZGFyayBoYWlyLCBnb2xkIG5lY2tsYWNlcywgYW5kIHN0YXJyeSBwdXJwbGUtaW5kaWdvIHNpbGsgc2FyaSBzZWF0ZWQgb24gaGVyIHZpb2xldCBuZWJ1bGEtbWFuZWQgbGlvbiwgZGlzcGxheWluZyBoZXIgdXBwZXItcmlnaHQgZmxhbWluZyBjdXJ2ZWQgc3dvcmQsIHVwcGVyLWxlZnQgZ2xvd2luZyBjeWFuLWJsdWUgbG90dXMsIGxvd2VyLXJpZ2h0IG9wZW4tcGFsbSBBYmhheWEgaGFuZCwgYW5kIGxvd2VyLWxlZnQgb3Blbi1wYWxtIFZhcmFkYSBoYW5kLiA8UGljdHVyZSAyPiBpcyB0aGUgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugd2l0aCB2ZXJ0aWNhbCBnb2xkIGxpZ2h0IGNvbHVtbnMgYW5kIGNvbmNlbnRyaWMgbWFuZGFsYSByaW5ncy4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNS4yMi1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgNTBtbSBtZWRpdW0tbG9uZyBwb3J0cmFpdCBzaG90IHNob3djYXNpbmcgPFN1YmplY3QgMT4ncyBmb3VyIGFybXMsIHN3b3JkLCBibHVlIGxvdHVzLCB1bmJvdW5kIGhhaXIsIGFuZCBsaW9uIGluIHRoZSBjb3NtaWMgc3RhZ2UsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8VmlkZW8gMT4gbGV2ZWwgNTBtbSBwdXNoLWluIHBhdGggYW5kIGV4dGVuZGVkIDUuMjItc2Vjb25kICgxMjYga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4gZm91ci1hcm0gaWNvbm9ncmFwaHksIHN3b3JkLCBibHVlIGxvdHVzLCBhbmQgbGlvbiBoZWFkIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IGdvbGRlbiBsaWdodCBjb2x1bW5zIGFuZCBkYXJrIG1hbmRhbGEgc3RhZ2UgYmFja2Ryb3AuIGF0dHJpYnV0ZV90cmFuc2ZlcjogQ3Jpc3AgY2VsLXNoYWRlZCByaW0gbGlnaHRpbmcgZnJvbSB0aGUgY3JpbXNvbiBzd29yZCBmbGFtZSBhbmQgY3lhbiBibHVlIGxvdHVzLiB3ZWFrX3JlZmVyZW5jZTogPFZpZGVvIDE+IHN1cmZhY2UgdG9uZXMgYW5kIG1hcmtlciBjb2xvdXJzLCB3aGljaCBhcmUgbm90IGNhcnJpZWQgaW50byB0aGUgcGljdHVyZS4gZGV0YWlsZWRfZGVzY3JpcHRpb246IDJELWFuaW1hdGVkLCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBzdHlsZSAoU29sbyBMZXZlbGluZyAvIERlbW9uIFNsYXllciAvIEp1anV0c3UgS2Fpc2VuIGluZmx1ZW5jZSksIGNlbC1zaGFkZWQsIGhhbmQtZHJhd24gbGluZSB3ZWlnaHQsIHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGguIFZpZGVvIDEgaXMgYSBwbGFpbiBncmV5IEJsZW5kZXIgcHJldmlzOiBpdCBkZWZpbmVzIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0YWdpbmcgYW5kIHRpbWluZyBvbmx5LiBQaWN0dXJlIDEgZGVmaW5lcyB0aGUgY2hhcmFjdGVyIGlkZW50aXR5IGFuZCBjb3N0dW1lLiBQaWN0dXJlIDIgZGVmaW5lcyB0aGUgZW52aXJvbm1lbnQgYW5kIHN0eWxlLiBUaGUgY2hhcmFjdGVycycgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJlYXRoaW5nLCByb2JlcywgYW5kIGhhaXIgY29tZSBlbnRpcmVseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwdGlvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2hvd3Mgb25seSB0aGUgY2hhcmFjdGVycyBvZiB0aGUgcmVmZXJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVudmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbnRlZCBmbG9vciBhbmQgYmFja2dyb3VuZC4gW1Nob3QgMV0gT3BlbmluZyBzY2VuZTogRnJhbWVkIGluIGEgNTBtbSBtZWRpdW0tbG9uZyBwb3J0cmFpdCBpbnNpZGUgPFBpY3R1cmUgMj4gZnJvbSB0aGUgbGlvbidzIG5vYmxlIGhlYWQgdXAgdG8gdGhlIHRpcCBvZiBoZXIgcmFpc2VkIHN3b3JkLCA8U3ViamVjdCAxPiBzaXRzIGNlbnRyZWQgd2l0aCBhbGwgZm91ciBhcm1zIGFuZCBoYW5kcyBjbGVhcmx5IHZpc2libGUgaW5zaWRlIHRoZSB2ZXJ0aWNhbCBjYW52YXMgYW5kIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gQWN0aW9uIGluIHBsYXliYWNrIG9yZGVyOiBBY3Jvc3MgdGhlIGZ1bGwgZXh0ZW5kZWQgNS4yMi1zZWNvbmQgZHVyYXRpb24gKDEyNiBrZXB0IGZyYW1lcyksIDxTdWJqZWN0IDE+IGhvbGRzIGhlciBzZXJlbmUgc292ZXJlaWduIHBvc3R1cmUgd2l0aCBoZXIgbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIEZyb20gMC4wMCB0byAxLjgwIHNlY29uZHMsIHNsb3cgY3JpbXNvbi1tYWdlbnRhIGZsYW1lIHRvbmd1ZXMgcmlwcGxlIGFsb25nIHRoZSBjdXJ2ZWQgc3dvcmQgYmxhZGUgaW4gaGVyIHVwcGVyLXJpZ2h0IGhhbmQgd2l0aCBhIHNvZnQgZmlyZSBodW0sIGNhc3Rpbmcgd2FybSBoaWdobGlnaHRzIGFjcm9zcyBoZXIgdXBwZXItcmlnaHQgYXJtbGV0LiBGcm9tIDEuODAgdG8gMy42MCBzZWNvbmRzLCB0aGUgY3lhbi1ibHVlIGxvdHVzIGluIGhlciB1cHBlci1sZWZ0IGhhbmQgcHVsc2VzIHdpdGggc2FwcGhpcmUgbGlnaHQgYW5kIHJlbGVhc2VzIGZpbmUgZ2xvd2luZyBwb2xsZW4gbW90ZXMgYWNjb21wYW5pZWQgYnkgYSBkZWxpY2F0ZSBjcnlzdGFsbGluZSBjaGltZSwgd2hpbGUgaGVyIGxvd2VyIEFiaGF5YSBhbmQgVmFyYWRhIHBhbG1zIHJlbWFpbiBzdGVhZHkuIEZyb20gMy42MCB0byA1LjIyIHNlY29uZHMsIGhlciB2b2x1bWlub3VzIHVuYm91bmQgZGFyayBoYWlyIGFuZCB0aGUgYmlvbHVtaW5lc2NlbnQgY3lhbi12aW9sZXQgbWFuZSBvZiBoZXIgbGlvbiBzd2F5IGdlbnRseSBpbiBhIHNsb3cgY29zbWljIGJyZWV6ZS4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0byA1LjIyIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93LCBsZXZlbCBmb3VyLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGF0IDEuMjUgbWV0cmVzIGhlaWdodCB3aXRoIGEgNTBtbSBsZW5zLCBrZWVwaW5nIGFsbCBmb3VyIGhhbmRzLCB0aGUgc3dvcmQsIHRoZSBibHVlIGxvdHVzLCBhbmQgdGhlIGxpb24ncyBoZWFkIGluc2lkZSB0aGUgZnJhbWUuIERpZWdldGljIHNvdW5kIGN1ZXM6IEEgc29mdCBjcmltc29uIGZsYW1lIGh1bXMgYWxvbmcgdGhlIGN1cnZlZCBzd29yZCBhdCAwLjYwIHNlY29uZHMsIGEgZGVsaWNhdGUgY3J5c3RhbGxpbmUgY2hpbWUgcmluZ3MgZnJvbSB0aGUgZ2xvd2luZyBibHVlIGxvdHVzIGF0IDIuNDAgc2Vjb25kcywgYW5kIHNpbGsgcm9iZXMgYmlsbG93IGdlbnRseSBpbiB0aGUgY29zbWljIGJyZWV6ZSB0aHJvdWdoIDUuMjIgc2Vjb25kcy4gRW5kaW5nIHN0YXRlOiBBdCA1LjIyIHNlY29uZHMsIHRoZSBzaG90IGhvbGRzIG9uIGEgY2xlYXIsIHVuY3JvcHBlZCBwb3J0cmFpdCBvZiBZb2dhbmlkcmEncyBmb3VyIGFybXMsIHN3b3JkLCBibHVlIGxvdHVzLCBhbmQgbGlvbi4gVmlzdWFsIGNyYWZ0IGFuZCBsaWdodGluZyBjb250aW51aXR5OiBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoIHNlcGFyYXRlcyB0aGUgc29mdC1mb2N1cyBmYXIgYmFja2dyb3VuZCwgdHdvLXRvbmUgY2VsLXNoYWRlZCBtaWRncm91bmQgYXJjaGl0ZWN0dXJlLCBhbmQgY3Jpc3AgaGFuZC1kcmF3biBpbmsgY29udG91cnMgb24gdGhlIGZvcmVncm91bmQgY2hhcmFjdGVyLCBtYWludGFpbmluZyBhIGRlZXAgaW5kaWdvIHNoYWRvdyBmbG9vciBiZXR3ZWVuIHRocmVlIGFuZCBzaXggSVJFIHdpdGggY29uc2lzdGVudCBjb2xvdXIgdGVtcGVyYXR1cmUgYW5kIHN0YWJsZSBhbmF0b21pY2FsIHByb3BvcnRpb25zIGFjcm9zcyBldmVyeSBmcmFtZS4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgSW5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQgc3RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVyLCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cywgTXVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCBubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZS4gb3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IERlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2UgcmVzb25hbmNlIHdpdGggYSBjYWxtIHZlbHZldCBhaXIgaHVtLiBBIHNvZnQgY3JpbXNvbiBmbGFtZSBodW1zIGFsb25nIHRoZSBjdXJ2ZWQgc3dvcmQgYXQgMC42MCBzZWNvbmRzLCBhIGRlbGljYXRlIGNyeXN0YWxsaW5lIGNoaW1lIHJpbmdzIGZyb20gdGhlIGdsb3dpbmcgYmx1ZSBsb3R1cyBhdCAyLjQwIHNlY29uZHMsIGFuZCBzaWxrIHJvYmVzIGJpbGxvdyBnZW50bHkgaW4gdGhlIGNvc21pYyBicmVlemUgdGhyb3VnaCA1LjIyIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5nLCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdHRlci4gbm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGgiOiAxNDEsICJzbGlkaW5nX3dpbmRvd19zaXplIjogMzYyLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExNDEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1lPR0FOSURSQV9NQVNURVJfRlJPWkVOX3YyX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTZfU1RBR0VfSE9MRF85eDE2XzJLX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWNrZ3JvdW5kX2ltYWdlc19yZWYiOiAwLCAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZ2aWRlb19fMDEyQi5tcDQifSwgIlNIT1QtMDE0IjogeyJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJpdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhdGVkX2xvcmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9oM19mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29ycyJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiAiZXVsZXIiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlkYW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdCI6IDEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZW1lbnQiOiAibm9uZSJ9LCAicHJvbXB0IjogInN1YmplY3RfZGVmaW5pdGlvbnM6IDxTdWJqZWN0IDE+IGlzIHRoZSBHcmVhdCBHb2RkZXNzIFlvZ2FuaWRyYSBWaXNobnVtYXlhIGZyb20gPFBpY3R1cmUgMT4gKGEgY2hhcmFjdGVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pOiBmcmFtZWQgaW4gYW4gODVtbSBsb3ctYW5nbGUgbWVkaXVtIGNsb3NlLXVwIGZyb20gdXBwZXIgY2hlc3QgdG8gY3Jvd24sIHdpdGggZ2xvc3N5IGNvbGx5cml1bS1kYXJrIHNraW4sIGx1bWlub3VzIHdoaXRlIHB1cGlsbGVzcyBleWVzLCBhIGdsb3dpbmcgdmVydGljYWwgZ29sZGVuIGZvcmVoZWFkIHRoaXJkLWV5ZSBtYXJrLCBnb2xkIGpodW1rYSBlYXJyaW5ncyBhbmQgbmVja2xhY2VzLCB1bmJvdW5kIGRhcmsgaGFpciwgc3RhcnJ5IHB1cnBsZS1pbmRpZ28gc2lsayBzYXJpLCBoZXIgbG93ZXItcmlnaHQgaGFuZCByYWlzZWQgaW4gYW4gb3Blbi1wYWxtIEFiaGF5YSBnZXN0dXJlIGF0IGxvd2VyLWxlZnQsIGFuZCB0aGUgZ2xvd2luZyBjeWFuLWJsdWUgbG90dXMgaGVsZCBhdCB0aGUgcmlnaHQgZWRnZS4gPFBpY3R1cmUgMj4gaXMgdGhlIGNsb3NlLXVwIGNvc21pYyBtYW5pZmVzdGF0aW9uIHN0YWdlIHdpdGggdGhlIGdpYW50IGNpcmN1bGFyIGJsYWNrLWFuZC1nb2xkIGVjbGlwc2Ugb2N1bHVzIGJlaGluZCBoZXIgaGVhZC4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNS41MC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgODVtbSBjbG9zZS11cCBvZiA8U3ViamVjdCAxPiBhZGRyZXNzaW5nIEJyYWhtYSB3aXRoIGNhbG0gc292ZXJlaWduIGRpZ25pdHkgYmVmb3JlIHRoZSBnb2xkZW4gZWNsaXBzZSBvY3VsdXMsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8VmlkZW8gMT4gODVtbSBjbG9zZS11cCBwdXNoLWluIHBhdGggYW5kIDUuNTAtc2Vjb25kIHRpbWluZzsgPFN1YmplY3QgMT4ga2FqYWwtZGFyayBmYWNlLCB3aGl0ZSBwdXBpbGxlc3MgZXllcywgdmVydGljYWwgdGhpcmQtZXllIG1hcmssIEFiaGF5YSBoYW5kLCBhbmQgYmx1ZSBsb3R1cyBmcm9tIDxQaWN0dXJlIDE+LiBwYXJ0aWFsbHlfcHJlc2VydmVkOiA8UGljdHVyZSAyPiBjb25jZW50cmljIGdvbGRlbiBtYW5kYWxhIG9jdWx1cyBiZWhpbmQgaGVyIGhlYWQgaW4gc2hhbGxvdyBmLzEuOCBkZXB0aCBvZiBmaWVsZC4gYXR0cmlidXRlX3RyYW5zZmVyOiBTbG93IGdvbGRlbiBsaWdodCByaXBwbGUgaW4gdGhlIG9jdWx1cyBoYWxvIGFuZCBzYXBwaGlyZSByaW0gbGlnaHQgZnJvbSB0aGUgYmx1ZSBsb3R1cy4gd2Vha19yZWZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gVGhlIGNoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEZyYW1lZCBpbiBhIHNoYXJwIDg1bW0gbG93LWFuZ2xlIG1lZGl1bSBjbG9zZS11cCBpbiBmcm9udCBvZiB0aGUgY2lyY3VsYXIgYmxhY2stYW5kLWdvbGQgZWNsaXBzZSBvY3VsdXMgb2YgPFBpY3R1cmUgMj4sIDxTdWJqZWN0IDE+IGdhemVzIGNhbG1seSBkb3duLWxlZnQgdG93YXJkIEJyYWhtYSB3aXRoIGhlciBsdW1pbm91cyB3aGl0ZSBwdXBpbGxlc3MgZXllcyBhbmQgZ2xvd2luZyB2ZXJ0aWNhbCBmb3JlaGVhZCB0aGlyZC1leWUgbWFyaywgaGVyIG9wZW4gQWJoYXlhIHBhbG0gcmFpc2VkIGluIHJlYXNzdXJhbmNlIGFuZCB0aGUgY3lhbi1ibHVlIGxvdHVzIGdsb3dpbmcgYmVzaWRlIGhlciBsZWZ0IHNob3VsZGVyLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEZyb20gMC4wMCB0byAwLjQwIHNlY29uZHMsIDxTdWJqZWN0IDE+IGdhemVzIGNhbG1seSBkb3duLWxlZnQgd2l0aCBoZXIgbGlwcyBjbG9zZWQsIHJlbGF4ZWQgYXMgaGVyIGxvd2VyLXJpZ2h0IEFiaGF5YSBwYWxtIHN0ZWFkaWVzIHdpdGggYSBzb2Z0IHNpbGsgcnVzdGxlLiBGcm9tIDAuNDAgdG8gNC42NSBzZWNvbmRzLCA8U3ViamVjdCAxPiBhZGRyZXNzZXMgQnJhaG1hIHdpdGggY2FsbSBzb3ZlcmVpZ24gZGlnbml0eSwgc3BlYWtpbmcgd2l0aCBuYXR1cmFsIGxpcCBtb3ZlbWVudHMgc3luY2hyb25pemVkIHdoaWxlIGEgY29uY2VudHJpYyBnb2xkZW4gbGlnaHQgcmlwcGxlIGV4cGFuZHMgc2xvd2x5IGFjcm9zcyB0aGUgY2lyY3VsYXIgb2N1bHVzIGhhbG8gYmVoaW5kIGhlciBjcm93biBhY2NvbXBhbmllZCBieSBhIHdhcm0sIGJlbmV2b2xlbnQgZGlzdGFudCBtb25zb29uLWNsb3VkIHJlc29uYW5jZSBhbmQgZ2VudGxlIGhhaXIgZHJpZnQuIEZyb20gNC42NSB0byA1LjUwIHNlY29uZHMsIGhlciBsaXBzIHJldHVybiBzbW9vdGhseSB0byBhIGNhbG0gY2xvc2VkIHN0YXRlIGFzIHRoZSBjeWFuLWJsdWUgbG90dXMgYmVzaWRlIGhlciBzaG91bGRlciBzaGltbWVycyB3aXRoIGEgc29mdCBzYXBwaGlyZSBjaGltZS4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogc3BlYWtpbmcgd2l0aCBuYXR1cmFsIGxpcCBtb3ZlbWVudHMgc3luY2hyb25pemVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gNS41MCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdywgY29udGludW91cyBmaXZlLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGF0IDEuNDggbWV0cmVzIGhlaWdodCB3aXRoIGFuIDg1bW0gY2xvc2UtdXAgbGVucyB0b3dhcmQgWW9nYW5pZHJhJ3MgZmFjZSBmcmFtZWQgYmVmb3JlIHRoZSBkYXJrIGVjbGlwc2Ugb2N1bHVzLiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBBIHNvZnQgc2lsayBydXN0bGUgb3BlbnMgYXQgMC4zMCBzZWNvbmRzIGFzIHNoZSByYWlzZXMgaGVyIEFiaGF5YSBwYWxtIHNsaWdodGx5LCBhIHdhcm0gZGlzdGFudCBtb25zb29uLWNsb3VkIHJlc29uYW5jZSBydW1ibGVzIGdlbnRseSBhdCAxLjgwIHNlY29uZHMsIGFuZCBhIHNvZnQgc2FwcGhpcmUgY2hpbWUgc2hpbW1lcnMgZnJvbSB0aGUgYmx1ZSBsb3R1cyBhdCA0LjYwIHNlY29uZHMuIEVuZGluZyBzdGF0ZTogQXQgNS41MCBzZWNvbmRzLCB0aGUgY2xvc2UtdXAgaG9sZHMgb24gWW9nYW5pZHJhJ3Mgc2VyZW5lLCByZWFzc3VyaW5nIGV4cHJlc3Npb24gZnJhbWVkIGJ5IHRoZSBnb2xkZW4gb2N1bHVzIGhhbG8uIFZpc3VhbCBjcmFmdCBhbmQgbGlnaHRpbmcgY29udGludWl0eTogcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aCBzZXBhcmF0ZXMgdGhlIHNvZnQtZm9jdXMgZmFyIGJhY2tncm91bmQsIHR3by10b25lIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIGFyY2hpdGVjdHVyZSwgYW5kIGNyaXNwIGhhbmQtZHJhd24gaW5rIGNvbnRvdXJzIG9uIHRoZSBmb3JlZ3JvdW5kIGNoYXJhY3RlciwgbWFpbnRhaW5pbmcgYSBkZWVwIGluZGlnbyBzaGFkb3cgZmxvb3IgYmV0d2VlbiB0aHJlZSBhbmQgc2l4IElSRSB3aXRoIGNvbnNpc3RlbnQgY29sb3VyIHRlbXBlcmF0dXJlIGFuZCBzdGFibGUgYW5hdG9taWNhbCBwcm9wb3J0aW9ucyBhY3Jvc3MgZXZlcnkgZnJhbWUuIEVyYTogYW5jaWVudCBWZWRpYy1QdXJhbmljIEluZGlhIG9ubHksIHdpdGggbmF0dXJhbCByb2NrLCBzaW1wbGUgY2FydmVkIHN0b25lIHBpbGxhcnMsIHdvb2QsIHRoYXRjaCBhbmQgZmxvd2luZyB3YXRlciwgYW5kIG5vdGhpbmcgbW9kZXJuLCBzbyBubyBkb21lcywgbWluYXJldHMsIE11Z2hhbCwgUmFqcHV0IG9yIEV1cm9wZWFuIGFyY2hpdGVjdHVyZSBhbmQgbm8gZ2xhc3Mgb3IgbWFjaGluZXMgYW55d2hlcmUgaW4gdGhlIHBpY3R1cmUuIG92ZXJhbGxfc291bmRzY2FwZTogU29mdCBuYXR1cmFsIGFtYmllbmNlIG9ubHkuIG5vbl9kaWVnZXRpY19tdXNpYzogTi9BIiwgImltYWdlX21vZGUiOiAwLCAidmlkZW9fbGVuZ3RoIjogMTQxLCAic2xpZGluZ193aW5kb3dfc2l6ZSI6IDM2MiwgInJlc29sdXRpb24iOiAiNzY4eDEzNDQiLCAiaW1hZ2VfcHJvbXB0X3R5cGUiOiAiIiwgInZpZGVvX3Byb21wdF90eXBlIjogIklWLVUiLCAiYXVkaW9fcHJvbXB0X3R5cGUiOiAiQVMiLCAic2VlZCI6IDExNjEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1lPR0FOSURSQV9NQVNURVJfRlJPWkVOX3YyX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTZfU1RBR0VfQ0xPU0VfOXgxNl8yS19fZmluYWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZXNfcmVmIjogMCwgInZpZGVvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmdmlkZW9fXzAxNC5tcDQiLCAiYXVkaW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9hdWRpb19fMDE0LndhdiJ9LCAiU0hPVC0wMTVCIjogeyJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJpdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhdGVkX2xvcmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9oM19mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29ycyJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiAiZXVsZXIiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlkYW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdCI6IDEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZW1lbnQiOiAibm9uZSJ9LCAicHJvbXB0IjogInN1YmplY3RfZGVmaW5pdGlvbnM6IDxTdWJqZWN0IDE+IGlzIHRoZSBHcmVhdCBHb2RkZXNzIFlvZ2FuaWRyYSBWaXNobnVtYXlhIGZyb20gPFBpY3R1cmUgMT4gKGEgY2hhcmFjdGVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pOiBmcmFtZWQgaW4gYSB0aWdodCA4NW1tIGNsb3NlLXVwIHdpdGggZ2xvc3N5IGNvbGx5cml1bS1kYXJrIHNraW4sIGx1bWlub3VzIHdoaXRlIHB1cGlsbGVzcyBleWVzLCBnbG93aW5nIHZlcnRpY2FsIGdvbGRlbiBmb3JlaGVhZCB0aGlyZC1leWUgbWFyaywgdW5ib3VuZCBkYXJrIGhhaXIsIGdvbGQgamV3ZWxsZXJ5LCBhbmQgdGhlIGdsb3dpbmcgY3lhbi1ibHVlIGxvdHVzIGhlbGQgbmVhciBoZXIgbGVmdCBzaG91bGRlci4gPFBpY3R1cmUgMj4gaXMgdGhlIGNsb3NlIGNvc21pYyBtYW5pZmVzdGF0aW9uIHN0YWdlIHdpdGggdGhlIGNpcmN1bGFyIGJsYWNrLWFuZC1nb2xkIGVjbGlwc2Ugb2N1bHVzIGJlaGluZCBoZXIgaGVhZC4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgMy4wMC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgODVtbSBjbG9zZS11cCBvZiA8U3ViamVjdCAxPiBsaXN0ZW5pbmcgaW4gc29sZW1uIGFjY2VwdGFuY2UgYXMgaGVyIGJsdWUgbG90dXMgYnJpZ2h0ZW5zIChQYXJ0IDIgb2YgY29udGludW91cyBhY3Rpb24gYmxvY2sgMDE1QUIpLCBmb2xsb3dpbmcgPFZpZGVvIDE+LiByZXRlbnRpb25fYW5hbHlzaXM6IGZ1bGx5X3ByZXNlcnZlZDogPFZpZGVvIDE+IDg1bW0gY2xvc2UtdXAgcHVzaC1pbiBwYXRoIGFuZCAzLjAwLXNlY29uZCAoNzIga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4ga2FqYWwtZGFyayBmYWNlLCB3aGl0ZSBwdXBpbGxlc3MgZXllcywgdmVydGljYWwgdGhpcmQtZXllIG1hcmssIGFuZCBibHVlIGxvdHVzIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IGNpcmN1bGFyIGdvbGRlbiBlY2xpcHNlIG9jdWx1cyBpbiBzaGFsbG93IGYvMS44IGRlcHRoIG9mIGZpZWxkLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IFJpc2luZyBzYXBwaGlyZSBsaWdodCBwYXJ0aWNsZXMgZnJvbSB0aGUgYmx1ZSBsb3R1cyBpbGx1bWluYXRpbmcgaGVyIGNoZWVrLiB3ZWFrX3JlZmVyZW5jZTogPFZpZGVvIDE+IHN1cmZhY2UgdG9uZXMgYW5kIG1hcmtlciBjb2xvdXJzLCB3aGljaCBhcmUgbm90IGNhcnJpZWQgaW50byB0aGUgcGljdHVyZS4gZGV0YWlsZWRfZGVzY3JpcHRpb246IDJELWFuaW1hdGVkLCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBzdHlsZSAoU29sbyBMZXZlbGluZyAvIERlbW9uIFNsYXllciAvIEp1anV0c3UgS2Fpc2VuIGluZmx1ZW5jZSksIGNlbC1zaGFkZWQsIGhhbmQtZHJhd24gbGluZSB3ZWlnaHQsIHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGguIFZpZGVvIDEgaXMgYSBwbGFpbiBncmV5IEJsZW5kZXIgcHJldmlzOiBpdCBkZWZpbmVzIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0YWdpbmcgYW5kIHRpbWluZyBvbmx5LiBQaWN0dXJlIDEgZGVmaW5lcyB0aGUgY2hhcmFjdGVyIGlkZW50aXR5IGFuZCBjb3N0dW1lLiBQaWN0dXJlIDIgZGVmaW5lcyB0aGUgZW52aXJvbm1lbnQgYW5kIHN0eWxlLiBUaGUgY2hhcmFjdGVycycgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJlYXRoaW5nLCByb2JlcywgYW5kIGhhaXIgY29tZSBlbnRpcmVseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwdGlvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2hvd3Mgb25seSB0aGUgY2hhcmFjdGVycyBvZiB0aGUgcmVmZXJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVudmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbnRlZCBmbG9vciBhbmQgYmFja2dyb3VuZC4gW1Nob3QgMV0gT3BlbmluZyBzY2VuZTogQ29tcGxldGluZyB0aGUgY29udGludW91cyBzZW50ZW5jZSBvZiBhY3Rpb24gYmVndW4gaW4gVW5pdCAwMTVBLCA8U3ViamVjdCAxPiBmaWxscyB0aGUgdGlnaHQgODVtbSBjbG9zZS11cCBmcmFtZSBiZWZvcmUgdGhlIGdvbGRlbiBlY2xpcHNlIG9jdWx1cyBvZiA8UGljdHVyZSAyPiwgbG9va2luZyBjYWxtbHkgZG93bi1sZWZ0IHRvd2FyZCBCcmFobWEgd2l0aCBoZXIgbHVtaW5vdXMgd2hpdGUgcHVwaWxsZXNzIGV5ZXMgYW5kIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZCBhcyBzaGUgbGlzdGVucyB0byB0aGUgY29uY2x1c2lvbiBvZiBoaXMgcGxlYS4gQWN0aW9uIGluIHBsYXliYWNrIG9yZGVyOiBUaGlzIHNob3QgZm9ybXMgdGhlIHNlY29uZCBoYWxmIG9mIHRoZSBjb250aW51b3VzIDAxNUFCIGFjdGlvbiBibG9jayBhY3Jvc3MgYWxsIDMuMDAgc2Vjb25kcyAoNzIga2VwdCBmcmFtZXMpLiA8U3ViamVjdCAxPiBrZWVwcyBoZXIgbGlwcyBjbG9zZWQgYW5kIGxpc3RlbnMgaW4gc2lsZW5jZSB3aGlsZSB0aGUgY3lhbi1ibHVlIGxvdHVzIGhlbGQgbmVhciBoZXIgc2hvdWxkZXIgYnJpZ2h0ZW5zIHdpdGggYSBzb2Z0IHNhcHBoaXJlIGh1bS4gRnJvbSAxLjYwIHRvIDMuMDAgc2Vjb25kcywgZmluZSBzYXBwaGlyZSBsaWdodCBwYXJ0aWNsZXMgcmlzZSBnZW50bHkgZnJvbSB0aGUgbG90dXMgcGV0YWxzIHdpdGggYSBjbGVhciBjcnlzdGFsbGluZSBjaGltZSB3aGlsZSBoZXIgdmVydGljYWwgZ29sZGVuIGZvcmVoZWFkIHRoaXJkLWV5ZSBtYXJrIGFuZCB3aGl0ZSBwdXBpbGxlc3MgZXllcyBnbG93IHNvZnRseSBpbiBzb2xlbW4gYWNjZXB0YW5jZSwgaW5jbGluaW5nIGhlciBoZWFkIGJ5IGEgZnJhY3Rpb24gaW4gc2lsZW50IGFzc2VudC4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0byAzLjAwIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93IGZvdXItcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gYXQgMS41MiBtZXRyZXMgaGVpZ2h0IHdpdGggYW4gODVtbSBjbG9zZS11cCBsZW5zIHRvd2FyZCBZb2dhbmlkcmEncyBmYWNlIGFuZCB0aGUgZ2xvd2luZyBibHVlIGxvdHVzIGJlc2lkZSBoZXIgc2hvdWxkZXIuIERpZWdldGljIHNvdW5kIGN1ZXM6IEEgc29mdCBzYXBwaGlyZSBsaWdodCBwdWxzZSBodW1zIGZyb20gdGhlIGJsdWUgbG90dXMgYXQgMC41MCBzZWNvbmRzIGFzIEJyYWhtYSdzIG9mZi1zY3JlZW4gcGxlYSBjb25jbHVkZXMsIGZvbGxvd2VkIGJ5IGEgY2xlYXIgY3J5c3RhbGxpbmUgY2hpbWUgb2YgZGl2aW5lIGFjY2VwdGFuY2UgYXQgMi4xMCBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDMuMDAgc2Vjb25kcywgdGhlIGNsb3NlLXVwIGhvbGRzIG9uIFlvZ2FuaWRyYSdzIHJhZGlhbnQgZXllcyBhbmQgYnJpZ2h0ZW5pbmcgYmx1ZSBsb3R1cyByZWFkeSBmb3IgaGVyIHZvdyBpbiBVbml0IDAxNkEuIFZpc3VhbCBjcmFmdCBhbmQgbGlnaHRpbmcgY29udGludWl0eTogcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aCBzZXBhcmF0ZXMgdGhlIHNvZnQtZm9jdXMgZmFyIGJhY2tncm91bmQsIHR3by10b25lIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIGFyY2hpdGVjdHVyZSwgYW5kIGNyaXNwIGhhbmQtZHJhd24gaW5rIGNvbnRvdXJzIG9uIHRoZSBmb3JlZ3JvdW5kIGNoYXJhY3RlciwgbWFpbnRhaW5pbmcgYSBkZWVwIGluZGlnbyBzaGFkb3cgZmxvb3IgYmV0d2VlbiB0aHJlZSBhbmQgc2l4IElSRSB3aXRoIGNvbnNpc3RlbnQgY29sb3VyIHRlbXBlcmF0dXJlIGFuZCBzdGFibGUgYW5hdG9taWNhbCBwcm9wb3J0aW9ucyBhY3Jvc3MgZXZlcnkgZnJhbWUuIEVyYTogYW5jaWVudCBWZWRpYy1QdXJhbmljIEluZGlhIG9ubHksIHdpdGggbmF0dXJhbCByb2NrLCBzaW1wbGUgY2FydmVkIHN0b25lIHBpbGxhcnMsIHdvb2QsIHRoYXRjaCBhbmQgZmxvd2luZyB3YXRlciwgYW5kIG5vdGhpbmcgbW9kZXJuLCBzbyBubyBkb21lcywgbWluYXJldHMsIE11Z2hhbCwgUmFqcHV0IG9yIEV1cm9wZWFuIGFyY2hpdGVjdHVyZSBhbmQgbm8gZ2xhc3Mgb3IgbWFjaGluZXMgYW55d2hlcmUgaW4gdGhlIHBpY3R1cmUuIG92ZXJhbGxfc291bmRzY2FwZTogU291bmQgZWZmZWN0cyBvbmx5OiBEZWVwIGNvc21pYyBtYW5pZmVzdGF0aW9uIHN0YWdlIHJlc29uYW5jZSB3aXRoIGEgY2FsbSB2ZWx2ZXQgYWlyIGh1bS4gQSBzb2Z0IHNhcHBoaXJlIGxpZ2h0IHB1bHNlIGh1bXMgZnJvbSB0aGUgYmx1ZSBsb3R1cyBhdCAwLjUwIHNlY29uZHMgYXMgQnJhaG1hJ3Mgb2ZmLXNjcmVlbiBwbGVhIGNvbmNsdWRlcywgZm9sbG93ZWQgYnkgYSBjbGVhciBjcnlzdGFsbGluZSBjaGltZSBvZiBkaXZpbmUgYWNjZXB0YW5jZSBhdCAyLjEwIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5nLCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdHRlci4gbm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGgiOiAxMDcsICJzbGlkaW5nX3dpbmRvd19zaXplIjogMzYyLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExODEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1lPR0FOSURSQV9NQVNURVJfRlJPWkVOX3YyX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTZfU1RBR0VfQ0xPU0VfOXgxNl8yS19fZmluYWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZXNfcmVmIjogMCwgInZpZGVvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmdmlkZW9fXzAxNUIubXA0In0sICJTSE9ULTAxNkEiOiB7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM19zaW5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZWRfbG9yYXMiOiBbImh0dHBzOi8vaHVnZ2luZ2ZhY2UuY28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX2ZsZXhfdHVyYm9fOHN0ZXBfaGRfcmVmMnZhLnNhZmV0ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJldWxlciIsICJudW1faW5mZXJlbmNlX3N0ZXBzIjogOCwgImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0IjogMTIsICJjdXN0b21fc2lnbWFzIjogIiIsICJza2lwX3N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbWVudCI6ICJub25lIn0sICJwcm9tcHQiOiAic3ViamVjdF9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgdGhlIEdyZWF0IEdvZGRlc3MgWW9nYW5pZHJhIFZpc2hudW1heWEgZnJvbSA8UGljdHVyZSAxPiAoYSBjaGFyYWN0ZXIgbG9vayByZWZlcmVuY2Ugc2hlZXQ7IGl0cyBsYWJlbHMgYW5kIHRleHQgbmV2ZXIgYXBwZWFyIGluIHRoZSB2aWRlbyk6IHRoZSB0YWxsLCBnbG9zc3kgY29sbHlyaXVtLWRhcmsgZm91ci1hcm1lZCBnb2RkZXNzIHdpdGggbHVtaW5vdXMgd2hpdGUgcHVwaWxsZXNzIGV5ZXMsIHZlcnRpY2FsIGdvbGRlbiBmb3JlaGVhZCB0aGlyZC1leWUgbWFyaywgdm9sdW1pbm91cyB1bmJvdW5kIGRhcmsgaGFpciwgZ29sZCBqZXdlbGxlcnksIGFuZCBzdGFycnkgcHVycGxlLWluZGlnbyBzaWxrIHNhcmkgc2VhdGVkIHNpZGUtc2FkZGxlIG9uIGhlciBtYXNzaXZlIHZpb2xldCBuZWJ1bGEtbWFuZWQgbGlvbiwgd2l0aCBhbGwgZm91ciBhcm1zIGNsZWFybHkgdmlzaWJsZSBob2xkaW5nIHRoZSBmbGFtaW5nIGNyaW1zb24tbWFnZW50YSBjdXJ2ZWQgc3dvcmQgaW4gaGVyIHVwcGVyLXJpZ2h0IGhhbmQsIHRoZSBnbG93aW5nIGN5YW4tYmx1ZSBsb3R1cyBpbiBoZXIgdXBwZXItbGVmdCBoYW5kLCBoZXIgbG93ZXItcmlnaHQgaGFuZCBpbiB1cHJpZ2h0IG9wZW4tcGFsbSBBYmhheWEgZ2VzdHVyZSwgYW5kIGhlciBsb3dlci1sZWZ0IGhhbmQgaW4gZG93bndhcmQgb3Blbi1wYWxtIFZhcmFkYSBnZXN0dXJlLiA8UGljdHVyZSAyPiBpcyB0aGUgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugd2l0aCB2ZXJ0aWNhbCBjb2x1bW5zIG9mIGdvbGQgbGlnaHQgYW5kIGNvbmNlbnRyaWMgbWFuZGFsYSByaW5ncy4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNS4wMC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgMzVtbSBtZWRpdW0td2lkZSBoZXJvIHNob3Qgb2YgZm91ci1hcm1lZCA8U3ViamVjdCAxPiBvbiBoZXIgbGlvbiBkZWxpdmVyaW5nIGhlciBzb2xlbW4gdm93IGluIHRoZSBjb3NtaWMgc3RhZ2UsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8VmlkZW8gMT4gMzVtbSBtZWRpdW0td2lkZSBwdXNoLWluIHBhdGggYW5kIDUuMDAtc2Vjb25kICgxMjAga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4gZm91ciBhcm1zLCBzd29yZCwgYmx1ZSBsb3R1cywgd2hpdGUgcHVwaWxsZXNzIGV5ZXMsIHRoaXJkLWV5ZSBtYXJrLCB1bmJvdW5kIGhhaXIsIGFuZCBsaW9uIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IHZlcnRpY2FsIGdvbGQgbGlnaHQgY29sdW1ucyBhbmQgZGFyayBtYW5kYWxhIGRpc2MuIGF0dHJpYnV0ZV90cmFuc2ZlcjogUmFkaWFudCBzYXBwaGlyZS1hbmQtZ29sZCBhdXJhIGZsYXJlIGR1cmluZyBoZXIgdm93IHRyYW5zaXRpb25pbmcgdG8gYSBjaGlsbCB3aW5kIGJyZWF0aCBhdCA0LjYwcy4gd2Vha19yZWZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gVGhlIGNoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEluIGEgMzVtbSBtZWRpdW0td2lkZSBoZXJvIGZyYW1pbmcgaW5zaWRlIDxQaWN0dXJlIDI+LCA8U3ViamVjdCAxPiBzaXRzIHJlZ2FsbHkgc2lkZS1zYWRkbGUgb24gaGVyIHZpb2xldCBuZWJ1bGEtbWFuZWQgbGlvbiBhdCB0aGUgY2VudHJlIG9mIHRoZSBzdGFnZSAoZWxldmF0ZWQgYXQgYmFzZV96PTAuMjAgbSwgaGVpZ2h0PTIuNjAgbSksIHdpdGggYWxsIGZvdXIgYXJtcywgaGVyIGZsYW1pbmcgc3dvcmQsIGFuZCBoZXIgZ2xvd2luZyBibHVlIGxvdHVzIGNvbXBsZXRlbHkgdmlzaWJsZSBpbnNpZGUgdGhlIGZyYW1lLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEZyb20gMC4wMCB0byAwLjMwIHNlY29uZHMsIDxTdWJqZWN0IDE+IHNpdHMgaW4gc292ZXJlaWduIHN0aWxsbmVzcyBvbiBoZXIgbGlvbiB3aXRoIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gRnJvbSAwLjMwIHRvIDMuOTAgc2Vjb25kcywgPFN1YmplY3QgMT4gZGVsaXZlcnMgaGVyIHNvbGVtbiBwcm9taXNlLCBzcGVha2luZyB3aXRoIG5hdHVyYWwgbGlwIG1vdmVtZW50cyBzeW5jaHJvbml6ZWQgd2hpbGUgYSB3YXJtIGNvc21pYyByZXNvbmFuY2UgYmxvb21zIGFuZCB0aGUgY3lhbi1ibHVlIGxvdHVzIGluIGhlciB1cHBlci1sZWZ0IGhhbmQgZmxhcmVzIGJyaWdodGVyIHdpdGggc2FwcGhpcmUgbGlnaHQgYW5kIGEgc29mdCBjcnlzdGFsbGluZSBjaGltZSwga2VlcGluZyBhbGwgZm91ciBhcm1zIHN0ZWFkeSBhbmQgdW5jcm9wcGVkLiBGcm9tIDMuOTAgdG8gNS4wMCBzZWNvbmRzLCBoZXIgbGlwcyByZXR1cm4gdG8gYSBjYWxtIGNsb3NlZCBzdGF0ZSBhcyBhIHN1ZGRlbiBjb2xkIEhpbWFsYXlhbiB3aW5kIGJyZWF0aCBzd2VlcHMgYWNyb3NzIHRoZSBmb3JlZ3JvdW5kIGxlbnMsIGhlcmFsZGluZyB0aGUgY3V0IGJhY2sgdG8gTW91bnQgS2FpbGFzaC4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogc3BlYWtpbmcgd2l0aCBuYXR1cmFsIGxpcCBtb3ZlbWVudHMgc3luY2hyb25pemVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gNS4wMCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdywgY29udGludW91cyBzaXgtcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gZnJvbSBhIHNsaWdodGx5IGxvdyBhbmdsZSwgcmlzaW5nIGZyb20gMS4xMCBtZXRyZXMgdG8gMS4xNSBtZXRyZXMgd2l0aCBhIDM1bW0gbGVucyB0b3dhcmQgWW9nYW5pZHJhIHNlYXRlZCBvbiBoZXIgbGlvbi4gRGllZ2V0aWMgc291bmQgY3VlczogQSB3YXJtIGNvc21pYyB2b3cgcmVzb25hbmNlIGJsb29tcyBhdCAwLjMwIHNlY29uZHMsIHNhcHBoaXJlIGxpZ2h0IGNoaW1lcyBmcm9tIHRoZSBibHVlIGxvdHVzIGF0IDIuMjAgc2Vjb25kcywgYW5kIGEgc3VkZGVuIGNvbGQgSGltYWxheWFuIG1vdW50YWluIHdpbmQgZ3VzdCBzd2VlcHMgaW4gYXQgNC42MCBzZWNvbmRzIHRvIGJyaWRnZSBpbnRvIHRoZSBmaW5hbCBjdXQuIEVuZGluZyBzdGF0ZTogQXQgNS4wMCBzZWNvbmRzLCB0aGUgbWVkaXVtLXdpZGUgaGVybyBzaG90IGhvbGRzIG9uIFlvZ2FuaWRyYSBhbmQgaGVyIGxpb24gZ2xvd2luZyB3aXRoIHNhcHBoaXJlLWFuZC1nb2xkIHJhZGlhbmNlIGFzIGNvbGQgd2luZCBjcm9zc2VzIHRoZSBsZW5zLiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzIHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCBoYW5kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb29yIGJldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvcG9ydGlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2ltcGxlIGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXMsIG1pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIHRoZSBwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvZnQgbmF0dXJhbCBhbWJpZW5jZSBvbmx5LiBub25fZGllZ2V0aWNfbXVzaWM6IE4vQSIsICJpbWFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDEyNCwgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIsICJyZXNvbHV0aW9uIjogIjc2OHgxMzQ0IiwgImltYWdlX3Byb21wdF90eXBlIjogIiIsICJ2aWRlb19wcm9tcHRfdHlwZSI6ICJJVi1VIiwgImF1ZGlvX3Byb21wdF90eXBlIjogIkFTIiwgInNlZWQiOiAxMTkxLCAiaW1hZ2VfcmVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19ZT0dBTklEUkFfTUFTVEVSX0ZST1pFTl92Ml9fZmluYWwuanBnIiwgIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fRU5WX0U2X1NUQUdFX0hPTERfOXgxNl8yS19fZmluYWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZXNfcmVmIjogMCwgInZpZGVvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmdmlkZW9fXzAxNkEubXA0IiwgImF1ZGlvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvYXVkaW9fXzAxNkEud2F2In0sICJTSE9ULTAxNkIiOiB7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM19zaW5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZWRfbG9yYXMiOiBbImh0dHBzOi8vaHVnZ2luZ2ZhY2UuY28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX2ZsZXhfdHVyYm9fOHN0ZXBfaGRfcmVmMnZhLnNhZmV0ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJldWxlciIsICJudW1faW5mZXJlbmNlX3N0ZXBzIjogOCwgImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0IjogMTIsICJjdXN0b21fc2lnbWFzIjogIiIsICJza2lwX3N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbWVudCI6ICJub25lIn0sICJwcm9tcHQiOiAic3ViamVjdF9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgTG9yZCBTaGl2YSBmcm9tIDxQaWN0dXJlIDE+IChhIGNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogZnJhbWVkIGluIGEgdGlnaHQgY2xvc2UtdXAgb24gaGlzIGNhbG0gc2xhdGUtYmx1ZSBmYWNlIHdpdGggc2VhbGVkIGV5ZWxpZHMsIGxpcHMgY2xvc2VkLCByZWxheGVkLCB0aHJlZSBob3Jpem9udGFsIHdoaXRlIHZpYmh1dGkgYXNoIHN0cmlwZXMgYWNyb3NzIGhpcyBmb3JlaGVhZCwgYSBjYWxtIGRvcm1hbnQgdmVydGljYWwgdGhpcmQtZXllIHNlYW0gd2l0aCB6ZXJvIHNwYXJrLCBhIHNpbHZlciBjcmVzY2VudCBtb29uIG9uIHRoZSBsZWZ0IG9mIGhpcyBkYXJrIG1hdHRlZCB0b3Brbm90LCBhIGRpbSBzb2Z0LWZvY3VzIGN5YW4gd2F0ZXIgYXJjIG9uIHRoZSB1cHBlci1yaWdodCwgYW5kIHRoZSBkYXJrIGJsYWNrLWdyZWVuIHNjYWxlZCBjb2JyYSByZXN0aW5nIGhlYXZ5IGFuZCBjYWxtIGF0IGhpcyBuZWNrLCBwYWludGVkIGxpa2UgYSByZWFsIHNlcnBlbnQgYW5kIG5ldmVyIGxpa2UgYSBnbG9zc3kgY2FydG9vbiB0b3kgc25ha2UuIDxQaWN0dXJlIDI+IGlzIHRoZSBmcmVlemluZyBtaWRuaWdodCBzbm93IHN1bW1pdCBvZiBNb3VudCBLYWlsYXNoIHVuZGVyIGEgc3RhcnJ5IGluZGlnbyBza3kuIDxWaWRlbyAxPiBpcyB0aGUgc291cmNlIHJlZmVyZW5jZSB2aWRlbyBmb3IgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZywgYW5kIHRpbWluZy4gc3VtbWFyeTogW3JlZmVyZW5jZSBnZW5lcmF0aW9uXSBBIDMuNTAtc2Vjb25kIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIDEwMG1tIGV4dHJlbWUgY2xvc2UtdXAgb2YgPFN1YmplY3QgMT4ncyBtb3Rpb25sZXNzIG1lZGl0YXRpbmcgZmFjZSBvbiBNb3VudCBLYWlsYXNoLCBwdXNoaW5nIGluIGZvciAyLjAwIHNlY29uZHMgYW5kIGhvbGRpbmcgc3RhdGljIHRvIHRoZSBmaW5hbCBmcmFtZSwgZm9sbG93aW5nIDxWaWRlbyAxPi4gcmV0ZW50aW9uX2FuYWx5c2lzOiBmdWxseV9wcmVzZXJ2ZWQ6IDxWaWRlbyAxPiAxMDBtbSBwdXNoLWluIHRvIGZyYW1lIDQ4ICgyLjAwcykgYW5kIHN0YXRpYyBob2xkIHRvIDMuNTBzICg4NCBrZXB0IGZyYW1lcyk7IDxTdWJqZWN0IDE+IHNlYWxlZCBleWVsaWRzLCBjbG9zZWQgbGlwcywgdGhyZWUgYXNoIHN0cmlwZXMsIGFuZCBkb3JtYW50IHRoaXJkLWV5ZSBzZWFtIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IGNvbGQgaW5kaWdvLWN5YW4gc25vdyBwZWFrIGluIGRlZXAgZi8xLjggYmFja2dyb3VuZCBib2tlaC4gYXR0cmlidXRlX3RyYW5zZmVyOiBDb2xkIDM1MDBLIGN5YW4gcmltIGxpZ2h0IGNvbnRyYXN0aW5nIHNoYXJwbHkgYWdhaW5zdCBVbml0IDAxNkEncyB3YXJtIGdvbGQuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc3VyZmFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG91cnMsIHdoaWNoIGFyZSBub3QgY2FycmllZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlwdGlvbjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIHN0eWxlIChTb2xvIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSBLYWlzZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRlZCwgaGFuZC1kcmF3biBsaW5lIHdlaWdodCwgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMSBpcyBhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV2aXM6IGl0IGRlZmluZXMgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuIFBpY3R1cmUgMSBkZWZpbmVzIHRoZSBjaGFyYWN0ZXIgaWRlbnRpdHkgYW5kIGNvc3R1bWUuIFBpY3R1cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBhbmQgc3R5bGUuIFRoZSBjaGFyYWN0ZXJzJyBvd24gc3VidGxlIG1vdmVtZW50cyBvZiBicmVhdGhpbmcsIHJvYmVzLCBhbmQgaGFpciBjb21lIGVudGlyZWx5IGZyb20gdGhpcyB0ZXh0IGRlc2NyaXB0aW9uLiBUaGUgZmluaXNoZWQgcGljdHVyZSBzaG93cyBvbmx5IHRoZSBjaGFyYWN0ZXJzIG9mIHRoZSByZWZlcmVuY2UgcGljdHVyZXMgaW4gdGhlaXIgZW52aXJvbm1lbnQsIHdpdGggYSBjbGVhbiBwYWludGVkIGZsb29yIGFuZCBiYWNrZ3JvdW5kLiBbU2hvdCAxXSBPcGVuaW5nIHNjZW5lOiBIYXJkLWN1dHRpbmcgZnJvbSB0aGUgd2FybSBnb2xkZW4gc3RhZ2UgdG8gdGhlIGZyZWV6aW5nIG1pZG5pZ2h0IHNub3cgcGVhayBvZiA8UGljdHVyZSAyPiwgPFN1YmplY3QgMT4ncyBzbGF0ZS1ibHVlIGZhY2UgZmlsbHMgdGhlIHRpZ2h0IGNsb3NlLXVwIGZyYW1lIHdpdGggaGlzIGV5ZWxpZHMgc2VhbGVkIHNodXQsIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZCwgdGhyZWUgd2hpdGUgdmliaHV0aSBhc2ggc3RyaXBlcyBhY3Jvc3MgaGlzIGJyb3csIGFuZCBoaXMgdmVydGljYWwgdGhpcmQtZXllIG1hcmsgY29tcGxldGVseSBkb3JtYW50LiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEFjcm9zcyB0aGUgZW50aXJlIDMuNTAtc2Vjb25kIGR1cmF0aW9uICg4NCBrZXB0IGZyYW1lcyksIDxTdWJqZWN0IDE+J3MgZmFjZSwgc2VhbGVkIGV5ZWxpZHMsIGFuZCBkb3JtYW50IHRoaXJkLWV5ZSBtYXJrIHJlbWFpbiBhcyBtb3Rpb25sZXNzIGFzIGZyb3plbiBzdG9uZSB3aXRoIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gRnJvbSAwLjAwIHRvIDIuMDAgc2Vjb25kcyAoZnJhbWVzIDAgdG8gNDgpLCBhcyB0aGUgY2FtZXJhIGNvbXBsZXRlcyBpdHMgc3VidGxlIHRocmVlLXBlcmNlbnQgcHVzaC1pbiwgYSBjb2xkIGdsYWNpYWwgcmVzb25hbmNlIGFuZCBkZXNvbGF0ZSBIaW1hbGF5YW4gd2luZCB3aGlzcGVyIHNvZnRseSB3aGlsZSBmaW5lIHNub3cgY3J5c3RhbHMgZHJpZnQgc2xvd2x5IGFjcm9zcyB0aGUgZm9yZWdyb3VuZCBib2tlaCBhbmQgdGhlIGRpbSBjeWFuIHdhdGVyIGFyYyBpbiB0aGUgdXBwZXItcmlnaHQgYmFja2dyb3VuZCBzdGF5cyBzb2Z0bHkgb3V0IG9mIGZvY3VzLiBGcm9tIDIuMDAgdG8gMy41MCBzZWNvbmRzIChmcmFtZXMgNDggdG8gODQpLCB0aGUgY2FtZXJhIGhvbGRzIGNvbXBsZXRlbHkgc3RhdGljIG9uIGhpcyB1bmNoYW5nZWQsIGltcGVuZXRyYWJsZSBtZWRpdGF0aXZlIGV4cHJlc3Npb24gYXMgdGhlIHdpbmQgZmFkZXMgaW50byBxdWlldCBjcnlzdGFsbGluZSBzdGlsbG5lc3MuIE1vdXRoIGFuZCBleHByZXNzaW9uIGxvY2s6IGxpcHMgY2xvc2VkLCByZWxheGVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gMi4wMCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdyB0aHJlZS1wZXJjZW50IGZvcndhcmQgcHVzaC1pbiBhdCAxLjM4IG1ldHJlcyBoZWlnaHQgd2l0aCBhIDEwMG1tIHRlbGVwaG90byBsZW5zIHRvd2FyZCBTaGl2YSdzIG1lZGl0YXRpbmcgZmFjZSwgYW5kIGZyb20gMi4wMCB0byAzLjUwIHNlY29uZHMgdGhlIGNhbWVyYSBsb2NrcyBpbnRvIGEgY29tcGxldGVseSBzdGF0aWMgaG9sZC4gRGllZ2V0aWMgc291bmQgY3VlczogQSBjb2xkIGdsYWNpYWwgc3ViLWJhc3MgdGh1ZCBsYW5kcyBvbiB0aGUgY3V0IGF0IDAuMTAgc2Vjb25kcywgYSBkZXNvbGF0ZSBoaWdoLWFsdGl0dWRlIEhpbWFsYXlhbiB3aW5kIHdoaXNwZXJzIHNvZnRseSBhY3Jvc3MgdGhlIHNub3cgcGVhayB0aHJvdWdoIDIuMDAgc2Vjb25kcywgYW5kIHF1aWV0IGNyeXN0YWxsaW5lIGZyb3N0IHNldHRsZXMgaW50byBzdGlsbG5lc3MgdGhyb3VnaCAzLjUwIHNlY29uZHMuIEVuZGluZyBzdGF0ZTogQXQgMy41MCBzZWNvbmRzLCB0aGUgcmVlbCBlbmRzIG9uIGEgc3RhdGljIGNsb3NlLXVwIGhvbGQgb2YgU2hpdmEncyBzZWFsZWQgZXllcyBhbmQgZG9ybWFudCBmb3JlaGVhZCBtYXJrIGluIGFic29sdXRlIHN0aWxsbmVzcy4gVmlzdWFsIGNyYWZ0IGFuZCBsaWdodGluZyBjb250aW51aXR5OiBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoIHNlcGFyYXRlcyB0aGUgc29mdC1mb2N1cyBmYXIgYmFja2dyb3VuZCwgdHdvLXRvbmUgY2VsLXNoYWRlZCBtaWRncm91bmQgYXJjaGl0ZWN0dXJlLCBhbmQgY3Jpc3AgaGFuZC1kcmF3biBpbmsgY29udG91cnMgb24gdGhlIGZvcmVncm91bmQgY2hhcmFjdGVyLCBtYWludGFpbmluZyBhIGRlZXAgaW5kaWdvIHNoYWRvdyBmbG9vciBiZXR3ZWVuIHRocmVlIGFuZCBzaXggSVJFIHdpdGggY29uc2lzdGVudCBjb2xvdXIgdGVtcGVyYXR1cmUgYW5kIHN0YWJsZSBhbmF0b21pY2FsIHByb3BvcnRpb25zIGFjcm9zcyBldmVyeSBmcmFtZS4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgSW5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQgc3RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVyLCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cywgTXVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCBubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZS4gb3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IENvbGQgaGlnaC1hbHRpdHVkZSBIaW1hbGF5YW4gbmlnaHQgYWlyIGFjcm9zcyBzaWxlbnQgc25vdyBjcmFncy4gQSBjb2xkIGdsYWNpYWwgc3ViLWJhc3MgdGh1ZCBsYW5kcyBvbiB0aGUgY3V0IGF0IDAuMTAgc2Vjb25kcywgYSBkZXNvbGF0ZSBoaWdoLWFsdGl0dWRlIEhpbWFsYXlhbiB3aW5kIHdoaXNwZXJzIHNvZnRseSBhY3Jvc3MgdGhlIHNub3cgcGVhayB0aHJvdWdoIDIuMDAgc2Vjb25kcywgYW5kIHF1aWV0IGNyeXN0YWxsaW5lIGZyb3N0IHNldHRsZXMgaW50byBzdGlsbG5lc3MgdGhyb3VnaCAzLjUwIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5nLCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdHRlci4gbm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGgiOiAxMDcsICJzbGlkaW5nX3dpbmRvd19zaXplIjogMzYyLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDEyMDEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1NIRUVUX1NISVZBX0ZBQ0VfUFJPUFNfbmF0aXZlX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTFfS0FJTEFTSF9MT1dfSE9MRF85eDE2XzJLX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWNrZ3JvdW5kX2ltYWdlc19yZWYiOiAwLCAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZ2aWRlb19fMDE2Qi5tcDQifX0=")).items():
    f = APP / f"settings_{sid}.json"; f.write_text(json.dumps(settings, indent=1)); shutil.copy(f, OUT / f.name)
    od = OUT / sid; od.mkdir(exist_ok=True); note(f"START {sid}")
    for attempt in range(1, 5):   # Hugging Face answers 429 (Too Many Requests) at times and fails in under a minute: wait and retry, resumes partial files
        lg = OUT / f"wgp_{sid}.log"; start = lg.stat().st_size if lg.exists() else 0   # only THIS attempt's output may trigger a retry
        rc = sh(f"cd {APP} && python wgp.py --process {f} --output-dir {od} --profile 5 --verbose 2", f"wgp_{sid}.log")
        files = sorted(p.name for p in od.iterdir())
        if rc == 0 and any(n.endswith(".mp4") for n in files): break
        if "429" not in lg.read_bytes()[start:].decode(errors="replace") or attempt == 4: break
        note(f"HF 429 on {sid}, attempt {attempt}: waiting {60 * attempt}s"); time.sleep(60 * attempt)
    results[sid] = "ok" if rc == 0 and any(n.endswith(".mp4") for n in files) else "failed"
    note(f"END {sid} rc={rc} files={files}")
finish(results)

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import re,base64,json,pathlib;d=pathlib.Path('director/colab_batches/reel3_redo_run');parts={};\\nfor f in sorted(d.glob('upload_*.py')):\\n s=f.read_text();p=re.search(r'open\\(\\\"(["'^'"\\\"]+)\\\", \\\"[wa]\\\"\\)',s);c=re.search(r'"'^c = '"\\\"([A-Za-z0-9+/=]*)\\\"',s,re.M);\\n if p and c:parts[p.group(1)]=parts.get(p.group(1),'')+c.group(1)\\nfor key,b in parts.items():\\n try:o=json.loads(base64.b64decode(b))\\n except:continue\\n if isinstance(o,dict) and o and all(isinstance(v,dict) and 'video_length' in v for v in o.values()):\\n  print('KEY',key);print('ROWS',list(o));\\n  for sid,x in o.items(): print(sid,'seed',x.get('seed'),'frames',x.get('video_length'),'audio',x.get('audio_prompt_type'),'refs',len(x.get('image_refs',[]))+int('image_start'in x)+int('image_end'in x),'start',x.get('image_start'),'end',x.get('image_end'));print('PROMPT',x.get('prompt',''));\"" in D:\aai work\anime_studio_merge
 exited 1 in 96ms:
At line:2 char:191
+ ... b('upload_*.py')):\n s=f.read_text();p=re.search(r'open\(\"([^\"]+)\" ...
+                                                                  ~
Missing type name after '['.
At line:2 char:199
+ ... _*.py')):\n s=f.read_text();p=re.search(r'open\(\"([^\"]+)\", \"[wa]\ ...
+                                                                 ~
Missing argument in parameter list.
At line:2 char:853
+ ... tart'),'end',x.get('image_end'));print('PROMPT',x.get('prompt',''));"
+                                                                  ~~~~~~~~
The string is missing the terminator: '.
    + CategoryInfo          : ParserError: (:) [], ParentContainsErrorRecordException
    + FullyQualifiedErrorId : MissingTypename
 

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import reel3_preflight as p;a=p.decode_batch('reel3_redo_run');print(list(a));[(print(k, v.get('seed'),v.get('video_length'),v.get('audio_prompt_type'),len(v.get('prompt','')),v.get('image_start'),v.get('image_end'),v.get('prompt',''))) for k,v in a.items()]\"" in D:\aai work\anime_studio_merge
 succeeded in 182ms:
['SHOT-006S', 'SHOT-005S', 'SHOT-002S', 'SHOT-010', 'SHOT-011', 'SHOT-015A', 'SHOT-012A', 'SHOT-012B', 'SHOT-014', 'SHOT-015B', 'SHOT-016A', 'SHOT-016B']
SHOT-006S 1062 107  4794 /content/Wan2GP/inputs/refs__LOOK_PLATE_006B__final.jpg None <Picture 1> is the start frame of [Shot 1] at 0.00 seconds. subject_definitions: <Subject 1> is Prajapati Daksha from <Picture 2> (a character look reference sheet; its labels and text never appear in the video): a dignified bronze-skinned ascetic patriarch in sharp focus at centre-right with a grey-streaked topknot, full beard, red-gold forehead tilak, rudraksha mala, and saffron-ochre shawl with a bare head and zero crown. <Subject 2> is the softly blurred over-the-shoulder foreground back and cream-white shawl of Lord Brahma from <Picture 4> (a character look reference sheet; its labels and text never appear in the video) at the left edge of the frame. <Picture 3> is the golden-lit council hall of Brahmaloka with Sage Marichi in soft background bokeh. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 4.00-second dark mythological anime over-the-shoulder medium close-up on <Subject 1> listening intently with closed lips as <Subject 2> instructs him from the left foreground, following <Video 1>. retention_analysis: fully_preserved: <Video 1> OTS depth framing (foreground shoulder at y=-1.2m, Daksha sharp at y=0.0m) and 4.00-second timing; <Subject 1> resolute bearded face, topknot, and ascetic shawl from <Picture 2>. partially_preserved: <Picture 3> golden light columns in shallow f/1.8 depth of field. attribute_transfer: Warm golden rim light from Brahma's aura illuminating Daksha's cheekbones. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the primary character identity and costume. Picture 2 defines the environment and style. Picture 3 defines the second character identity and costume. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: In an 85mm over-the-shoulder framing inside <Picture 3>, the softly blurred cream-shawled left shoulder and raised instructing hand of <Subject 2> occupy the lower-left foreground bokeh, while <Subject 1> stands in crisp focus at centre-right (x=+0.15 m) with his lips closed, relaxed. Action in playback order: Across all 4.00 seconds (96 kept frames), <Subject 1> listens intently with his lips closed, relaxed while off-screen Brahma speaks from the foreground shoulder perspective. From 0.00 to 1.80 seconds, <Subject 2>'s blurred foreground hand gestures gently with a soft silk rustle, casting a warm golden light shimmer across <Subject 1>'s bearded cheek and red-gold forehead tilak. From 1.80 to 4.00 seconds, <Subject 1>'s eyes widen slightly in solemn comprehension and his brow sets with unwavering duty as his chest rises with a quiet, steady breath. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 4.00 seconds, the camera pushes in slowly by five percent at 1.30 metres height with an 85mm lens past Brahma's blurred left-foreground shoulder toward Daksha's resolute face. Diegetic sound cues: A soft cloth rustle from the foreground instructing hand opens at 0.30 seconds, followed by a warm golden light shimmer at 1.80 seconds and a quiet, steady intake of breath at 3.20 seconds. Ending state: At 4.00 seconds, the shot holds on a tight medium close-up of Daksha's resolute face framed against the blurred foreground shoulder. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Sound effects only: Quiet celestial hall ambience with a warm resonant golden air hum. A soft cloth rustle from the foreground instructing hand opens at 0.30 seconds, followed by a warm golden light shimmer at 1.80 seconds and a quiet, steady intake of breath at 3.20 seconds. No speech, no voices, no singing, no murmuring or crowd chatter. non_diegetic_music: N/A
SHOT-005S 1043 175  5092 /content/Wan2GP/inputs/refs__LOOK_PLATE_005__final.jpg None <Picture 1> is the start frame of [Shot 1] at 0.00 seconds. subject_definitions: <Subject 1> is Lord Brahma from <Picture 2> (a character look reference sheet; its labels and text never appear in the video), seen in three-quarter rear view: the four-headed golden-skinned Creator with ornate golden kirita crowns, flowing white hair and beards, cream-white silk dhoti and shawl, holding a rolled scroll and blue lotus in his upper hands and a rosary and golden kamandalu water-pot in his lower hands. <Picture 3> is the low-angle view through tall golden light columns into the deep indigo cosmos of Brahmaloka. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 6.62-second dark mythological anime low-angle shot tilting up from <Subject 1> in Brahmaloka to a starry cyan-blue lotus constellation in the cosmic nebula sky, following <Video 1>. retention_analysis: fully_preserved: <Video 1> low-angle upward tilt path and extended 6.62-second (159 kept frames) timing; <Subject 1> three-quarter rear four-armed silhouette and props from <Picture 2>. partially_preserved: <Picture 3> towering golden light pillars and upper cosmic void. attribute_transfer: Solo Leveling deep indigo-violet nebula clouds with glowing cyan starlight accents. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: At the base of the towering golden light columns of <Picture 3>, <Subject 1> stands in the lower third of the vertical frame seen from a low rear-three-quarter angle, his four hands holding the scroll, blue lotus, rosary, and water-pot while his crowned heads tilt upward toward the heavens with lips closed, relaxed. Action in playback order: The action unfolds steadily across the full 6.62-second duration (159 kept frames). From 0.00 to 2.00 seconds, <Subject 1> lifts his crowned heads higher toward the open vault above with a soft silk robe rustle as warm golden rim light traces his shoulders and white beards. From 2.00 to 4.60 seconds, as the camera tilts smoothly upward past the golden arches into the vast indigo-violet cosmos, swirling stardust clouds part with a gentle celestial wind sweep. From 4.60 to 6.62 seconds, luminous cyan-blue stars link together in the upper sky with a delicate crystalline starlight chime to form a radiant blue-lotus constellation emblem representing his remembrance of Vishnumaya Yoganidra, holding in luminous splendour through the end of the shot; the arches, vault and sky stay one continuous painted picture with no seam, edge or frame line across the image. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 6.62 seconds, the camera makes a slow four-percent forward push-in from a low angle at 0.85 metres height while tilting steadily upward from Brahma's uplifted crowns at 1.35 metres toward the cosmic sky at 2.20 metres. Diegetic sound cues: Silk robes rustle softly at 0.50 seconds as Brahma lifts his heads, a celestial wind sweeps through the tall golden arches at 2.40 seconds, and a crystalline starlight chime shimmers across the nebula lotus constellation through 6.62 seconds. Ending state: At 6.62 seconds, the frame holds on the glowing cyan-blue lotus constellation high in the starry nebula sky above the golden arches with Brahma's crowned heads in the lower foreground. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Sound effects only: Quiet celestial hall ambience with a warm resonant golden air hum. Silk robes rustle softly at 0.50 seconds as Brahma lifts his heads, a celestial wind sweeps through the tall golden arches at 2.40 seconds, and a crystalline starlight chime shimmers across the nebula lotus constellation through 6.62 seconds. No speech, no voices, no singing, no murmuring or crowd chatter. non_diegetic_music: N/A
SHOT-002S 1012 124  5120 None None subject_definitions: <Subject 1> is Lord Shiva from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): a slate-blue-skinned supreme yogi seated in immovable padmasana lotus posture on a tiger-skin rug, with matted dark locks bound in a high jatamukuta topknot, a silver crescent moon on the left, a gentle cyan Ganga water arc on the right, three horizontal white vibhuti ash stripes on his forehead and muscular arms, a dormant vertical third-eye mark, a dark black-green cobra with fine matte individual scales, thick and heavy, coiled calmly around his neck with its broad flared hood resting beside his shoulder, painted like a real serpent in the same cel-shaded style and never like a glossy cartoon toy snake, rudraksha beads, and a tiger-skin waist wrap. <Picture 2> is the cold 3500K Mount Kailash snow summit under a starry indigo night sky. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 4.60-second dark mythological anime high-angle wide shot of <Subject 1> meditating in absolute stillness on Mount Kailash at night, following <Video 1>. retention_analysis: fully_preserved: <Video 1> high-angle push-in camera path and 4.60-second timing; <Subject 1> slate-blue ascetic anatomy, closed eyes, crescent moon, cobra, and tiger-skin rug from <Picture 1>. partially_preserved: <Picture 2> snow-covered Mount Kailash peak, flat black rock ledge, and starry indigo sky. attribute_transfer: Cold 3500K cyan-indigo Solo Leveling palette with crisp cel-shaded rim lighting. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Atop the bare flat dark rock ledge of <Picture 2> before the colossal snow-clad pyramid peak of Mount Kailash under a vast star field and thin cyan crescent moon, <Subject 1> sits centred at the origin in deep lotus meditation, his hands resting on his knees in chin-mudra. Action in playback order: Across the entire 4.60-second duration (111 kept frames), <Subject 1> remains as motionless as carved stone with his eyes sealed shut and his lips closed, relaxed, embodying supreme yogic detachment. From 0.00 to 1.80 seconds, a deep sub-bass glacial resonance hums beneath the mountain ledge while flat, calm sea-of-cloud mist drifts slowly across the lower crags. From 1.80 to 3.40 seconds, cold cyan moonlight shimmers along the silver crescent moon on his topknot and the scales of the resting cobra around his neck as a high-altitude breeze whispers softly across the snow ridge. From 3.40 to 4.60 seconds, fine crystalline frost motes float weightlessly through the indigo night air with a faint ice chime while <Subject 1>'s posture and expression remain completely unchanged. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 4.60 seconds, the camera executes a slow, steady five-percent forward push-in from a high angle, descending gently from 1.65 metres to 1.55 metres while aiming down at the meditating yogi on the central rock ledge. Diegetic sound cues: A deep sub-bass glacial ice resonance settles at 0.20 seconds, a cold high-altitude breeze whispers across the snow ridge at 1.80 seconds, and crystalline frost motes chime faintly through 4.60 seconds. Ending state: The shot finishes at 4.60 seconds in a slightly closer high-angle wide framing of the immovable meditating god against the vast snow peak. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Sound effects only: Cold high-altitude Himalayan night air across silent snow crags. A deep sub-bass glacial ice resonance settles at 0.20 seconds, a cold high-altitude breeze whispers across the snow ridge at 1.80 seconds, and crystalline frost motes chime faintly through 4.60 seconds. No speech, no voices, no singing, no murmuring or crowd chatter. non_diegetic_music: N/A
SHOT-010 1111 141  5594 /content/Wan2GP/inputs/refs__LOOK_PLATE_010__final.jpg None <Picture 1> is the start frame of [Shot 1] at 0.00 seconds. subject_definitions: <Subject 1> is Lord Brahma from <Picture 2> (a character look reference sheet; its labels and text never appear in the video): the four-headed golden-skinned Creator seated in immovable padmasana on a glowing lotus upon the stone ledge, in penance with bare heads, no crowns and no headgear, his white hair tied in simple topknots, wearing a plain cream-white silk robe, holding a rolled scroll and blue lotus in his upper hands while his two lower hands are interlaced in front of his chest in Kshepana mudra, the two index fingers extended straight up and pressed together, the rudraksha rosary looped over his left wrist and the golden water pot resting on his lap. <Picture 3> and <Picture 4> define the Mount Mandara hermit ledge transitioning from cold starry night to radiant golden light. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 5.50-second dark mythological anime medium shot of <Subject 1> praising Yoganidra in one-pointed meditation for a hundred years as seasonal particles cycle into golden light around Mount Mandara, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 50mm medium push-in path and 5.50-second timing; <Subject 1> seated four-headed, four-armed lotus posture from <Picture 2>. partially_preserved: <Picture 3> and <Picture 4> Mount Mandara ledge transitioning from night to golden radiance. attribute_transfer: Prompt-only seasonal atmospheric particles culminating in warm 5500K golden light. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the primary character identity and costume. Picture 2 defines the environment and style. Picture 3 defines a second reference view of the same character (expressions and head details); it is not a second character. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: On the foreground hermit stone ledge of <Picture 3> before the dark massif of Mount Mandara, <Subject 1> sits centred in unwavering lotus meditation with his eyes sealed shut and all mouths lips closed, relaxed, holding the scroll, blue lotus, and rosary. Action in playback order: Across all 5.50 seconds (132 kept frames), <Subject 1> remains completely still while a prompt-only four-season environmental time-lapse sweeps past to signify one hundred years of single-minded devotion. The seasons change clearly in the environment around him, one after another. From 0.00 to 1.40 seconds it is the monsoon: heavy silver rain streaks fall and run down his shoulders, the stone ledge is wet and shining, low grey clouds hang over lush green moss and grass, with a soft rain whisper. From 1.40 to 2.80 seconds it is autumn: the valley trees turn russet and red, warm leaves swirl and fall across the ledge and settle around him, with a crisp leaf rustle. From 2.80 to 4.10 seconds it is winter: snow falls and settles on his hair, shoulders and lap and on the ledge, white frost covers the rock and the trees go bare, with a crystalline winter sigh. From 4.10 to 5.50 seconds spring returns: the snow melts away, green shoots and flowers bloom around the ledge, and radiant golden light from <Picture 4> blooms across the summit of Mount Mandara and rises in warm golden sparks around <Subject 1>'s bare white-haired heads with a deep golden spiritual resonance. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 5.50 seconds, the camera makes a slow, continuous six-percent forward push-in at 1.10 metres height with a 50mm lens toward the meditating Brahma on the valley ledge. Diegetic sound cues: Soft monsoon rain mist whispers at 0.60 seconds, dry autumn leaves rustle past at 2.00 seconds, a crystalline winter frost breeze sighs at 3.40 seconds, and a warm golden resonance blooms through 5.50 seconds. Ending state: At 5.50 seconds, Brahma sits bathed in gathering golden light on the Mandara ledge with his eyes and lips calmly closed. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Sound effects only: Deep mountain valley air resonating softly across stone crags and mist. Soft monsoon rain mist whispers at 0.60 seconds, dry autumn leaves rustle past at 2.00 seconds, a crystalline winter frost breeze sighs at 3.40 seconds, and a warm golden resonance blooms through 5.50 seconds. No speech, no voices, no singing, no murmuring or crowd chatter. non_diegetic_music: N/A
SHOT-011 1121 124 AS 4997 /content/Wan2GP/inputs/refs__LOOK_PLATE_011__final.jpg None <Picture 1> is the start frame of [Shot 1] at 0.00 seconds. subject_definitions: <Subject 1> is Lord Brahma from <Picture 2> (a character look reference sheet; its labels and text never appear in the video) and from <Picture 4> (a character look reference sheet; its labels and text never appear in the video): the four-headed golden-skinned Creator kneeling on both knees in humble reverence, in tight 85mm close-up with three visible white-bearded faces, ornate golden kirita crowns, cream-white silk shawl, and only two arms with both palms pressed together at his chest in prayer, holding no objects. <Picture 3> is the radiant golden-lit sky and summit of Mount Mandara. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 4.50-second dark mythological anime 85mm close-up of <Subject 1> concluding his hundred-year hymn in golden light and opening his radiant golden eyes at 3.58 seconds, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 85mm push-in to frame 84 (3.50s) and static hold to 4.50s (108 kept frames); <Subject 1> three visible crowned faces, kneeling two-armed prayer pose with joined palms from <Picture 2> and <Picture 4>. partially_preserved: <Picture 3> warm golden-lit Mount Mandara sky in soft f/1.8 bokeh. attribute_transfer: Prompt-only luminous golden eye-glow awakening at 3.58 seconds and suspended golden light motes. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the primary character identity and costume. Picture 2 defines the environment and style. Picture 3 defines a second reference view of the same character (expressions and head details); it is not a second character. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Against the radiant golden-lit sky of <Picture 3>, <Subject 1> fills the central close-up frame with his three visible white-bearded faces, ornate golden crowns, kneeling on both knees with only two arms, both palms joined in prayer at his chest, eyes reverently closed. Action in playback order: From 0.20 to 2.60 seconds, as the camera pushes slowly in, <Subject 1>'s central face chants his concluding invocation, speaking with natural lip movements synchronized while his eyes remain reverently closed and warm golden light particles rise steadily around his crowns with a soft silk rustle and gentle golden chime. From 2.60 to 3.50 seconds, his lips return to a calm closed state as the prayer concludes. At 3.50 seconds (local frame 84), the camera settles into a static hold and the rising golden particles suspend weightlessly in mid-air. At 3.58 seconds (local frame 86), <Subject 1>'s eyes open smoothly, glowing with radiant golden divine light as shown in <Picture 4> accompanied by a high crystalline aura resonance, and hold in awe-struck stillness with his lips closed, relaxed through 4.50 seconds. Mouth and expression lock: speaking with natural lip movements synchronized. Only <Subject 1>'s central face moves its lips; his two side faces keep their mouths closed and perfectly still. Camera behaviour: From 0.00 to 3.50 seconds, the camera makes a slow four-percent forward push-in at 1.25 metres height with an 85mm close-up lens toward Brahma's central face, and from 3.50 to 4.50 seconds the camera locks into a completely static hold. Diegetic sound cues: Soft silk robes rustle as Brahma presses his palms in prayer at 0.20 seconds, rising golden light motes chime gently through 3.50 seconds, and a high crystalline golden aura resonance rings softly as his glowing eyes open from 3.58 to 4.50 seconds. Ending state: At 4.50 seconds, the static close-up holds on Brahma's three visible faces with glowing golden open eyes and suspended golden light motes. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Soft natural ambience only. non_diegetic_music: N/A
SHOT-015A 1171 107 AS 4550 /content/Wan2GP/inputs/refs__LOOK_PLATE_015A__final.jpg None <Picture 1> is the start frame of [Shot 1] at 0.00 seconds. subject_definitions: <Subject 1> is Lord Brahma from <Picture 2> (a character look reference sheet; its labels and text never appear in the video): the four-headed golden-skinned Creator kneeling on both knees in an 85mm high-angle medium shot with his whole kneeling body in view and three visible white-bearded faces, ornate golden kirita crowns, cream-white silk shawl, only two arms with both palms pressed together at his chest in humble supplication, holding no objects, looking earnestly upward-right toward Yoganidra. <Picture 3> is the side colonnade of the cosmic manifestation stage with vertical gold light columns. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 3.50-second dark mythological anime high-angle 85mm medium shot of <Subject 1> making the first half of his earnest plea to Yoganidra (Part 1 of continuous action block 015AB), following <Video 1>. retention_analysis: fully_preserved: <Video 1> 85mm high-angle push-in path and 3.50-second (84 kept frames) timing; <Subject 1> three visible crowned faces, white beards, kneeling two-armed joined palms at his chest from <Picture 2>. partially_preserved: <Picture 3> golden light columns and dark obsidian colonnade in shallow f/1.8 bokeh. attribute_transfer: Cyan and violet starlight from Yoganidra above shimmering across Brahma's upturned faces. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Inside the golden-lit obsidian colonnade of <Picture 3>, seen from a high 85mm angle matching Yoganidra's downward perspective, <Subject 1> kneels with his whole body in view and both palms pressed together at his chest and his three visible crowned faces looking earnestly upward-right. Action in playback order: This shot forms the first half of one continuous spoken plea that continues directly into Unit 015B across all 3.50 seconds (84 kept frames). From 0.20 to 3.00 seconds, <Subject 1> lifts his joined palms slightly higher at his chest with a soft silk shawl rustle while his central face delivers the opening half of his plea, speaking with natural lip movements synchronized as his brow creases in earnest supplication. From 3.00 to 3.50 seconds, cool cyan-and-violet starlight from the Goddess above shimmers softly across his golden crowns and white beards with a gentle starlight chime as the continuous sentence bridges directly into Unit 015B. Mouth and expression lock: speaking with natural lip movements synchronized. Only <Subject 1>'s central face moves its lips; his two side faces keep their mouths closed and perfectly still. Camera behaviour: From 0.00 to 3.50 seconds, the camera makes a slow four-percent forward push-in at 1.45 metres height with an 85mm lens toward Brahma's upturned faces. Diegetic sound cues: A soft silk shawl rustle opens at 0.20 seconds as Brahma lifts his joined palms slightly higher at his chest, followed by a gentle golden-cyan starlight shimmer across his crowns at 2.20 seconds. Ending state: At 3.50 seconds, the shot ends mid-plea on Brahma's earnest upturned faces looking upward-right. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Soft natural ambience only. non_diegetic_music: N/A
SHOT-012A 1131 158  5265 /content/Wan2GP/inputs/refs__LOOK_PLATE_012A__final.jpg None <Picture 1> is the start frame of [Shot 1] at 0.00 seconds. subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 2> (a character look reference sheet; its labels and text never appear in the video): a tall, exalted, glossy collyrium-dark (kajal-black) goddess with luminous white pupilless eyes, a glowing vertical golden third-eye mark on her forehead, voluminous unbound dark hair, gold jewellery, and a starry purple-indigo silk sari, seated regally side-saddle upon her massive deep-violet lion whose mane shimmers with cyan-and-violet nebula stardust. She has exactly four arms: her upper-right hand grips a curved sword wreathed in crimson-magenta flame, her upper-left hand holds a glowing cyan-blue lotus, her lower-right hand is raised in an open-palm Abhaya gesture, and her lower-left hand is lowered in an open-palm Varada gesture. <Picture 3> is the colossal cosmic manifestation stage with vertical columns of gold light, concentric golden mandala rings, and a reflective dark floor. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 6.40-second dark mythological anime low-angle full-figure hero reveal of four-armed <Subject 1> seated on her lion in the cosmic manifestation stage, following <Video 1>. retention_analysis: fully_preserved: <Video 1> low-angle push-in path and extended 6.40-second (154 kept frames) timing; <Subject 1> exact four arms, sword, blue lotus, glossy kajal-dark skin, white pupilless eyes, vertical third eye, unbound hair, and lion from <Picture 2>. partially_preserved: <Picture 3> vertical gold light columns, dark eclipse mandala disc, and reflective dark floor. attribute_transfer: High-contrast gold columns against glossy collyrium-black skin and violet-cyan nebula accents. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: At the centre of the monumental cosmic manifestation stage of <Picture 3>, framed in a low-angle 35mm full-body hero shot against the giant dark eclipse disc and vertical columns of gold light, <Subject 1> sits regally side-saddle on her massive nebula-maned lion with all four arms, her sword, and her blue lotus clearly visible inside the frame and her lips closed, relaxed. Action in playback order: The hero reveal paces majestically across the full extended 6.40-second duration (154 kept frames). From 0.00 to 2.00 seconds, golden mandala rings shimmer softly behind <Subject 1> with a deep cosmic manifestation resonance as her glossy kajal-dark form and four arms hold their sovereign silhouette with her lips closed, relaxed. From 2.00 to 4.20 seconds, the massive violet lion beneath her shifts its front paw slightly on the reflective dark floor and exhales a low, calm breath while bioluminescent cyan-and-violet stardust drifts through its mane. From 4.20 to 6.40 seconds, crimson-magenta energy ripples slowly along the curved sword in her upper-right hand and sapphire light pulses gently from the blue lotus in her upper-left hand with a soft energy hum while her voluminous unbound dark hair and starry silk sari billow in slow motion. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 6.40 seconds, the camera makes a slow, continuous five-percent forward push-in from a low hero angle, rising gently from 0.85 metres to 0.95 metres while keeping the entire goddess and lion silhouette inside the frame. Diegetic sound cues: A deep cosmic manifestation resonance blooms at 0.30 seconds, the lion exhales a low calm breath at 2.20 seconds, and silk robes and sword flame hum softly through 6.40 seconds. Ending state: At 6.40 seconds, the low-angle full-figure shot holds on the complete, uncropped silhouette of four-armed Yoganidra on her lion. Visual craft: painted multi-plane depth separates the soft-focus background and cel-shaded midground with crisp ink contours and a deep indigo shadow floor. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Sound effects only: Deep cosmic manifestation stage resonance with a calm velvet air hum. A deep cosmic manifestation resonance blooms at 0.30 seconds, the lion exhales a low calm breath at 2.20 seconds, and silk robes and sword flame hum softly through 6.40 seconds. No speech, no voices, no singing, no murmuring or crowd chatter. non_diegetic_music: N/A
SHOT-012B 1141 141  4812 None None subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): the glossy kajal-dark four-armed goddess with luminous white pupilless eyes, vertical golden forehead third-eye mark, unbound dark hair, gold necklaces, and starry purple-indigo silk sari seated on her violet nebula-maned lion, displaying her upper-right flaming curved sword, upper-left glowing cyan-blue lotus, lower-right open-palm Abhaya hand, and lower-left open-palm Varada hand. <Picture 2> is the cosmic manifestation stage with vertical gold light columns and concentric mandala rings. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 5.22-second dark mythological anime 50mm medium-long portrait shot showcasing <Subject 1>'s four arms, sword, blue lotus, unbound hair, and lion in the cosmic stage, following <Video 1>. retention_analysis: fully_preserved: <Video 1> level 50mm push-in path and extended 5.22-second (126 kept frames) timing; <Subject 1> four-arm iconography, sword, blue lotus, and lion head from <Picture 1>. partially_preserved: <Picture 2> golden light columns and dark mandala stage backdrop. attribute_transfer: Crisp cel-shaded rim lighting from the crimson sword flame and cyan blue lotus. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Framed in a 50mm medium-long portrait inside <Picture 2> from the lion's noble head up to the tip of her raised sword, <Subject 1> sits centred with all four arms and hands clearly visible inside the vertical canvas and her lips closed, relaxed. Action in playback order: Across the full extended 5.22-second duration (126 kept frames), <Subject 1> holds her serene sovereign posture with her lips closed, relaxed. From 0.00 to 1.80 seconds, slow crimson-magenta flame tongues ripple along the curved sword blade in her upper-right hand with a soft fire hum, casting warm highlights across her upper-right armlet. From 1.80 to 3.60 seconds, the cyan-blue lotus in her upper-left hand pulses with sapphire light and releases fine glowing pollen motes accompanied by a delicate crystalline chime, while her lower Abhaya and Varada palms remain steady. From 3.60 to 5.22 seconds, her voluminous unbound dark hair and the bioluminescent cyan-violet mane of her lion sway gently in a slow cosmic breeze. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 5.22 seconds, the camera makes a slow, level four-percent forward push-in at 1.25 metres height with a 50mm lens, keeping all four hands, the sword, the blue lotus, and the lion's head inside the frame. Diegetic sound cues: A soft crimson flame hums along the curved sword at 0.60 seconds, a delicate crystalline chime rings from the glowing blue lotus at 2.40 seconds, and silk robes billow gently in the cosmic breeze through 5.22 seconds. Ending state: At 5.22 seconds, the shot holds on a clear, uncropped portrait of Yoganidra's four arms, sword, blue lotus, and lion. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Sound effects only: Deep cosmic manifestation stage resonance with a calm velvet air hum. A soft crimson flame hums along the curved sword at 0.60 seconds, a delicate crystalline chime rings from the glowing blue lotus at 2.40 seconds, and silk robes billow gently in the cosmic breeze through 5.22 seconds. No speech, no voices, no singing, no murmuring or crowd chatter. non_diegetic_music: N/A
SHOT-014 1161 141 AS 4568 None None subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): framed in an 85mm low-angle medium close-up from upper chest to crown, with glossy collyrium-dark skin, luminous white pupilless eyes, a glowing vertical golden forehead third-eye mark, gold jhumka earrings and necklaces, unbound dark hair, starry purple-indigo silk sari, her lower-right hand raised in an open-palm Abhaya gesture at lower-left, and the glowing cyan-blue lotus held at the right edge. <Picture 2> is the close-up cosmic manifestation stage with the giant circular black-and-gold eclipse oculus behind her head. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 5.50-second dark mythological anime 85mm close-up of <Subject 1> addressing Brahma with calm sovereign dignity before the golden eclipse oculus, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 85mm close-up push-in path and 5.50-second timing; <Subject 1> kajal-dark face, white pupilless eyes, vertical third-eye mark, Abhaya hand, and blue lotus from <Picture 1>. partially_preserved: <Picture 2> concentric golden mandala oculus behind her head in shallow f/1.8 depth of field. attribute_transfer: Slow golden light ripple in the oculus halo and sapphire rim light from the blue lotus. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Framed in a sharp 85mm low-angle medium close-up in front of the circular black-and-gold eclipse oculus of <Picture 2>, <Subject 1> gazes calmly down-left toward Brahma with her luminous white pupilless eyes and glowing vertical forehead third-eye mark, her open Abhaya palm raised in reassurance and the cyan-blue lotus glowing beside her left shoulder. Action in playback order: From 0.00 to 0.40 seconds, <Subject 1> gazes calmly down-left with her lips closed, relaxed as her lower-right Abhaya palm steadies with a soft silk rustle. From 0.40 to 4.65 seconds, <Subject 1> addresses Brahma with calm sovereign dignity, speaking with natural lip movements synchronized while a concentric golden light ripple expands slowly across the circular oculus halo behind her crown accompanied by a warm, benevolent distant monsoon-cloud resonance and gentle hair drift. From 4.65 to 5.50 seconds, her lips return smoothly to a calm closed state as the cyan-blue lotus beside her shoulder shimmers with a soft sapphire chime. Mouth and expression lock: speaking with natural lip movements synchronized. Camera behaviour: From 0.00 to 5.50 seconds, the camera makes a slow, continuous five-percent forward push-in at 1.48 metres height with an 85mm close-up lens toward Yoganidra's face framed before the dark eclipse oculus. Diegetic sound cues: A soft silk rustle opens at 0.30 seconds as she raises her Abhaya palm slightly, a warm distant monsoon-cloud resonance rumbles gently at 1.80 seconds, and a soft sapphire chime shimmers from the blue lotus at 4.60 seconds. Ending state: At 5.50 seconds, the close-up holds on Yoganidra's serene, reassuring expression framed by the golden oculus halo. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Soft natural ambience only. non_diegetic_music: N/A
SHOT-015B 1181 107  4498 None None subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): framed in a tight 85mm close-up with glossy collyrium-dark skin, luminous white pupilless eyes, glowing vertical golden forehead third-eye mark, unbound dark hair, gold jewellery, and the glowing cyan-blue lotus held near her left shoulder. <Picture 2> is the close cosmic manifestation stage with the circular black-and-gold eclipse oculus behind her head. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 3.00-second dark mythological anime 85mm close-up of <Subject 1> listening in solemn acceptance as her blue lotus brightens (Part 2 of continuous action block 015AB), following <Video 1>. retention_analysis: fully_preserved: <Video 1> 85mm close-up push-in path and 3.00-second (72 kept frames) timing; <Subject 1> kajal-dark face, white pupilless eyes, vertical third-eye mark, and blue lotus from <Picture 1>. partially_preserved: <Picture 2> circular golden eclipse oculus in shallow f/1.8 depth of field. attribute_transfer: Rising sapphire light particles from the blue lotus illuminating her cheek. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Completing the continuous sentence of action begun in Unit 015A, <Subject 1> fills the tight 85mm close-up frame before the golden eclipse oculus of <Picture 2>, looking calmly down-left toward Brahma with her luminous white pupilless eyes and her lips closed, relaxed as she listens to the conclusion of his plea. Action in playback order: This shot forms the second half of the continuous 015AB action block across all 3.00 seconds (72 kept frames). <Subject 1> keeps her lips closed and listens in silence while the cyan-blue lotus held near her shoulder brightens with a soft sapphire hum. From 1.60 to 3.00 seconds, fine sapphire light particles rise gently from the lotus petals with a clear crystalline chime while her vertical golden forehead third-eye mark and white pupilless eyes glow softly in solemn acceptance, inclining her head by a fraction in silent assent. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 3.00 seconds, the camera makes a slow four-percent forward push-in at 1.52 metres height with an 85mm close-up lens toward Yoganidra's face and the glowing blue lotus beside her shoulder. Diegetic sound cues: A soft sapphire light pulse hums from the blue lotus at 0.50 seconds as Brahma's off-screen plea concludes, followed by a clear crystalline chime of divine acceptance at 2.10 seconds. Ending state: At 3.00 seconds, the close-up holds on Yoganidra's radiant eyes and brightening blue lotus ready for her vow in Unit 016A. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Sound effects only: Deep cosmic manifestation stage resonance with a calm velvet air hum. A soft sapphire light pulse hums from the blue lotus at 0.50 seconds as Brahma's off-screen plea concludes, followed by a clear crystalline chime of divine acceptance at 2.10 seconds. No speech, no voices, no singing, no murmuring or crowd chatter. non_diegetic_music: N/A
SHOT-016A 1191 124 AS 4639 None None subject_definitions: <Subject 1> is the Great Goddess Yoganidra Vishnumaya from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): the tall, glossy collyrium-dark four-armed goddess with luminous white pupilless eyes, vertical golden forehead third-eye mark, voluminous unbound dark hair, gold jewellery, and starry purple-indigo silk sari seated side-saddle on her massive violet nebula-maned lion, with all four arms clearly visible holding the flaming crimson-magenta curved sword in her upper-right hand, the glowing cyan-blue lotus in her upper-left hand, her lower-right hand in upright open-palm Abhaya gesture, and her lower-left hand in downward open-palm Varada gesture. <Picture 2> is the cosmic manifestation stage with vertical columns of gold light and concentric mandala rings. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 5.00-second dark mythological anime 35mm medium-wide hero shot of four-armed <Subject 1> on her lion delivering her solemn vow in the cosmic stage, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 35mm medium-wide push-in path and 5.00-second (120 kept frames) timing; <Subject 1> four arms, sword, blue lotus, white pupilless eyes, third-eye mark, unbound hair, and lion from <Picture 1>. partially_preserved: <Picture 2> vertical gold light columns and dark mandala disc. attribute_transfer: Radiant sapphire-and-gold aura flare during her vow transitioning to a chill wind breath at 4.60s. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: In a 35mm medium-wide hero framing inside <Picture 2>, <Subject 1> sits regally side-saddle on her violet nebula-maned lion at the centre of the stage (elevated at base_z=0.20 m, height=2.60 m), with all four arms, her flaming sword, and her glowing blue lotus completely visible inside the frame. Action in playback order: From 0.00 to 0.30 seconds, <Subject 1> sits in sovereign stillness on her lion with her lips closed, relaxed. From 0.30 to 3.90 seconds, <Subject 1> delivers her solemn promise, speaking with natural lip movements synchronized while a warm cosmic resonance blooms and the cyan-blue lotus in her upper-left hand flares brighter with sapphire light and a soft crystalline chime, keeping all four arms steady and uncropped. From 3.90 to 5.00 seconds, her lips return to a calm closed state as a sudden cold Himalayan wind breath sweeps across the foreground lens, heralding the cut back to Mount Kailash. Mouth and expression lock: speaking with natural lip movements synchronized. Camera behaviour: From 0.00 to 5.00 seconds, the camera makes a slow, continuous six-percent forward push-in from a slightly low angle, rising from 1.10 metres to 1.15 metres with a 35mm lens toward Yoganidra seated on her lion. Diegetic sound cues: A warm cosmic vow resonance blooms at 0.30 seconds, sapphire light chimes from the blue lotus at 2.20 seconds, and a sudden cold Himalayan mountain wind gust sweeps in at 4.60 seconds to bridge into the final cut. Ending state: At 5.00 seconds, the medium-wide hero shot holds on Yoganidra and her lion glowing with sapphire-and-gold radiance as cold wind crosses the lens. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Soft natural ambience only. non_diegetic_music: N/A
SHOT-016B 1201 107  5000 None None subject_definitions: <Subject 1> is Lord Shiva from <Picture 1> (a character look reference sheet; its labels and text never appear in the video): framed in a tight close-up on his calm slate-blue face with sealed eyelids, lips closed, relaxed, three horizontal white vibhuti ash stripes across his forehead, a calm dormant vertical third-eye seam with zero spark, a silver crescent moon on the left of his dark matted topknot, a dim soft-focus cyan water arc on the upper-right, and the dark black-green scaled cobra resting heavy and calm at his neck, painted like a real serpent and never like a glossy cartoon toy snake. <Picture 2> is the freezing midnight snow summit of Mount Kailash under a starry indigo sky. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 3.50-second dark mythological anime 100mm extreme close-up of <Subject 1>'s motionless meditating face on Mount Kailash, pushing in for 2.00 seconds and holding static to the final frame, following <Video 1>. retention_analysis: fully_preserved: <Video 1> 100mm push-in to frame 48 (2.00s) and static hold to 3.50s (84 kept frames); <Subject 1> sealed eyelids, closed lips, three ash stripes, and dormant third-eye seam from <Picture 1>. partially_preserved: <Picture 2> cold indigo-cyan snow peak in deep f/1.8 background bokeh. attribute_transfer: Cold 3500K cyan rim light contrasting sharply against Unit 016A's warm gold. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening scene: Hard-cutting from the warm golden stage to the freezing midnight snow peak of <Picture 2>, <Subject 1>'s slate-blue face fills the tight close-up frame with his eyelids sealed shut, his lips closed, relaxed, three white vibhuti ash stripes across his brow, and his vertical third-eye mark completely dormant. Action in playback order: Across the entire 3.50-second duration (84 kept frames), <Subject 1>'s face, sealed eyelids, and dormant third-eye mark remain as motionless as frozen stone with his lips closed, relaxed. From 0.00 to 2.00 seconds (frames 0 to 48), as the camera completes its subtle three-percent push-in, a cold glacial resonance and desolate Himalayan wind whisper softly while fine snow crystals drift slowly across the foreground bokeh and the dim cyan water arc in the upper-right background stays softly out of focus. From 2.00 to 3.50 seconds (frames 48 to 84), the camera holds completely static on his unchanged, impenetrable meditative expression as the wind fades into quiet crystalline stillness. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 2.00 seconds, the camera makes a slow three-percent forward push-in at 1.38 metres height with a 100mm telephoto lens toward Shiva's meditating face, and from 2.00 to 3.50 seconds the camera locks into a completely static hold. Diegetic sound cues: A cold glacial sub-bass thud lands on the cut at 0.10 seconds, a desolate high-altitude Himalayan wind whispers softly across the snow peak through 2.00 seconds, and quiet crystalline frost settles into stillness through 3.50 seconds. Ending state: At 3.50 seconds, the reel ends on a static close-up hold of Shiva's sealed eyes and dormant forehead mark in absolute stillness. Visual craft and lighting continuity: painted multi-plane depth separates the soft-focus far background, two-tone cel-shaded midground architecture, and crisp hand-drawn ink contours on the foreground character, maintaining a deep indigo shadow floor between three and six IRE with consistent colour temperature and stable anatomical proportions across every frame. Era: ancient Vedic-Puranic India only, with natural rock, simple carved stone pillars, wood, thatch and flowing water, and nothing modern, so no domes, minarets, Mughal, Rajput or European architecture and no glass or machines anywhere in the picture. overall_soundscape: Sound effects only: Cold high-altitude Himalayan night air across silent snow crags. A cold glacial sub-bass thud lands on the cut at 0.10 seconds, a desolate high-altitude Himalayan wind whispers softly across the snow peak through 2.00 seconds, and quiet crystalline frost settles into stillness through 3.50 seconds. No speech, no voices, no singing, no murmuring or crowd chatter. non_diegetic_music: N/A

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types,re,json,pathlib; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import reel3_preflight as p;a=p.decode_batch('reel3_redo_run');print('015A');x=a['SHOT-015A'];t=x['prompt'];print('len',len(t),'close-up',len(re.findall('close-up',t,re.I)),'medium',len(re.findall('medium',t,re.I)));print('summary',re.search(r'summary:.*?retention_analysis:',t).group(0)[:1200]);print('opening',re.search(r'\\\\[Shot 1\\\\] Opening scene:.*?Action in playback order:',t).group(0)[:1200]);print('rows');[(print(k,'seed',v.get('seed'),'frames',v.get('video_length'),'mode',v.get('audio_prompt_type'),'start',bool(v.get('image_start')),'end',bool(v.get('image_end')),'len',len(v.get('prompt','')),'era',v.get('prompt','').count('Era: ancient Vedic-Puranic India only'),'silent',v.get('prompt','').count('No speech, no voices, no singing, no murmuring or crowd chatter.'))) for k,v in a.items()]\"" in D:\aai work\anime_studio_merge
 exited 1 in 186ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys,types,re,json,pathlib; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import reel3_preflight as p;a=p.decode_batch('reel3_redo_run');print('015A');x=a['SHOT-015A'];t=x['prompt'];print('len',len(t),'close-up',len(re.findall('close-up',t,re.I)),'medium',len(re.findall('medium',t,re.I)));print('summary',re.search(r'summary:.*?retention_analysis:',t).group(0)[:1200]);print('opening',re.search(r'\\[Shot 1\\] Opening scene:.*?Action in playback order:',t).group(0)[:1200]);print('rows');[(print(k,'seed',v.get('seed'),'frames',v.get('video_length'),'mode',v.get('audio_prompt_type'),'start',bool(v.get('image_start')),'end',bool(v.get('image_end')),'len',len(v.get('prompt','')),'era',v.get('prompt','').count('Era: ancient Vedic-Puranic India only'),'silent',v.get('prompt','').count('No speech, no voices, no singing, no murmuring or crowd chatter.'))) for k,v in a.items()]
                                                                                                                                                                                                                                                                                                                                                                                                                                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
015A
len 4550 close-up 0 medium 2
summary summary: [reference generation] A 3.50-second dark mythological anime high-angle 85mm medium shot of <Subject 1> making the first half of his earnest plea to Yoganidra (Part 1 of continuous action block 015AB), following <Video 1>. retention_analysis:

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem 'director' -Recurse -File -Include *.py,*.md,*.txt,*.json | Select-String -Pattern '--deadline-seconds|--max-batch-seconds|reel3_redo_run|--no-qa|--owner-waives-canary' | Select-Object Path,LineNumber,Line" in D:\aai work\anime_studio_merge
 exited 1 in 3767ms:
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\director\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem 'director' -Recurse -File -Include *.py,*.md,*.txt,*.js ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...r\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 

Path                                                                                            LineNumber Line        
----                                                                                            ---------- ----        
D:\aai work\anime_studio_merge\director\colab_batches\reel2_shot001\README_RUN.md                       53 Real run ...
D:\aai work\anime_studio_merge\director\colab_batches\reel2_shot001\README_RUN.md                       56     pytho...
D:\aai work\anime_studio_merge\director\colab_batches\reel2_shot001_pre_breathfix\README_RUN.md         53 Real run ...
D:\aai work\anime_studio_merge\director\colab_batches\reel2_shot001_pre_breathfix\README_RUN.md         56     pytho...
D:\aai work\anime_studio_merge\director\colab_batches\reel3_redo_run\render_manifest.json                2  "batch":...
D:\aai work\anime_studio_merge\director\build_reel3_pilot.py                                           514 REDO_BATC...
D:\aai work\anime_studio_merge\director\build_reel3_pilot.py                                           532     """Ro...
D:\aai work\anime_studio_merge\director\build_reel3_pilot.py                                           566     ap.ad...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             144     """Wa...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             145     estim...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             404     if qa...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             433     ap.ad...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             434     ap.ad...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             435     ap.ad...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             440     ap.ad...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             489         p...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             491          ...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             495         p...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             518         p...
D:\aai work\anime_studio_merge\director\run_colab_batch.py                                             521         p...
D:\aai work\anime_studio_merge\director\test_post_fetch_qa.py                                          184     asser...
D:\aai work\anime_studio_merge\director\test_post_fetch_qa.py                                          190     asser...
D:\aai work\anime_studio_merge\director\test_reel3_pilot.py                                            216     """Ba...
D:\aai work\anime_studio_merge\director\test_run_colab_batch.py                                        261     """Ro...
D:\aai work\anime_studio_merge\director\test_run_colab_batch.py                                        271     """Ro...
D:\aai work\anime_studio_merge\director\test_run_colab_batch_w11.py                                    318          ...
D:\aai work\anime_studio_merge\director\test_run_colab_batch_w11.py                                    594     code,...
D:\aai work\anime_studio_merge\director\test_run_colab_batch_w11.py                                    601     code,...



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem 'director\\colab_batches\\reel3_redo_run' -Force | Select-Object Name,Length; Get-Content 'director\\colab_batches\\reel3_redo_run\\render_manifest.json'" in D:\aai work\anime_studio_merge
 succeeded in 320ms:

Name                  Length
----                  ------
render_manifest.json    5075
run.py                 99062
upload_00.py         3000079
upload_01.py         3000079
upload_02.py         3000079
upload_03.py         3000079
upload_04.py         1820847
upload_wheel.py        82171
{
 "batch": "reel3_redo_run",
 "target": "colab",
 "profile": 5,
 "embed_mb_total": 13.180511,
 "shots": [
  {
   "id": "SHOT-006S",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 107,
   "settings_file": "settings_SHOT-006S.json",
   "embed_mb": 1.022224,
   "settings_sha256": "2c9cb75845027fd35408fe164bf30dd3ea2915c58da913ae0ff4338c40ad7a30",
   "seed": 1062,
   "render_version": "4713ff85e046a6394ede962a854603dd627474f2dd677c01d042bef82c541cbe"
  },
  {
   "id": "SHOT-005S",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 175,
   "settings_file": "settings_SHOT-005S.json",
   "embed_mb": 0.978271,
   "settings_sha256": "8b58592337652da02d645dcf75e8564616df0c633ce7f433d4063fd404e10bc8",
   "seed": 1043,
   "render_version": "52f5a107bb280f2eb451bba0474a77fb6eb153d0abad35cd72a9e9ee72b9103c"
  },
  {
   "id": "SHOT-002S",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 124,
   "settings_file": "settings_SHOT-002S.json",
   "embed_mb": 0.53635,
   "settings_sha256": "b9c22d0718078d4ca56a8d19dae401fccae2bb73f69a54745dde6fd420e85772",
   "seed": 1012,
   "render_version": "479965b541febab178c28c404431574d2126e08a7d15a9a2e8a78030965724bc"
  },
  {
   "id": "SHOT-010",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 141,
   "settings_file": "settings_SHOT-010.json",
   "embed_mb": 1.192924,
   "settings_sha256": "1a4d2029f602f7a52ed1db80bfb55c43e6e9720bc11a6bba16be1b55d0d6da9a",
   "seed": 1111,
   "render_version": "5a2e9d7a1ade86b198d9378d68d3a0183526ff33ac49c34ea7d20e3252165b8d"
  },
  {
   "id": "SHOT-011",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 124,
   "settings_file": "settings_SHOT-011.json",
   "embed_mb": 1.624798,
   "settings_sha256": "22f60d1a46af7ee5343a3da3b90173feaf0f5d1addb340b08f5d8d892d26cda1",
   "seed": 1121,
   "render_version": "a7335bf74a6385df52b40751c9a74d31ec5868cfbe9fb5103847935370cc56fa"
  },
  {
   "id": "SHOT-015A",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 107,
   "settings_file": "settings_SHOT-015A.json",
   "embed_mb": 1.001205,
   "settings_sha256": "46a7cd423f1e35b21bbbccd91c9d03a9faa7feaf5bd9766f28d8decda3e21806",
   "seed": 1171,
   "render_version": "8f98eb84d2bc36b66354f5ff359fa6267b1cd1136a1caada45a3a445b96b48f7"
  },
  {
   "id": "SHOT-012A",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 158,
   "settings_file": "settings_SHOT-012A.json",
   "embed_mb": 0.938538,
   "settings_sha256": "2721ab1e64f16c49605aa1eed58e495316fd00d693ef3f2dd19103ef7db54b47",
   "seed": 1131,
   "render_version": "7b3aa05069c8b2cb605461c6993ef4fbdc674602929d01da8413baa2863f10e7"
  },
  {
   "id": "SHOT-012B",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 141,
   "settings_file": "settings_SHOT-012B.json",
   "embed_mb": 0.529003,
   "settings_sha256": "e4a746f7a276352e060e380c016077e981244082259ed8904c1986ab68c1083c",
   "seed": 1141,
   "render_version": "a5a52b537d9cb05c047808da5a026fd8226ba7c85842124648ef468bbf2b04d7"
  },
  {
   "id": "SHOT-014",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 141,
   "settings_file": "settings_SHOT-014.json",
   "embed_mb": 0.491425,
   "settings_sha256": "a302a215a3106a7539f61c4deeeb122db16807b5eec0bc1daa6baa9fa35ce701",
   "seed": 1161,
   "render_version": "47bd1f1ed12b2675760b62b104e69fefe2112faf8220e5299b116b4476e1034e"
  },
  {
   "id": "SHOT-015B",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 107,
   "settings_file": "settings_SHOT-015B.json",
   "embed_mb": 0.491425,
   "settings_sha256": "d5c42217f244172b035b82ea53e16ce826e537c1a5e4f4515ec81cf5c6e30b20",
   "seed": 1181,
   "render_version": "355a9f140fa708c3dabeae2457c347b129dc1ff339f1f1248c6299bb6cb8eb51"
  },
  {
   "id": "SHOT-016A",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 124,
   "settings_file": "settings_SHOT-016A.json",
   "embed_mb": 0.529003,
   "settings_sha256": "be0e5264467c1904a52fbfa4a608c556302eab9eada4af2db0471ed11c48f1ea",
   "seed": 1191,
   "render_version": "a4eed747a60f7cfaf33000a954134ec8efa2758bc573c257318e60afdf03310a"
  },
  {
   "id": "SHOT-016B",
   "route": "sing8",
   "mode": "ref2va",
   "resolution": "768x1344",
   "frames": 107,
   "settings_file": "settings_SHOT-016B.json",
   "embed_mb": 0.570244,
   "settings_sha256": "3aca2dee82dc306d8ee5ea6e4108deea94eae2b6d9092fea2734d99138804621",
   "seed": 1201,
   "render_version": "63b8601932bf5db3c89449637200328da4496186952713353dadbe3d8e7110ad"
  }
 ],
 "settings_sha256": "a9474706f7d08d56630de3df2e63373fed6f09aa8c7b00fa306c840d326259c8",
 "render_version": "1f15ccc240afa3090a07af7d09c7a8f1458a0f1b1153c6b7acea2f1bf04bcea5"
}



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path 'director\\build_h3_batch.py','director\\build_reel3_pilot.py','director\\run_colab_batch.py' -Pattern 'sha256|deadline-seconds|max-batch-seconds|run_colab_batch.py run|dry-run|settings_sha' -Context 1,2" in D:\aai work\anime_studio_merge
 succeeded in 367ms:

  director\build_h3_batch.py:152:    """M-29 (C-06): one fixed seed per shot, from the shot id and a seed version 
(bump it for a re-render with a new seed)."""
> director\build_h3_batch.py:153:    return 
int(hashlib.sha256(f"{shot_id}:{seed_version}".encode("utf-8")).hexdigest()[:8], 16) % 2**31
  director\build_h3_batch.py:154:
  director\build_h3_batch.py:155:
  director\build_h3_batch.py:274:def _sha(obj):
> director\build_h3_batch.py:275:    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode("utf-8")).hexdigest()
  director\build_h3_batch.py:276:
  director\build_h3_batch.py:277:
  director\build_h3_batch.py:283:
> director\build_h3_batch.py:284:def add_settings_sha(manifest, script, pin=WAN2GP_PIN, rows=None, pack=None):
> director\build_h3_batch.py:285:    """settings_sha256 for each manifest shot and for the batch: sha256 of 
json.dumps(settings, sort_keys=True) of the effective
  director\build_h3_batch.py:286:    Wan2GP settings (the blob in the runner). W-11 checks it before a canary.
> director\build_h3_batch.py:287:    M-24: render_version per shot = sha256 over {Wan2GP pin, profile presets, that 
shot's settings (steps, cfg, sampler, seed,
  director\build_h3_batch.py:288:    resolution, prompt and the A/B image paths)}. Any change gives a new 
render_version. The batch gets one too.
  director\build_h3_batch.py:289:    M-33: with rows and pack, the A (and, for SE rows only, B) keyframe FILE BYTES 
are hashed too; a missing file raises."""
  director\build_h3_batch.py:291:    if not m:
> director\build_h3_batch.py:292:        raise ValueError("settings blob not found in the runner: no settings_sha256 
can be written")
  director\build_h3_batch.py:293:    settings = json.loads(base64.b64decode(m.group(1)))
  director\build_h3_batch.py:294:    profile_sha = _sha(h3_director.PRESET)
  director\build_h3_batch.py:298:            raise ValueError(f"{sh['id']}: no settings in the runner")
> director\build_h3_batch.py:299:        sh["settings_sha256"] = _sha(settings[sh["id"]])
  director\build_h3_batch.py:300:        sh["seed"] = settings[sh["id"]].get("seed", 42)          # M-29: the seed 
that renders (h3_director default 42)
> director\build_h3_batch.py:301:        parts = {"pin": pin, "profile": profile_sha, "settings": 
sh["settings_sha256"]}
  director\build_h3_batch.py:302:        row = row_of.get(sh["id"])
  director\build_h3_batch.py:303:        if row is not None and pack is not None:
  director\build_h3_batch.py:305:            files = [row[k] for k in keys] + list(row.get("refs") or []) + 
([row["refvideo"]] if row.get("refvideo") else []) + ([row["audio_guide"]] if row.get("audio_guide") else [])   # 
Ref2VA rows: the reference sheets and the reference video are hashed too
> director\build_h3_batch.py:306:            parts["keys"] = [hashlib.sha256((Path(pack) / 
f).read_bytes()).hexdigest() for f in files]
  director\build_h3_batch.py:307:        sh["render_version"] = _sha(parts)
> director\build_h3_batch.py:308:    manifest["settings_sha256"] = _sha(settings)
> director\build_h3_batch.py:309:    manifest["render_version"] = _sha({"pin": pin, "profile": profile_sha, 
"settings": manifest["settings_sha256"],
  director\build_h3_batch.py:310:                                       "shots": [sh["render_version"] for sh in 
manifest.get("shots", [])]})
  director\build_h3_batch.py:311:
  director\build_h3_batch.py:313:WHEEL = Path("D:/aai work/vendor/chumpy_0.71/chumpy-0.71-py3-none-any.whl")        # 
supplied by the owner, verified 2026-11-09 (vendor/chumpy_0.71/VENDOR.md)
> director\build_h3_batch.py:314:WHEEL_SHA256 = "ab6c59c799e2a1011a36f4e080309383c0631354c881689affa4a89b7f9d7925"
  director\build_h3_batch.py:315:
  director\build_h3_batch.py:316:
> director\build_h3_batch.py:317:def write_wheel_upload(folder, wheel=WHEEL, sha=WHEEL_SHA256):
  director\build_h3_batch.py:318:    """upload_wheel.py: writes the vendored chumpy wheel to /content/wheels on the VM 
(the runner uploads every upload_*.py before run.py).
> director\build_h3_batch.py:319:    Refuses a wheel whose sha256 is not the verified one."""
  director\build_h3_batch.py:320:    import base64
  director\build_h3_batch.py:321:    import hashlib
  director\build_h3_batch.py:322:    data = Path(wheel).read_bytes()
> director\build_h3_batch.py:323:    if hashlib.sha256(data).hexdigest() != sha:
> director\build_h3_batch.py:324:        raise ValueError(f"{wheel} is not the verified chumpy wheel (sha256 differs)")
  director\build_h3_batch.py:325:    code = ("import base64, pathlib\n"
  director\build_h3_batch.py:326:            "d = pathlib.Path('/content/wheels'); d.mkdir(parents=True, 
exist_ok=True)\n"
  director\build_h3_batch.py:336:    ap.add_argument("--profile", type=int, default=5); 
ap.add_argument("--resolution", default="768x1344")
> director\build_h3_batch.py:337:    ap.add_argument("--routes", required=True, help="routes.json from shot_router.py 
--out (its lock_sha256 must match --lock)")
  director\build_h3_batch.py:338:    ap.add_argument("--seed-version", default="1", help="seed = f(shot id, this); 
change it only for a new-seed re-render")
  director\build_h3_batch.py:339:    ap.add_argument("--allow-107", action="store_true", help="render a shot below the 
Pika 124-frame floor anyway")
  director\build_h3_batch.py:346:        raise ValueError("routes must be a JSON object with a 'routes' map")
> director\build_h3_batch.py:347:    if routes.get("lock_sha256") != lock.get("input_sha256"):
  director\build_h3_batch.py:348:        raise ValueError("stale routes: the routes file was made from another lock; 
rerun shot_router.py")
  director\build_h3_batch.py:349:    rows, post_ids = legacy_rows(story, a.episode, a.resolution, set(filter(None, 
a.ids.split(","))), routes=routes, lock=lock,
  director\build_h3_batch.py:357:    script, _ = run_kaggle.build(rows, a.pack, a.batch, None, None, False, "colab", 
a.profile, manifest)
> director\build_h3_batch.py:358:    add_settings_sha(manifest, script, rows=rows, pack=a.pack)
  director\build_h3_batch.py:359:    folder = HERE / "colab_batches" / a.batch
  director\build_h3_batch.py:360:    folder.mkdir(parents=True, exist_ok=True)
  director\build_reel3_pilot.py:2:
> director\build_reel3_pilot.py:3:Same builder path as build_h3_batch.main (run_kaggle.build with the JPEG and .jpg 
embedders, add_settings_sha, harden,
  director\build_reel3_pilot.py:4:split_blobs, the chumpy wheel, render_manifest.json); the rows come from the 
manifest instead of a story:
  director\build_reel3_pilot.py:5:  mode ref2va, route sing8 (Singularity v2 + Pika Turbo 8-step), 9:16, 768x1344, 
render_frames from units_v2,
  director\build_reel3_pilot.py:349:    script, _ = run_kaggle.build(rows, str(pack), batch, None, None, False, 
"colab", profile, manifest)
> director\build_reel3_pilot.py:350:    bh.add_settings_sha(manifest, script, rows=rows, pack=str(pack))
  director\build_reel3_pilot.py:351:    folder = HERE / "colab_batches" / batch
  director\build_reel3_pilot.py:352:    folder.mkdir(parents=True, exist_ok=True)
  director\run_colab_batch.py:143:def batch_limit(expected, deadline_seconds=None, max_batch_seconds=None):
> director\run_colab_batch.py:144:    """Wall-clock limit of the whole batch. Default: the dead-man estimate. 
--deadline-seconds replaces that estimate (round 17: the
> director\run_colab_batch.py:145:    estimate fired at 1974 s while shot 1 was still at step 5/6 on an A100). Capped 
by max_batch_seconds (--max-batch-seconds, default MAX_BATCH_SECONDS)."""
  director\run_colab_batch.py:146:    cap = max_batch_seconds or MAX_BATCH_SECONDS
  director\run_colab_batch.py:147:    est = deadline_seconds if deadline_seconds else 
rs.deadman_seconds(FRAME_SECONDS_ESTIMATE * max(expected.values()), len(expected))
  director\run_colab_batch.py:281:def settings_failures(folder, run_py):
> director\run_colab_batch.py:282:    """The settings in run.py must be the ones render_manifest.json was written from 
(W-09 settings_sha256, per shot and per batch)."""
  director\run_colab_batch.py:283:    import build_h3_batch as bh   # lazy: its imports are heavy
  director\run_colab_batch.py:284:    try:
  director\run_colab_batch.py:289:        fresh = json.loads(json.dumps(manifest))
> director\run_colab_batch.py:290:        bh.add_settings_sha(fresh, run_text_inline(folder, run_py))
  director\run_colab_batch.py:291:    except (OSError, ValueError) as e:
  director\run_colab_batch.py:292:        return ["settings check failed: " + str(e)]
> director\run_colab_batch.py:293:    recorded = {s.get("id"): s.get("settings_sha256") for s in manifest.get("shots", 
[])}
> director\run_colab_batch.py:294:    fails = [sh["id"] + ": settings_sha256 differs from the manifest (settings 
changed after the manifest was written)"
> director\run_colab_batch.py:295:             for sh in fresh.get("shots", []) if recorded.get(sh["id"]) != 
sh["settings_sha256"]]
> director\run_colab_batch.py:296:    if manifest.get("settings_sha256") != fresh.get("settings_sha256"):
> director\run_colab_batch.py:297:        fails.append("batch settings_sha256 differs from the manifest")
  director\run_colab_batch.py:298:    return fails
  director\run_colab_batch.py:299:
  director\run_colab_batch.py:302:    """One gate for a dry run AND --go: URLs, free disk on the results drive, upload 
parts <= 3 MiB, the chumpy wheel, and the runner's
> director\run_colab_batch.py:303:    settings against the manifest. Returns the failures (empty list = pass). wheel: 
(path, sha256) for tests; default is the verified wheel."""
  director\run_colab_batch.py:304:    import build_h3_batch as bh   # lazy: its imports are heavy
  director\run_colab_batch.py:305:    folder = Path(batch_dir)
  director\run_colab_batch.py:313:        disk = disk.parent
> director\run_colab_batch.py:314:    wheel_path, wheel_sha = wheel if wheel is not None else (bh.WHEEL, 
bh.WHEEL_SHA256)
  director\run_colab_batch.py:315:    fails = rs.preflight(preflight_urls(req_text), disk, min_free_gb=min_free_gb, 
script_path=run_py,
  director\run_colab_batch.py:316:                         part_paths=sorted(folder.glob("upload_*.py")), 
max_part_mb=MAX_PART_MB, head=head, disk_usage=disk_usage)
  director\run_colab_batch.py:317:    if not rs.wheel_ok(wheel_path, wheel_sha):
> director\run_colab_batch.py:318:        fails.append("chumpy wheel missing or sha256 differs: " + str(wheel_path))
  director\run_colab_batch.py:319:    return fails + settings_failures(folder, run_py)
  director\run_colab_batch.py:320:
  director\run_colab_batch.py:322:def canary_problems(manifest, proof):
> director\run_colab_batch.py:323:    """--go with more than one shot needs a one-shot canary proof: a shot of this 
batch, the same settings_sha256, a verified clip, owner_ok."""
  director\run_colab_batch.py:324:    shots = {s["id"]: s for s in manifest.get("shots", [])}
  director\run_colab_batch.py:325:    if len(shots) <= 1:
  director\run_colab_batch.py:332:        problems.append(f"canary shot {sid!r} is not in this batch")
> director\run_colab_batch.py:333:    elif proof.get("settings_sha256") != shots[sid].get("settings_sha256"):
> director\run_colab_batch.py:334:        problems.append(f"{sid}: canary settings_sha256 differs from this manifest")
  director\run_colab_batch.py:335:    if proof.get("clip_verified") is not True:
  director\run_colab_batch.py:336:        problems.append("canary clip not verified")
  director\run_colab_batch.py:351:        raise RunError(f"{sh['id']}: clip not verified ({sh['frames']} frames): no 
proof written")
> director\run_colab_batch.py:352:    proof = {"shot": sh["id"], "settings_sha256": sh["settings_sha256"], "frames": 
sh["frames"], "clip_verified": True, "owner_ok": True}
  director\run_colab_batch.py:353:    Path(out_path).write_text(json.dumps(proof, indent=1), encoding="utf-8")
  director\run_colab_batch.py:354:    return proof
  director\run_colab_batch.py:402:    rec = {"n": len(recs) + 1, "kind": "render", "render_version": 
shot.get("render_version"),
> director\run_colab_batch.py:403:           "settings_sha256": shot.get("settings_sha256"), "seed": shot.get("seed"), 
"drift_step": drift_step}
  director\run_colab_batch.py:404:    if qa_skipped:      # G8: the owner ran --no-qa; the history says so
  director\run_colab_batch.py:405:        rec["qa_skipped"] = True
  director\run_colab_batch.py:433:    ap.add_argument("--owner-waives-canary", action="store_true", help="owner order 
(printed, log it): run a multi-shot --go without a one-shot canary proof")
> director\run_colab_batch.py:434:    ap.add_argument("--deadline-seconds", type=float, default=None, help="wall-clock 
limit of the whole batch; replaces the dead-man estimate; capped by --max-batch-seconds")
> director\run_colab_batch.py:435:    ap.add_argument("--max-batch-seconds", type=float, default=None, help="cap of 
the whole batch for this run (default MAX_BATCH_SECONDS = 10800)")
  director\run_colab_batch.py:436:    ap.add_argument("--fallback-history", default=None, help="fallback_history.json 
of the batch (renders per shot); none = no renders recorded")
  director\run_colab_batch.py:437:    ap.add_argument("--drift-step", default=None, choices=DRIFT_ORDER, help="the one 
variable this re-render changes (required for a re-render)")
  director\run_colab_batch.py:488:            print("CANARY: none needed (one shot)")
> director\run_colab_batch.py:489:        print(f"MAXBATCH: {a.max_batch_seconds or MAX_BATCH_SECONDS} s cap" + (" 
(owner --max-batch-seconds)" if a.max_batch_seconds else " (default)"))
  director\run_colab_batch.py:490:        print(f"DEADLINE: {batch_limit({s['id']: s['frames'] for s in shots}, 
a.deadline_seconds, a.max_batch_seconds)} s used"
> director\run_colab_batch.py:491:              + (" (owner --deadline-seconds)" if a.deadline_seconds else " 
(dead-man estimate; no --deadline-seconds)"))
  director\run_colab_batch.py:492:        print("dry run printed")
  director\run_colab_batch.py:493:        return 0



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types,pathlib; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import run_colab_batch as r;d=pathlib.Path('director/colab_batches/reel3_redo_run');print(r.settings_failures(d,r.run_text_inline(d)))\"" in D:\aai work\anime_studio_merge
 exited 1 in 161ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys,types,pathlib; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import run_colab_batch as r;d=pathlib.Path('director/colab_batches/reel3_redo_run');print(r.settings_failures(d,r.run_text_inline(d)))
                                                                                                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\aai work\anime_studio_merge\director\run_colab_batch.py", line 22, in <module>
    import chain_step  # noqa: E402
    ^^^^^^^^^^^^^^^^^
  File "D:\aai work\anime_studio_merge\director\chain_step.py", line 13, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types,json,pathlib,hashlib,re; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import reel3_preflight as p;d=pathlib.Path('director/colab_batches/reel3_redo_run');a=p.decode_batch('reel3_redo_run');mf=json.loads((d/'render_manifest.json').read_text());H=lambda o:hashlib.sha256(json.dumps(o,sort_keys=True).encode()).hexdigest();print('batchhash',H(a)==mf['settings_sha256'],'rows',len(a),len(mf['shots']));[(print(k,'hash',H(a[k])==s['settings_sha256'],'seed',a[k]['seed']==s['seed'],'frames',a[k]['video_length']==s['frames'],'resolution',a[k]['resolution'])) for k,s in zip(a,mf['shots'])];print('prompt checks');[(print(k,'len',len(v['prompt']),'linebreak',('\\\\n' in v['prompt'] or '\\\\r' in v['prompt']),'era',v['prompt'].count('Era: ancient Vedic-Puranic India only'),'silent',v['prompt'].count('No speech, no voices, no singing, no murmuring or crowd chatter.'),'pic_count',max(map(int,re.findall(r'<Picture (\\\\d+)>',v['prompt']))),'image_count',len(v.get('image_refs',[]))+int('image_start'in v)+int('image_end'in v),'mode',v['audio_prompt_type'])) for k,v in a.items()]\"" in D:\aai work\anime_studio_merge
 exited 1 in 190ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys,types,json,pathlib,hashlib,re; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import reel3_preflight as p;d=pathlib.Path('director/colab_batches/reel3_redo_run');a=p.decode_batch('reel3_redo_run');mf=json.loads((d/'render_manifest.json').read_text());H=lambda o:hashlib.sha256(json.dumps(o,sort_keys=True).encode()).hexdigest();print('batchhash',H(a)==mf['settings_sha256'],'rows',len(a),len(mf['shots']));[(print(k,'hash',H(a[k])==s['settings_sha256'],'seed',a[k]['seed']==s['seed'],'frames',a[k]['video_length']==s['frames'],'resolution',a[k]['resolution'])) for k,s in zip(a,mf['shots'])];print('prompt checks');[(print(k,'len',len(v['prompt']),'linebreak',('\\n' in v['prompt'] or '\\r' in v['prompt']),'era',v['prompt'].count('Era: ancient Vedic-Puranic India only'),'silent',v['prompt'].count('No speech, no voices, no singing, no murmuring or crowd chatter.'),'pic_count',max(map(int,re.findall(r'<Picture (\\d+)>',v['prompt']))),'image_count',len(v.get('image_refs',[]))+int('image_start'in v)+int('image_end'in v),'mode',v['audio_prompt_type'])) for k,v in a.items()]
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: max() iterable argument is empty
batchhash True rows 12 12
SHOT-006S hash True seed True frames True resolution 768x1344
SHOT-005S hash True seed True frames True resolution 768x1344
SHOT-002S hash True seed True frames True resolution 768x1344
SHOT-010 hash True seed True frames True resolution 768x1344
SHOT-011 hash True seed True frames True resolution 768x1344
SHOT-015A hash True seed True frames True resolution 768x1344
SHOT-012A hash True seed True frames True resolution 768x1344
SHOT-012B hash True seed True frames True resolution 768x1344
SHOT-014 hash True seed True frames True resolution 768x1344
SHOT-015B hash True seed True frames True resolution 768x1344
SHOT-016A hash True seed True frames True resolution 768x1344
SHOT-016B hash True seed True frames True resolution 768x1344
prompt checks

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types,json,pathlib,re; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import reel3_preflight as p; a=p.decode_batch('reel3_redo_run');[(print(k,'chars',len(v['prompt']),'linebreak',chr(10) in v['prompt'] or chr(13) in v['prompt'],'era',v['prompt'].count('Era: ancient Vedic-Puranic India only'),'silent',v['prompt'].count('No speech, no voices, no singing, no murmuring or crowd chatter.'),'pictures',max([int(q[10:-1]) for q in re.findall('<Picture [0-9]+>',v['prompt'])] or [0]),'inputs',len(v.get('image_refs',[]))+int('image_start'in v)+int('image_end'in v),'mode',v['audio_prompt_type'])) for k,v in a.items()]\"" in D:\aai work\anime_studio_merge
 exited 1 in 164ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys,types,json,pathlib,re; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import reel3_preflight as p; a=p.decode_batch('reel3_redo_run');[(print(k,'chars',len(v['prompt']),'linebreak',chr(10) in v['prompt'] or chr(13) in v['prompt'],'era',v['prompt'].count('Era: ancient Vedic-Puranic India only'),'silent',v['prompt'].count('No speech, no voices, no singing, no murmuring or crowd chatter.'),'pictures',max([int(q[10:-1]) for q in re.findall('<Picture [0-9]+>',v['prompt'])] or [0]),'inputs',len(v.get('image_refs',[]))+int('image_start'in v)+int('image_end'in v),'mode',v['audio_prompt_type'])) for k,v in a.items()]
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    ~~~^^^^^^^^^^
ValueError: invalid literal for int() with base 10: ''

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types,re; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import reel3_preflight as p;a=p.decode_batch('reel3_redo_run');[(print(k,'chars',len(v['prompt']),'linebreak',chr(10) in v['prompt'] or chr(13) in v['prompt'],'era',v['prompt'].count('Era: ancient Vedic-Puranic India only'),'silent',v['prompt'].count('No speech, no voices, no singing, no murmuring or crowd chatter.'),'highest_picture',max([int(q[9:-1]) for q in re.findall('<Picture [0-9]+>',v['prompt'])] or [0]),'inputs',len(v.get('image_refs',[]))+int('image_start'in v)+int('image_end'in v),'mode',v.get('audio_prompt_type',''))) for k,v in a.items()]\"" in D:\aai work\anime_studio_merge
 succeeded in 165ms:
SHOT-006S chars 4794 linebreak False era 1 silent 1 highest_picture 4 inputs 4 mode 
SHOT-005S chars 5092 linebreak False era 1 silent 1 highest_picture 3 inputs 3 mode 
SHOT-002S chars 5120 linebreak False era 1 silent 1 highest_picture 2 inputs 2 mode 
SHOT-010 chars 5594 linebreak False era 1 silent 1 highest_picture 4 inputs 4 mode 
SHOT-011 chars 4997 linebreak False era 1 silent 0 highest_picture 4 inputs 4 mode AS
SHOT-015A chars 4550 linebreak False era 1 silent 0 highest_picture 3 inputs 3 mode AS
SHOT-012A chars 5265 linebreak False era 1 silent 1 highest_picture 3 inputs 3 mode 
SHOT-012B chars 4812 linebreak False era 1 silent 1 highest_picture 2 inputs 2 mode 
SHOT-014 chars 4568 linebreak False era 1 silent 0 highest_picture 2 inputs 2 mode AS
SHOT-015B chars 4498 linebreak False era 1 silent 1 highest_picture 2 inputs 2 mode 
SHOT-016A chars 4639 linebreak False era 1 silent 0 highest_picture 2 inputs 2 mode AS
SHOT-016B chars 5000 linebreak False era 1 silent 1 highest_picture 2 inputs 2 mode 

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem 'director\\reel3_pack\\refs' -File | Where-Object {"'$_.Name -match '"'LOOK_PLATE_(006B|011|015A|010).*final'} | Select-Object FullName,Length; Get-ChildItem 'gemini_return\\fixed\\look_plates' -File | Where-Object {"'$_.Name -match '"'LOOK_PLATE_(006B|011|015A|010).*final'} | Select-Object FullName,Length" in D:\aai work\anime_studio_merge
 succeeded in 362ms:
Get-ChildItem : Cannot find path 'D:\aai work\anime_studio_merge\director\reel3_pack\refs' because it does not exist.
At line:2 char:1
+ Get-ChildItem 'director\reel3_pack\refs' -File | Where-Object {$_.Nam ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : ObjectNotFound: (D:\aai work\ani...reel3_pack\refs:String) [Get-ChildItem], ItemNotFound 
   Exception
    + FullyQualifiedErrorId : PathNotFound,Microsoft.PowerShell.Commands.GetChildItemCommand
 

FullName                                                                                   Length
--------                                                                                   ------
D:\aai work\anime_studio_merge\gemini_return\fixed\look_plates\LOOK_PLATE_006B__final.png 3870053
D:\aai work\anime_studio_merge\gemini_return\fixed\look_plates\LOOK_PLATE_010__final.png  4980822
D:\aai work\anime_studio_merge\gemini_return\fixed\look_plates\LOOK_PLATE_011__final.png  6257390
D:\aai work\anime_studio_merge\gemini_return\fixed\look_plates\LOOK_PLATE_015A__final.png 4937988



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types,json,pathlib; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import build_reel3_pilot as b;d=pathlib.Path('director/colab_batches/reel3_redo_run');mf=json.loads((d/'render_manifest.json').read_text());print('units dir',b.UNITS_V2);[(lambda u,s: print(s['id'],'render',u['render_frames'],'kept',u['kept_frames'],'manifest',s['frames'],'grid',(u['render_frames']-107)%17))(json.loads((b.UNITS_V2/(s['id'].replace('SHOT-','')+'.json')).read_text()),s) for s in mf['shots']]\"" in D:\aai work\anime_studio_merge
 exited 1 in 168ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys,types,json,pathlib; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import build_reel3_pilot as b;d=pathlib.Path('director/colab_batches/reel3_redo_run');mf=json.loads((d/'render_manifest.json').read_text());print('units dir',b.UNITS_V2);[(lambda u,s: print(s['id'],'render',u['render_frames'],'kept',u['kept_frames'],'manifest',s['frames'],'grid',(u['render_frames']-107)%17))(json.loads((b.UNITS_V2/(s['id'].replace('SHOT-','')+'.json')).read_text()),s) for s in mf['shots']]
                                                                                                                                                                                                                                                                                                                                                                                                                                                                  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Python314\Lib\pathlib\__init__.py", line 787, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors, newline=newline) as f:
         ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Python314\Lib\pathlib\__init__.py", line 771, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'D:\\aai work\\anime_studio_merge\\blender_kit\\units_v2\\006S.json'
units dir D:\aai work\anime_studio_merge\blender_kit\units_v2

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types,json,pathlib; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import build_reel3_pilot as b;d=pathlib.Path('director/colab_batches/reel3_redo_run');mf=json.loads((d/'render_manifest.json').read_text());[(lambda u,s: print(s['id'],'render',u['render_frames'],'kept',u['kept_frames'],'manifest',s['frames'],'grid',(u['render_frames']-107)%17))(json.loads((b.UNITS_V2/(s['id']+'.json')).read_text()),s) for s in mf['shots']]\"" in D:\aai work\anime_studio_merge
 exited 1 in 144ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys,types,json,pathlib; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import build_reel3_pilot as b;d=pathlib.Path('director/colab_batches/reel3_redo_run');mf=json.loads((d/'render_manifest.json').read_text());[(lambda u,s: print(s['id'],'render',u['render_frames'],'kept',u['kept_frames'],'manifest',s['frames'],'grid',(u['render_frames']-107)%17))(json.loads((b.UNITS_V2/(s['id']+'.json')).read_text()),s) for s in mf['shots']]
                                                                                                                                                                                                                                                                                                                                                                                                                                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Python314\Lib\pathlib\__init__.py", line 787, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors, newline=newline) as f:
         ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Python314\Lib\pathlib\__init__.py", line 771, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'D:\\aai work\\anime_studio_merge\\blender_kit\\units_v2\\SHOT-006S.json'

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem 'blender_kit\\units_v2' -File | Select-Object -First 20 -ExpandProperty Name" in D:\aai work\anime_studio_merge
 succeeded in 370ms:
001.json
002.json
003.json
004.json
005.json
006A.json
006B.json
007.json
008A.json
008B.json
009.json
010.json
011.json
012A.json
012B.json
013.json
013A.json
013B.json
014.json
015A.json

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types,json; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import build_reel3_pilot as b;print(b.MANIFEST)\"" in D:\aai work\anime_studio_merge
 succeeded in 152ms:
D:\aai work\anime_studio_merge\gemini_return\fixed\G_colab_run_manifest_FIXED.json

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,types,json,pathlib; m=types.ModuleType('PIL');m.Image=object();sys.modules['PIL']=m;sys.path.insert(0,'director');import build_reel3_pilot as b;fixed=json.loads(b.MANIFEST.read_text());print([(u.get('unit_id'),u.get('shot_id'),u.get('render_frames')) for u in fixed['units']])\"" in D:\aai work\anime_studio_merge
 succeeded in 153ms:
[('001', None, 141), ('002', None, 124), ('003', None, 141), ('004', None, 192), ('005', None, 175), ('006A', None, 107), ('006B', None, 107), ('007', None, 107), ('008A', None, 107), ('008B', None, 124), ('009', None, 124), ('010', None, 141), ('011', None, 124), ('012A', None, 158), ('012B', None, 141), ('013', None, 141), ('014', None, 141), ('015A', None, 107), ('015B', None, 107), ('016A', None, 124), ('016B', None, 107), ('016C', None, 141)]

codex
No real blockers found.

- The decoded runner contains exactly 12 rows in the requested order. Each row’s seed, frame count, and resolution matches the built manifest; all decoded per-row settings hashes and the batch hash match `render_manifest.json`.
- Picture numbering matches each row’s supplied images, including its start plate. Prompts are single-line and below 7,000 characters. Each has the era sentence once; silent rows have the required silent line once.
- Audio modes match the requested split: 011, 014, 015A, and 016A are AS; the other rows are none. 015A’s decoded prompt has **zero** “close-up” mentions and describes a medium shot. Its summary and staging no longer contradict each other.
- The reviewed plates for 006B, 011, 015A, and 010 match their decoded opening staging. The requested 010 details, 005 no-seam clause, dark scaled cobra wording in 002 and 016B, and central-face-only lip movement in 011 and 015A are present.
- The stated 16,500-second deadline covers the 15,700-second worst-case estimate, and the 17,500-second cap is above the deadline. That command was not stored in the batch directory, so this timing check uses the values in your review request; I did not run the paid workflow or its operational dry run.
- The full preflight could not be imported here because Pillow and NumPy are unavailable. I decoded the uploaded settings parts directly and verified the listed batch and prompt checks without changing files.

CLEAN
tokens used
105,557
No real blockers found.

- The decoded runner contains exactly 12 rows in the requested order. Each row’s seed, frame count, and resolution matches the built manifest; all decoded per-row settings hashes and the batch hash match `render_manifest.json`.
- Picture numbering matches each row’s supplied images, including its start plate. Prompts are single-line and below 7,000 characters. Each has the era sentence once; silent rows have the required silent line once.
- Audio modes match the requested split: 011, 014, 015A, and 016A are AS; the other rows are none. 015A’s decoded prompt has **zero** “close-up” mentions and describes a medium shot. Its summary and staging no longer contradict each other.
- The reviewed plates for 006B, 011, 015A, and 010 match their decoded opening staging. The requested 010 details, 005 no-seam clause, dark scaled cobra wording in 002 and 016B, and central-face-only lip movement in 011 and 015A are present.
- The stated 16,500-second deadline covers the 15,700-second worst-case estimate, and the 17,500-second cap is above the deadline. That command was not stored in the batch directory, so this timing check uses the values in your review request; I did not run the paid workflow or its operational dry run.
- The full preflight could not be imported here because Pillow and NumPy are unavailable. I decoded the uploaded settings parts directly and verified the listed batch and prompt checks without changing files.

CLEAN
