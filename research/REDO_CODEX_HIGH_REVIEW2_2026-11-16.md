OpenAI Codex v0.163.0
--------
workdir: D:\aai work\anime_studio_merge
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a1e41c-551a-7b81-95d2-5cd995770b42
--------
user
SECOND REVIEW after repairs. Previous findings handled: (1) deadline now 14500 s / cap 15500 s; (3) 015A prompt changed to a medium shot with the whole kneeling body (plate matches); 011 plate file gemini_return/fixed/look_plates/LOOK_PLATE_011__final.png is a TIGHT close-up (mtime 16:12, check the actual pixels if you can; the audit note was stale) and 010 plate shows interlaced hands with index fingers up (Kshepana); (4) an era sentence is now in all 12 rows before overall_soundscape; (2),(5): --no-qa and --owner-waives-canary and the Fable advisor and the owner's plate approval are asked at the END by design, not blockers for this review. Re-decode the rebuilt batch and re-check everything again, strictly, especially the new era sentence (does it break any check or the one-line rule, is it present exactly once), the 015A text, picture numbering, audio modes, deadline vs 12 rows. Then give: real blockers first; CLEAN only if none.

Read-only HIGH-effort final review before a paid A100 run. Repo D:\aai work\anime_studio_merge. Batch: director/colab_batches/reel3_redo_run (12 rows: SHOT-006S, 005S, 002S, 010, 011, 015A, 012A, 012B, 014, 015B, 016A, 016B) built by director/build_reel3_pilot.py (--redo plan), checked by director/reel3_preflight.py, tests director/test_reel3_pilot.py and test_run_colab_batch*.py. Inputs: gemini_return/fixed/prompts/*.txt (final prompts, see research/BEFORE_ADVISOR_PACKAGE_2026-11-16.md), plates gemini_return/fixed/look_plates/LOOK_PLATE_{006B,011,015A,010,012A,...}__final.png, Shiva sheets in C:/Users/Satvik/reel3_masters/sheets_native_clean, refs copied into reel3_pack/refs.
Read research/REEL4_LESSONS_FROM_REEL3_2026-11-16.md (29 mistakes) and research/MISTAKES_AND_LESSONS.md and the H3 guide research/MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md. Decode the real rows (python -c "import sys;sys.path.insert(0,'director');import reel3_preflight as p;a=p.decode_batch('reel3_redo_run');..."; the settings blob is split into upload parts) and check EVERY row against the mistakes list: (1) row id/seed/frames vs units_v2 render_frames and the 107+17k grid; (2) picture numbering after the start-frame shift, Subject definitions pointing at the right Picture, sheet clause on the right picture; (3) start/end frames exactly 768:1344 and the right unit's plate; the plate and the prompt Opening scene must agree on who is foreground/background, pose, props, shot size (known fixed: 006B, 011, 015A, 010); (4) audio modes: 011 014 015A 016A = AS with the EN wav (silent for narrator parts as spec'd), all others none; (5) silent rows carry 'No speech, no voices, no singing, no murmuring or crowd chatter.' once, one-line prompt <= 7000 chars; (6) multi-face Brahma speaking rows (011, 015A) say only the central face moves its lips; (7) 010 prompt: no crowns, four clear seasons, Kshepana, water pot; 005 no-seam clause; 002 and 016B dark scaled cobra wording; (8) anything in the prompts that violates the H3 guide; (9) era problems: any wording that invites domes, palaces, Mughal or modern items in a Puranic scene (list them even if the owner accepted them for Reel 3); (10) runner: settings check, deadline 10300 s vs 12 rows (first shot about 1400 s, others 550-1300 s), the dry-run flags. Report real blockers first with file:line and a concrete failure scenario, then lower-severity items, then say CLEAN only if there is no blocker.

codex
I’m applying the code review skill for a strict read-only pass. I’ll re-decode the built batch and inspect the prompts, plates, runner, and test coverage against the listed lessons.
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -Raw 'C:\\Users\\Satvik\\.codex\\plugins\\cache\\ponytail\\ponytail\\5.3.3\\skills\\ponytail-review\\SKILL.md'" in D:\aai work\anime_studio_merge
 succeeded in 315ms:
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


exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Location; rg --files -g 'AGENTS.md' -g 'reel3_preflight.py' -g 'build_reel3_pilot.py' -g 'test_reel3_pilot.py' -g 'test_run_colab_batch*' -g 'REEL4_LESSONS_FROM_REEL3_2026-11-16.md' -g 'MISTAKES_AND_LESSONS.md' -g 'MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md' -g 'BEFORE_ADVISOR_PACKAGE_2026-11-16.md' -g 'units_v2*' -g 'reel3_redo_run/**' -g 'LOOK_PLATE_*__final.png'" in D:\aai work\anime_studio_merge
 exited 1 in 2419ms:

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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-ChildItem -Force | Select-Object Mode,Name; Get-ChildItem -Path . -Filter AGENTS.md -Recurse -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName' in D:\aai work\anime_studio_merge
 exited 1 in 367ms:

Mode   Name                                      
----   ----                                      
d----- .claude                                   
d----- .edit_runner_backup_dvoice                
d----- .githooks                                 
d----- .pytest_cache                             
d----- assets                                    
d----- blender_kit                               
d----- checklists                                
d----- core                                      
d----- director                                  
d----- docs                                      
d----- flow                                      
d----- gemini_pack_reel3                         
d----- gemini_return                             
d----- h3                                        
d----- ledgers                                   
d----- reel3_masters                             
d----- reel3_pack                                
d----- reel3_pilot_clips                         
d----- reel3_results                             
d----- res                                       
d----- research                                  
d----- score                                     
d----- stories                                   
d----- styles                                    
d----- tools                                     
d----- ui                                        
d----- voice_research                            
d----- voice_system                              
d----- x                                         
-a-h-- .git                                      
-a---- .gitignore                                
-a---- blot.md                                   
-a---- CHECKLIST_ARCHITECTURE_2026-11-07.md      
-a---- CLAUDE.md                                 
-a---- GEMINI_PACK_REEL3_2026-11-15.zip          
-a---- GEMINI_PACK_REEL3_ALL_IN_ONE_2026-11-15.md
-a---- HANDOFF_2026-11-05.md                     
-a---- HANDOFF_2026-11-05_2345.md                
-a---- HANDOFF_2026-11-07.md                     
-a---- HANDOFF_2026-11-10.md                     
-a---- HANDOFF_2026-11-15_REEL3.md               
-a---- MASTER_PROMPT_v2.1_CHANGES.md             
-a---- MISTAKES_AND_LESSONS.md                   
-a---- OPEN_QUESTIONS.md                         
-a---- PROJECT_LOG.md                            
-a---- README.md                                 
-a---- reel2_voice_new_check.json                
-a---- STATUS.md                                 
-a---- ui_8765.err.log                           
-a---- ui_8765.out.log                           



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-ChildItem director -Recurse -File | Where-Object {$_.Name -match '"'reel3_preflight|build_reel3_pilot|test_reel3_pilot|test_run_colab_batch'} | Select-Object -ExpandProperty FullName; Get-ChildItem research -File | Where-Object {"'$_.Name -match '"'REEL4_LESSONS|MINIMAX_H3|BEFORE_ADVISOR'} | Select-Object -ExpandProperty FullName; Get-ChildItem director\\colab_batches\\reel3_redo_run -Force | Select-Object Mode,Name,Length,LastWriteTime" in D:\aai work\anime_studio_merge
 succeeded in 406ms:
D:\aai work\anime_studio_merge\director\build_reel3_pilot.py
D:\aai work\anime_studio_merge\director\reel3_preflight.py
D:\aai work\anime_studio_merge\director\test_reel3_pilot.py
D:\aai work\anime_studio_merge\director\test_run_colab_batch.py
D:\aai work\anime_studio_merge\director\test_run_colab_batch_w11.py
Get-ChildItem : Access to the path 'D:\aai work\anime_studio_merge\director\.pytest_cache' is denied.
At line:2 char:1
+ Get-ChildItem director -Recurse -File | Where-Object {$_.Name -match  ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (D:\aai work\ani...r\.pytest_cache:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 
D:\aai work\anime_studio_merge\director\__pycache__\build_reel3_pilot.cpython-314.pyc
D:\aai work\anime_studio_merge\research\BEFORE_ADVISOR_PACKAGE_2026-11-16.md
D:\aai work\anime_studio_merge\research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md
D:\aai work\anime_studio_merge\research\REEL4_LESSONS_FROM_REEL3_2026-11-16.md

Mode   Name                  Length LastWriteTime      
----   ----                  ------ -------------      
-a---- render_manifest.json    5075 16-11-2026 16:56:05
-a---- run.py                 99058 16-11-2026 16:56:05
-a---- upload_00.py         3000079 16-11-2026 16:56:05
-a---- upload_01.py         3000079 16-11-2026 16:56:05
-a---- upload_02.py         3000079 16-11-2026 16:56:05
-a---- upload_03.py         3000079 16-11-2026 16:56:05
-a---- upload_04.py         1820847 16-11-2026 16:56:05
-a---- upload_wheel.py        82171 16-11-2026 16:56:05



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -Raw research\\REEL4_LESSONS_FROM_REEL3_2026-11-16.md; Get-Content -Raw MISTAKES_AND_LESSONS.md" in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -Raw research\\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md" in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -Raw director\\reel3_preflight.py" in D:\aai work\anime_studio_merge
 succeeded in 0ms:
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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -Raw research\\BEFORE_ADVISOR_PACKAGE_2026-11-16.md; Get-ChildItem gemini_return\\fixed\\prompts -File | Select-Object Name,Length,LastWriteTime" in D:\aai work\anime_studio_merge
 succeeded in 318ms:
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


Name                      Length LastWriteTime      
----                      ------ -------------      
001.txt                     5119 15-11-2026 19:53:40
002.txt                     4803 16-11-2026 16:03:28
003.txt                     4657 16-11-2026 04:57:25
004.txt                     4982 16-11-2026 04:57:27
005.txt                     4715 16-11-2026 16:00:53
006A.txt                    4726 15-11-2026 19:53:40
006B.txt                    4417 16-11-2026 04:57:26
007.txt                     4548 16-11-2026 04:57:26
008A.txt                    4144 15-11-2026 19:53:40
008B.txt                    4666 15-11-2026 19:53:40
009.txt                     4274 15-11-2026 19:53:40
010.txt                     5217 16-11-2026 16:21:19
011.txt                     4723 16-11-2026 04:57:27
011_audio.txt               4685 16-11-2026 12:36:19
012A.txt                    4888 16-11-2026 01:54:28
012B.txt                    4495 16-11-2026 01:54:29
013.txt                     5020 16-11-2026 02:07:38
013_audio.txt               5041 16-11-2026 12:36:18
014.txt                     4621 16-11-2026 01:54:29
014_audio.txt               4316 16-11-2026 01:54:30
014_audio_presetsound.txt   4231 15-11-2026 19:53:40
015A.txt                    4266 16-11-2026 02:07:49
015AB.txt                   4243 15-11-2026 19:53:40
015AB_audio.txt             4074 15-11-2026 19:53:40
015A_audio.txt              4235 16-11-2026 16:54:04
015B.txt                    4181 16-11-2026 05:03:56
015B_audio.txt              3884 16-11-2026 05:03:58
016A.txt                    4693 16-11-2026 01:54:32
016A_audio.txt              4387 16-11-2026 01:54:32
016B.txt                    4683 16-11-2026 16:03:29
016C.txt                    6215 16-11-2026 16:01:53
016C_NOTES.md               2987 16-11-2026 01:33:52



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path director\\reel3_preflight.py -Pattern '"'^def |argparse|deadline|dry|no-qa|owner-waives|decode_batch|settings|one.line|7000|768|1344'"' -Context 1,2; Select-String -Path director\\build_reel3_pilot.py -Pattern '"'^def |deadline|no-qa|owner-waives|silent|ERA|era|picture|seed|render_frames'"' -Context 1,2" in D:\aai work\anime_studio_merge
 succeeded in 460ms:

  director\reel3_preflight.py:4:Local only: reads files and runs ffprobe. No network, no render, no spend.
> director\reel3_preflight.py:5:Checks per unit: C1 frames (manifest = units_v2 = ffprobe, 107+17k grid, 768x1344 at 
24 fps), C2 files (images under
  director\reel3_preflight.py:6:reel3_masters, prompts, audio, reference clip), C3 image count = highest <Picture N> 
in the prompt (no look_plate named),
> director\reel3_preflight.py:7:C4 prompt bytes (no CR/LF, <= 7000 chars, Video 1, Picture 1, Sound effects only:, no 
speaker ids, language tags or <d>),
> director\reel3_preflight.py:8:C5 settings = the director's sing8 settings (manifest settings block; audio_shift 5 is 
a known-wrong field and fails),
  director\reel3_preflight.py:9:C6 reference clip is video-only.
  director\reel3_preflight.py:10:"""
  director\reel3_preflight.py:24:VOICE = ROOT / "voice_system"
> director\reel3_preflight.py:25:MAX_CHARS = 7000
  director\reel3_preflight.py:26:SPEAKER = re.compile(r"\bspeaker\s*_?\s*\d*\b|\bSPEAKER_\d+\b|\bS\d+:", re.I)
  director\reel3_preflight.py:27:LANG = re.compile(r"\[(en|hi|mr)\]|\b(en|hi|mr)-IN\b|\blang(?:uage)?\s*[:=]", re.I)
  director\reel3_preflight.py:28:PICTURE = re.compile(r"<Picture (\d+)>")
> director\reel3_preflight.py:29:EXPECT = {"steps": hd.TURBO["sing8"][1], "sampler": "euler", "flow_shift": 12, 
"guidance": 1, "fps": 24, "resolution": "768x1344"}
  director\reel3_preflight.py:30:EXPECT_VPT = hd.PRESET["ref2va"][2] + "V-U"   # director: I + V-U = IV-U
> director\reel3_preflight.py:31:CHECKS = ["C1 frames", "C2 files", "C3 refs", "C4 prompt", "C5 settings", "C6 
video-only", "C7 sheet"]
  director\reel3_preflight.py:32:
  director\reel3_preflight.py:33:
> director\reel3_preflight.py:34:def probe(path):
  director\reel3_preflight.py:35:    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
  director\reel3_preflight.py:36:                          
"stream=codec_type,nb_read_frames,width,height,r_frame_rate", "-of", "json", str(path)],
  director\reel3_preflight.py:45:
> director\reel3_preflight.py:46:def check_frames(u, v2, clip):
  director\reel3_preflight.py:47:    f = []
  director\reel3_preflight.py:48:    if u["render_frames"] != v2["render_frames"]:
  director\reel3_preflight.py:56:        f.append(f"ffprobe {clip['frames']} frames != render {r}")
> director\reel3_preflight.py:57:    if clip["wh"] != (768, 1344) or clip["fps"] != "24/1":
> director\reel3_preflight.py:58:        f.append(f"clip is {clip['wh']} at {clip['fps']}: want 768x1344 at 24/1")
  director\reel3_preflight.py:59:    return f
  director\reel3_preflight.py:60:
  director\reel3_preflight.py:61:
> director\reel3_preflight.py:62:def check_files(u, fixed_dir):
  director\reel3_preflight.py:63:    f = []
  director\reel3_preflight.py:64:    for key in ("prompt_file", "prompt_audio_file"):
  director\reel3_preflight.py:79:
> director\reel3_preflight.py:80:def prompt_text(u, fixed_dir):
  director\reel3_preflight.py:81:    return (fixed_dir / u["prompt_file"]).read_text(encoding="utf-8") if 
u.get("prompt_file") else ""
  director\reel3_preflight.py:82:
  director\reel3_preflight.py:83:
> director\reel3_preflight.py:84:def check_refs(u, fixed_dir):
  director\reel3_preflight.py:85:    f = []
  director\reel3_preflight.py:86:    if any("look_plate" in n for n in u["images"]):
  director\reel3_preflight.py:93:
> director\reel3_preflight.py:94:def check_prompt(path, need_sfx=True):
  director\reel3_preflight.py:95:    raw = Path(path).read_bytes()
  director\reel3_preflight.py:96:    f = []
  director\reel3_preflight.py:114:
> director\reel3_preflight.py:115:def check_sheet_manifest(u, fixed_dir):
  director\reel3_preflight.py:116:    """C7 on a manifest unit: the prompt the unit uses (audio prompt for kept-audio 
units) carries the sheet clause for its SHEET_/KAMADEVA_ pictures."""
  director\reel3_preflight.py:117:    key = "prompt_audio_file" if u.get("audio_mode", "none") != "none" and 
u.get("prompt_audio_file") else "prompt_file"
  director\reel3_preflight.py:123:
> director\reel3_preflight.py:124:def check_prompts(u, fixed_dir):
  director\reel3_preflight.py:125:    f = []
  director\reel3_preflight.py:126:    for key in ("prompt_file", "prompt_audio_file"):
  director\reel3_preflight.py:134:
> director\reel3_preflight.py:135:def check_settings(m, u):
  director\reel3_preflight.py:136:    f = []
> director\reel3_preflight.py:137:    s = m["settings"]
  director\reel3_preflight.py:138:    for k, want in EXPECT.items():
  director\reel3_preflight.py:139:        if s.get(k) != want:
  director\reel3_preflight.py:147:
> director\reel3_preflight.py:148:def check_c6(mode, clip, wav, render):
  director\reel3_preflight.py:149:    """Mode-aware clip check. none: video-only clip. KS: the clip's audio stream 
within 1 frame of the video.
  director\reel3_preflight.py:150:    AS: video-only clip and the unit wav exists, is 24 kHz mono and has 
render_frames*1000 samples."""
  director\reel3_preflight.py:170:
> director\reel3_preflight.py:171:def probe_av(path):
  director\reel3_preflight.py:172:    """probe() plus the audio and video stream durations (seconds)."""
  director\reel3_preflight.py:173:    out = probe(path)
  director\reel3_preflight.py:180:
> director\reel3_preflight.py:181:def check_take(t, m):
  director\reel3_preflight.py:182:    """One pilot take (build_reel3_pilot.PILOT3): the same checks, on the pack files 
the batch uses."""
  director\reel3_preflight.py:183:    unit = t["unit"]
  director\reel3_preflight.py:203:           + ([f"{t['prompt']} (audio): {x}" for x in bp.check_audio_prompt(raw, 
preset_sound=bp.is_preset(t["prompt"]))] if mode != "none" and raw else []),
> director\reel3_preflight.py:204:           "C5 settings": check_settings(m, u),
  director\reel3_preflight.py:205:           "C6 video-only": check_c6(mode, clip, wav, render),
  director\reel3_preflight.py:206:           "C7 sheet": bp.check_c7(bp.prompt_for_images(raw, u["images"]), 
u["images"]) if raw else ["prompt missing"]}
  director\reel3_preflight.py:209:
> director\reel3_preflight.py:210:def run(manifest_path=bp.MANIFEST, write_report=True):
  director\reel3_preflight.py:211:    fixed_dir = Path(manifest_path).parent
  director\reel3_preflight.py:212:    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
  director\reel3_preflight.py:225:               "C4 prompt": check_prompts(u, fixed_dir),
> director\reel3_preflight.py:226:               "C5 settings": check_settings(m, u),
  director\reel3_preflight.py:227:               "C6 video-only": check_c6(mode, clip, wav, v2["render_frames"]),
  director\reel3_preflight.py:228:               "C7 sheet": check_sheet_manifest(u, fixed_dir)}
  director\reel3_preflight.py:260:
> director\reel3_preflight.py:261:def decode_batch(batch, folder=None):
> director\reel3_preflight.py:262:    """The settings blob of a built batch: {shot id: settings} (the same blob the 
runner reads). folder: override of the batch folder."""
  director\reel3_preflight.py:263:    import base64
  director\reel3_preflight.py:264:    import build_h3_batch as bh
  director\reel3_preflight.py:266:    text = (d / "run.py").read_text(encoding="utf-8")
> director\reel3_preflight.py:267:    m = bh.SETTINGS_RE.search(text)
  director\reel3_preflight.py:268:    if m:
  director\reel3_preflight.py:269:        return json.loads(base64.b64decode(m.group(1)))
> director\reel3_preflight.py:270:    # split batches (build_h3_batch.split_blobs): the settings literal is in 
/content/_blobK.txt, written by the upload_NN.py parts
  director\reel3_preflight.py:271:    parts = {}
  director\reel3_preflight.py:272:    for f in sorted(d.glob("upload_*.py")):
  director\reel3_preflight.py:284:            return obj
> director\reel3_preflight.py:285:    raise ValueError(f"{batch}: settings blob not found")
  director\reel3_preflight.py:286:
  director\reel3_preflight.py:287:
> director\reel3_preflight.py:288:def expected_settings(route):
> director\reel3_preflight.py:289:    """The director's settings for a route: sing8 = Singularity v2 + Turbo 8-step; 
pika6 = Pika H3 Flex Ref2VA 6-step."""
  director\reel3_preflight.py:290:    if route == "pika6":
  director\reel3_preflight.py:291:        model, lora, vpt = hd.PRESET["ref2va"]
  director\reel3_preflight.py:298:
> director\reel3_preflight.py:299:def check_full(meta, folder=None, batch=bp.FULL_BATCH):
> director\reel3_preflight.py:300:    """C1-C7 on every row of the built full batch (meta from 
build_reel3_pilot.full_plan): the settings blob against the
> director\reel3_preflight.py:301:    pack files, the render length, the picture count, the prompt, the director 
settings, the clip mode and the sheet clause."""
> director\reel3_preflight.py:302:    blob = decode_batch(batch, folder)
> director\reel3_preflight.py:303:    exp = expected_settings("sing8")
  director\reel3_preflight.py:304:    rows, bad = [], 0
  director\reel3_preflight.py:305:    for r in meta:
  director\reel3_preflight.py:325:                             + ([] if not r.get("silent") or bp.SILENT_LINE in text 
else ["silent line missing on a mode-none row"])),
> director\reel3_preflight.py:326:               "C5 settings": [f"{k} {s.get(k)!r} != {v!r}" for k, v in exp.items() 
if s.get(k) != v]
> director\reel3_preflight.py:327:               + ([] if s.get("resolution") == "768x1344" and s.get("seed") == 
r["seed"] else ["resolution or seed differs"])
  director\reel3_preflight.py:328:               + ([] if s.get("image_prompt_type", "") == r["ipt"] else 
[f"image_prompt_type {s.get('image_prompt_type')!r} != {r['ipt']!r}"])
  director\reel3_preflight.py:329:               + ([] if s.get("audio_prompt_type", "") == ("" if mode == "none" else 
mode) else [f"audio_prompt_type {s.get('audio_prompt_type')!r} != {mode}"]),
  director\reel3_preflight.py:349:
> director\reel3_preflight.py:350:def check_prompt_text(text, need_sfx=True):
  director\reel3_preflight.py:351:    """check_prompt for an in-memory prompt (the row text the runner gets)."""
  director\reel3_preflight.py:352:    f = []
  director\reel3_preflight.py:364:
> director\reel3_preflight.py:365:def all_in(batch=bp.ALL_IN_BATCH, write=False):
> director\reel3_preflight.py:366:    """Mode-aware C1-C6 over every row of reel3_all_in, read from the built batch's 
settings blob and the pack files.
> director\reel3_preflight.py:367:    Prints the per-row settings (model, lora, solver, steps, shift, guidance, vpt, 
apt, resolution, frames, seed, files)."""
  director\reel3_preflight.py:368:    m = json.loads(bp.MANIFEST.read_text(encoding="utf-8"))
> director\reel3_preflight.py:369:    blob = decode_batch(batch)
  director\reel3_preflight.py:370:    rows, bad = [], 0
  director\reel3_preflight.py:371:    for spec in bp.ALL_IN:
  director\reel3_preflight.py:381:        raw = prompt_path.read_text(encoding="utf-8") if prompt_path.is_file() else 
""
> director\reel3_preflight.py:382:        exp = expected_settings(route)
  director\reel3_preflight.py:383:        wav = bp.PACK / "audio" / f"{unit}.wav" if mode == "AS" else None
  director\reel3_preflight.py:384:        picture_max = max((int(n) for n in PICTURE.findall(raw)), default=0)
  director\reel3_preflight.py:396:                             if prompt_path.is_file() else []),
> director\reel3_preflight.py:397:               "C5 settings": [f"{k} {s.get(k)!r} != {v!r}" for k, v in exp.items() 
if s.get(k) != v]
  director\reel3_preflight.py:398:               + ([] if s.get("audio_prompt_type", "") == ("" if mode == "none" else 
mode) else
  director\reel3_preflight.py:399:                  [f"audio_prompt_type {s.get('audio_prompt_type')!r} != mode 
{mode}"])
> director\reel3_preflight.py:400:               + ([] if s.get("resolution") == "768x1344" and s.get("seed") == 
spec["seed"] else ["resolution or seed differs"]),
  director\reel3_preflight.py:401:               "C6 video-only": check_c6(mode, clip, (bp.PACK / "audio" / 
f"{unit}.wav") if mode == "AS" else
  director\reel3_preflight.py:402:                                         (bp.UNIT_AUDIO / "en" / f"{unit}.wav" if 
mode == "KS" else None), render),
  director\reel3_preflight.py:427:
> director\reel3_preflight.py:428:def main():
  director\reel3_preflight.py:429:    failed, _, _ = run()
  director\reel3_preflight.py:430:    _, bad = all_in()
  director\build_reel3_pilot.py:4:split_blobs, the chumpy wheel, render_manifest.json); the rows come from the 
manifest instead of a story:
> director\build_reel3_pilot.py:5:  mode ref2va, route sing8 (Singularity v2 + Pika Turbo 8-step), 9:16, 768x1344, 
render_frames from units_v2,
  director\build_reel3_pilot.py:6:  refs = the manifest images in manifest order (copied to reel3_pack/refs/), 
subjects read from the prompt's
> director\build_reel3_pilot.py:7:  "<Subject k> is ... from <Picture N>" definitions, seed = the given seed.
  director\build_reel3_pilot.py:8:  audio_mode none: refvideo = refvideo/<UNIT>.mp4 (video only).
  director\build_reel3_pilot.py:9:  audio_mode KS:   refvideo = refvideo/<UNIT>_ks.mp4 (clip video + the unit wav 
muxed as AAC; the kept soundtrack).
  director\build_reel3_pilot.py:12:Builds only; nothing is run or spent, no network.
> director\build_reel3_pilot.py:13:  python build_reel3_pilot.py 016A [--seed 1191]
  director\build_reel3_pilot.py:14:  python build_reel3_pilot.py --pilot3          (batch reel3_pilot3: the six takes 
in PILOT3)
  director\build_reel3_pilot.py:15:"""
  director\build_reel3_pilot.py:52:DEVANAGARI = re.compile(r"[\u0900-\u097F]")
> director\build_reel3_pilot.py:53:SUBJECT_DEF = re.compile(r"<Subject (\d+)> is (.+?) from <Picture (\d+)>")
> director\build_reel3_pilot.py:54:SHOT_PICTURE = re.compile(r"<Picture (\d+)>")
  director\build_reel3_pilot.py:55:# the director's Ref2VA start-frame line (h3_director.keyframes_of), prepended when 
a look plate is the START frame
> director\build_reel3_pilot.py:56:START_LINE = "<Picture 1> is the start frame of [Shot 1] at 0.00 seconds."
  director\build_reel3_pilot.py:57:START_END_UNITS = {"016C": 2}   # the first two manifest images are START and END; 
the prompt already numbers them 1 and 2 (no shift)
  director\build_reel3_pilot.py:58:FULL_BATCH = "reel3_full"
> director\build_reel3_pilot.py:59:FULL_FIRST = ("013", "006A", "016C")   # these three units get their second seed as 
a row too
  director\build_reel3_pilot.py:60:
  director\build_reel3_pilot.py:61:# the six takes of batch reel3_pilot3 (owner round 13). 013 take A and B use the 
narrator-muted wav.
  director\build_reel3_pilot.py:63:PILOT3 = [
> director\build_reel3_pilot.py:64:    {"unit": "013", "take": "A", "mode": "KS", "prompt": "013_audio.txt", "seed": 
1151},
> director\build_reel3_pilot.py:65:    {"unit": "013", "take": "B", "mode": "AS", "prompt": "013_audio.txt", "seed": 
1152},
> director\build_reel3_pilot.py:66:    {"unit": "006A", "take": "A", "mode": "none", "prompt": "006A.txt", "seed": 
1051},
> director\build_reel3_pilot.py:67:    {"unit": "006A", "take": "B", "mode": "none", "prompt": "006A.txt", "seed": 
1052},
> director\build_reel3_pilot.py:68:    {"unit": "001", "take": "A", "mode": "none", "prompt": "001.txt", "seed": 1001},
> director\build_reel3_pilot.py:69:    {"unit": "001", "take": "B", "mode": "none", "prompt": "001.txt", "seed": 1002},
  director\build_reel3_pilot.py:70:]
  director\build_reel3_pilot.py:71:
  director\build_reel3_pilot.py:72:
> director\build_reel3_pilot.py:73:SILENT_LINE = "No speech, no voices, no singing, no murmuring or crowd chatter."   
# 2026-11-16 owner order: mode-none rows only (final run)
  director\build_reel3_pilot.py:74:
  director\build_reel3_pilot.py:75:
> director\build_reel3_pilot.py:76:def silence_line(text):
> director\build_reel3_pilot.py:77:    """Mode-none rows (final run): the silent line goes at the end of the 
overall_soundscape sentence, before 'non_diegetic_music'."""
> director\build_reel3_pilot.py:78:    if SILENT_LINE in text:
  director\build_reel3_pilot.py:79:        return text
  director\build_reel3_pilot.py:80:    if text.count(" non_diegetic_music:") != 1:
> director\build_reel3_pilot.py:81:        raise ValueError("prompt has no single ' non_diegetic_music:' to anchor the 
silent line")
> director\build_reel3_pilot.py:82:    return text.replace(" non_diegetic_music:", f" {SILENT_LINE} 
non_diegetic_music:", 1)
  director\build_reel3_pilot.py:83:
  director\build_reel3_pilot.py:84:
> director\build_reel3_pilot.py:85:ERA_LINE = ("Era: ancient Vedic-Puranic India only, with natural rock, simple 
carved stone pillars, wood, thatch and flowing water, "
> director\build_reel3_pilot.py:86:            "and nothing modern, so no domes, minarets, Mughal, Rajput or European 
architecture and no glass or machines anywhere in the picture.")
  director\build_reel3_pilot.py:87:
  director\build_reel3_pilot.py:88:
> director\build_reel3_pilot.py:89:def era_line(text):
> director\build_reel3_pilot.py:90:    """REDO rows (2026-11-16 owner): the era sentence goes into every row, right 
before 'overall_soundscape:', exactly once."""
> director\build_reel3_pilot.py:91:    if ERA_LINE in text:
  director\build_reel3_pilot.py:92:        return text
> director\build_reel3_pilot.py:93:    if text.count(" overall_soundscape:") != 1:
> director\build_reel3_pilot.py:94:        raise ValueError("prompt has no single ' overall_soundscape:' to anchor the 
era line")
> director\build_reel3_pilot.py:95:    return text.replace(" overall_soundscape:", f" {ERA_LINE} overall_soundscape:", 
1)
  director\build_reel3_pilot.py:96:
  director\build_reel3_pilot.py:97:
> director\build_reel3_pilot.py:98:def find_image(name):
  director\build_reel3_pilot.py:99:    """Path of a manifest image under the masters folders (first match in 
IMAGE_DIRS order), or None."""
  director\build_reel3_pilot.py:100:    for d in IMAGE_DIRS:
  director\build_reel3_pilot.py:106:
> director\build_reel3_pilot.py:107:def load_unit(manifest_path, unit):
  director\build_reel3_pilot.py:108:    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
  director\build_reel3_pilot.py:109:    u = next((x for x in m["units"] if x["unit_id"] == unit), None)
  director\build_reel3_pilot.py:114:
> director\build_reel3_pilot.py:115:def flat(prompt):
  director\build_reel3_pilot.py:116:    return prompt.replace("\r\n", "\n").replace("\r", "\n").replace("\n", " 
").strip()
  director\build_reel3_pilot.py:117:
  director\build_reel3_pilot.py:118:
> director\build_reel3_pilot.py:119:def is_preset(name):
  director\build_reel3_pilot.py:120:    """The one A/B row that keeps the preset soundscape 
(014_audio_presetsound.txt)."""
  director\build_reel3_pilot.py:121:    return "presetsound" in name
  director\build_reel3_pilot.py:123:
> director\build_reel3_pilot.py:124:def check_audio_prompt(text, preset_sound=False):
  director\build_reel3_pilot.py:125:    """Problems with an audio prompt (<unit>_audio.txt): one line, lip-sync 
wording, soundscape rule, no <Audio N>, no dialogue, no language word."""
  director\build_reel3_pilot.py:126:    f = []
  director\build_reel3_pilot.py:132:        f.append("no 'speaking with natural lip movements synchronized' wording")
> director\build_reel3_pilot.py:133:    m = re.search(r"overall_soundscape: (.*?)(?: non_diegetic|$)", text)
  director\build_reel3_pilot.py:134:    got = m.group(1).strip() if m else None
  director\build_reel3_pilot.py:135:    allowed = {SOUND_DEFAULT} | ({SOUND_PRESET} if preset_sound else set())
  director\build_reel3_pilot.py:136:    if got not in allowed:
> director\build_reel3_pilot.py:137:        f.append(f"overall_soundscape is {got!r}, must be one of 
{sorted(allowed)}")
  director\build_reel3_pilot.py:138:    rest = text.replace(SOUND_PRESET, "")
  director\build_reel3_pilot.py:139:    if re.search(r"soundtrack|supplied", rest, re.I):
  director\build_reel3_pilot.py:149:
> director\build_reel3_pilot.py:150:def prompt_for_images(raw, images):
> director\build_reel3_pilot.py:151:    """The prompt as built for these pictures: CROP_ pictures are single-pose 
crops, so their sheet clause is removed."""
  director\build_reel3_pilot.py:152:    text = raw
> director\build_reel3_pilot.py:153:    for i, name in enumerate(images, 1):
  director\build_reel3_pilot.py:154:        if name.startswith(CROP_PREFIX):
> director\build_reel3_pilot.py:155:            text = text.replace(f"from <Picture {i}>{SHEET_CLAUSE}", f"from 
<Picture {i}>")
  director\build_reel3_pilot.py:156:    return text
  director\build_reel3_pilot.py:157:
  director\build_reel3_pilot.py:158:
> director\build_reel3_pilot.py:159:def check_c7(text, images):
> director\build_reel3_pilot.py:160:    """C7: every SHEET_/KAMADEVA_ picture carries the sheet clause right after its 
'from <Picture N>'; every CROP_ picture does not."""
  director\build_reel3_pilot.py:161:    f = []
> director\build_reel3_pilot.py:162:    for i, name in enumerate(images, 1):
> director\build_reel3_pilot.py:163:        has = f"from <Picture {i}>{SHEET_CLAUSE}" in text
  director\build_reel3_pilot.py:164:        if name.startswith(SHEET_PREFIX) and not has:
> director\build_reel3_pilot.py:165:            f.append(f"Picture {i} ({name}) lacks the sheet clause")
  director\build_reel3_pilot.py:166:        if name.startswith(CROP_PREFIX) and has:
> director\build_reel3_pilot.py:167:            f.append(f"Picture {i} ({name}) is a crop but carries the sheet 
clause")
  director\build_reel3_pilot.py:168:    return f
  director\build_reel3_pilot.py:169:
  director\build_reel3_pilot.py:170:
> director\build_reel3_pilot.py:171:def stream_seconds(path):
  director\build_reel3_pilot.py:172:    """{codec_type: duration seconds} of a media file (ffprobe)."""
  director\build_reel3_pilot.py:173:    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", 
"stream=codec_type,duration", "-of", "json", str(path)],
  director\build_reel3_pilot.py:177:
> director\build_reel3_pilot.py:178:def wav_frames(path):
  director\build_reel3_pilot.py:179:    import soundfile as sf
  director\build_reel3_pilot.py:180:    return sf.info(str(path)).frames
  director\build_reel3_pilot.py:182:
> director\build_reel3_pilot.py:183:def check_wav(wav, render):
> director\build_reel3_pilot.py:184:    """A unit wav must be 24 kHz mono and exactly render_frames/24 s (render * 
1000 samples)."""
  director\build_reel3_pilot.py:185:    import soundfile as sf
  director\build_reel3_pilot.py:186:    info = sf.info(str(wav))
> director\build_reel3_pilot.py:187:    if info.samplerate != 24000 or info.channels != 1:
> director\build_reel3_pilot.py:188:        raise ValueError(f"{wav.name}: {info.samplerate} Hz {info.channels} ch, 
want 24000 Hz mono")
  director\build_reel3_pilot.py:189:    if info.frames != render * 1000:
> director\build_reel3_pilot.py:190:        raise ValueError(f"{wav.name}: {info.frames} samples, want {render * 1000} 
(render_frames/24 s)")
  director\build_reel3_pilot.py:191:
  director\build_reel3_pilot.py:192:
> director\build_reel3_pilot.py:193:def mux_ks(unit, wav, pack, render):
> director\build_reel3_pilot.py:194:    """Refvideo for KS: the unit clip's video stream + the unit wav as AAC 48 kHz 
stereo, length = render_frames/24 s."""
  director\build_reel3_pilot.py:195:    check_wav(wav, render)
  director\build_reel3_pilot.py:196:    clip = CLIPS_V2 / f"{unit}.mp4"
  director\build_reel3_pilot.py:210:
> director\build_reel3_pilot.py:211:def copy_refs(images, pack):
  director\build_reel3_pilot.py:212:    refs = []
  director\build_reel3_pilot.py:213:    for name in images:
  director\build_reel3_pilot.py:227:
> director\build_reel3_pilot.py:228:def crop_render_box(w, h):
> director\build_reel3_pilot.py:229:    """Largest centred box of the render aspect 4:7 in a w x h picture: width a 
multiple of 4, height = width * 7 / 4.
  director\build_reel3_pilot.py:230:    1536x2752 -> (0, 32, 1536, 2720) = 1536x2688; 768x1376 -> (0, 16, 768, 1360) = 
768x1344."""
  director\build_reel3_pilot.py:231:    cw = min(w, h * RENDER_AR[0] // RENDER_AR[1]) // RENDER_AR[0] * RENDER_AR[0]
  director\build_reel3_pilot.py:236:
> director\build_reel3_pilot.py:237:def crop_render(src, dst):
  director\build_reel3_pilot.py:238:    """Centre-crop src to the render aspect and write it to dst (PNG). src is only 
read; dst may equal src (in-place is safe)."""
  director\build_reel3_pilot.py:239:    from PIL import Image
  director\build_reel3_pilot.py:248:
> director\build_reel3_pilot.py:249:def is_render_aspect(path, tol=0.001):
> director\build_reel3_pilot.py:250:    """True when the picture is within tol (0.1%) of the render aspect 768:1344."""
  director\build_reel3_pilot.py:251:    from PIL import Image
  director\build_reel3_pilot.py:252:    with Image.open(path) as im:
  director\build_reel3_pilot.py:256:
> director\build_reel3_pilot.py:257:def shift_pictures(text, by=1):
> director\build_reel3_pilot.py:258:    """Every <Picture N> +by (the director numbers the start/end frames first, 
then the references)."""
> director\build_reel3_pilot.py:259:    return SHOT_PICTURE.sub(lambda m: f"<Picture {int(m.group(1)) + by}>", text)
  director\build_reel3_pilot.py:260:
  director\build_reel3_pilot.py:261:
> director\build_reel3_pilot.py:262:def derive_subjects(raw, frames=0):
> director\build_reel3_pilot.py:263:    """Subject strings for settings_for's subject check, which numbers refs only 
(frames = start/end pictures before them).
> director\build_reel3_pilot.py:264:    A subject on a frame picture maps to the first ref (016C: Yoganidra is the 
master identity, Picture 3)."""
  director\build_reel3_pilot.py:265:    found = SUBJECT_DEF.findall(raw)
  director\build_reel3_pilot.py:266:    if not found:
> director\build_reel3_pilot.py:267:        raise ValueError("prompt names no '<Subject k> is ... from <Picture N>' 
definition")
> director\build_reel3_pilot.py:268:    return [f"<Subject {k}> is {desc} in <Picture {max(int(n) - frames, 1)}>" for 
k, desc, n in found]
  director\build_reel3_pilot.py:269:
  director\build_reel3_pilot.py:270:
> director\build_reel3_pilot.py:271:def build_row(unit, u, pack, seed=None, take="A", mode="none", prompt_name=None, 
lang="en", route="sing8", row_id=None, images=None, silent=False, era=False):
  director\build_reel3_pilot.py:272:    """One ref2va sing8 row for the unit and take; copies the refs, the reference 
video and the audio into the pack."""
  director\build_reel3_pilot.py:273:    pack = Path(pack)
  director\build_reel3_pilot.py:274:    v2 = json.loads((UNITS_V2 / f"{unit}.json").read_text(encoding="utf-8"))
> director\build_reel3_pilot.py:275:    render = v2["render_frames"]
  director\build_reel3_pilot.py:276:    if (render - 107) % 17 or render < 107:
> director\build_reel3_pilot.py:277:        raise ValueError(f"{unit}: render_frames {render} is not on the 107+17k 
grid")
  director\build_reel3_pilot.py:278:    name = prompt_name or Path(u["prompt_file"]).name
  director\build_reel3_pilot.py:279:    raw = (FIXED / "prompts" / name).read_text(encoding="utf-8")
> director\build_reel3_pilot.py:280:    if era:                                          # REDO rows: era sentence 
before overall_soundscape (every row, AS and silent alike)
> director\build_reel3_pilot.py:281:        raw = era_line(raw)
> director\build_reel3_pilot.py:282:    if silent and mode == "none":                    # final run: a video-only row 
is told to stay silent (no speech, no voices)
  director\build_reel3_pilot.py:283:        raw = silence_line(raw)
  director\build_reel3_pilot.py:284:    if mode != "none":
  director\build_reel3_pilot.py:293:    text = prompt_for_images(raw, images)            # sheet clause handled on the 
prompt file's own numbering
> director\build_reel3_pilot.py:294:    if frames:                                       # 016C: START and END are 
Pictures 1 and 2 in the prompt already
  director\build_reel3_pilot.py:295:        start_src, end_src = images[0], images[1]
> director\build_reel3_pilot.py:296:        refs_names, pictures, subj_text = images[frames:], list(images), text
> director\build_reel3_pilot.py:297:    elif plate:                                      # look plate = START frame 
(Picture 1); every prompt picture moves +1
  director\build_reel3_pilot.py:298:        if not (FIXED / plate).is_file():
  director\build_reel3_pilot.py:299:            raise ValueError(f"{unit}: look_plate {plate} is missing (a missing 
plate is a hard error)")
  director\build_reel3_pilot.py:300:        refs_names, subj_text = images, text         # subjects keep the refs-only 
numbering (settings_for checks it)
> director\build_reel3_pilot.py:301:        text = START_LINE + " " + shift_pictures(text)
> director\build_reel3_pilot.py:302:        pictures = [Path(plate).name] + images
  director\build_reel3_pilot.py:303:    else:
> director\build_reel3_pilot.py:304:        refs_names, pictures, subj_text = images, images, text
> director\build_reel3_pilot.py:305:    problems = check_c7(text, pictures)              # the final text against the 
final picture order
  director\build_reel3_pilot.py:306:    if problems:
  director\build_reel3_pilot.py:307:        raise ValueError(f"{unit} {take}: {name}: " + "; ".join(problems))
  director\build_reel3_pilot.py:320:    row = {"id": row_id or f"SHOT-{unit[:3]}{take}", "mode": "ref2va", "route": 
route, "aspect": "9:16", "resolution": RES,
> director\build_reel3_pilot.py:321:           "render_frames": render, "refs": refs, "subjects": 
derive_subjects(subj_text, frames), "prompt_override": flat(text),
> director\build_reel3_pilot.py:322:           "seed": seed if seed is not None else u["seeds"][0], "audio_mode": 
mode, **frame_keys}
  director\build_reel3_pilot.py:323:    if mode == "KS":
  director\build_reel3_pilot.py:324:        row["refvideo"] = f"refvideo/{unit}_ks.mp4"
  director\build_reel3_pilot.py:341:
> director\build_reel3_pilot.py:342:def build_batch(batch, rows, pack, profile=5, cmd_limit=2700):
  director\build_reel3_pilot.py:343:    """Write director/colab_batches/<batch>/ (run.py, upload parts, wheel upload, 
render_manifest.json) for the rows."""
  director\build_reel3_pilot.py:344:    pack = Path(pack)
  director\build_reel3_pilot.py:362:
> director\build_reel3_pilot.py:363:def build(unit, pack=PACK, manifest_path=MANIFEST, seed=None, profile=5):
  director\build_reel3_pilot.py:364:    _, u = load_unit(manifest_path, unit)
> director\build_reel3_pilot.py:365:    row = build_row(unit, u, Path(pack), seed)
  director\build_reel3_pilot.py:366:    return build_batch(f"reel3_pilot_{unit}", [row], pack, profile)
  director\build_reel3_pilot.py:367:
  director\build_reel3_pilot.py:368:
> director\build_reel3_pilot.py:369:def build_pilot3(pack=PACK, manifest_path=MANIFEST, profile=5):
  director\build_reel3_pilot.py:370:    rows = []
  director\build_reel3_pilot.py:371:    for t in PILOT3:
  director\build_reel3_pilot.py:372:        _, u = load_unit(manifest_path, t["unit"])
> director\build_reel3_pilot.py:373:        rows.append(build_row(t["unit"], u, Path(pack), seed=t["seed"], 
take=t["take"], mode=t["mode"],
  director\build_reel3_pilot.py:374:                              prompt_name=t["prompt"]))
  director\build_reel3_pilot.py:375:    return build_batch(PILOT3_BATCH, rows, pack, profile)
  director\build_reel3_pilot.py:381:# round 15b: 10 rows, in this order (row 1 is the canary-first clip; row 10 is the 
pika6 comparison, last).
> director\build_reel3_pilot.py:382:# Row ids use the director's T0 variant pattern SHOT-T0-<A|B|C|D>-S<seed> (letter 
= mode: A none, B KS, C AS, D pika6),
> director\build_reel3_pilot.py:383:# so they cannot be read as real unit ids. Each (letter, seed) pair is unique in 
the batch.
  director\build_reel3_pilot.py:384:ALL_IN = [
> director\build_reel3_pilot.py:385:    {"row": "SHOT-T0-A-S1051", "unit": "006A", "mode": "none", "prompt": 
"006A.txt", "seed": 1051, "route": "sing8"},
> director\build_reel3_pilot.py:386:    {"row": "SHOT-T0-A-S1191", "unit": "016A", "mode": "none", "prompt": 
"016A.txt", "seed": 1191, "route": "sing8"},
> director\build_reel3_pilot.py:387:    {"row": "SHOT-T0-B-S1191", "unit": "016A", "mode": "KS", "prompt": 
"016A_audio.txt", "seed": 1191, "route": "sing8"},
> director\build_reel3_pilot.py:388:    {"row": "SHOT-T0-C-S1191", "unit": "016A", "mode": "AS", "prompt": 
"016A_audio.txt", "seed": 1191, "route": "sing8"},
> director\build_reel3_pilot.py:389:    {"row": "SHOT-T0-B-S1141", "unit": "014", "mode": "KS", "prompt": 
"014_audio.txt", "seed": 1141, "route": "sing8"},
> director\build_reel3_pilot.py:390:    {"row": "SHOT-T0-C-S1141", "unit": "014", "mode": "AS", "prompt": 
"014_audio.txt", "seed": 1141, "route": "sing8"},
> director\build_reel3_pilot.py:391:    {"row": "SHOT-T0-FL-S1141", "unit": "014", "mode": "AS", "prompt": 
"014_audio_presetsound.txt", "seed": 1141, "route": "sing8"},
> director\build_reel3_pilot.py:392:    {"row": "SHOT-T0-B-S1151", "unit": "013", "mode": "KS", "prompt": 
"013_audio.txt", "seed": 1151, "route": "sing8"},
> director\build_reel3_pilot.py:393:    {"row": "SHOT-T0-C-S1151", "unit": "013", "mode": "AS", "prompt": 
"013_audio.txt", "seed": 1151, "route": "sing8"},
> director\build_reel3_pilot.py:394:    {"row": "SHOT-T0-A-S1001", "unit": "001", "mode": "none", "prompt": "001.txt", 
"seed": 1001, "route": "sing8"},
> director\build_reel3_pilot.py:395:    {"row": "SHOT-T0-REF-S1051", "unit": "006A", "mode": "none", "prompt": 
"006A.txt", "seed": 1051, "route": "sing8",
  director\build_reel3_pilot.py:396:     "images": ["CROP_BRAHMA_SEATED.png", "ENV_E2_BRAHMALOKA_9x16_2K__final.png", 
"CROP_DAKSHA_FRONT.png"]},
> director\build_reel3_pilot.py:397:    {"row": "SHOT-T0-D-S1001", "unit": "001", "mode": "none", "prompt": "001.txt", 
"seed": 1001, "route": "pika6"},   # round 18b: pika6 comparison vs row 10 (141 frames, above the 124 floor)
  director\build_reel3_pilot.py:398:]
  director\build_reel3_pilot.py:399:
  director\build_reel3_pilot.py:400:
> director\build_reel3_pilot.py:401:def build_all_in(pack=PACK, manifest_path=MANIFEST, profile=5):
  director\build_reel3_pilot.py:402:    rows = []
  director\build_reel3_pilot.py:403:    for t in ALL_IN:
  director\build_reel3_pilot.py:404:        _, u = load_unit(manifest_path, t["unit"])
> director\build_reel3_pilot.py:405:        rows.append(build_row(t["unit"], u, Path(pack), seed=t["seed"], 
mode=t["mode"], prompt_name=t["prompt"],
  director\build_reel3_pilot.py:406:                              route=t["route"], row_id=t["row"], 
images=t.get("images")))
  director\build_reel3_pilot.py:407:    return build_batch(ALL_IN_BATCH, rows, pack, profile, 
cmd_limit=CMD_LIMIT_ALL_IN)
  director\build_reel3_pilot.py:409:
> director\build_reel3_pilot.py:410:def full_plan(pack=PACK, manifest_path=MANIFEST):
> director\build_reel3_pilot.py:411:    """Rows of batch reel3_full: one take per manifest unit (its first seed), 013, 
006A, 016C first, then the rest in unit order.
  director\build_reel3_pilot.py:412:    Manifest audio_mode S = AS with the EN unit wav and the unit's 
prompt_audio_file; none = the manifest prompt_file.
> director\build_reel3_pilot.py:413:    Returns (rows, meta); meta feeds reel3_preflight.check_full (pictures in 
order, prompt file text, expected mode)."""
  director\build_reel3_pilot.py:414:    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
  director\build_reel3_pilot.py:415:    skip = set(m.get("do_not_render", []))
  director\build_reel3_pilot.py:427:
> director\build_reel3_pilot.py:428:def plan_unit(unit, u, pack, seed=None, take="A", mode=None, row_id=None, 
silent=False, era=False):
> director\build_reel3_pilot.py:429:    """One row and its preflight meta. Defaults: the manifest's mode (S = AS, else 
none), its first seed, take A, id SHOT-<unit>."""
  director\build_reel3_pilot.py:430:    if mode is None:
  director\build_reel3_pilot.py:431:        mode = "AS" if u.get("audio_mode") == "S" else "none"
  director\build_reel3_pilot.py:434:        raise ValueError(f"{unit}: no prompt file for mode {mode}")
> director\build_reel3_pilot.py:435:    seed = seed if seed is not None else u["seeds"][0]
  director\build_reel3_pilot.py:436:    row_id = row_id or f"SHOT-{unit}"
> director\build_reel3_pilot.py:437:    row = build_row(unit, u, Path(pack), seed=seed, take=take, mode=mode, 
prompt_name=Path(prompt).name, row_id=row_id, silent=silent, era=era)
  director\build_reel3_pilot.py:438:    frames = START_END_UNITS.get(unit, 0)
  director\build_reel3_pilot.py:439:    images = list(u["images"])
> director\build_reel3_pilot.py:440:    pictures = images if frames else ([Path(u["look_plate"]).name] + images if 
u.get("look_plate") else images)
  director\build_reel3_pilot.py:441:    raw = (FIXED / "prompts" / Path(prompt).name).read_text(encoding="utf-8")
> director\build_reel3_pilot.py:442:    if era:
> director\build_reel3_pilot.py:443:        raw = era_line(raw)
> director\build_reel3_pilot.py:444:    silent = silent and mode == "none"
> director\build_reel3_pilot.py:445:    meta = {"id": row_id, "unit": unit, "mode": mode, "seed": seed, "pictures": 
pictures,
> director\build_reel3_pilot.py:446:            "raw": silence_line(raw) if silent else raw, "ipt": 
row.get("image_prompt_type", ""), "silent": silent}
  director\build_reel3_pilot.py:447:    return row, meta
  director\build_reel3_pilot.py:448:
  director\build_reel3_pilot.py:452:
> director\build_reel3_pilot.py:453:def build_full(pack=PACK, manifest_path=MANIFEST, profile=5, split=False):
  director\build_reel3_pilot.py:454:    """One folder reel3_full, or with split: reel3_full_a (up to FULL_SPLIT_AFTER) 
and reel3_full_b (the rest).
  director\build_reel3_pilot.py:455:    Returns the list of (folder, meta) pairs, meta is the rows' preflight metadata 
in the same order."""
  director\build_reel3_pilot.py:463:
> director\build_reel3_pilot.py:464:def build_full_b(pack=PACK, manifest_path=MANIFEST, profile=5):
  director\build_reel3_pilot.py:465:    """Rebuild reel3_full_b only: the rows after FULL_SPLIT_AFTER (009..016B). 
reel3_full_a is not touched."""
  director\build_reel3_pilot.py:466:    rows, meta = full_plan(pack, manifest_path)
  director\build_reel3_pilot.py:471:FULL_C_BATCH = "reel3_full_c"
> director\build_reel3_pilot.py:472:FULL_C_UNITS = ["002", "003", "004", "005", "006B", "007", "008A", "008B"]   # 
first seed each, manifest mode
  director\build_reel3_pilot.py:473:
  director\build_reel3_pilot.py:474:
> director\build_reel3_pilot.py:475:def build_full_c(pack=PACK, manifest_path=MANIFEST, profile=5):
> director\build_reel3_pilot.py:476:    """Batch reel3_full_c: SHOT-013B (013 take 2, seed 1152, AS, fixed prompt) 
first, then the units in FULL_C_UNITS."""
> director\build_reel3_pilot.py:477:    pairs = [plan_unit("013", load_unit(manifest_path, "013")[1], pack, seed=1152, 
take="B", mode="AS", row_id="SHOT-013B")]
  director\build_reel3_pilot.py:478:    for unit in FULL_C_UNITS:
  director\build_reel3_pilot.py:479:        pairs.append(plan_unit(unit, load_unit(manifest_path, unit)[1], pack))
  director\build_reel3_pilot.py:488:FINAL_REDO = [
> director\build_reel3_pilot.py:489:    ("013", {"seed": 1152, "take": "B", "mode": "AS", "row_id": "SHOT-013B"}),
> director\build_reel3_pilot.py:490:    ("006A", {"seed": 1052, "take": "R", "row_id": "SHOT-006R"}),
> director\build_reel3_pilot.py:491:    ("016C", {"seed": 1231, "take": "R", "row_id": "SHOT-016R"}),
  director\build_reel3_pilot.py:492:]
  director\build_reel3_pilot.py:493:FINAL_UNITS = ["002", "003", "004", "005", "006B", "007", "008A", "008B",
> director\build_reel3_pilot.py:494:               "009", "010", "011", "012A", "012B", "014", "015A", "015B", "016A", 
"016B"]   # first seed each, manifest mode
  director\build_reel3_pilot.py:495:
  director\build_reel3_pilot.py:496:
> director\build_reel3_pilot.py:497:def final_plan(pack=PACK, manifest_path=MANIFEST):
> director\build_reel3_pilot.py:498:    """Rows of batch reel3_final_run in run order, each with silent=True 
(mode-none rows get the silent line). Returns (rows, meta)."""
  director\build_reel3_pilot.py:499:    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
  director\build_reel3_pilot.py:500:    by_id = {u["unit_id"]: u for u in m["units"]}
  director\build_reel3_pilot.py:501:    specs = FINAL_REDO + [(unit, {}) for unit in FINAL_UNITS]
> director\build_reel3_pilot.py:502:    pairs = [plan_unit(unit, by_id[unit], pack, silent=True, **kw) for unit, kw in 
specs]
  director\build_reel3_pilot.py:503:    return [r for r, _ in pairs], [mt for _, mt in pairs]
  director\build_reel3_pilot.py:504:
  director\build_reel3_pilot.py:505:
> director\build_reel3_pilot.py:506:def build_final_run(pack=PACK, manifest_path=MANIFEST, profile=5):
  director\build_reel3_pilot.py:507:    rows, meta = final_plan(pack, manifest_path)
  director\build_reel3_pilot.py:508:    return build_batch(FINAL_BATCH, rows, pack, profile), meta
  director\build_reel3_pilot.py:510:
> director\build_reel3_pilot.py:511:# 2026-11-16 REDO session (owner): one take each, in this order, silent line on 
mode-none rows. Redo plates and Shiva sheets
  director\build_reel3_pilot.py:512:# are picked up from gemini_return/fixed/look_plates and reel3_pack/refs 
(refreshed before the build). 016C dropped by owner
> director\build_reel3_pilot.py:513:# (its tongue is held in post by freezing the last frame). Seed 1043 for 005 is 
the owner's value (not in the manifest seed list).
  director\build_reel3_pilot.py:514:REDO_BATCH = "reel3_redo_run"
  director\build_reel3_pilot.py:515:REDO = [
> director\build_reel3_pilot.py:516:    ("006B", {"seed": 1062, "take": "R", "mode": "none", "row_id": "SHOT-006S"}),
> director\build_reel3_pilot.py:517:    ("005", {"seed": 1043, "take": "R", "mode": "none", "row_id": "SHOT-005S"}),
> director\build_reel3_pilot.py:518:    ("002", {"seed": 1012, "take": "R", "mode": "none", "row_id": "SHOT-002S"}),
> director\build_reel3_pilot.py:519:    ("010", {"seed": 1111, "take": "R", "mode": "none", "row_id": "SHOT-010"}),
> director\build_reel3_pilot.py:520:    ("011", {"seed": 1121, "take": "R", "mode": "AS", "row_id": "SHOT-011"}),
> director\build_reel3_pilot.py:521:    ("015A", {"seed": 1171, "take": "R", "mode": "AS", "row_id": "SHOT-015A"}),
> director\build_reel3_pilot.py:522:    ("012A", {"seed": 1131, "take": "R", "mode": "none", "row_id": "SHOT-012A"}),
> director\build_reel3_pilot.py:523:    ("012B", {"seed": 1141, "take": "R", "mode": "none", "row_id": "SHOT-012B"}),
> director\build_reel3_pilot.py:524:    ("014", {"seed": 1161, "take": "R", "mode": "AS", "row_id": "SHOT-014"}),
> director\build_reel3_pilot.py:525:    ("015B", {"seed": 1181, "take": "R", "mode": "none", "row_id": "SHOT-015B"}),
> director\build_reel3_pilot.py:526:    ("016A", {"seed": 1191, "take": "R", "mode": "AS", "row_id": "SHOT-016A"}),
> director\build_reel3_pilot.py:527:    ("016B", {"seed": 1201, "take": "R", "mode": "none", "row_id": "SHOT-016B"}),
  director\build_reel3_pilot.py:528:]
  director\build_reel3_pilot.py:529:
  director\build_reel3_pilot.py:530:
> director\build_reel3_pilot.py:531:def redo_plan(pack=PACK, manifest_path=MANIFEST):
> director\build_reel3_pilot.py:532:    """Rows of batch reel3_redo_run in run order, each with silent=True (mode-none 
rows get the silent line). Returns (rows, meta)."""
  director\build_reel3_pilot.py:533:    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
  director\build_reel3_pilot.py:534:    by_id = {u["unit_id"]: u for u in m["units"]}
> director\build_reel3_pilot.py:535:    pairs = [plan_unit(unit, by_id[unit], pack, silent=True, era=True, **kw) for 
unit, kw in REDO]
  director\build_reel3_pilot.py:536:    return [r for r, _ in pairs], [mt for _, mt in pairs]
  director\build_reel3_pilot.py:537:
  director\build_reel3_pilot.py:538:
> director\build_reel3_pilot.py:539:def build_redo(pack=PACK, manifest_path=MANIFEST, profile=5):
  director\build_reel3_pilot.py:540:    rows, meta = redo_plan(pack, manifest_path)
  director\build_reel3_pilot.py:541:    return build_batch(REDO_BATCH, rows, pack, profile), meta
  director\build_reel3_pilot.py:546:
> director\build_reel3_pilot.py:547:def build_canary(pack=PACK, manifest_path=MANIFEST, profile=5):
> director\build_reel3_pilot.py:548:    """One-shot canary for batch reel3_pilot3: exactly the SHOT-006A take-A row 
(same seed, refs, refvideo and prompt)."""
  director\build_reel3_pilot.py:549:    _, u = load_unit(manifest_path, "006A")
> director\build_reel3_pilot.py:550:    row = build_row("006A", u, Path(pack), seed=1051, take="A", mode="none", 
prompt_name="006A.txt")
  director\build_reel3_pilot.py:551:    return build_batch(CANARY_BATCH, [row], pack, profile)
  director\build_reel3_pilot.py:552:
  director\build_reel3_pilot.py:553:
> director\build_reel3_pilot.py:554:def main(argv=None):
  director\build_reel3_pilot.py:555:    ap = argparse.ArgumentParser(description=__doc__, 
formatter_class=argparse.RawDescriptionHelpFormatter)
  director\build_reel3_pilot.py:556:    ap.add_argument("unit", nargs="?")
> director\build_reel3_pilot.py:557:    ap.add_argument("--seed", type=int, default=None, help="default: the 
manifest's first seed for the unit")
  director\build_reel3_pilot.py:558:    ap.add_argument("--pilot3", action="store_true", help="build batch 
reel3_pilot3 (the six takes in PILOT3)")
  director\build_reel3_pilot.py:559:    ap.add_argument("--canary", action="store_true", help="build the one-shot 
canary reel3_canary_006A (SHOT-006A take A)")
  director\build_reel3_pilot.py:584:    elif a.unit:
> director\build_reel3_pilot.py:585:        build(a.unit, seed=a.seed)
  director\build_reel3_pilot.py:586:    else:
  director\build_reel3_pilot.py:587:        ap.error("give a unit or --pilot3")



codex
The rebuilt batch is present with five upload parts, so I’m decoding those embedded settings from the actual upload payloads now. I’m also checking the prompt text after image-number shifts, since that’s where a correct source prompt can still become wrong in the rendered row.
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import sys,json;sys.path.insert(0,'director');import reel3_preflight as p,build_reel3_pilot as b; blob=p.decode_batch('reel3_redo_run'); rows,meta=b.redo_plan(); print('decoded rows',len(blob),'planned',len(rows)); print('batch keys',list(blob)); print('deadline flags',[(x, x in open('director/colab_batches/reel3_redo_run/run.py',encoding='utf-8').read()) for x in ['14500','15500','--deadline-seconds','--no-qa','--owner-waives-canary']]); print('meta:'); [(lambda r,m: print(json.dumps({'id':r['id'],'unit':m['unit'],'seed':r['seed'],'frames':r['render_frames'],'mode':r.get('audio_mode'),'ipt':r.get('image_prompt_type'),'refs':r.get('refs'),'first_frame':r.get('start_frame'),'last_frame':r.get('end_frame'),'prompt_len':len(r['prompt_override']),'lines':r['prompt_override'].count(chr(10))+1,'era':r['prompt_override'].count(b.ERA_LINE),'silent':r['prompt_override'].count(b.SILENT_LINE),'picture_nums':sorted(set(__import__('re').findall(r'<Picture (\\\\d+)>',r['prompt_override']))),'audio':r.get('audio')},ensure_ascii=False))) (r,m) for r,m in zip(rows,meta)]\"" in D:\aai work\anime_studio_merge
 exited 1 in 182ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys,json;sys.path.insert(0,'director');import reel3_preflight as p,build_reel3_pilot as b; blob=p.decode_batch('reel3_redo_run'); rows,meta=b.redo_plan(); print('decoded rows',len(blob),'planned',len(rows)); print('batch keys',list(blob)); print('deadline flags',[(x, x in open('director/colab_batches/reel3_redo_run/run.py',encoding='utf-8').read()) for x in ['14500','15500','--deadline-seconds','--no-qa','--owner-waives-canary']]); print('meta:'); [(lambda r,m: print(json.dumps({'id':r['id'],'unit':m['unit'],'seed':r['seed'],'frames':r['render_frames'],'mode':r.get('audio_mode'),'ipt':r.get('image_prompt_type'),'refs':r.get('refs'),'first_frame':r.get('start_frame'),'last_frame':r.get('end_frame'),'prompt_len':len(r['prompt_override']),'lines':r['prompt_override'].count(chr(10))+1,'era':r['prompt_override'].count(b.ERA_LINE),'silent':r['prompt_override'].count(b.SILENT_LINE),'picture_nums':sorted(set(__import__('re').findall(r'<Picture (\\d+)>',r['prompt_override']))),'audio':r.get('audio')},ensure_ascii=False))) (r,m) for r,m in zip(rows,meta)]
                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path director\\colab_batches\\reel3_redo_run\\run.py,director\\colab_batches\\reel3_redo_run\\upload_*.py -Pattern 'deadline|15500|14500|no-qa|owner-waives|settings|blobK|render_frames|start_frame|end_frame' -Context 0,1 | Select-Object -First 80; Get-Command python,py | Select-Object Name,Source" in D:\aai work\anime_studio_merge
 succeeded in 2924ms:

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
VyYXRpb25dIEEgMy41MC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgaGlnaC1hbmdsZSA4NW1tIGNsb3NlLXVwIG9mIDxTdWJqZWN0IDE+IG1ha
2luZyB0aGUgZmlyc3QgaGFsZiBvZiBoaXMgZWFybmVzdCBwbGVhIHRvIFlvZ2FuaWRyYSAoUGFydCAxIG9mIGNvbnRpbnVvdXMgYWN0aW9uIGJsb2NrIDAx
NUFCKSwgZm9sbG93aW5nIDxWaWRlbyAxPi4gcmV0ZW50aW9uX2FuYWx5c2lzOiBmdWxseV9wcmVzZXJ2ZWQ6IDxWaWRlbyAxPiA4NW1tIGhpZ2gtYW5nbGU
gcHVzaC1pbiBwYXRoIGFuZCAzLjUwLXNlY29uZCAoODQga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4gdGhyZWUgdmlzaWJsZSBjcm93bmVkIG
ZhY2VzLCB3aGl0ZSBiZWFyZHMsIGtuZWVsaW5nIHR3by1hcm1lZCBqb2luZWQgcGFsbXMgYXQgaGlzIGNoZXN0IGZyb20gPFBpY3R1cmUgMj4uIHBhcnRpY
WxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDM+IGdvbGRlbiBsaWdodCBjb2x1bW5zIGFuZCBkYXJrIG9ic2lkaWFuIGNvbG9ubmFkZSBpbiBzaGFsbG93IGYv
MS44IGJva2VoLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IEN5YW4gYW5kIHZpb2xldCBzdGFybGlnaHQgZnJvbSBZb2dhbmlkcmEgYWJvdmUgc2hpbW1lcmluZyB
hY3Jvc3MgQnJhaG1hJ3MgdXB0dXJuZWQgZmFjZXMuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc3VyZmFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG91cn
MsIHdoaWNoIGFyZSBub3QgY2FycmllZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlwdGlvbjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0aG9sb
2dpY2FsIGFuaW1lIHN0eWxlIChTb2xvIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSBLYWlzZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRlZCwg
aGFuZC1kcmF3biBsaW5lIHdlaWdodCwgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMSBpcyBhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV2aXM
6IGl0IGRlZmluZXMgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuIFBpY3R1cmUgMSBkZWZpbmVzIHRoZSBjaGFyYWN0ZX
IgaWRlbnRpdHkgYW5kIGNvc3R1bWUuIFBpY3R1cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBhbmQgc3R5bGUuIFRoZSBjaGFyYWN0ZXJzJyBvd24gc
3VidGxlIG1vdmVtZW50cyBvZiBicmVhdGhpbmcsIHJvYmVzLCBhbmQgaGFpciBjb21lIGVudGlyZWx5IGZyb20gdGhpcyB0ZXh0IGRlc2NyaXB0aW9uLiBU
aGUgZmluaXNoZWQgcGljdHVyZSBzaG93cyBvbmx5IHRoZSBjaGFyYWN0ZXJzIG9mIHRoZSByZWZlcmVuY2UgcGljdHVyZXMgaW4gdGhlaXIgZW52aXJvbm1
lbnQsIHdpdGggYSBjbGVhbiBwYWludGVkIGZsb29yIGFuZCBiYWNrZ3JvdW5kLiBbU2hvdCAxXSBPcGVuaW5nIHNjZW5lOiBJbnNpZGUgdGhlIGdvbGRlbi
1saXQgb2JzaWRpYW4gY29sb25uYWRlIG9mIDxQaWN0dXJlIDM+LCBzZWVuIGZyb20gYSBoaWdoIDg1bW0gYW5nbGUgbWF0Y2hpbmcgWW9nYW5pZHJhJ3MgZ
G93bndhcmQgcGVyc3BlY3RpdmUsIDxTdWJqZWN0IDE+IGtuZWVscyB3aXRoIGhpcyB3aG9sZSBib2R5IGluIHZpZXcgYW5kIGJvdGggcGFsbXMgcHJlc3Nl
ZCB0b2dldGhlciBhdCBoaXMgY2hlc3QgYW5kIGhpcyB0aHJlZSB2aXNpYmxlIGNyb3duZWQgZmFjZXMgbG9va2luZyBlYXJuZXN0bHkgdXB3YXJkLXJpZ2h
0LiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IFRoaXMgc2hvdCBmb3JtcyB0aGUgZmlyc3QgaGFsZiBvZiBvbmUgY29udGludW91cyBzcG9rZW4gcGxlYS
B0aGF0IGNvbnRpbnVlcyBkaXJlY3RseSBpbnRvIFVuaXQgMDE1QiBhY3Jvc3MgYWxsIDMuNTAgc2Vjb25kcyAoODQga2VwdCBmcmFtZXMpLiBGcm9tIDAuM
jAgdG8gMy4wMCBzZWNvbmRzLCA8U3ViamVjdCAxPiBsaWZ0cyBoaXMgam9pbmVkIHBhbG1zIHNsaWdodGx5IGhpZ2hlciBhdCBoaXMgY2hlc3Qgd2l0aCBh
IHNvZnQgc2lsayBzaGF3bCBydXN0bGUgd2hpbGUgaGlzIGNlbnRyYWwgZmFjZSBkZWxpdmVycyB0aGUgb3BlbmluZyBoYWxmIG9mIGhpcyBwbGVhLCBzcGV
ha2luZyB3aXRoIG5hdHVyYWwgbGlwIG1vdmVtZW50cyBzeW5jaHJvbml6ZWQgYXMgaGlzIGJyb3cgY3JlYXNlcyBpbiBlYXJuZXN0IHN1cHBsaWNhdGlvbi
4gRnJvbSAzLjAwIHRvIDMuNTAgc2Vjb25kcywgY29vbCBjeWFuLWFuZC12aW9sZXQgc3RhcmxpZ2h0IGZyb20gdGhlIEdvZGRlc3MgYWJvdmUgc2hpbW1lc
nMgc29mdGx5IGFjcm9zcyBoaXMgZ29sZGVuIGNyb3ducyBhbmQgd2hpdGUgYmVhcmRzIHdpdGggYSBnZW50bGUgc3RhcmxpZ2h0IGNoaW1lIGFzIHRoZSBj
b250aW51b3VzIHNlbnRlbmNlIGJyaWRnZXMgZGlyZWN0bHkgaW50byBVbml0IDAxNUIuIE1vdXRoIGFuZCBleHByZXNzaW9uIGxvY2s6IHNwZWFraW5nIHd
pdGggbmF0dXJhbCBsaXAgbW92ZW1lbnRzIHN5bmNocm9uaXplZC4gT25seSA8U3ViamVjdCAxPidzIGNlbnRyYWwgZmFjZSBtb3ZlcyBpdHMgbGlwczsgaG
lzIHR3byBzaWRlIGZhY2VzIGtlZXAgdGhlaXIgbW91dGhzIGNsb3NlZCBhbmQgcGVyZmVjdGx5IHN0aWxsLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuM
DAgdG8gMy41MCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdyBmb3VyLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGF0IDEuNDUgbWV0cmVzIGhl
aWdodCB3aXRoIGFuIDg1bW0gbGVucyB0b3dhcmQgQnJhaG1hJ3MgdXB0dXJuZWQgZmFjZXMuIERpZWdldGljIHNvdW5kIGN1ZXM6IEEgc29mdCBzaWxrIHN
oYXdsIHJ1c3RsZSBvcGVucyBhdCAwLjIwIHNlY29uZHMgYXMgQnJhaG1hIGxpZnRzIGhpcyBqb2luZWQgcGFsbXMgc2xpZ2h0bHkgaGlnaGVyIGF0IGhpcy
BjaGVzdCwgZm9sbG93ZWQgYnkgYSBnZW50bGUgZ29sZGVuLWN5YW4gc3RhcmxpZ2h0IHNoaW1tZXIgYWNyb3NzIGhpcyBjcm93bnMgYXQgMi4yMCBzZWNvb
mRzLiBFbmRpbmcgc3RhdGU6IEF0IDMuNTAgc2Vjb25kcywgdGhlIHNob3QgZW5kcyBtaWQtcGxlYSBvbiBCcmFobWEncyBlYXJuZXN0IHVwdHVybmVkIGZh
Y2VzIGxvb2tpbmcgdXB3YXJkLXJpZ2h0LiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGg
gc2VwYXJhdGVzIHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZC
BjcmlzcCBoYW5kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZ
G93IGZsb29yIGJldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWlj
YWwgcHJvcG9ydGlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9
jaywgc2ltcGxlIGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm
8gZG9tZXMsIG1pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZ
XJlIGluIHRoZSBwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvZnQgbmF0dXJhbCBhbWJpZW5jZSBvbmx5LiBub25fZGllZ2V0aWNfbXVzaWM6IE4v
QSIsICJpbWFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDEwNywgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIsICJyZXNvbHV0aW9uIjogIjc2OHg
xMzQ0IiwgImltYWdlX3Byb21wdF90eXBlIjogIlMiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICJBUyIsIC
JzZWVkIjogMTE3MSwgImltYWdlX3N0YXJ0IjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fTE9PS19QTEFURV8wMTVBX19maW5hbC5qcGciLCAia
W1hZ2VfcmVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19TSEVFVF9CUkFITUFfSEVBRF9QUk9QU19uYXRpdmVfX2ZpbmFsLmpwZyIsICIv
Y29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FNl9TVEFHRV9TSURFXzl4MTZfMktfX2ZpbmFsLmpwZyJdLCAiaW1hZ2VfcmVmc19yZWxhdGl2ZV9
zaXplIjogMTAwLCAicmVtb3ZlX2JhY2tncm91bmRfaW1hZ2VzX3JlZiI6IDAsICJ2aWRlb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZn
ZpZGVvX18wMTVBLm1wNCIsICJhdWRpb19ndWlkZSI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL2F1ZGlvX18wMTVBLndhdiJ9LCAiU0hPVC0wMTJBIjoge
yJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJpdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhdGVkX2xv
cmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9oM19mbGV
4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29ycyJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiAiZXVsZX
IiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlkYW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdCI6IDEyL
CAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZW1lbnQi
OiAibm9uZSJ9LCAicHJvbXB0IjogIjxQaWN0dXJlIDE+IGlzIHRoZSBzdGFydCBmcmFtZSBvZiBbU2hvdCAxXSBhdCAwLjAwIHNlY29uZHMuIHN1YmplY3R
fZGVmaW5pdGlvbnM6IDxTdWJqZWN0IDE+IGlzIHRoZSBHcmVhdCBHb2RkZXNzIFlvZ2FuaWRyYSBWaXNobnVtYXlhIGZyb20gPFBpY3R1cmUgMj4gKGEgY2
hhcmFjdGVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pOiBhIHRhbGwsIGV4Y
Wx0ZWQsIGdsb3NzeSBjb2xseXJpdW0tZGFyayAoa2FqYWwtYmxhY2spIGdvZGRlc3Mgd2l0aCBsdW1pbm91cyB3aGl0ZSBwdXBpbGxlc3MgZXllcywgYSBn
bG93aW5nIHZlcnRpY2FsIGdvbGRlbiB0aGlyZC1leWUgbWFyayBvbiBoZXIgZm9yZWhlYWQsIHZvbHVtaW5vdXMgdW5ib3VuZCBkYXJrIGhhaXIsIGdvbGQ
gamV3ZWxsZXJ5LCBhbmQgYSBzdGFycnkgcHVycGxlLWluZGlnbyBzaWxrIHNhcmksIHNlYXRlZCByZWdhbGx5IHNpZGUtc2FkZGxlIHVwb24gaGVyIG1hc3
NpdmUgZGVlcC12aW9sZXQgbGlvbiB3aG9zZSBtYW5lIHNoaW1tZXJzIHdpdGggY3lhbi1hbmQtdmlvbGV0IG5lYnVsYSBzdGFyZHVzdC4gU2hlIGhhcyBle
GFjdGx5IGZvdXIgYXJtczogaGVyIHVwcGVyLXJpZ2h0IGhhbmQgZ3JpcHMgYSBjdXJ2ZWQgc3dvcmQgd3JlYXRoZWQgaW4gY3JpbXNvbi1tYWdlbnRhIGZs
YW1lLCBoZXIgdXBwZXItbGVmdCBoYW5kIGhvbGRzIGEgZ2xvd2luZyBjeWFuLWJsdWUgbG90dXMsIGhlciBsb3dlci1yaWdodCBoYW5kIGlzIHJhaXNlZCB
pbiBhbiBvcGVuLXBhbG0gQWJoYXlhIGdlc3R1cmUsIGFuZCBoZXIgbG93ZXItbGVmdCBoYW5kIGlzIGxvd2VyZWQgaW4gYW4gb3Blbi1wYWxtIFZhcmFkYS
BnZXN0dXJlLiA8UGljdHVyZSAzPiBpcyB0aGUgY29sb3NzYWwgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugd2l0aCB2ZXJ0aWNhbCBjb2x1bW5zIG9mI
GdvbGQgbGlnaHQsIGNvbmNlbnRyaWMgZ29sZGVuIG1hbmRhbGEgcmluZ3MsIGFuZCBhIHJlZmxlY3RpdmUgZGFyayBmbG9vci4gPFZpZGVvIDE+IGlzIHRo
ZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmN
lIGdlbmVyYXRpb25dIEEgNi40MC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgbG93LWFuZ2xlIGZ1bGwtZmlndXJlIGhlcm8gcmV2ZWFsIG9mIG
ZvdXItYXJtZWQgPFN1YmplY3QgMT4gc2VhdGVkIG9uIGhlciBsaW9uIGluIHRoZSBjb3NtaWMgbWFuaWZlc3RhdGlvbiBzdGFnZSwgZm9sbG93aW5nIDxWa
WRlbyAxPi4gcmV0ZW50aW9uX2FuYWx5c2lzOiBmdWxseV9wcmVzZXJ2ZWQ6IDxWaWRlbyAxPiBsb3ctYW5nbGUgcHVzaC1pbiBwYXRoIGFuZCBleHRlbmRl
ZCA2LjQwLXNlY29uZCAoMTU0IGtlcHQgZnJhbWVzKSB0aW1pbmc7IDxTdWJqZWN0IDE+IGV4YWN0IGZvdXIgYXJtcywgc3dvcmQsIGJsdWUgbG90dXMsIGd
sb3NzeSBrYWphbC1kYXJrIHNraW4sIHdoaXRlIHB1cGlsbGVzcyBleWVzLCB2ZXJ0aWNhbCB0aGlyZCBleWUsIHVuYm91bmQgaGFpciwgYW5kIGxpb24gZn
JvbSA8UGljdHVyZSAyPi4gcGFydGlhbGx5X3ByZXNlcnZlZDogPFBpY3R1cmUgMz4gdmVydGljYWwgZ29sZCBsaWdodCBjb2x1bW5zLCBkYXJrIGVjbGlwc
2UgbWFuZGFsYSBkaXNjLCBhbmQgcmVmbGVjdGl2ZSBkYXJrIGZsb29yLiBhdHRyaWJ1dGVfdHJhbnNmZXI6IEhpZ2gtY29udHJhc3QgZ29sZCBjb2x1bW5z
IGFnYWluc3QgZ2xvc3N5IGNvbGx5cml1bS1ibGFjayBza2luIGFuZCB2aW9sZXQtY3lhbiBuZWJ1bGEgYWNjZW50cy4gd2Vha19yZWZlcmVuY2U6IDxWaWR
lbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2
Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKd
Wp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBW
aWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmc
gb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb2
5tZW50IGFuZCBzdHlsZS4gVGhlIGNoYXJhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZ
W50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhl
IHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG9
0IDFdIE9wZW5pbmcgc2NlbmU6IEF0IHRoZSBjZW50cmUgb2YgdGhlIG1vbnVtZW50YWwgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugb2YgPFBpY3R1cm
UgMz4sIGZyYW1lZCBpbiBhIGxvdy1hbmdsZSAzNW1tIGZ1bGwtYm9keSBoZXJvIHNob3QgYWdhaW5zdCB0aGUgZ2lhbnQgZGFyayBlY2xpcHNlIGRpc2MgY
W5kIHZlcnRpY2FsIGNvbHVtbnMgb2YgZ29sZCBsaWdodCwgPFN1YmplY3QgMT4gc2l0cyByZWdhbGx5IHNpZGUtc2FkZGxlIG9uIGhlciBtYXNzaXZlIG5l
YnVsYS1tYW5lZCBsaW9uIHdpdGggYWxsIGZvdXIgYXJtcywgaGVyIHN3b3JkLCBhbmQgaGVyIGJsdWUgbG90dXMgY2xlYXJseSB2aXNpYmxlIGluc2lkZSB
0aGUgZnJhbWUgYW5kIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gQWN0aW9uIGluIHBsYXliYWNrIG9yZGVyOiBUaGUgaGVybyByZXZlYWwgcGFjZXMgbW
FqZXN0aWNhbGx5IGFjcm9zcyB0aGUgZnVsbCBleHRlbmRlZCA2LjQwLXNlY29uZCBkdXJhdGlvbiAoMTU0IGtlcHQgZnJhbWVzKS4gRnJvbSAwLjAwIHRvI
DIuMDAgc2Vjb25kcywgZ29sZGVuIG1hbmRhbGEgcmluZ3Mgc2hpbW1lciBzb2Z0bHkgYmVoaW5kIDxTdWJqZWN0IDE+IHdpdGggYSBkZWVwIGNvc21pYyBt
YW5pZmVzdGF0aW9uIHJlc29uYW5jZSBhcyBoZXIgZ2xvc3N5IGthamFsLWRhcmsgZm9ybSBhbmQgZm91ciBhcm1zIGhvbGQgdGhlaXIgc292ZXJlaWduIHN
pbGhvdWV0dGUgd2l0aCBoZXIgbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIEZyb20gMi4wMCB0byA0LjIwIHNlY29uZHMsIHRoZSBtYXNzaXZlIHZpb2xldCBsaW
9uIGJlbmVhdGggaGVyIHNoaWZ0cyBpdHMgZnJvbnQgcGF3IHNsaWdodGx5IG9uIHRoZSByZWZsZWN0aXZlIGRhcmsgZmxvb3IgYW5kIGV4aGFsZXMgYSBsb
3csIGNhbG0gYnJlYXRoIHdoaWxlIGJpb2x1bWluZXNjZW50IGN5YW4tYW5kLXZpb2xldCBzdGFyZHVzdCBkcmlmdHMgdGhyb3VnaCBpdHMgbWFuZS4gRnJv
bSA0LjIwIHRvIDYuNDAgc2Vjb25kcywgY3JpbXNvbi1tYWdlbnRhIGVuZXJneSByaXBwbGVzIHNsb3dseSBhbG9uZyB0aGUgY3VydmVkIHN3b3JkIGluIGh
lciB1cHBlci1yaWdodCBoYW5kIGFuZCBzYXBwaGlyZSBsaWdodCBwdWxzZXMgZ2VudGx5IGZyb20gdGhlIGJsdWUgbG90dXMgaW4gaGVyIHVwcGVyLWxlZn
QgaGFuZCB3aXRoIGEgc29mdCBlbmVyZ3kgaHVtIHdoaWxlIGhlciB2b2x1bWlub3VzIHVuYm91bmQgZGFyayBoYWlyIGFuZCBzdGFycnkgc2lsayBzYXJpI
GJpbGxvdyBpbiBzbG93IG1vdGlvbi4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6
IEZyb20gMC4wMCB0byA2LjQwIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93LCBjb250aW51b3VzIGZpdmUtcGVyY2VudCBmb3J3YXJkIHB1c2g
taW4gZnJvbSBhIGxvdyBoZXJvIGFuZ2xlLCByaXNpbmcgZ2VudGx5IGZyb20gMC44NSBtZXRyZXMgdG8gMC45NSBtZXRyZXMgd2hpbGUga2VlcGluZyB0aG
UgZW50aXJlIGdvZGRlc3MgYW5kIGxpb24gc2lsaG91ZXR0ZSBpbnNpZGUgdGhlIGZyYW1lLiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBBIGRlZXAgY29zbWljI
G1hbmlmZXN0YXRpb24gcmVzb25hbmNlIGJsb29tcyBhdCAwLjMwIHNlY29uZHMsIHRoZSBsaW9uIGV4aGFsZXMgYSBsb3cgY2FsbSBicmVhdGggYXQgMi4y
MCBzZWNvbmRzLCBhbmQgc2lsayByb2JlcyBhbmQgc3dvcmQgZmxhbWUgaHVtIHNvZnRseSB0aHJvdWdoIDYuNDAgc2Vjb25kcy4gRW5kaW5nIHN0YXRlOiB
BdCA2LjQwIHNlY29uZHMsIHRoZSBsb3ctYW5nbGUgZnVsbC1maWd1cmUgc2hvdCBob2xkcyBvbiB0aGUgY29tcGxldGUsIHVuY3JvcHBlZCBzaWxob3VldH
RlIG9mIGZvdXItYXJtZWQgWW9nYW5pZHJhIG9uIGhlciBsaW9uLiBWaXN1YWwgY3JhZnQ6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVzI
HRoZSBzb2Z0LWZvY3VzIGJhY2tncm91bmQgYW5kIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIHdpdGggY3Jpc3AgaW5rIGNvbnRvdXJzIGFuZCBhIGRlZXAgaW5k
aWdvIHNoYWRvdyBmbG9vci4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgSW5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQ
gc3RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVyLCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cy
wgTXVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCBubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZ
S4gb3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IERlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2UgcmVzb25hbmNlIHdpdGgg
YSBjYWxtIHZlbHZldCBhaXIgaHVtLiBBIGRlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gcmVzb25hbmNlIGJsb29tcyBhdCAwLjMwIHNlY29uZHMsIHRoZSB
saW9uIGV4aGFsZXMgYSBsb3cgY2FsbSBicmVhdGggYXQgMi4yMCBzZWNvbmRzLCBhbmQgc2lsayByb2JlcyBhbmQgc3dvcmQgZmxhbWUgaHVtIHNvZnRseS
B0aHJvdWdoIDYuNDAgc2Vjb25kcy4gTm8gc3BlZWNoLCBubyB2b2ljZXMsIG5vIHNpbmdpbmcsIG5vIG11cm11cmluZyBvciBjcm93ZCBjaGF0dGVyLiBub
25fZGllZ2V0aWNfbXVzaWM6IE4vQSIsICJpbWFnZV9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDE1OCwgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIs
ICJyZXNvbHV0aW9uIjogIjc2OHgxMzQ0IiwgImltYWdlX3Byb21wdF90eXBlIjogIlMiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19
wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExMzEsICJpbWFnZV9zdGFydCI6ICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0xPT0tfUExBVEVfMD
EyQV9fZmluYWwuanBnIiwgImltYWdlX3JlZnMiOiBbIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fWU9HQU5JRFJBX01BU1RFUl9GUk9aRU5fdjJfX
2ZpbmFsLmpwZyIsICIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX0VOVl9FNl9TVEFHRV85eDE2XzJLX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNf
cmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWNrZ3JvdW5kX2ltYWdlc19yZWYiOiAwLCAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2l
ucHV0cy9yZWZ2aWRlb19fMDEyQS5tcDQifSwgIlNIT1QtMDEyQiI6IHsibW9kZWxfdHlwZSI6ICJtaW5pbWF4X2gzX3Npbmd1bGFyaXR5X3YyX3BydW5lZC
IsICJzZXR0aW5nc192ZXJzaW9uIjogMi44MiwgImFjdGl2YXRlZF9sb3JhcyI6IFsiaHR0cHM6Ly9odWdnaW5nZmFjZS5jby9QaWthLUxhYnMvUGlrYS1IM
y1GbGV4LVR1cmJvLUxvUkEvcmVzb2x2ZS9tYWluL3Bpa2FfaDNfZmxleF90dXJib184c3RlcF9oZF9yZWYydmEuc2FmZXRlbnNvcnMiXSwgImxvcmFzX211
bHRpcGxpZXJzIjogIjEuMCIsICJzYW1wbGVfc29sdmVyIjogImV1bGVyIiwgIm51bV9pbmZlcmVuY2Vfc3RlcHMiOiA4LCAiZ3VpZGFuY2VfcGhhc2VzIjo
gMSwgImd1aWRhbmNlX3NjYWxlIjogMSwgImZsb3dfc2hpZnQiOiAxMiwgImN1c3RvbV9zaWdtYXMiOiAiIiwgInNraXBfc3RlcHNfY2FjaGVfdHlwZSI6IC
IiLCAiY3VzdG9tX3NldHRpbmdzIjogeyJhdWRpb19yZWZpbmVtZW50IjogIm5vbmUifSwgInByb21wdCI6ICJzdWJqZWN0X2RlZmluaXRpb25zOiA8U3Via
mVjdCAxPiBpcyB0aGUgR3JlYXQgR29kZGVzcyBZb2dhbmlkcmEgVmlzaG51bWF5YSBmcm9tIDxQaWN0dXJlIDE+IChhIGNoYXJhY3RlciBsb29rIHJlZmVy
ZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogdGhlIGdsb3NzeSBrYWphbC1kYXJrIGZvdXItYXJ
tZWQgZ29kZGVzcyB3aXRoIGx1bWlub3VzIHdoaXRlIHB1cGlsbGVzcyBleWVzLCB2ZXJ0aWNhbCBnb2xkZW4gZm9yZWhlYWQgdGhpcmQtZXllIG1hcmssIH
VuYm91bmQgZGFyayBoYWlyLCBnb2xkIG5lY2tsYWNlcywgYW5kIHN0YXJyeSBwdXJwbGUtaW5kaWdvIHNpbGsgc2FyaSBzZWF0ZWQgb24gaGVyIHZpb2xld
CBuZWJ1bGEtbWFuZWQgbGlvbiwgZGlzcGxheWluZyBoZXIgdXBwZXItcmlnaHQgZmxhbWluZyBjdXJ2ZWQgc3dvcmQsIHVwcGVyLWxlZnQgZ2xvd2luZyBj
eWFuLWJsdWUgbG90dXMsIGxvd2VyLXJpZ2h0IG9wZW4tcGFsbSBBYmhheWEgaGFuZCwgYW5kIGxvd2VyLWxlZnQgb3Blbi1wYWxtIFZhcmFkYSBoYW5kLiA
8UGljdHVyZSAyPiBpcyB0aGUgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugd2l0aCB2ZXJ0aWNhbCBnb2xkIGxpZ2h0IGNvbHVtbnMgYW5kIGNvbmNlbn
RyaWMgbWFuZGFsYSByaW5ncy4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFna
W5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNS4yMi1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgNTBt
bSBtZWRpdW0tbG9uZyBwb3J0cmFpdCBzaG90IHNob3djYXNpbmcgPFN1YmplY3QgMT4ncyBmb3VyIGFybXMsIHN3b3JkLCBibHVlIGxvdHVzLCB1bmJvdW5
kIGhhaXIsIGFuZCBsaW9uIGluIHRoZSBjb3NtaWMgc3RhZ2UsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2
VydmVkOiA8VmlkZW8gMT4gbGV2ZWwgNTBtbSBwdXNoLWluIHBhdGggYW5kIGV4dGVuZGVkIDUuMjItc2Vjb25kICgxMjYga2VwdCBmcmFtZXMpIHRpbWluZ
zsgPFN1YmplY3QgMT4gZm91ci1hcm0gaWNvbm9ncmFwaHksIHN3b3JkLCBibHVlIGxvdHVzLCBhbmQgbGlvbiBoZWFkIGZyb20gPFBpY3R1cmUgMT4uIHBh
cnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IGdvbGRlbiBsaWdodCBjb2x1bW5zIGFuZCBkYXJrIG1hbmRhbGEgc3RhZ2UgYmFja2Ryb3AuIGF0dHJ
pYnV0ZV90cmFuc2ZlcjogQ3Jpc3AgY2VsLXNoYWRlZCByaW0gbGlnaHRpbmcgZnJvbSB0aGUgY3JpbXNvbiBzd29yZCBmbGFtZSBhbmQgY3lhbiBibHVlIG
xvdHVzLiB3ZWFrX3JlZmVyZW5jZTogPFZpZGVvIDE+IHN1cmZhY2UgdG9uZXMgYW5kIG1hcmtlciBjb2xvdXJzLCB3aGljaCBhcmUgbm90IGNhcnJpZWQga
W50byB0aGUgcGljdHVyZS4gZGV0YWlsZWRfZGVzY3JpcHRpb246IDJELWFuaW1hdGVkLCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBzdHlsZSAoU29sbyBM
ZXZlbGluZyAvIERlbW9uIFNsYXllciAvIEp1anV0c3UgS2Fpc2VuIGluZmx1ZW5jZSksIGNlbC1zaGFkZWQsIGhhbmQtZHJhd24gbGluZSB3ZWlnaHQsIHB
haW50ZWQgbXVsdGktcGxhbmUgZGVwdGguIFZpZGVvIDEgaXMgYSBwbGFpbiBncmV5IEJsZW5kZXIgcHJldmlzOiBpdCBkZWZpbmVzIGNhbWVyYSBwYXRoLC
BsYXlvdXQsIHN0YWdpbmcgYW5kIHRpbWluZyBvbmx5LiBQaWN0dXJlIDEgZGVmaW5lcyB0aGUgY2hhcmFjdGVyIGlkZW50aXR5IGFuZCBjb3N0dW1lLiBQa
WN0dXJlIDIgZGVmaW5lcyB0aGUgZW52aXJvbm1lbnQgYW5kIHN0eWxlLiBUaGUgY2hhcmFjdGVycycgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJlYXRo
aW5nLCByb2JlcywgYW5kIGhhaXIgY29tZSBlbnRpcmVseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwdGlvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2hvd3M
gb25seSB0aGUgY2hhcmFjdGVycyBvZiB0aGUgcmVmZXJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVudmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbnRlZC
BmbG9vciBhbmQgYmFja2dyb3VuZC4gW1Nob3QgMV0gT3BlbmluZyBzY2VuZTogRnJhbWVkIGluIGEgNTBtbSBtZWRpdW0tbG9uZyBwb3J0cmFpdCBpbnNpZ
GUgPFBpY3R1cmUgMj4gZnJvbSB0aGUgbGlvbidzIG5vYmxlIGhlYWQgdXAgdG8gdGhlIHRpcCBvZiBoZXIgcmFpc2VkIHN3b3JkLCA8U3ViamVjdCAxPiBz
aXRzIGNlbnRyZWQgd2l0aCBhbGwgZm91ciBhcm1zIGFuZCBoYW5kcyBjbGVhcmx5IHZpc2libGUgaW5zaWRlIHRoZSB2ZXJ0aWNhbCBjYW52YXMgYW5kIGh
lciBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gQWN0aW9uIGluIHBsYXliYWNrIG9yZGVyOiBBY3Jvc3MgdGhlIGZ1bGwgZXh0ZW5kZWQgNS4yMi1zZWNvbmQgZH
VyYXRpb24gKDEyNiBrZXB0IGZyYW1lcyksIDxTdWJqZWN0IDE+IGhvbGRzIGhlciBzZXJlbmUgc292ZXJlaWduIHBvc3R1cmUgd2l0aCBoZXIgbGlwcyBjb
G9zZWQsIHJlbGF4ZWQuIEZyb20gMC4wMCB0byAxLjgwIHNlY29uZHMsIHNsb3cgY3JpbXNvbi1tYWdlbnRhIGZsYW1lIHRvbmd1ZXMgcmlwcGxlIGFsb25n
IHRoZSBjdXJ2ZWQgc3dvcmQgYmxhZGUgaW4gaGVyIHVwcGVyLXJpZ2h0IGhhbmQgd2l0aCBhIHNvZnQgZmlyZSBodW0sIGNhc3Rpbmcgd2FybSBoaWdobGl
naHRzIGFjcm9zcyBoZXIgdXBwZXItcmlnaHQgYXJtbGV0LiBGcm9tIDEuODAgdG8gMy42MCBzZWNvbmRzLCB0aGUgY3lhbi1ibHVlIGxvdHVzIGluIGhlci
B1cHBlci1sZWZ0IGhhbmQgcHVsc2VzIHdpdGggc2FwcGhpcmUgbGlnaHQgYW5kIHJlbGVhc2VzIGZpbmUgZ2xvd2luZyBwb2xsZW4gbW90ZXMgYWNjb21wY
W5pZWQgYnkgYSBkZWxpY2F0ZSBjcnlzdGFsbGluZSBjaGltZSwgd2hpbGUgaGVyIGxvd2VyIEFiaGF5YSBhbmQgVmFyYWRhIHBhbG1zIHJlbWFpbiBzdGVh
ZHkuIEZyb20gMy42MCB0byA1LjIyIHNlY29uZHMsIGhlciB2b2x1bWlub3VzIHVuYm91bmQgZGFyayBoYWlyIGFuZCB0aGUgYmlvbHVtaW5lc2NlbnQgY3l
hbi12aW9sZXQgbWFuZSBvZiBoZXIgbGlvbiBzd2F5IGdlbnRseSBpbiBhIHNsb3cgY29zbWljIGJyZWV6ZS4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jaz
ogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gMC4wMCB0byA1LjIyIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzb
G93LCBsZXZlbCBmb3VyLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGF0IDEuMjUgbWV0cmVzIGhlaWdodCB3aXRoIGEgNTBtbSBsZW5zLCBrZWVwaW5nIGFs
bCBmb3VyIGhhbmRzLCB0aGUgc3dvcmQsIHRoZSBibHVlIGxvdHVzLCBhbmQgdGhlIGxpb24ncyBoZWFkIGluc2lkZSB0aGUgZnJhbWUuIERpZWdldGljIHN
vdW5kIGN1ZXM6IEEgc29mdCBjcmltc29uIGZsYW1lIGh1bXMgYWxvbmcgdGhlIGN1cnZlZCBzd29yZCBhdCAwLjYwIHNlY29uZHMsIGEgZGVsaWNhdGUgY3
J5c3RhbGxpbmUgY2hpbWUgcmluZ3MgZnJvbSB0aGUgZ2xvd2luZyBibHVlIGxvdHVzIGF0IDIuNDAgc2Vjb25kcywgYW5kIHNpbGsgcm9iZXMgYmlsbG93I
GdlbnRseSBpbiB0aGUgY29zbWljIGJyZWV6ZSB0aHJvdWdoIDUuMjIgc2Vjb25kcy4gRW5kaW5nIHN0YXRlOiBBdCA1LjIyIHNlY29uZHMsIHRoZSBzaG90
IGhvbGRzIG9uIGEgY2xlYXIsIHVuY3JvcHBlZCBwb3J0cmFpdCBvZiBZb2dhbmlkcmEncyBmb3VyIGFybXMsIHN3b3JkLCBibHVlIGxvdHVzLCBhbmQgbGl
vbi4gVmlzdWFsIGNyYWZ0IGFuZCBsaWdodGluZyBjb250aW51aXR5OiBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoIHNlcGFyYXRlcyB0aGUgc29mdC1mb2
N1cyBmYXIgYmFja2dyb3VuZCwgdHdvLXRvbmUgY2VsLXNoYWRlZCBtaWRncm91bmQgYXJjaGl0ZWN0dXJlLCBhbmQgY3Jpc3AgaGFuZC1kcmF3biBpbmsgY
29udG91cnMgb24gdGhlIGZvcmVncm91bmQgY2hhcmFjdGVyLCBtYWludGFpbmluZyBhIGRlZXAgaW5kaWdvIHNoYWRvdyBmbG9vciBiZXR3ZWVuIHRocmVl
IGFuZCBzaXggSVJFIHdpdGggY29uc2lzdGVudCBjb2xvdXIgdGVtcGVyYXR1cmUgYW5kIHN0YWJsZSBhbmF0b21pY2FsIHByb3BvcnRpb25zIGFjcm9zcyB
ldmVyeSBmcmFtZS4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgSW5kaWEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQgc3Rvbm
UgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVyLCBhbmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cywgTXVna
GFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCBubyBnbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZS4gb3Zl
cmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IERlZXAgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2UgcmVzb25hbmNlIHdpdGggYSBjYWx
tIHZlbHZldCBhaXIgaHVtLiBBIHNvZnQgY3JpbXNvbiBmbGFtZSBodW1zIGFsb25nIHRoZSBjdXJ2ZWQgc3dvcmQgYXQgMC42MCBzZWNvbmRzLCBhIGRlbG
ljYXRlIGNyeXN0YWxsaW5lIGNoaW1lIHJpbmdzIGZyb20gdGhlIGdsb3dpbmcgYmx1ZSBsb3R1cyBhdCAyLjQwIHNlY29uZHMsIGFuZCBzaWxrIHJvYmVzI
GJpbGxvdyBnZW50bHkgaW4gdGhlIGNvc21pYyBicmVlemUgdGhyb3VnaCA1LjIyIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5n
LCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdHRlci4gbm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGg
iOiAxNDEsICJzbGlkaW5nX3dpbmRvd19zaXplIjogMzYyLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidm
lkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExNDEsICJpbWFnZV9yZWZzIjogWyIvY29udGVud
C9XYW4yR1AvaW5wdXRzL3JlZnNfX1lPR0FOSURSQV9NQVNURVJfRlJPWkVOX3YyX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZz
X19FTlZfRTZfU1RBR0VfSE9MRF85eDE2XzJLX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWNrZ3J
vdW5kX2ltYWdlc19yZWYiOiAwLCAidmlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZ2aWRlb19fMDEyQi5tcDQifSwgIlNIT1QtMD
E0IjogeyJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJpdHlfdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhd
GVkX2xvcmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2EtTGFicy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9o
M19mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29ycyJdLCAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiA
iZXVsZXIiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlkYW5jZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdC
I6IDEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19jYWNoZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZ
W1lbnQiOiAibm9uZSJ9LCAicHJvbXB0IjogInN1YmplY3RfZGVmaW5pdGlvbnM6IDxTdWJqZWN0IDE+IGlzIHRoZSBHcmVhdCBHb2RkZXNzIFlvZ2FuaWRy
YSBWaXNobnVtYXlhIGZyb20gPFBpY3R1cmUgMT4gKGEgY2hhcmFjdGVyIGxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5ldmV
yIGFwcGVhciBpbiB0aGUgdmlkZW8pOiBmcmFtZWQgaW4gYW4gODVtbSBsb3ctYW5nbGUgbWVkaXVtIGNsb3NlLXVwIGZyb20gdXBwZXIgY2hlc3QgdG8gY3
Jvd24sIHdpdGggZ2xvc3N5IGNvbGx5cml1bS1kYXJrIHNraW4sIGx1bWlub3VzIHdoaXRlIHB1cGlsbGVzcyBleWVzLCBhIGdsb3dpbmcgdmVydGljYWwgZ
29sZGVuIGZvcmVoZWFkIHRoaXJkLWV5ZSBtYXJrLCBnb2xkIGpodW1rYSBlYXJyaW5ncyBhbmQgbmVja2xhY2VzLCB1bmJvdW5kIGRhcmsgaGFpciwgc3Rh
cnJ5IHB1cnBsZS1pbmRpZ28gc2lsayBzYXJpLCBoZXIgbG93ZXItcmlnaHQgaGFuZCByYWlzZWQgaW4gYW4gb3Blbi1wYWxtIEFiaGF5YSBnZXN0dXJlIGF
0IGxvd2VyLWxlZnQsIGFuZCB0aGUgZ2xvd2luZyBjeWFuLWJsdWUgbG90dXMgaGVsZCBhdCB0aGUgcmlnaHQgZWRnZS4gPFBpY3R1cmUgMj4gaXMgdGhlIG
Nsb3NlLXVwIGNvc21pYyBtYW5pZmVzdGF0aW9uIHN0YWdlIHdpdGggdGhlIGdpYW50IGNpcmN1bGFyIGJsYWNrLWFuZC1nb2xkIGVjbGlwc2Ugb2N1bHVzI
GJlaGluZCBoZXIgaGVhZC4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5n
LCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNS41MC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgODVtbSB
jbG9zZS11cCBvZiA8U3ViamVjdCAxPiBhZGRyZXNzaW5nIEJyYWhtYSB3aXRoIGNhbG0gc292ZXJlaWduIGRpZ25pdHkgYmVmb3JlIHRoZSBnb2xkZW4gZW
NsaXBzZSBvY3VsdXMsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8VmlkZW8gMT4gODVtbSBjb
G9zZS11cCBwdXNoLWluIHBhdGggYW5kIDUuNTAtc2Vjb25kIHRpbWluZzsgPFN1YmplY3QgMT4ga2FqYWwtZGFyayBmYWNlLCB3aGl0ZSBwdXBpbGxlc3Mg
ZXllcywgdmVydGljYWwgdGhpcmQtZXllIG1hcmssIEFiaGF5YSBoYW5kLCBhbmQgYmx1ZSBsb3R1cyBmcm9tIDxQaWN0dXJlIDE+LiBwYXJ0aWFsbHlfcHJ
lc2VydmVkOiA8UGljdHVyZSAyPiBjb25jZW50cmljIGdvbGRlbiBtYW5kYWxhIG9jdWx1cyBiZWhpbmQgaGVyIGhlYWQgaW4gc2hhbGxvdyBmLzEuOCBkZX
B0aCBvZiBmaWVsZC4gYXR0cmlidXRlX3RyYW5zZmVyOiBTbG93IGdvbGRlbiBsaWdodCByaXBwbGUgaW4gdGhlIG9jdWx1cyBoYWxvIGFuZCBzYXBwaGlyZ
SByaW0gbGlnaHQgZnJvbSB0aGUgYmx1ZSBsb3R1cy4gd2Vha19yZWZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCBtYXJrZXIgY29sb3Vy
cywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZCwgZGFyayBteXRob2x
vZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpLCBjZWwtc2hhZGVkLC
BoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBCbGVuZGVyIHByZXZpc
zogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXMgdGhlIGNoYXJhY3Rl
ciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gVGhlIGNoYXJhY3RlcnMnIG93biB
zdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZGVzY3JpcHRpb24uIF
RoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0aGVpciBlbnZpcm9ub
WVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEZyYW1lZCBpbiBhIHNoYXJw
IDg1bW0gbG93LWFuZ2xlIG1lZGl1bSBjbG9zZS11cCBpbiBmcm9udCBvZiB0aGUgY2lyY3VsYXIgYmxhY2stYW5kLWdvbGQgZWNsaXBzZSBvY3VsdXMgb2Y
gPFBpY3R1cmUgMj4sIDxTdWJqZWN0IDE+IGdhemVzIGNhbG1seSBkb3duLWxlZnQgdG93YXJkIEJyYWhtYSB3aXRoIGhlciBsdW1pbm91cyB3aGl0ZSBwdX
BpbGxlc3MgZXllcyBhbmQgZ2xvd2luZyB2ZXJ0aWNhbCBmb3JlaGVhZCB0aGlyZC1leWUgbWFyaywgaGVyIG9wZW4gQWJoYXlhIHBhbG0gcmFpc2VkIGluI
HJlYXNzdXJhbmNlIGFuZCB0aGUgY3lhbi1ibHVlIGxvdHVzIGdsb3dpbmcgYmVzaWRlIGhlciBsZWZ0IHNob3VsZGVyLiBBY3Rpb24gaW4gcGxheWJhY2sg
b3JkZXI6IEZyb20gMC4wMCB0byAwLjQwIHNlY29uZHMsIDxTdWJqZWN0IDE+IGdhemVzIGNhbG1seSBkb3duLWxlZnQgd2l0aCBoZXIgbGlwcyBjbG9zZWQ
sIHJlbGF4ZWQgYXMgaGVyIGxvd2VyLXJpZ2h0IEFiaGF5YSBwYWxtIHN0ZWFkaWVzIHdpdGggYSBzb2Z0IHNpbGsgcnVzdGxlLiBGcm9tIDAuNDAgdG8gNC
42NSBzZWNvbmRzLCA8U3ViamVjdCAxPiBhZGRyZXNzZXMgQnJhaG1hIHdpdGggY2FsbSBzb3ZlcmVpZ24gZGlnbml0eSwgc3BlYWtpbmcgd2l0aCBuYXR1c
mFsIGxpcCBtb3ZlbWVudHMgc3luY2hyb25pemVkIHdoaWxlIGEgY29uY2VudHJpYyBnb2xkZW4gbGlnaHQgcmlwcGxlIGV4cGFuZHMgc2xvd2x5IGFjcm9z
cyB0aGUgY2lyY3VsYXIgb2N1bHVzIGhhbG8gYmVoaW5kIGhlciBjcm93biBhY2NvbXBhbmllZCBieSBhIHdhcm0sIGJlbmV2b2xlbnQgZGlzdGFudCBtb25
zb29uLWNsb3VkIHJlc29uYW5jZSBhbmQgZ2VudGxlIGhhaXIgZHJpZnQuIEZyb20gNC42NSB0byA1LjUwIHNlY29uZHMsIGhlciBsaXBzIHJldHVybiBzbW
9vdGhseSB0byBhIGNhbG0gY2xvc2VkIHN0YXRlIGFzIHRoZSBjeWFuLWJsdWUgbG90dXMgYmVzaWRlIGhlciBzaG91bGRlciBzaGltbWVycyB3aXRoIGEgc
29mdCBzYXBwaGlyZSBjaGltZS4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogc3BlYWtpbmcgd2l0aCBuYXR1cmFsIGxpcCBtb3ZlbWVudHMgc3luY2hy
b25pemVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gNS41MCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdywgY29udGludW91cyB
maXZlLXBlcmNlbnQgZm9yd2FyZCBwdXNoLWluIGF0IDEuNDggbWV0cmVzIGhlaWdodCB3aXRoIGFuIDg1bW0gY2xvc2UtdXAgbGVucyB0b3dhcmQgWW9nYW
5pZHJhJ3MgZmFjZSBmcmFtZWQgYmVmb3JlIHRoZSBkYXJrIGVjbGlwc2Ugb2N1bHVzLiBEaWVnZXRpYyBzb3VuZCBjdWVzOiBBIHNvZnQgc2lsayBydXN0b
GUgb3BlbnMgYXQgMC4zMCBzZWNvbmRzIGFzIHNoZSByYWlzZXMgaGVyIEFiaGF5YSBwYWxtIHNsaWdodGx5LCBhIHdhcm0gZGlzdGFudCBtb25zb29uLWNs
b3VkIHJlc29uYW5jZSBydW1ibGVzIGdlbnRseSBhdCAxLjgwIHNlY29uZHMsIGFuZCBhIHNvZnQgc2FwcGhpcmUgY2hpbWUgc2hpbW1lcnMgZnJvbSB0aGU
gYmx1ZSBsb3R1cyBhdCA0LjYwIHNlY29uZHMuIEVuZGluZyBzdGF0ZTogQXQgNS41MCBzZWNvbmRzLCB0aGUgY2xvc2UtdXAgaG9sZHMgb24gWW9nYW5pZH
JhJ3Mgc2VyZW5lLCByZWFzc3VyaW5nIGV4cHJlc3Npb24gZnJhbWVkIGJ5IHRoZSBnb2xkZW4gb2N1bHVzIGhhbG8uIFZpc3VhbCBjcmFmdCBhbmQgbGlna
HRpbmcgY29udGludWl0eTogcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aCBzZXBhcmF0ZXMgdGhlIHNvZnQtZm9jdXMgZmFyIGJhY2tncm91bmQsIHR3by10
b25lIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIGFyY2hpdGVjdHVyZSwgYW5kIGNyaXNwIGhhbmQtZHJhd24gaW5rIGNvbnRvdXJzIG9uIHRoZSBmb3JlZ3JvdW5
kIGNoYXJhY3RlciwgbWFpbnRhaW5pbmcgYSBkZWVwIGluZGlnbyBzaGFkb3cgZmxvb3IgYmV0d2VlbiB0aHJlZSBhbmQgc2l4IElSRSB3aXRoIGNvbnNpc3
RlbnQgY29sb3VyIHRlbXBlcmF0dXJlIGFuZCBzdGFibGUgYW5hdG9taWNhbCBwcm9wb3J0aW9ucyBhY3Jvc3MgZXZlcnkgZnJhbWUuIEVyYTogYW5jaWVud
CBWZWRpYy1QdXJhbmljIEluZGlhIG9ubHksIHdpdGggbmF0dXJhbCByb2NrLCBzaW1wbGUgY2FydmVkIHN0b25lIHBpbGxhcnMsIHdvb2QsIHRoYXRjaCBh
bmQgZmxvd2luZyB3YXRlciwgYW5kIG5vdGhpbmcgbW9kZXJuLCBzbyBubyBkb21lcywgbWluYXJldHMsIE11Z2hhbCwgUmFqcHV0IG9yIEV1cm9wZWFuIGF
yY2hpdGVjdHVyZSBhbmQgbm8gZ2xhc3Mgb3IgbWFjaGluZXMgYW55d2hlcmUgaW4gdGhlIHBpY3R1cmUuIG92ZXJhbGxfc291bmRzY2FwZTogU29mdCBuYX
R1cmFsIGFtYmllbmNlIG9ubHkuIG5vbl9kaWVnZXRpY19tdXNpYzogTi9BIiwgImltYWdlX21vZGUiOiAwLCAidmlkZW9fbGVuZ3RoIjogMTQxLCAic2xpZ
GluZ193aW5kb3dfc2l6ZSI6IDM2MiwgInJlc29sdXRpb24iOiAiNzY4eDEzNDQiLCAiaW1hZ2VfcHJvbXB0X3R5cGUiOiAiIiwgInZpZGVvX3Byb21wdF90
eXBlIjogIklWLVUiLCAiYXVkaW9fcHJvbXB0X3R5cGUiOiAiQVMiLCAic2VlZCI6IDExNjEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5
wdXRzL3JlZnNfX1lPR0FOSURSQV9NQVNURVJfRlJPWkVOX3YyX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTZfU1
RBR0VfQ0xPU0VfOXgxNl8yS19fZmluYWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZ
XNfcmVmIjogMCwgInZpZGVvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmdmlkZW9fXzAxNC5tcDQiLCAiYXVkaW9fZ3VpZGUiOiAiL2Nv
bnRlbnQvV2FuMkdQL2lucHV0cy9hdWRpb19fMDE0LndhdiJ9LCAiU0hPVC0wMTVCIjogeyJtb2RlbF90eXBlIjogIm1pbmltYXhfaDNfc2luZ3VsYXJpdHl
fdjJfcHJ1bmVkIiwgInNldHRpbmdzX3ZlcnNpb24iOiAyLjgyLCAiYWN0aXZhdGVkX2xvcmFzIjogWyJodHRwczovL2h1Z2dpbmdmYWNlLmNvL1Bpa2EtTG
Ficy9QaWthLUgzLUZsZXgtVHVyYm8tTG9SQS9yZXNvbHZlL21haW4vcGlrYV9oM19mbGV4X3R1cmJvXzhzdGVwX2hkX3JlZjJ2YS5zYWZldGVuc29ycyJdL
CAibG9yYXNfbXVsdGlwbGllcnMiOiAiMS4wIiwgInNhbXBsZV9zb2x2ZXIiOiAiZXVsZXIiLCAibnVtX2luZmVyZW5jZV9zdGVwcyI6IDgsICJndWlkYW5j
ZV9waGFzZXMiOiAxLCAiZ3VpZGFuY2Vfc2NhbGUiOiAxLCAiZmxvd19zaGlmdCI6IDEyLCAiY3VzdG9tX3NpZ21hcyI6ICIiLCAic2tpcF9zdGVwc19jYWN
oZV90eXBlIjogIiIsICJjdXN0b21fc2V0dGluZ3MiOiB7ImF1ZGlvX3JlZmluZW1lbnQiOiAibm9uZSJ9LCAicHJvbXB0IjogInN1YmplY3RfZGVmaW5pdG
lvbnM6IDxTdWJqZWN0IDE+IGlzIHRoZSBHcmVhdCBHb2RkZXNzIFlvZ2FuaWRyYSBWaXNobnVtYXlhIGZyb20gPFBpY3R1cmUgMT4gKGEgY2hhcmFjdGVyI
Gxvb2sgcmVmZXJlbmNlIHNoZWV0OyBpdHMgbGFiZWxzIGFuZCB0ZXh0IG5ldmVyIGFwcGVhciBpbiB0aGUgdmlkZW8pOiBmcmFtZWQgaW4gYSB0aWdodCA4
NW1tIGNsb3NlLXVwIHdpdGggZ2xvc3N5IGNvbGx5cml1bS1kYXJrIHNraW4sIGx1bWlub3VzIHdoaXRlIHB1cGlsbGVzcyBleWVzLCBnbG93aW5nIHZlcnR
pY2FsIGdvbGRlbiBmb3JlaGVhZCB0aGlyZC1leWUgbWFyaywgdW5ib3VuZCBkYXJrIGhhaXIsIGdvbGQgamV3ZWxsZXJ5LCBhbmQgdGhlIGdsb3dpbmcgY3
lhbi1ibHVlIGxvdHVzIGhlbGQgbmVhciBoZXIgbGVmdCBzaG91bGRlci4gPFBpY3R1cmUgMj4gaXMgdGhlIGNsb3NlIGNvc21pYyBtYW5pZmVzdGF0aW9uI
HN0YWdlIHdpdGggdGhlIGNpcmN1bGFyIGJsYWNrLWFuZC1nb2xkIGVjbGlwc2Ugb2N1bHVzIGJlaGluZCBoZXIgaGVhZC4gPFZpZGVvIDE+IGlzIHRoZSBz
b3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGd
lbmVyYXRpb25dIEEgMy4wMC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgODVtbSBjbG9zZS11cCBvZiA8U3ViamVjdCAxPiBsaXN0ZW5pbmcgaW
4gc29sZW1uIGFjY2VwdGFuY2UgYXMgaGVyIGJsdWUgbG90dXMgYnJpZ2h0ZW5zIChQYXJ0IDIgb2YgY29udGludW91cyBhY3Rpb24gYmxvY2sgMDE1QUIpL
CBmb2xsb3dpbmcgPFZpZGVvIDE+LiByZXRlbnRpb25fYW5hbHlzaXM6IGZ1bGx5X3ByZXNlcnZlZDogPFZpZGVvIDE+IDg1bW0gY2xvc2UtdXAgcHVzaC1p
biBwYXRoIGFuZCAzLjAwLXNlY29uZCAoNzIga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4ga2FqYWwtZGFyayBmYWNlLCB3aGl0ZSBwdXBpbGx
lc3MgZXllcywgdmVydGljYWwgdGhpcmQtZXllIG1hcmssIGFuZCBibHVlIGxvdHVzIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6ID
xQaWN0dXJlIDI+IGNpcmN1bGFyIGdvbGRlbiBlY2xpcHNlIG9jdWx1cyBpbiBzaGFsbG93IGYvMS44IGRlcHRoIG9mIGZpZWxkLiBhdHRyaWJ1dGVfdHJhb
nNmZXI6IFJpc2luZyBzYXBwaGlyZSBsaWdodCBwYXJ0aWNsZXMgZnJvbSB0aGUgYmx1ZSBsb3R1cyBpbGx1bWluYXRpbmcgaGVyIGNoZWVrLiB3ZWFrX3Jl
ZmVyZW5jZTogPFZpZGVvIDE+IHN1cmZhY2UgdG9uZXMgYW5kIG1hcmtlciBjb2xvdXJzLCB3aGljaCBhcmUgbm90IGNhcnJpZWQgaW50byB0aGUgcGljdHV
yZS4gZGV0YWlsZWRfZGVzY3JpcHRpb246IDJELWFuaW1hdGVkLCBkYXJrIG15dGhvbG9naWNhbCBhbmltZSBzdHlsZSAoU29sbyBMZXZlbGluZyAvIERlbW
9uIFNsYXllciAvIEp1anV0c3UgS2Fpc2VuIGluZmx1ZW5jZSksIGNlbC1zaGFkZWQsIGhhbmQtZHJhd24gbGluZSB3ZWlnaHQsIHBhaW50ZWQgbXVsdGktc
GxhbmUgZGVwdGguIFZpZGVvIDEgaXMgYSBwbGFpbiBncmV5IEJsZW5kZXIgcHJldmlzOiBpdCBkZWZpbmVzIGNhbWVyYSBwYXRoLCBsYXlvdXQsIHN0YWdp
bmcgYW5kIHRpbWluZyBvbmx5LiBQaWN0dXJlIDEgZGVmaW5lcyB0aGUgY2hhcmFjdGVyIGlkZW50aXR5IGFuZCBjb3N0dW1lLiBQaWN0dXJlIDIgZGVmaW5
lcyB0aGUgZW52aXJvbm1lbnQgYW5kIHN0eWxlLiBUaGUgY2hhcmFjdGVycycgb3duIHN1YnRsZSBtb3ZlbWVudHMgb2YgYnJlYXRoaW5nLCByb2JlcywgYW
5kIGhhaXIgY29tZSBlbnRpcmVseSBmcm9tIHRoaXMgdGV4dCBkZXNjcmlwdGlvbi4gVGhlIGZpbmlzaGVkIHBpY3R1cmUgc2hvd3Mgb25seSB0aGUgY2hhc
mFjdGVycyBvZiB0aGUgcmVmZXJlbmNlIHBpY3R1cmVzIGluIHRoZWlyIGVudmlyb25tZW50LCB3aXRoIGEgY2xlYW4gcGFpbnRlZCBmbG9vciBhbmQgYmFj
a2dyb3VuZC4gW1Nob3QgMV0gT3BlbmluZyBzY2VuZTogQ29tcGxldGluZyB0aGUgY29udGludW91cyBzZW50ZW5jZSBvZiBhY3Rpb24gYmVndW4gaW4gVW5
pdCAwMTVBLCA8U3ViamVjdCAxPiBmaWxscyB0aGUgdGlnaHQgODVtbSBjbG9zZS11cCBmcmFtZSBiZWZvcmUgdGhlIGdvbGRlbiBlY2xpcHNlIG9jdWx1cy
BvZiA8UGljdHVyZSAyPiwgbG9va2luZyBjYWxtbHkgZG93bi1sZWZ0IHRvd2FyZCBCcmFobWEgd2l0aCBoZXIgbHVtaW5vdXMgd2hpdGUgcHVwaWxsZXNzI
GV5ZXMgYW5kIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZCBhcyBzaGUgbGlzdGVucyB0byB0aGUgY29uY2x1c2lvbiBvZiBoaXMgcGxlYS4gQWN0aW9uIGlu
IHBsYXliYWNrIG9yZGVyOiBUaGlzIHNob3QgZm9ybXMgdGhlIHNlY29uZCBoYWxmIG9mIHRoZSBjb250aW51b3VzIDAxNUFCIGFjdGlvbiBibG9jayBhY3J
vc3MgYWxsIDMuMDAgc2Vjb25kcyAoNzIga2VwdCBmcmFtZXMpLiA8U3ViamVjdCAxPiBrZWVwcyBoZXIgbGlwcyBjbG9zZWQgYW5kIGxpc3RlbnMgaW4gc2
lsZW5jZSB3aGlsZSB0aGUgY3lhbi1ibHVlIGxvdHVzIGhlbGQgbmVhciBoZXIgc2hvdWxkZXIgYnJpZ2h0ZW5zIHdpdGggYSBzb2Z0IHNhcHBoaXJlIGh1b
S4gRnJvbSAxLjYwIHRvIDMuMDAgc2Vjb25kcywgZmluZSBzYXBwaGlyZSBsaWdodCBwYXJ0aWNsZXMgcmlzZSBnZW50bHkgZnJvbSB0aGUgbG90dXMgcGV0
YWxzIHdpdGggYSBjbGVhciBjcnlzdGFsbGluZSBjaGltZSB3aGlsZSBoZXIgdmVydGljYWwgZ29sZGVuIGZvcmVoZWFkIHRoaXJkLWV5ZSBtYXJrIGFuZCB
3aGl0ZSBwdXBpbGxlc3MgZXllcyBnbG93IHNvZnRseSBpbiBzb2xlbW4gYWNjZXB0YW5jZSwgaW5jbGluaW5nIGhlciBoZWFkIGJ5IGEgZnJhY3Rpb24gaW
4gc2lsZW50IGFzc2VudC4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogbGlwcyBjbG9zZWQsIHJlbGF4ZWQuIENhbWVyYSBiZWhhdmlvdXI6IEZyb20gM
C4wMCB0byAzLjAwIHNlY29uZHMsIHRoZSBjYW1lcmEgbWFrZXMgYSBzbG93IGZvdXItcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gYXQgMS41MiBtZXRyZXMg
aGVpZ2h0IHdpdGggYW4gODVtbSBjbG9zZS11cCBsZW5zIHRvd2FyZCBZb2dhbmlkcmEncyBmYWNlIGFuZCB0aGUgZ2xvd2luZyBibHVlIGxvdHVzIGJlc2l
kZSBoZXIgc2hvdWxkZXIuIERpZWdldGljIHNvdW5kIGN1ZXM6IEEgc29mdCBzYXBwaGlyZSBsaWdodCBwdWxzZSBodW1zIGZyb20gdGhlIGJsdWUgbG90dX
MgYXQgMC41MCBzZWNvbmRzIGFzIEJyYWhtYSdzIG9mZi1zY3JlZW4gcGxlYSBjb25jbHVkZXMsIGZvbGxvd2VkIGJ5IGEgY2xlYXIgY3J5c3RhbGxpbmUgY
2hpbWUgb2YgZGl2aW5lIGFjY2VwdGFuY2UgYXQgMi4xMCBzZWNvbmRzLiBFbmRpbmcgc3RhdGU6IEF0IDMuMDAgc2Vjb25kcywgdGhlIGNsb3NlLXVwIGhv
bGRzIG9uIFlvZ2FuaWRyYSdzIHJhZGlhbnQgZXllcyBhbmQgYnJpZ2h0ZW5pbmcgYmx1ZSBsb3R1cyByZWFkeSBmb3IgaGVyIHZvdyBpbiBVbml0IDAxNkE
uIFZpc3VhbCBjcmFmdCBhbmQgbGlnaHRpbmcgY29udGludWl0eTogcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aCBzZXBhcmF0ZXMgdGhlIHNvZnQtZm9jdX
MgZmFyIGJhY2tncm91bmQsIHR3by10b25lIGNlbC1zaGFkZWQgbWlkZ3JvdW5kIGFyY2hpdGVjdHVyZSwgYW5kIGNyaXNwIGhhbmQtZHJhd24gaW5rIGNvb
nRvdXJzIG9uIHRoZSBmb3JlZ3JvdW5kIGNoYXJhY3RlciwgbWFpbnRhaW5pbmcgYSBkZWVwIGluZGlnbyBzaGFkb3cgZmxvb3IgYmV0d2VlbiB0aHJlZSBh
bmQgc2l4IElSRSB3aXRoIGNvbnNpc3RlbnQgY29sb3VyIHRlbXBlcmF0dXJlIGFuZCBzdGFibGUgYW5hdG9taWNhbCBwcm9wb3J0aW9ucyBhY3Jvc3MgZXZ
lcnkgZnJhbWUuIEVyYTogYW5jaWVudCBWZWRpYy1QdXJhbmljIEluZGlhIG9ubHksIHdpdGggbmF0dXJhbCByb2NrLCBzaW1wbGUgY2FydmVkIHN0b25lIH
BpbGxhcnMsIHdvb2QsIHRoYXRjaCBhbmQgZmxvd2luZyB3YXRlciwgYW5kIG5vdGhpbmcgbW9kZXJuLCBzbyBubyBkb21lcywgbWluYXJldHMsIE11Z2hhb
CwgUmFqcHV0IG9yIEV1cm9wZWFuIGFyY2hpdGVjdHVyZSBhbmQgbm8gZ2xhc3Mgb3IgbWFjaGluZXMgYW55d2hlcmUgaW4gdGhlIHBpY3R1cmUuIG92ZXJh
bGxfc291bmRzY2FwZTogU291bmQgZWZmZWN0cyBvbmx5OiBEZWVwIGNvc21pYyBtYW5pZmVzdGF0aW9uIHN0YWdlIHJlc29uYW5jZSB3aXRoIGEgY2FsbSB
2ZWx2ZXQgYWlyIGh1bS4gQSBzb2Z0IHNhcHBoaXJlIGxpZ2h0IHB1bHNlIGh1bXMgZnJvbSB0aGUgYmx1ZSBsb3R1cyBhdCAwLjUwIHNlY29uZHMgYXMgQn
JhaG1hJ3Mgb2ZmLXNjcmVlbiBwbGVhIGNvbmNsdWRlcywgZm9sbG93ZWQgYnkgYSBjbGVhciBjcnlzdGFsbGluZSBjaGltZSBvZiBkaXZpbmUgYWNjZXB0Y
W5jZSBhdCAyLjEwIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5nLCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdHRlci4gbm9u
X2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGgiOiAxMDcsICJzbGlkaW5nX3dpbmRvd19zaXplIjogMzYyLCA
icmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRpb19wcm
9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDExODEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1lPR0FOSURSQV9NQVNUR
VJfRlJPWkVOX3YyX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTZfU1RBR0VfQ0xPU0VfOXgxNl8yS19fZmluYWwu
anBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZXNfcmVmIjogMCwgInZpZGVvX2d1aWRlIjo
gIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmdmlkZW9fXzAxNUIubXA0In0sICJTSE9ULTAxNkEiOiB7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM19zaW
5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZWRfbG9yYXMiOiBbImh0dHBzOi8vaHVnZ2luZ2ZhY2UuY
28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX2ZsZXhfdHVyYm9fOHN0ZXBfaGRfcmVmMnZhLnNhZmV0
ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJldWxlciIsICJudW1faW5mZXJlbmNlX3N0ZXBzIjogOCw
gImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0IjogMTIsICJjdXN0b21fc2lnbWFzIjogIiIsICJza2lwX3
N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbWVudCI6ICJub25lIn0sICJwcm9tcHQiOiAic3ViamVjd
F9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgdGhlIEdyZWF0IEdvZGRlc3MgWW9nYW5pZHJhIFZpc2hudW1heWEgZnJvbSA8UGljdHVyZSAxPiAoYSBj
aGFyYWN0ZXIgbG9vayByZWZlcmVuY2Ugc2hlZXQ7IGl0cyBsYWJlbHMgYW5kIHRleHQgbmV2ZXIgYXBwZWFyIGluIHRoZSB2aWRlbyk6IHRoZSB0YWxsLCB
nbG9zc3kgY29sbHlyaXVtLWRhcmsgZm91ci1hcm1lZCBnb2RkZXNzIHdpdGggbHVtaW5vdXMgd2hpdGUgcHVwaWxsZXNzIGV5ZXMsIHZlcnRpY2FsIGdvbG
RlbiBmb3JlaGVhZCB0aGlyZC1leWUgbWFyaywgdm9sdW1pbm91cyB1bmJvdW5kIGRhcmsgaGFpciwgZ29sZCBqZXdlbGxlcnksIGFuZCBzdGFycnkgcHVyc
GxlLWluZGlnbyBzaWxrIHNhcmkgc2VhdGVkIHNpZGUtc2FkZGxlIG9uIGhlciBtYXNzaXZlIHZpb2xldCBuZWJ1bGEtbWFuZWQgbGlvbiwgd2l0aCBhbGwg
Zm91ciBhcm1zIGNsZWFybHkgdmlzaWJsZSBob2xkaW5nIHRoZSBmbGFtaW5nIGNyaW1zb24tbWFnZW50YSBjdXJ2ZWQgc3dvcmQgaW4gaGVyIHVwcGVyLXJ
pZ2h0IGhhbmQsIHRoZSBnbG93aW5nIGN5YW4tYmx1ZSBsb3R1cyBpbiBoZXIgdXBwZXItbGVmdCBoYW5kLCBoZXIgbG93ZXItcmlnaHQgaGFuZCBpbiB1cH
JpZ2h0IG9wZW4tcGFsbSBBYmhheWEgZ2VzdHVyZSwgYW5kIGhlciBsb3dlci1sZWZ0IGhhbmQgaW4gZG93bndhcmQgb3Blbi1wYWxtIFZhcmFkYSBnZXN0d
XJlLiA8UGljdHVyZSAyPiBpcyB0aGUgY29zbWljIG1hbmlmZXN0YXRpb24gc3RhZ2Ugd2l0aCB2ZXJ0aWNhbCBjb2x1bW5zIG9mIGdvbGQgbGlnaHQgYW5k
IGNvbmNlbnRyaWMgbWFuZGFsYSByaW5ncy4gPFZpZGVvIDE+IGlzIHRoZSBzb3VyY2UgcmVmZXJlbmNlIHZpZGVvIGZvciBjYW1lcmEgcGF0aCwgbGF5b3V
0LCBzdGFnaW5nLCBhbmQgdGltaW5nLiBzdW1tYXJ5OiBbcmVmZXJlbmNlIGdlbmVyYXRpb25dIEEgNS4wMC1zZWNvbmQgZGFyayBteXRob2xvZ2ljYWwgYW
5pbWUgMzVtbSBtZWRpdW0td2lkZSBoZXJvIHNob3Qgb2YgZm91ci1hcm1lZCA8U3ViamVjdCAxPiBvbiBoZXIgbGlvbiBkZWxpdmVyaW5nIGhlciBzb2xlb
W4gdm93IGluIHRoZSBjb3NtaWMgc3RhZ2UsIGZvbGxvd2luZyA8VmlkZW8gMT4uIHJldGVudGlvbl9hbmFseXNpczogZnVsbHlfcHJlc2VydmVkOiA8Vmlk
ZW8gMT4gMzVtbSBtZWRpdW0td2lkZSBwdXNoLWluIHBhdGggYW5kIDUuMDAtc2Vjb25kICgxMjAga2VwdCBmcmFtZXMpIHRpbWluZzsgPFN1YmplY3QgMT4
gZm91ciBhcm1zLCBzd29yZCwgYmx1ZSBsb3R1cywgd2hpdGUgcHVwaWxsZXNzIGV5ZXMsIHRoaXJkLWV5ZSBtYXJrLCB1bmJvdW5kIGhhaXIsIGFuZCBsaW
9uIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IHZlcnRpY2FsIGdvbGQgbGlnaHQgY29sdW1ucyBhbmQgZGFya
yBtYW5kYWxhIGRpc2MuIGF0dHJpYnV0ZV90cmFuc2ZlcjogUmFkaWFudCBzYXBwaGlyZS1hbmQtZ29sZCBhdXJhIGZsYXJlIGR1cmluZyBoZXIgdm93IHRy
YW5zaXRpb25pbmcgdG8gYSBjaGlsbCB3aW5kIGJyZWF0aCBhdCA0LjYwcy4gd2Vha19yZWZlcmVuY2U6IDxWaWRlbyAxPiBzdXJmYWNlIHRvbmVzIGFuZCB
tYXJrZXIgY29sb3Vycywgd2hpY2ggYXJlIG5vdCBjYXJyaWVkIGludG8gdGhlIHBpY3R1cmUuIGRldGFpbGVkX2Rlc2NyaXB0aW9uOiAyRC1hbmltYXRlZC
wgZGFyayBteXRob2xvZ2ljYWwgYW5pbWUgc3R5bGUgKFNvbG8gTGV2ZWxpbmcgLyBEZW1vbiBTbGF5ZXIgLyBKdWp1dHN1IEthaXNlbiBpbmZsdWVuY2UpL
CBjZWwtc2hhZGVkLCBoYW5kLWRyYXduIGxpbmUgd2VpZ2h0LCBwYWludGVkIG11bHRpLXBsYW5lIGRlcHRoLiBWaWRlbyAxIGlzIGEgcGxhaW4gZ3JleSBC
bGVuZGVyIHByZXZpczogaXQgZGVmaW5lcyBjYW1lcmEgcGF0aCwgbGF5b3V0LCBzdGFnaW5nIGFuZCB0aW1pbmcgb25seS4gUGljdHVyZSAxIGRlZmluZXM
gdGhlIGNoYXJhY3RlciBpZGVudGl0eSBhbmQgY29zdHVtZS4gUGljdHVyZSAyIGRlZmluZXMgdGhlIGVudmlyb25tZW50IGFuZCBzdHlsZS4gVGhlIGNoYX
JhY3RlcnMnIG93biBzdWJ0bGUgbW92ZW1lbnRzIG9mIGJyZWF0aGluZywgcm9iZXMsIGFuZCBoYWlyIGNvbWUgZW50aXJlbHkgZnJvbSB0aGlzIHRleHQgZ
GVzY3JpcHRpb24uIFRoZSBmaW5pc2hlZCBwaWN0dXJlIHNob3dzIG9ubHkgdGhlIGNoYXJhY3RlcnMgb2YgdGhlIHJlZmVyZW5jZSBwaWN0dXJlcyBpbiB0
aGVpciBlbnZpcm9ubWVudCwgd2l0aCBhIGNsZWFuIHBhaW50ZWQgZmxvb3IgYW5kIGJhY2tncm91bmQuIFtTaG90IDFdIE9wZW5pbmcgc2NlbmU6IEluIGE
gMzVtbSBtZWRpdW0td2lkZSBoZXJvIGZyYW1pbmcgaW5zaWRlIDxQaWN0dXJlIDI+LCA8U3ViamVjdCAxPiBzaXRzIHJlZ2FsbHkgc2lkZS1zYWRkbGUgb2
4gaGVyIHZpb2xldCBuZWJ1bGEtbWFuZWQgbGlvbiBhdCB0aGUgY2VudHJlIG9mIHRoZSBzdGFnZSAoZWxldmF0ZWQgYXQgYmFzZV96PTAuMjAgbSwgaGVpZ
2h0PTIuNjAgbSksIHdpdGggYWxsIGZvdXIgYXJtcywgaGVyIGZsYW1pbmcgc3dvcmQsIGFuZCBoZXIgZ2xvd2luZyBibHVlIGxvdHVzIGNvbXBsZXRlbHkg
dmlzaWJsZSBpbnNpZGUgdGhlIGZyYW1lLiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEZyb20gMC4wMCB0byAwLjMwIHNlY29uZHMsIDxTdWJqZWN0IDE
+IHNpdHMgaW4gc292ZXJlaWduIHN0aWxsbmVzcyBvbiBoZXIgbGlvbiB3aXRoIGhlciBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gRnJvbSAwLjMwIHRvIDMuOT
Agc2Vjb25kcywgPFN1YmplY3QgMT4gZGVsaXZlcnMgaGVyIHNvbGVtbiBwcm9taXNlLCBzcGVha2luZyB3aXRoIG5hdHVyYWwgbGlwIG1vdmVtZW50cyBze
W5jaHJvbml6ZWQgd2hpbGUgYSB3YXJtIGNvc21pYyByZXNvbmFuY2UgYmxvb21zIGFuZCB0aGUgY3lhbi1ibHVlIGxvdHVzIGluIGhlciB1cHBlci1sZWZ0
IGhhbmQgZmxhcmVzIGJyaWdodGVyIHdpdGggc2FwcGhpcmUgbGlnaHQgYW5kIGEgc29mdCBjcnlzdGFsbGluZSBjaGltZSwga2VlcGluZyBhbGwgZm91ciB
hcm1zIHN0ZWFkeSBhbmQgdW5jcm9wcGVkLiBGcm9tIDMuOTAgdG8gNS4wMCBzZWNvbmRzLCBoZXIgbGlwcyByZXR1cm4gdG8gYSBjYWxtIGNsb3NlZCBzdG
F0ZSBhcyBhIHN1ZGRlbiBjb2xkIEhpbWFsYXlhbiB3aW5kIGJyZWF0aCBzd2VlcHMgYWNyb3NzIHRoZSBmb3JlZ3JvdW5kIGxlbnMsIGhlcmFsZGluZyB0a
GUgY3V0IGJhY2sgdG8gTW91bnQgS2FpbGFzaC4gTW91dGggYW5kIGV4cHJlc3Npb24gbG9jazogc3BlYWtpbmcgd2l0aCBuYXR1cmFsIGxpcCBtb3ZlbWVu
dHMgc3luY2hyb25pemVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gNS4wMCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdywgY29
udGludW91cyBzaXgtcGVyY2VudCBmb3J3YXJkIHB1c2gtaW4gZnJvbSBhIHNsaWdodGx5IGxvdyBhbmdsZSwgcmlzaW5nIGZyb20gMS4xMCBtZXRyZXMgdG
8gMS4xNSBtZXRyZXMgd2l0aCBhIDM1bW0gbGVucyB0b3dhcmQgWW9nYW5pZHJhIHNlYXRlZCBvbiBoZXIgbGlvbi4gRGllZ2V0aWMgc291bmQgY3VlczogQ
SB3YXJtIGNvc21pYyB2b3cgcmVzb25hbmNlIGJsb29tcyBhdCAwLjMwIHNlY29uZHMsIHNhcHBoaXJlIGxpZ2h0IGNoaW1lcyBmcm9tIHRoZSBibHVlIGxv
dHVzIGF0IDIuMjAgc2Vjb25kcywgYW5kIGEgc3VkZGVuIGNvbGQgSGltYWxheWFuIG1vdW50YWluIHdpbmQgZ3VzdCBzd2VlcHMgaW4gYXQgNC42MCBzZWN
vbmRzIHRvIGJyaWRnZSBpbnRvIHRoZSBmaW5hbCBjdXQuIEVuZGluZyBzdGF0ZTogQXQgNS4wMCBzZWNvbmRzLCB0aGUgbWVkaXVtLXdpZGUgaGVybyBzaG
90IGhvbGRzIG9uIFlvZ2FuaWRyYSBhbmQgaGVyIGxpb24gZ2xvd2luZyB3aXRoIHNhcHBoaXJlLWFuZC1nb2xkIHJhZGlhbmNlIGFzIGNvbGQgd2luZCBjc
m9zc2VzIHRoZSBsZW5zLiBWaXN1YWwgY3JhZnQgYW5kIGxpZ2h0aW5nIGNvbnRpbnVpdHk6IHBhaW50ZWQgbXVsdGktcGxhbmUgZGVwdGggc2VwYXJhdGVz
IHRoZSBzb2Z0LWZvY3VzIGZhciBiYWNrZ3JvdW5kLCB0d28tdG9uZSBjZWwtc2hhZGVkIG1pZGdyb3VuZCBhcmNoaXRlY3R1cmUsIGFuZCBjcmlzcCBoYW5
kLWRyYXduIGluayBjb250b3VycyBvbiB0aGUgZm9yZWdyb3VuZCBjaGFyYWN0ZXIsIG1haW50YWluaW5nIGEgZGVlcCBpbmRpZ28gc2hhZG93IGZsb29yIG
JldHdlZW4gdGhyZWUgYW5kIHNpeCBJUkUgd2l0aCBjb25zaXN0ZW50IGNvbG91ciB0ZW1wZXJhdHVyZSBhbmQgc3RhYmxlIGFuYXRvbWljYWwgcHJvcG9yd
GlvbnMgYWNyb3NzIGV2ZXJ5IGZyYW1lLiBFcmE6IGFuY2llbnQgVmVkaWMtUHVyYW5pYyBJbmRpYSBvbmx5LCB3aXRoIG5hdHVyYWwgcm9jaywgc2ltcGxl
IGNhcnZlZCBzdG9uZSBwaWxsYXJzLCB3b29kLCB0aGF0Y2ggYW5kIGZsb3dpbmcgd2F0ZXIsIGFuZCBub3RoaW5nIG1vZGVybiwgc28gbm8gZG9tZXMsIG1
pbmFyZXRzLCBNdWdoYWwsIFJhanB1dCBvciBFdXJvcGVhbiBhcmNoaXRlY3R1cmUgYW5kIG5vIGdsYXNzIG9yIG1hY2hpbmVzIGFueXdoZXJlIGluIHRoZS
BwaWN0dXJlLiBvdmVyYWxsX3NvdW5kc2NhcGU6IFNvZnQgbmF0dXJhbCBhbWJpZW5jZSBvbmx5LiBub25fZGllZ2V0aWNfbXVzaWM6IE4vQSIsICJpbWFnZ
V9tb2RlIjogMCwgInZpZGVvX2xlbmd0aCI6IDEyNCwgInNsaWRpbmdfd2luZG93X3NpemUiOiAzNjIsICJyZXNvbHV0aW9uIjogIjc2OHgxMzQ0IiwgImlt
YWdlX3Byb21wdF90eXBlIjogIiIsICJ2aWRlb19wcm9tcHRfdHlwZSI6ICJJVi1VIiwgImF1ZGlvX3Byb21wdF90eXBlIjogIkFTIiwgInNlZWQiOiAxMTk
xLCAiaW1hZ2VfcmVmcyI6IFsiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19ZT0dBTklEUkFfTUFTVEVSX0ZST1pFTl92Ml9fZmluYWwuanBnIiwgIi
9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVmc19fRU5WX0U2X1NUQUdFX0hPTERfOXgxNl8yS19fZmluYWwuanBnIl0sICJpbWFnZV9yZWZzX3JlbGF0aXZlX
3NpemUiOiAxMDAsICJyZW1vdmVfYmFja2dyb3VuZF9pbWFnZXNfcmVmIjogMCwgInZpZGVvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvcmVm
dmlkZW9fXzAxNkEubXA0IiwgImF1ZGlvX2d1aWRlIjogIi9jb250ZW50L1dhbjJHUC9pbnB1dHMvYXVkaW9fXzAxNkEud2F2In0sICJTSE9ULTAxNkIiOiB
7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM19zaW5ndWxhcml0eV92Ml9wcnVuZWQiLCAic2V0dGluZ3NfdmVyc2lvbiI6IDIuODIsICJhY3RpdmF0ZWRfbG
9yYXMiOiBbImh0dHBzOi8vaHVnZ2luZ2ZhY2UuY28vUGlrYS1MYWJzL1Bpa2EtSDMtRmxleC1UdXJiby1Mb1JBL3Jlc29sdmUvbWFpbi9waWthX2gzX2ZsZ
XhfdHVyYm9fOHN0ZXBfaGRfcmVmMnZhLnNhZmV0ZW5zb3JzIl0sICJsb3Jhc19tdWx0aXBsaWVycyI6ICIxLjAiLCAic2FtcGxlX3NvbHZlciI6ICJldWxl
ciIsICJudW1faW5mZXJlbmNlX3N0ZXBzIjogOCwgImd1aWRhbmNlX3BoYXNlcyI6IDEsICJndWlkYW5jZV9zY2FsZSI6IDEsICJmbG93X3NoaWZ0IjogMTI
sICJjdXN0b21fc2lnbWFzIjogIiIsICJza2lwX3N0ZXBzX2NhY2hlX3R5cGUiOiAiIiwgImN1c3RvbV9zZXR0aW5ncyI6IHsiYXVkaW9fcmVmaW5lbWVudC
I6ICJub25lIn0sICJwcm9tcHQiOiAic3ViamVjdF9kZWZpbml0aW9uczogPFN1YmplY3QgMT4gaXMgTG9yZCBTaGl2YSBmcm9tIDxQaWN0dXJlIDE+IChhI
GNoYXJhY3RlciBsb29rIHJlZmVyZW5jZSBzaGVldDsgaXRzIGxhYmVscyBhbmQgdGV4dCBuZXZlciBhcHBlYXIgaW4gdGhlIHZpZGVvKTogZnJhbWVkIGlu
IGEgdGlnaHQgY2xvc2UtdXAgb24gaGlzIGNhbG0gc2xhdGUtYmx1ZSBmYWNlIHdpdGggc2VhbGVkIGV5ZWxpZHMsIGxpcHMgY2xvc2VkLCByZWxheGVkLCB
0aHJlZSBob3Jpem9udGFsIHdoaXRlIHZpYmh1dGkgYXNoIHN0cmlwZXMgYWNyb3NzIGhpcyBmb3JlaGVhZCwgYSBjYWxtIGRvcm1hbnQgdmVydGljYWwgdG
hpcmQtZXllIHNlYW0gd2l0aCB6ZXJvIHNwYXJrLCBhIHNpbHZlciBjcmVzY2VudCBtb29uIG9uIHRoZSBsZWZ0IG9mIGhpcyBkYXJrIG1hdHRlZCB0b3Brb
m90LCBhIGRpbSBzb2Z0LWZvY3VzIGN5YW4gd2F0ZXIgYXJjIG9uIHRoZSB1cHBlci1yaWdodCwgYW5kIHRoZSBkYXJrIGJsYWNrLWdyZWVuIHNjYWxlZCBj
b2JyYSByZXN0aW5nIGhlYXZ5IGFuZCBjYWxtIGF0IGhpcyBuZWNrLCBwYWludGVkIGxpa2UgYSByZWFsIHNlcnBlbnQgYW5kIG5ldmVyIGxpa2UgYSBnbG9
zc3kgY2FydG9vbiB0b3kgc25ha2UuIDxQaWN0dXJlIDI+IGlzIHRoZSBmcmVlemluZyBtaWRuaWdodCBzbm93IHN1bW1pdCBvZiBNb3VudCBLYWlsYXNoIH
VuZGVyIGEgc3RhcnJ5IGluZGlnbyBza3kuIDxWaWRlbyAxPiBpcyB0aGUgc291cmNlIHJlZmVyZW5jZSB2aWRlbyBmb3IgY2FtZXJhIHBhdGgsIGxheW91d
Cwgc3RhZ2luZywgYW5kIHRpbWluZy4gc3VtbWFyeTogW3JlZmVyZW5jZSBnZW5lcmF0aW9uXSBBIDMuNTAtc2Vjb25kIGRhcmsgbXl0aG9sb2dpY2FsIGFu
aW1lIDEwMG1tIGV4dHJlbWUgY2xvc2UtdXAgb2YgPFN1YmplY3QgMT4ncyBtb3Rpb25sZXNzIG1lZGl0YXRpbmcgZmFjZSBvbiBNb3VudCBLYWlsYXNoLCB
wdXNoaW5nIGluIGZvciAyLjAwIHNlY29uZHMgYW5kIGhvbGRpbmcgc3RhdGljIHRvIHRoZSBmaW5hbCBmcmFtZSwgZm9sbG93aW5nIDxWaWRlbyAxPi4gcm
V0ZW50aW9uX2FuYWx5c2lzOiBmdWxseV9wcmVzZXJ2ZWQ6IDxWaWRlbyAxPiAxMDBtbSBwdXNoLWluIHRvIGZyYW1lIDQ4ICgyLjAwcykgYW5kIHN0YXRpY
yBob2xkIHRvIDMuNTBzICg4NCBrZXB0IGZyYW1lcyk7IDxTdWJqZWN0IDE+IHNlYWxlZCBleWVsaWRzLCBjbG9zZWQgbGlwcywgdGhyZWUgYXNoIHN0cmlw
ZXMsIGFuZCBkb3JtYW50IHRoaXJkLWV5ZSBzZWFtIGZyb20gPFBpY3R1cmUgMT4uIHBhcnRpYWxseV9wcmVzZXJ2ZWQ6IDxQaWN0dXJlIDI+IGNvbGQgaW5
kaWdvLWN5YW4gc25vdyBwZWFrIGluIGRlZXAgZi8xLjggYmFja2dyb3VuZCBib2tlaC4gYXR0cmlidXRlX3RyYW5zZmVyOiBDb2xkIDM1MDBLIGN5YW4gcm
ltIGxpZ2h0IGNvbnRyYXN0aW5nIHNoYXJwbHkgYWdhaW5zdCBVbml0IDAxNkEncyB3YXJtIGdvbGQuIHdlYWtfcmVmZXJlbmNlOiA8VmlkZW8gMT4gc3VyZ
mFjZSB0b25lcyBhbmQgbWFya2VyIGNvbG91cnMsIHdoaWNoIGFyZSBub3QgY2FycmllZCBpbnRvIHRoZSBwaWN0dXJlLiBkZXRhaWxlZF9kZXNjcmlwdGlv
bjogMkQtYW5pbWF0ZWQsIGRhcmsgbXl0aG9sb2dpY2FsIGFuaW1lIHN0eWxlIChTb2xvIExldmVsaW5nIC8gRGVtb24gU2xheWVyIC8gSnVqdXRzdSBLYWl
zZW4gaW5mbHVlbmNlKSwgY2VsLXNoYWRlZCwgaGFuZC1kcmF3biBsaW5lIHdlaWdodCwgcGFpbnRlZCBtdWx0aS1wbGFuZSBkZXB0aC4gVmlkZW8gMSBpcy
BhIHBsYWluIGdyZXkgQmxlbmRlciBwcmV2aXM6IGl0IGRlZmluZXMgY2FtZXJhIHBhdGgsIGxheW91dCwgc3RhZ2luZyBhbmQgdGltaW5nIG9ubHkuIFBpY
3R1cmUgMSBkZWZpbmVzIHRoZSBjaGFyYWN0ZXIgaWRlbnRpdHkgYW5kIGNvc3R1bWUuIFBpY3R1cmUgMiBkZWZpbmVzIHRoZSBlbnZpcm9ubWVudCBhbmQg
c3R5bGUuIFRoZSBjaGFyYWN0ZXJzJyBvd24gc3VidGxlIG1vdmVtZW50cyBvZiBicmVhdGhpbmcsIHJvYmVzLCBhbmQgaGFpciBjb21lIGVudGlyZWx5IGZ
yb20gdGhpcyB0ZXh0IGRlc2NyaXB0aW9uLiBUaGUgZmluaXNoZWQgcGljdHVyZSBzaG93cyBvbmx5IHRoZSBjaGFyYWN0ZXJzIG9mIHRoZSByZWZlcmVuY2
UgcGljdHVyZXMgaW4gdGhlaXIgZW52aXJvbm1lbnQsIHdpdGggYSBjbGVhbiBwYWludGVkIGZsb29yIGFuZCBiYWNrZ3JvdW5kLiBbU2hvdCAxXSBPcGVua
W5nIHNjZW5lOiBIYXJkLWN1dHRpbmcgZnJvbSB0aGUgd2FybSBnb2xkZW4gc3RhZ2UgdG8gdGhlIGZyZWV6aW5nIG1pZG5pZ2h0IHNub3cgcGVhayBvZiA8
UGljdHVyZSAyPiwgPFN1YmplY3QgMT4ncyBzbGF0ZS1ibHVlIGZhY2UgZmlsbHMgdGhlIHRpZ2h0IGNsb3NlLXVwIGZyYW1lIHdpdGggaGlzIGV5ZWxpZHM
gc2VhbGVkIHNodXQsIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZCwgdGhyZWUgd2hpdGUgdmliaHV0aSBhc2ggc3RyaXBlcyBhY3Jvc3MgaGlzIGJyb3csIG
FuZCBoaXMgdmVydGljYWwgdGhpcmQtZXllIG1hcmsgY29tcGxldGVseSBkb3JtYW50LiBBY3Rpb24gaW4gcGxheWJhY2sgb3JkZXI6IEFjcm9zcyB0aGUgZ
W50aXJlIDMuNTAtc2Vjb25kIGR1cmF0aW9uICg4NCBrZXB0IGZyYW1lcyksIDxTdWJqZWN0IDE+J3MgZmFjZSwgc2VhbGVkIGV5ZWxpZHMsIGFuZCBkb3Jt
YW50IHRoaXJkLWV5ZSBtYXJrIHJlbWFpbiBhcyBtb3Rpb25sZXNzIGFzIGZyb3plbiBzdG9uZSB3aXRoIGhpcyBsaXBzIGNsb3NlZCwgcmVsYXhlZC4gRnJ
vbSAwLjAwIHRvIDIuMDAgc2Vjb25kcyAoZnJhbWVzIDAgdG8gNDgpLCBhcyB0aGUgY2FtZXJhIGNvbXBsZXRlcyBpdHMgc3VidGxlIHRocmVlLXBlcmNlbn
QgcHVzaC1pbiwgYSBjb2xkIGdsYWNpYWwgcmVzb25hbmNlIGFuZCBkZXNvbGF0ZSBIaW1hbGF5YW4gd2luZCB3aGlzcGVyIHNvZnRseSB3aGlsZSBmaW5lI
HNub3cgY3J5c3RhbHMgZHJpZnQgc2xvd2x5IGFjcm9zcyB0aGUgZm9yZWdyb3VuZCBib2tlaCBhbmQgdGhlIGRpbSBjeWFuIHdhdGVyIGFyYyBpbiB0aGUg
dXBwZXItcmlnaHQgYmFja2dyb3VuZCBzdGF5cyBzb2Z0bHkgb3V0IG9mIGZvY3VzLiBGcm9tIDIuMDAgdG8gMy41MCBzZWNvbmRzIChmcmFtZXMgNDggdG8
gODQpLCB0aGUgY2FtZXJhIGhvbGRzIGNvbXBsZXRlbHkgc3RhdGljIG9uIGhpcyB1bmNoYW5nZWQsIGltcGVuZXRyYWJsZSBtZWRpdGF0aXZlIGV4cHJlc3
Npb24gYXMgdGhlIHdpbmQgZmFkZXMgaW50byBxdWlldCBjcnlzdGFsbGluZSBzdGlsbG5lc3MuIE1vdXRoIGFuZCBleHByZXNzaW9uIGxvY2s6IGxpcHMgY
2xvc2VkLCByZWxheGVkLiBDYW1lcmEgYmVoYXZpb3VyOiBGcm9tIDAuMDAgdG8gMi4wMCBzZWNvbmRzLCB0aGUgY2FtZXJhIG1ha2VzIGEgc2xvdyB0aHJl
ZS1wZXJjZW50IGZvcndhcmQgcHVzaC1pbiBhdCAxLjM4IG1ldHJlcyBoZWlnaHQgd2l0aCBhIDEwMG1tIHRlbGVwaG90byBsZW5zIHRvd2FyZCBTaGl2YSd
zIG1lZGl0YXRpbmcgZmFjZSwgYW5kIGZyb20gMi4wMCB0byAzLjUwIHNlY29uZHMgdGhlIGNhbWVyYSBsb2NrcyBpbnRvIGEgY29tcGxldGVseSBzdGF0aW
MgaG9sZC4gRGllZ2V0aWMgc291bmQgY3VlczogQSBjb2xkIGdsYWNpYWwgc3ViLWJhc3MgdGh1ZCBsYW5kcyBvbiB0aGUgY3V0IGF0IDAuMTAgc2Vjb25kc
ywgYSBkZXNvbGF0ZSBoaWdoLWFsdGl0dWRlIEhpbWFsYXlhbiB3aW5kIHdoaXNwZXJzIHNvZnRseSBhY3Jvc3MgdGhlIHNub3cgcGVhayB0aHJvdWdoIDIu
MDAgc2Vjb25kcywgYW5kIHF1aWV0IGNyeXN0YWxsaW5lIGZyb3N0IHNldHRsZXMgaW50byBzdGlsbG5lc3MgdGhyb3VnaCAzLjUwIHNlY29uZHMuIEVuZGl
uZyBzdGF0ZTogQXQgMy41MCBzZWNvbmRzLCB0aGUgcmVlbCBlbmRzIG9uIGEgc3RhdGljIGNsb3NlLXVwIGhvbGQgb2YgU2hpdmEncyBzZWFsZWQgZXllcy
BhbmQgZG9ybWFudCBmb3JlaGVhZCBtYXJrIGluIGFic29sdXRlIHN0aWxsbmVzcy4gVmlzdWFsIGNyYWZ0IGFuZCBsaWdodGluZyBjb250aW51aXR5OiBwY
WludGVkIG11bHRpLXBsYW5lIGRlcHRoIHNlcGFyYXRlcyB0aGUgc29mdC1mb2N1cyBmYXIgYmFja2dyb3VuZCwgdHdvLXRvbmUgY2VsLXNoYWRlZCBtaWRn
cm91bmQgYXJjaGl0ZWN0dXJlLCBhbmQgY3Jpc3AgaGFuZC1kcmF3biBpbmsgY29udG91cnMgb24gdGhlIGZvcmVncm91bmQgY2hhcmFjdGVyLCBtYWludGF
pbmluZyBhIGRlZXAgaW5kaWdvIHNoYWRvdyBmbG9vciBiZXR3ZWVuIHRocmVlIGFuZCBzaXggSVJFIHdpdGggY29uc2lzdGVudCBjb2xvdXIgdGVtcGVyYX
R1cmUgYW5kIHN0YWJsZSBhbmF0b21pY2FsIHByb3BvcnRpb25zIGFjcm9zcyBldmVyeSBmcmFtZS4gRXJhOiBhbmNpZW50IFZlZGljLVB1cmFuaWMgSW5ka
WEgb25seSwgd2l0aCBuYXR1cmFsIHJvY2ssIHNpbXBsZSBjYXJ2ZWQgc3RvbmUgcGlsbGFycywgd29vZCwgdGhhdGNoIGFuZCBmbG93aW5nIHdhdGVyLCBh
bmQgbm90aGluZyBtb2Rlcm4sIHNvIG5vIGRvbWVzLCBtaW5hcmV0cywgTXVnaGFsLCBSYWpwdXQgb3IgRXVyb3BlYW4gYXJjaGl0ZWN0dXJlIGFuZCBubyB
nbGFzcyBvciBtYWNoaW5lcyBhbnl3aGVyZSBpbiB0aGUgcGljdHVyZS4gb3ZlcmFsbF9zb3VuZHNjYXBlOiBTb3VuZCBlZmZlY3RzIG9ubHk6IENvbGQgaG
lnaC1hbHRpdHVkZSBIaW1hbGF5YW4gbmlnaHQgYWlyIGFjcm9zcyBzaWxlbnQgc25vdyBjcmFncy4gQSBjb2xkIGdsYWNpYWwgc3ViLWJhc3MgdGh1ZCBsY
W5kcyBvbiB0aGUgY3V0IGF0IDAuMTAgc2Vjb25kcywgYSBkZXNvbGF0ZSBoaWdoLWFsdGl0dWRlIEhpbWFsYXlhbiB3aW5kIHdoaXNwZXJzIHNvZnRseSBh
Y3Jvc3MgdGhlIHNub3cgcGVhayB0aHJvdWdoIDIuMDAgc2Vjb25kcywgYW5kIHF1aWV0IGNyeXN0YWxsaW5lIGZyb3N0IHNldHRsZXMgaW50byBzdGlsbG5
lc3MgdGhyb3VnaCAzLjUwIHNlY29uZHMuIE5vIHNwZWVjaCwgbm8gdm9pY2VzLCBubyBzaW5naW5nLCBubyBtdXJtdXJpbmcgb3IgY3Jvd2QgY2hhdHRlci
4gbm9uX2RpZWdldGljX211c2ljOiBOL0EiLCAiaW1hZ2VfbW9kZSI6IDAsICJ2aWRlb19sZW5ndGgiOiAxMDcsICJzbGlkaW5nX3dpbmRvd19zaXplIjogM
zYyLCAicmVzb2x1dGlvbiI6ICI3Njh4MTM0NCIsICJpbWFnZV9wcm9tcHRfdHlwZSI6ICIiLCAidmlkZW9fcHJvbXB0X3R5cGUiOiAiSVYtVSIsICJhdWRp
b19wcm9tcHRfdHlwZSI6ICIiLCAic2VlZCI6IDEyMDEsICJpbWFnZV9yZWZzIjogWyIvY29udGVudC9XYW4yR1AvaW5wdXRzL3JlZnNfX1NIRUVUX1NISVZ
BX0ZBQ0VfUFJPUFNfbmF0aXZlX19maW5hbC5qcGciLCAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZzX19FTlZfRTFfS0FJTEFTSF9MT1dfSE9MRF85eD
E2XzJLX19maW5hbC5qcGciXSwgImltYWdlX3JlZnNfcmVsYXRpdmVfc2l6ZSI6IDEwMCwgInJlbW92ZV9iYWNrZ3JvdW5kX2ltYWdlc19yZWYiOiAwLCAid
mlkZW9fZ3VpZGUiOiAiL2NvbnRlbnQvV2FuMkdQL2lucHV0cy9yZWZ2aWRlb19fMDE2Qi5tcDQifX0=")).items():
> director\colab_batches\reel3_redo_run\run.py:48:    f = APP / f"settings_{sid}.json"; 
f.write_text(json.dumps(settings, indent=1)); shutil.copy(f, OUT / f.name)
  director\colab_batches\reel3_redo_run\run.py:49:    od = OUT / sid; od.mkdir(exist_ok=True); note(f"START {sid}")

Name   : python.exe
Source : C:\Python314\python.exe


Name   : py.exe
Source : C:\WINDOWS\py.exe




exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import re,base64,json,pathlib; f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8'); m=re.search(r'json.loads\\\\(base64.b64decode\\\\(\\\"(["'^'"\\\"]+)\\\"\\\\)\\\\)',f); print('blob found',bool(m)); d=json.loads(base64.b64decode(m.group(1))); print('rows',len(d)); print('manifest rows'); [(lambda x:print(x['id'],x['unit'],x['seed'],x['render_frames'],x.get('audio_mode'),x.get('start_frame'),x.get('end_frame'),len(x.get('prompt_override',''))))(x) for x in json.loads(pathlib.Path('director/colab_batches/reel3_redo_run/render_manifest.json').read_text()).get('units',[])] if False else None; print('ids',list(d)); print('runner relevant',[(s, s in f) for s in ['14500','15500','deadline_seconds','--no-qa','--owner-waives-canary','settings_', 'refs__LOOK_PLATE_011']])\"" in D:\aai work\anime_studio_merge
 exited 1 in 93ms:
At line:2 char:184
+ ... g='utf8'); m=re.search(r'json.loads\\(base64.b64decode\\(\"([^\"]+)\" ...
+                                                                  ~
Missing type name after '['.
At line:2 char:197
+ ... e.search(r'json.loads\\(base64.b64decode\\(\"([^\"]+)\"\\)\\)',f); pr ...
+                                                                 ~
Unexpected token ')' in expression or statement.
At line:2 char:211
+ ... oads\\(base64.b64decode\\(\"([^\"]+)\"\\)\\)',f); print('blob found', ...
+                                                              ~~~~
Unexpected token 'blob' in expression or statement.
At line:2 char:802
+ ... o-qa','--owner-waives-canary','settings_', 'refs__LOOK_PLATE_011']])"
+                                                                     ~~~~~
The string is missing the terminator: '.
    + CategoryInfo          : ParserError: (:) [], ParentContainsErrorRecordException
    + FullyQualifiedErrorId : MissingTypename
 

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import base64,json,pathlib; f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8'); line=next(x for x in f.splitlines() if 'json.loads(base64.b64decode(' in x); enc=line.split('b64decode(\\\"',1)[1].split('\\\")',1)[0]; d=json.loads(base64.b64decode(enc)); print('rows',len(d),'ids',list(d)); print('runner relevant',[(s,s in f) for s in ['14500','15500','deadline_seconds','--no-qa','--owner-waives-canary','refs__LOOK_PLATE_011']])\"" in D:\aai work\anime_studio_merge
 succeeded in 77ms:
<string>:1: SyntaxWarning: "\)" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\)"? A raw string is also an option.

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c 'import base64,json,pathlib; f=pathlib.Path(\"director/colab_batches/reel3_redo_run/run.py\").read_text(encoding=\"utf8\"); line=next(x for x in f.splitlines() if \"json.loads(base64.b64decode(\" in x); enc=line.split(\"b64decode(\\\"\",1)[1].split(\"\\\")\",1)[0]; d=json.loads(base64.b64decode(enc)); print(\"rows\",len(d),\"ids\",list(d)); print(\"runner relevant\",[(s,s in f) for s in [\"14500\",\"15500\",\"deadline_seconds\",\"--no-qa\",\"--owner-waives-canary\",\"refs__LOOK_PLATE_011\"]])'" in D:\aai work\anime_studio_merge
 exited 1 in 92ms:
  File "<string>", line 1
    import base64,json,pathlib; f=pathlib.Path(director/colab_batches/reel3_redo_run/run.py).read_text(encoding=utf8); line=next(x for x in f.splitlines() if json.loads(base64.b64decode( in x); enc=line.split(b64decode(",1)[1].split("),1)[0]; d=json.loads(base64.b64decode(enc)); print(rows,len(d),ids,list(d)); print(runner
                                                                                                                                                                                           ^^
SyntaxError: invalid syntax

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "py -0p; Get-Content director\\colab_batches\\reel3_redo_run\\render_manifest.json -Raw | ConvertFrom-Json | Format-List *" in D:\aai work\anime_studio_merge
 succeeded in 484ms:
 -V:3.14 *        C:\Python314\python.exe


batch           : reel3_redo_run
target          : colab
profile         : 5
embed_mb_total  : 13.180511
shots           : {@{id=SHOT-006S; route=sing8; mode=ref2va; resolution=768x1344; frames=107; 
                  settings_file=settings_SHOT-006S.json; embed_mb=1.022224; 
                  settings_sha256=2c9cb75845027fd35408fe164bf30dd3ea2915c58da913ae0ff4338c40ad7a30; seed=1062; 
                  render_version=4713ff85e046a6394ede962a854603dd627474f2dd677c01d042bef82c541cbe}, @{id=SHOT-005S; 
                  route=sing8; mode=ref2va; resolution=768x1344; frames=175; settings_file=settings_SHOT-005S.json; 
                  embed_mb=0.978271; settings_sha256=8b58592337652da02d645dcf75e8564616df0c633ce7f433d4063fd404e10bc8; 
                  seed=1043; render_version=52f5a107bb280f2eb451bba0474a77fb6eb153d0abad35cd72a9e9ee72b9103c}, 
                  @{id=SHOT-002S; route=sing8; mode=ref2va; resolution=768x1344; frames=124; 
                  settings_file=settings_SHOT-002S.json; embed_mb=0.53635; 
                  settings_sha256=b9c22d0718078d4ca56a8d19dae401fccae2bb73f69a54745dde6fd420e85772; seed=1012; 
                  render_version=479965b541febab178c28c404431574d2126e08a7d15a9a2e8a78030965724bc}, @{id=SHOT-010; 
                  route=sing8; mode=ref2va; resolution=768x1344; frames=141; settings_file=settings_SHOT-010.json; 
                  embed_mb=1.192924; settings_sha256=1a4d2029f602f7a52ed1db80bfb55c43e6e9720bc11a6bba16be1b55d0d6da9a; 
                  seed=1111; render_version=5a2e9d7a1ade86b198d9378d68d3a0183526ff33ac49c34ea7d20e3252165b8d}...}
settings_sha256 : e5089f223bea3c4ae6576874964c5c8f5f55f91d15936cbb55f373018be9c724
render_version  : cbf757859e713d80f66be08df1d1232ce1a64a26144101a3ca4435a3a637dce8




exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib,re
root=pathlib.Path('director/colab_batches/reel3_redo_run')
run=(root/'run.py').read_text(encoding='utf8')
line=next(x for x in run.splitlines() if 'json.loads(base64.b64decode(' in x)
enc=line.split('b64decode(\"',1)[1].split('\")',1)[0]
d=json.loads(base64.b64decode(enc))
print('decoded rows',len(d),list(d))
print('flags in run:',[(s,s in run) for s in ['14500','15500','deadline_seconds','--no-qa','--owner-waives-canary']])
manifest=json.loads((root/'render_manifest.json').read_text(encoding='utf8'))
print('shots',len(manifest['shots']))
for shot in manifest['shots']:
 s=d[shot['id']]; p=s['prompt']; print(shot['id'],'seed=',s['seed'],'frames=',shot['frames'],'manifest_seed=',shot['seed'],'audio_mode=',s.get('audio_prompt_type') or 'none','audio_guide=',pathlib.PurePosixPath(s.get('audio_guide','')).name,'start=',pathlib.PurePosixPath(s.get('image_start','')).name,'refs=',[pathlib.PurePosixPath(x).name for x in s.get('image_refs',[])], 'len=',len(p),'newlines=',p.count('\\n'),'era=',p.count('Era: ancient Vedic-Puranic India only'),'silent=',p.count('No speech, no voices, no singing, no murmuring or crowd chatter.'),'pictures=',re.findall(r'<Picture (\\d+)>',p),'settings=',(s.get('resolution'),s.get('video_length'),s.get('sample_solver'),s.get('num_inference_steps'),s.get('flow_shift'),s.get('guidance_scale'),s.get('image_prompt_type'),s.get('video_prompt_type')))
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 exited 1 in 99ms:
Traceback (most recent call last):
  File "<string>", line 6, in <module>
    d=json.loads(base64.b64decode(enc))
                 ~~~~~~~~~~~~~~~~^^^^^
  File "C:\Python314\Lib\base64.py", line 85, in b64decode
    return binascii.a2b_base64(s, strict_mode=validate)
           ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
binascii.Error: Invalid base64-encoded string: number of data characters (21) cannot be 1 more than a multiple of 4

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import pathlib
run=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8')
for i,x in enumerate(run.splitlines()):
 if 'json.loads(base64.b64decode(' in x: print(i,len(x),repr(x[:120]),repr(x[-30:]))
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 61ms:
38 141 'for name, b64 in json.loads(base64.b64decode(open("/content/_blob0.txt").read())).items(): (inputs / name).write_bytes(b' 'e_bytes(base64.b64decode(b64))'
46 95122 'for sid, settings in json.loads(base64.b64decode("eyJTSE9ULTAwNlMiOiB7Im1vZGVsX3R5cGUiOiAibWluaW1heF9oM19zaW5ndWxhcml0eV' '9fMDE2Qi5tcDQifX0=")).items():'

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib,re
root=pathlib.Path('director/colab_batches/reel3_redo_run')
run=(root/'run.py').read_text(encoding='utf8')
line=next(x for x in run.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x)
enc=line.split('b64decode(\"',1)[1].split('\")',1)[0]
d=json.loads(base64.b64decode(enc))
print('decoded rows',len(d),list(d))
print('flags in run:',[(s,s in run) for s in ['14500','15500','deadline_seconds','--no-qa','--owner-waives-canary']])
manifest=json.loads((root/'render_manifest.json').read_text(encoding='utf8'))
print('shots',len(manifest['shots']))
for shot in manifest['shots']:
 s=d[shot['id']]; p=s['prompt']; print(shot['id'],'seed=',s['seed'],'frames=',shot['frames'],'manifest_seed=',shot['seed'],'audio_mode=',s.get('audio_prompt_type') or 'none','audio_guide=',pathlib.PurePosixPath(s.get('audio_guide','')).name,'start=',pathlib.PurePosixPath(s.get('image_start','')).name,'refs=',[pathlib.PurePosixPath(x).name for x in s.get('image_refs',[])], 'len=',len(p),'newlines=',p.count('\\n'),'era=',p.count('Era: ancient Vedic-Puranic India only'),'silent=',p.count('No speech, no voices, no singing, no murmuring or crowd chatter.'),'pictures=',re.findall(r'<Picture (\\d+)>',p),'settings=',(s.get('resolution'),s.get('video_length'),s.get('sample_solver'),s.get('num_inference_steps'),s.get('flow_shift'),s.get('guidance_scale'),s.get('image_prompt_type'),s.get('video_prompt_type')))
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 92ms:
decoded rows 12 ['SHOT-006S', 'SHOT-005S', 'SHOT-002S', 'SHOT-010', 'SHOT-011', 'SHOT-015A', 'SHOT-012A', 'SHOT-012B', 'SHOT-014', 'SHOT-015B', 'SHOT-016A', 'SHOT-016B']
flags in run: [('14500', False), ('15500', False), ('deadline_seconds', False), ('--no-qa', False), ('--owner-waives-canary', False)]
shots 12
SHOT-006S seed= 1062 frames= 107 manifest_seed= 1062 audio_mode= none audio_guide=  start= refs__LOOK_PLATE_006B__final.jpg refs= ['refs__SHEET_DAKSHA_FACE_PROPS_native__final.jpg', 'refs__ENV_E2_BRAHMALOKA_CLOSE_SEAT_9x16_2K__final.jpg', 'refs__SHEET_BRAHMA_BODY_native__final.jpg'] len= 4794 newlines= 0 era= 1 silent= 1 pictures= ['1', '2', '4', '3', '2', '3', '3'] settings= ('768x1344', 107, 'euler', 8, 12, 1, 'S', 'IV-U')
SHOT-005S seed= 1043 frames= 175 manifest_seed= 1043 audio_mode= none audio_guide=  start= refs__LOOK_PLATE_005__final.jpg refs= ['refs__SHEET_BRAHMA_BODY_native__final.jpg', 'refs__ENV_E2_BRAHMALOKA_LOOKUP_9x16_2K__final.jpg'] len= 5092 newlines= 0 era= 1 silent= 1 pictures= ['1', '2', '3', '2', '3', '3'] settings= ('768x1344', 175, 'euler', 8, 12, 1, 'S', 'IV-U')
SHOT-002S seed= 1012 frames= 124 manifest_seed= 1012 audio_mode= none audio_guide=  start=  refs= ['refs__SHEET_SHIVA_BODY_2K__final.jpg', 'refs__ENV_E1_KAILASH_9x16_2K__final.jpg'] len= 5120 newlines= 0 era= 1 silent= 1 pictures= ['1', '2', '1', '2', '2'] settings= ('768x1344', 124, 'euler', 8, 12, 1, '', 'IV-U')
SHOT-010 seed= 1111 frames= 141 manifest_seed= 1111 audio_mode= none audio_guide=  start= refs__LOOK_PLATE_010__final.jpg refs= ['refs__SHEET_BRAHMA_BODY_native__final.jpg', 'refs__ENV_E5_MANDARA_LOW_LEDGE_9x16_2K__final.jpg', 'refs__ENV_E5_MANDARA_GOLDEN_9x16_2K__final.jpg'] len= 5594 newlines= 0 era= 1 silent= 1 pictures= ['1', '2', '3', '4', '2', '3', '4', '3', '4'] settings= ('768x1344', 141, 'euler', 8, 12, 1, 'S', 'IV-U')
SHOT-011 seed= 1121 frames= 124 manifest_seed= 1121 audio_mode= AS audio_guide= audio__011.wav start= refs__LOOK_PLATE_011__final.jpg refs= ['refs__SHEET_BRAHMA_HEAD_PROPS_native__final.jpg', 'refs__ENV_E5_MANDARA_GOLDEN_9x16_2K__final.jpg', 'refs__SHEET_BRAHMA_HEAD_EXPR_native__final.jpg'] len= 4997 newlines= 0 era= 1 silent= 0 pictures= ['1', '2', '4', '3', '2', '4', '3', '3', '4'] settings= ('768x1344', 124, 'euler', 8, 12, 1, 'S', 'IV-U')
SHOT-015A seed= 1171 frames= 107 manifest_seed= 1171 audio_mode= AS audio_guide= audio__015A.wav start= refs__LOOK_PLATE_015A__final.jpg refs= ['refs__SHEET_BRAHMA_HEAD_PROPS_native__final.jpg', 'refs__ENV_E6_STAGE_SIDE_9x16_2K__final.jpg'] len= 4547 newlines= 0 era= 1 silent= 0 pictures= ['1', '2', '3', '2', '3', '3'] settings= ('768x1344', 107, 'euler', 8, 12, 1, 'S', 'IV-U')
SHOT-012A seed= 1131 frames= 158 manifest_seed= 1131 audio_mode= none audio_guide=  start= refs__LOOK_PLATE_012A__final.jpg refs= ['refs__YOGANIDRA_MASTER_FROZEN_v2__final.jpg', 'refs__ENV_E6_STAGE_9x16_2K__final.jpg'] len= 5265 newlines= 0 era= 1 silent= 1 pictures= ['1', '2', '3', '2', '3', '3'] settings= ('768x1344', 158, 'euler', 8, 12, 1, 'S', 'IV-U')
SHOT-012B seed= 1141 frames= 141 manifest_seed= 1141 audio_mode= none audio_guide=  start=  refs= ['refs__YOGANIDRA_MASTER_FROZEN_v2__final.jpg', 'refs__ENV_E6_STAGE_HOLD_9x16_2K__final.jpg'] len= 4812 newlines= 0 era= 1 silent= 1 pictures= ['1', '2', '1', '2', '2'] settings= ('768x1344', 141, 'euler', 8, 12, 1, '', 'IV-U')
SHOT-014 seed= 1161 frames= 141 manifest_seed= 1161 audio_mode= AS audio_guide= audio__014.wav start=  refs= ['refs__YOGANIDRA_MASTER_FROZEN_v2__final.jpg', 'refs__ENV_E6_STAGE_CLOSE_9x16_2K__final.jpg'] len= 4568 newlines= 0 era= 1 silent= 0 pictures= ['1', '2', '1', '2', '2'] settings= ('768x1344', 141, 'euler', 8, 12, 1, '', 'IV-U')
SHOT-015B seed= 1181 frames= 107 manifest_seed= 1181 audio_mode= none audio_guide=  start=  refs= ['refs__YOGANIDRA_MASTER_FROZEN_v2__final.jpg', 'refs__ENV_E6_STAGE_CLOSE_9x16_2K__final.jpg'] len= 4498 newlines= 0 era= 1 silent= 1 pictures= ['1', '2', '1', '2', '2'] settings= ('768x1344', 107, 'euler', 8, 12, 1, '', 'IV-U')
SHOT-016A seed= 1191 frames= 124 manifest_seed= 1191 audio_mode= AS audio_guide= audio__016A.wav start=  refs= ['refs__YOGANIDRA_MASTER_FROZEN_v2__final.jpg', 'refs__ENV_E6_STAGE_HOLD_9x16_2K__final.jpg'] len= 4639 newlines= 0 era= 1 silent= 0 pictures= ['1', '2', '1', '2', '2'] settings= ('768x1344', 124, 'euler', 8, 12, 1, '', 'IV-U')
SHOT-016B seed= 1201 frames= 107 manifest_seed= 1201 audio_mode= none audio_guide=  start=  refs= ['refs__SHEET_SHIVA_FACE_PROPS_native__final.jpg', 'refs__ENV_E1_KAILASH_LOW_HOLD_9x16_2K__final.jpg'] len= 5000 newlines= 0 era= 1 silent= 1 pictures= ['1', '2', '1', '2', '2'] settings= ('768x1344', 107, 'euler', 8, 12, 1, '', 'IV-U')

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-ChildItem director -File | Where-Object {$_.Name -match '"'run_colab_batch|preflight|build_h3'} | Select-Object Name,Length; Select-String -Path director\\run_colab_batch.py,director\\test_reel3_pilot.py,director\\test_run_colab_batch.py,director\\test_run_colab_batch_w11.py -Pattern 'deadline|15500|14500|no.qa|owner.waives|waive|canary|dry.run|start_frame|end_frame|image_start|ERA_LINE|picture' -Context 1,2" in D:\aai work\anime_studio_merge
 succeeded in 361ms:

Name                            Length
----                            ------
build_h3_batch.py                23994
reel3_preflight.py               24911
run_colab_batch.py               31613
test_build_h3_batch.py            6665
test_build_h3_batch_m24.py        3607
test_build_h3_batch_ref2va.py     1019
test_build_h3_batch_refvideo.py   6115
test_build_h3_batch_w09.py        9781
test_preflight.py                10382
test_run_colab_batch.py          12466
test_run_colab_batch_w11.py      28060
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      
                                      



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path director\\run_colab_batch.py -Pattern 'deadline|canary|no-qa|qa|owner-waives|argparse|dry-run' -Context 1,1 | Select-Object -First 80; Get-ChildItem director\\colab_batches\\reel3_redo_run -Force | Select-Object Name,Length" in D:\aai work\anime_studio_merge
 succeeded in 380ms:

  director\run_colab_batch.py:7:download keeps the session (stopping it would delete the clips) and prints the stop 
command. Never --logtostderr."""
> director\run_colab_batch.py:8:import argparse
  director\run_colab_batch.py:9:import json
  director\run_colab_batch.py:18:sys.path.insert(0, str(HERE / "t0_pack"))
> director\run_colab_batch.py:19:import run_t0_colab as t0  # noqa: E402
> director\run_colab_batch.py:20:import runner_safety as rs  # noqa: E402
  director\run_colab_batch.py:21:sys.path.insert(0, str(HERE.parent))     # repo root: the h3 package 
(render_controller, fallback_policy)
> director\run_colab_batch.py:22:import chain_step  # noqa: E402
> director\run_colab_batch.py:23:import post_fetch_qa  # noqa: E402
> director\run_colab_batch.py:24:from h3 import fallback_policy as fp  # noqa: E402
> director\run_colab_batch.py:25:from h3.asset_manifest import atomic_write_json  # noqa: E402
> director\run_colab_batch.py:26:from h3.render_controller import DRIFT_ORDER, record_drift_step, render_allowed  # 
noqa: E402
  director\run_colab_batch.py:27:
> director\run_colab_batch.py:28:# clip_qa knows route S (no end keyframe) and SE only; the start-only and reference 
variants map onto them
> director\run_colab_batch.py:29:QA_ROUTE = {"S": "S", "REF_S": "S", "SE": "SE", "REF_SE": "SE", "SOFT_SE": "SE"}
  director\run_colab_batch.py:30:
  director\run_colab_batch.py:142:
> director\run_colab_batch.py:143:def batch_limit(expected, deadline_seconds=None, max_batch_seconds=None):
> director\run_colab_batch.py:144:    """Wall-clock limit of the whole batch. Default: the dead-man estimate. 
--deadline-seconds replaces that estimate (round 17: the
  director\run_colab_batch.py:145:    estimate fired at 1974 s while shot 1 was still at step 5/6 on an A100). Capped 
by max_batch_seconds (--max-batch-seconds, default MAX_BATCH_SECONDS)."""
  director\run_colab_batch.py:146:    cap = max_batch_seconds or MAX_BATCH_SECONDS
> director\run_colab_batch.py:147:    est = deadline_seconds if deadline_seconds else 
rs.deadman_seconds(FRAME_SECONDS_ESTIMATE * max(expected.values()), len(expected))
  director\run_colab_batch.py:148:    return min(cap, est)
  director\run_colab_batch.py:151:def batch(name, gpu, run_py, results, proof_seconds=PROOF_SECONDS, poll=15, 
popen=subprocess.Popen, sleep=time.sleep, max_seconds=MAX_BATCH_SECONDS,
> director\run_colab_batch.py:152:          clip_poll=CLIP_POLL_SECONDS, clock=time.monotonic, 
hf_token_file=HF_TOKEN_FILE, expected=None, probe_frames=None, deadline_seconds=None):
  director\run_colab_batch.py:153:    if not expected:
  director\run_colab_batch.py:154:        raise ValueError("batch needs the expected frame count of every shot")
> director\run_colab_batch.py:155:    max_seconds = batch_limit(expected, deadline_seconds, max_seconds)
  director\run_colab_batch.py:156:    run_cli(["usage"])
  director\run_colab_batch.py:194:                break
> director\run_colab_batch.py:195:            step = min(poll, proof_seconds - waited)    # never sleep past the 
deadline (W-01: 195 s with the default poll)
  director\run_colab_batch.py:196:            sleep(step)
  director\run_colab_batch.py:217:                if clock() > end:
> director\run_colab_batch.py:218:                    print(f"BATCH DEADLINE {max_seconds} s reached: stopping the 
wait, fetching what finished", flush=True)
  director\run_colab_batch.py:219:                    proc.kill()
  director\run_colab_batch.py:321:
> director\run_colab_batch.py:322:def canary_problems(manifest, proof):
> director\run_colab_batch.py:323:    """--go with more than one shot needs a one-shot canary proof: a shot of this 
batch, the same settings_sha256, a verified clip, owner_ok."""
  director\run_colab_batch.py:324:    shots = {s["id"]: s for s in manifest.get("shots", [])}
  director\run_colab_batch.py:327:    if proof is None:
> director\run_colab_batch.py:328:        return [f"{len(shots)} shots: --go needs --canary-proof (a one-shot canary, 
clip verified, owner_ok)"]
  director\run_colab_batch.py:329:    problems = []
  director\run_colab_batch.py:331:    if sid not in shots:
> director\run_colab_batch.py:332:        problems.append(f"canary shot {sid!r} is not in this batch")
  director\run_colab_batch.py:333:    elif proof.get("settings_sha256") != shots[sid].get("settings_sha256"):
> director\run_colab_batch.py:334:        problems.append(f"{sid}: canary settings_sha256 differs from this manifest")
  director\run_colab_batch.py:335:    if proof.get("clip_verified") is not True:
> director\run_colab_batch.py:336:        problems.append("canary clip not verified")
  director\run_colab_batch.py:337:    if proof.get("owner_ok") is not True:
> director\run_colab_batch.py:338:        problems.append("canary proof has no owner_ok")
  director\run_colab_batch.py:339:    return problems
  director\run_colab_batch.py:341:
> director\run_colab_batch.py:342:def write_canary_proof(manifest, results, out_path, owner_ok, probe_frames=None):
> director\run_colab_batch.py:343:    """Offline: after a one-shot canary, verify its clip against the expected frames 
and write the proof that --go reads."""
  director\run_colab_batch.py:344:    shots = manifest.get("shots", [])
  director\run_colab_batch.py:345:    if len(shots) != 1:
> director\run_colab_batch.py:346:        raise RunError("the canary proof is written from a one-shot batch only")
  director\run_colab_batch.py:347:    if not owner_ok:
  director\run_colab_batch.py:356:
> director\run_colab_batch.py:357:def qa_inputs(shot_id, sheet, routes, pack):
> director\run_colab_batch.py:358:    """clip_qa.qa_shot inputs for one shot: route from the shot router's routes map, 
and chain_prev = the saved last kept PNG
  director\run_colab_batch.py:359:    of the previous shot when the blocking sheet has chain_from (a missing PNG is 
refused, never skipped silently)."""
  director\run_colab_batch.py:362:        raise ValueError(f"{shot_id}: no route in the routes file")
> director\run_colab_batch.py:363:    route = QA_ROUTE.get(entry.get("route"))
  director\run_colab_batch.py:364:    if route is None:
> director\run_colab_batch.py:365:        raise ValueError(f"{shot_id}: route {entry.get('route')!r} has no clip QA")
  director\run_colab_batch.py:366:    chain_prev = None
  director\run_colab_batch.py:396:
> director\run_colab_batch.py:397:def record_render(history_path, shot, drift_step=None, qa_skipped=False):
  director\run_colab_batch.py:398:    """Append one render of a shot (a manifest shot dict) to fallback_history.json: 
render_version, settings sha, seed, drift step.
  director\run_colab_batch.py:403:           "settings_sha256": shot.get("settings_sha256"), "seed": shot.get("seed"), 
"drift_step": drift_step}
> director\run_colab_batch.py:404:    if qa_skipped:      # G8: the owner ran --no-qa; the history says so
> director\run_colab_batch.py:405:        rec["qa_skipped"] = True
> director\run_colab_batch.py:406:        doc["qa_skipped"] = True
  director\run_colab_batch.py:407:    recs.append(rec)
  director\run_colab_batch.py:411:
> director\run_colab_batch.py:412:def record_fetched(history_path, results, shots, drift_log=None, qa_skipped=False):
  director\run_colab_batch.py:413:    """Record a render for every manifest shot whose clip is on this PC (an mp4 of a 
plausible size). Returns the shot ids recorded."""
  director\run_colab_batch.py:417:        if sid and any(f.stat().st_size >= MIN_CLIP_BYTES for f in (Path(results) / 
sid).glob("*.mp4")):
> director\run_colab_batch.py:418:            record_render(history_path, sh, ((drift_log or {}).get(sid) or 
[None])[-1], qa_skipped)
  director\run_colab_batch.py:419:            done.append(sid)
  director\run_colab_batch.py:423:def main(argv=None):
> director\run_colab_batch.py:424:    ap = argparse.ArgumentParser(description=__doc__, 
formatter_class=argparse.RawDescriptionHelpFormatter)
  director\run_colab_batch.py:425:    ap.add_argument("batch")
  director\run_colab_batch.py:429:    ap.add_argument("--requirements", required=True, help="the pinned 
requirements.txt of Wan2GP")
> director\run_colab_batch.py:430:    ap.add_argument("--canary-proof", default=None, help="proof of a one-shot canary 
(required with --go for a batch of more than one shot)")
> director\run_colab_batch.py:431:    ap.add_argument("--write-canary-proof", action="store_true", help="offline: 
write --canary-proof from a one-shot batch whose clip is verified")
> director\run_colab_batch.py:432:    ap.add_argument("--owner-ok", action="store_true", help="with 
--write-canary-proof: the owner has watched the clip")
> director\run_colab_batch.py:433:    ap.add_argument("--owner-waives-canary", action="store_true", help="owner order 
(printed, log it): run a multi-shot --go without a one-shot canary proof")
> director\run_colab_batch.py:434:    ap.add_argument("--deadline-seconds", type=float, default=None, help="wall-clock 
limit of the whole batch; replaces the dead-man estimate; capped by --max-batch-seconds")
  director\run_colab_batch.py:435:    ap.add_argument("--max-batch-seconds", type=float, default=None, help="cap of 
the whole batch for this run (default MAX_BATCH_SECONDS = 10800)")
  director\run_colab_batch.py:438:    ap.add_argument("--owner-render-flag", action="store_true", help="the owner 
allows a 4th render of a shot")
> director\run_colab_batch.py:439:    ap.add_argument("--qa-plan", default=None, help="post-fetch clip QA plan 
(post_fetch_qa.py); needs --routes and --pack")
> director\run_colab_batch.py:440:    ap.add_argument("--no-qa", action="store_true", help="owner only: --go without 
post-fetch clip QA; recorded in the history")
> director\run_colab_batch.py:441:    ap.add_argument("--routes", default=None, help="routes.json of the shot router 
(route per shot, for the QA)")
> director\run_colab_batch.py:442:    ap.add_argument("--pack", default=None, help="blocking pack folder (chain PNGs, 
for the QA)")
  director\run_colab_batch.py:443:    a = ap.parse_args(argv)
  director\run_colab_batch.py:449:    folder = run_py.parent
> director\run_colab_batch.py:450:    if a.write_canary_proof:      # offline: no free_checks (no HEAD requests), no 
colab call
> director\run_colab_batch.py:451:        if not a.canary_proof:
> director\run_colab_batch.py:452:            print("--write-canary-proof needs --canary-proof <file>")
  director\run_colab_batch.py:453:            return 1
  director\run_colab_batch.py:455:            manifest = json.loads((folder / 
"render_manifest.json").read_text(encoding="utf-8"))
> director\run_colab_batch.py:456:            write_canary_proof(manifest, Path(a.results), a.canary_proof, 
owner_ok=a.owner_ok)
  director\run_colab_batch.py:457:        except (RunError, OSError, ValueError) as e:
> director\run_colab_batch.py:458:            print("CANARY PROOF NOT WRITTEN:", e)
  director\run_colab_batch.py:459:            return 1
> director\run_colab_batch.py:460:        print("canary proof written:", a.canary_proof)
  director\run_colab_batch.py:461:        return 0
  director\run_colab_batch.py:484:        if len(shots) > 1:
> director\run_colab_batch.py:485:            print(f"CANARY: {len(shots)} shots; --go needs --canary-proof of one 
shot of this manifest (a one-shot batch of that shot, "
> director\run_colab_batch.py:486:                  "same settings, then --write-canary-proof --owner-ok)")
  director\run_colab_batch.py:487:        else:
> director\run_colab_batch.py:488:            print("CANARY: none needed (one shot)")
  director\run_colab_batch.py:489:        print(f"MAXBATCH: {a.max_batch_seconds or MAX_BATCH_SECONDS} s cap" + (" 
(owner --max-batch-seconds)" if a.max_batch_seconds else " (default)"))
> director\run_colab_batch.py:490:        print(f"DEADLINE: {batch_limit({s['id']: s['frames'] for s in shots}, 
a.deadline_seconds, a.max_batch_seconds)} s used"
> director\run_colab_batch.py:491:              + (" (owner --deadline-seconds)" if a.deadline_seconds else " 
(dead-man estimate; no --deadline-seconds)"))
  director\run_colab_batch.py:492:        print("dry run printed")
  director\run_colab_batch.py:493:        return 0
> director\run_colab_batch.py:494:    if len(shots) > 1 and a.owner_waives_canary:
> director\run_colab_batch.py:495:        print("CANARY WAIVED BY THE OWNER'S ORDER (--owner-waives-canary): no 
one-shot proof for this batch; log it")
  director\run_colab_batch.py:496:    elif len(shots) > 1:
  director\run_colab_batch.py:497:        proof = None
> director\run_colab_batch.py:498:        if a.canary_proof:
  director\run_colab_batch.py:499:            try:
> director\run_colab_batch.py:500:                proof = json.loads(Path(a.canary_proof).read_text(encoding="utf-8"))
  director\run_colab_batch.py:501:            except (OSError, ValueError) as e:
> director\run_colab_batch.py:502:                print("CANARY PROOF UNREADABLE:", e)
  director\run_colab_batch.py:503:                return 1
> director\run_colab_batch.py:504:        problems = canary_problems(manifest, proof)
  director\run_colab_batch.py:505:        if problems:
  director\run_colab_batch.py:513:        return 1
> director\run_colab_batch.py:514:    if a.qa_plan and not (a.routes and a.pack):
> director\run_colab_batch.py:515:        print("REFUSED: --qa-plan needs --routes and --pack")
  director\run_colab_batch.py:516:        return 1
> director\run_colab_batch.py:517:    if a.no_qa and a.qa_plan:
> director\run_colab_batch.py:518:        print("REFUSED: --no-qa and --qa-plan together")
  director\run_colab_batch.py:519:        return 1
> director\run_colab_batch.py:520:    if not a.qa_plan and not a.no_qa:      # G8: fail closed, before any compute is 
spent
> director\run_colab_batch.py:521:        print("REFUSED: --go needs --qa-plan (post-fetch clip QA); pass --no-qa to 
skip it on purpose")
  director\run_colab_batch.py:522:        return 1
  director\run_colab_batch.py:528:    try:
> director\run_colab_batch.py:529:        batch(name, a.gpu, run_py, a.results, expected=expected, 
deadline_seconds=a.deadline_seconds,
  director\run_colab_batch.py:530:              max_seconds=a.max_batch_seconds or MAX_BATCH_SECONDS)
  director\run_colab_batch.py:532:        stopped = e
> director\run_colab_batch.py:533:    recorded = record_fetched(history_path, a.results, shots, new_log, a.no_qa)      
# a fetched clip is a spent render, even when the run stopped
  director\run_colab_batch.py:534:    print("renders recorded in", history_path, ":", recorded, flush=True)
  director\run_colab_batch.py:538:    print(f"done: clips and logs in {a.results}")
> director\run_colab_batch.py:539:    if not a.qa_plan:
> director\run_colab_batch.py:540:        print("POST-FETCH QA NOT RUN: no --qa-plan given (each clip still needs 
clip_qa)")
  director\run_colab_batch.py:541:        return 0
> director\run_colab_batch.py:542:    qa = post_fetch_qa.run_from_files(a.qa_plan, a.results, a.routes, a.pack, 
[s["id"] for s in shots])
> director\run_colab_batch.py:543:    for sid, v in qa.items():
> director\run_colab_batch.py:544:        print(("QA PASS " if v["ok"] else "QA FAIL ") + sid + ": " + v["reason"] if 
"reason" in v else sid)
> director\run_colab_batch.py:545:    return post_fetch_qa.exit_code(qa)
  director\run_colab_batch.py:546:

Name   : render_manifest.json
Length : 5075


Name   : run.py
Length : 99058


Name   : upload_00.py
Length : 3000079


Name   : upload_01.py
Length : 3000079


Name   : upload_02.py
Length : 3000079


Name   : upload_03.py
Length : 3000079


Name   : upload_04.py
Length : 1820847


Name   : upload_wheel.py
Length : 82171




exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content director\\run_colab_batch.py | Select-Object -Skip 420 -First 80; Get-Content director\\t0_pack\\run_t0_colab.py -TotalCount 50; Get-Content director\\run_colab_batch.py | Select-Object -First 35" in D:\aai work\anime_studio_merge
 succeeded in 338ms:


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("batch")
    ap.add_argument("--results", required=True, help="local folder for the clips and logs")
    ap.add_argument("--go", action="store_true"); ap.add_argument("--gpu", default="G4", choices=("G4", "A100"))
    ap.add_argument("--min-free-gb", type=float, required=True, help="free space the results drive must keep (owner decision D5: no default)")
    ap.add_argument("--requirements", required=True, help="the pinned requirements.txt of Wan2GP")
    ap.add_argument("--canary-proof", default=None, help="proof of a one-shot canary (required with --go for a batch of more than one shot)")
    ap.add_argument("--write-canary-proof", action="store_true", help="offline: write --canary-proof from a one-shot batch whose clip is verified")
    ap.add_argument("--owner-ok", action="store_true", help="with --write-canary-proof: the owner has watched the clip")
    ap.add_argument("--owner-waives-canary", action="store_true", help="owner order (printed, log it): run a multi-shot --go without a one-shot canary proof")
    ap.add_argument("--deadline-seconds", type=float, default=None, help="wall-clock limit of the whole batch; replaces the dead-man estimate; capped by --max-batch-seconds")
    ap.add_argument("--max-batch-seconds", type=float, default=None, help="cap of the whole batch for this run (default MAX_BATCH_SECONDS = 10800)")
    ap.add_argument("--fallback-history", default=None, help="fallback_history.json of the batch (renders per shot); none = no renders recorded")
    ap.add_argument("--drift-step", default=None, choices=DRIFT_ORDER, help="the one variable this re-render changes (required for a re-render)")
    ap.add_argument("--owner-render-flag", action="store_true", help="the owner allows a 4th render of a shot")
    ap.add_argument("--qa-plan", default=None, help="post-fetch clip QA plan (post_fetch_qa.py); needs --routes and --pack")
    ap.add_argument("--no-qa", action="store_true", help="owner only: --go without post-fetch clip QA; recorded in the history")
    ap.add_argument("--routes", default=None, help="routes.json of the shot router (route per shot, for the QA)")
    ap.add_argument("--pack", default=None, help="blocking pack folder (chain PNGs, for the QA)")
    a = ap.parse_args(argv)
    run_py = HERE / "colab_batches" / a.batch / "run.py"
    if not run_py.exists():
        print(f"missing {run_py}: build it first (build_h3_batch.py or run_kaggle.py --target colab)")
        return 1
    name = a.batch.replace("_", "-")
    folder = run_py.parent
    if a.write_canary_proof:      # offline: no free_checks (no HEAD requests), no colab call
        if not a.canary_proof:
            print("--write-canary-proof needs --canary-proof <file>")
            return 1
        try:
            manifest = json.loads((folder / "render_manifest.json").read_text(encoding="utf-8"))
            write_canary_proof(manifest, Path(a.results), a.canary_proof, owner_ok=a.owner_ok)
        except (RunError, OSError, ValueError) as e:
            print("CANARY PROOF NOT WRITTEN:", e)
            return 1
        print("canary proof written:", a.canary_proof)
        return 0
    failures = free_checks(folder, Path(a.results), a.requirements, a.min_free_gb)
    if failures:
        for f in failures:
            print("FAILED CHECK:", f)
        return 1
    manifest = json.loads((folder / "render_manifest.json").read_text(encoding="utf-8"))
    shots = manifest.get("shots", [])
    history_path = a.fallback_history or str(Path(a.results) / "fallback_history.json")
    history = fp.load_history(history_path)
    drift_path = Path(a.results) / "drift_log.json"
    drift_log = json.loads(drift_path.read_text(encoding="utf-8")) if drift_path.is_file() else {}
    problems, new_log = render_gate(history, [s["id"] for s in shots if "id" in s], a.owner_render_flag, drift_log, a.drift_step)
    if problems:
        for p in problems:
            print("REFUSED:", p)
        return 1
    if not a.go:
        for line in (["usage"], ["new", "-s", name, "--gpu", a.gpu], ["exec", "-s", name, "-f", "upload_NN.py (each part, 300 s limit)"],
                     ["exec", "-s", name, "-f", str(run_py), "(background)"],
                     ["ls", "-s", name, "/content", f"(proof within {PROOF_SECONDS} s: out/ must appear, else stop)"],
                     ["exec", "-s", name, "(list files)"], ["download", "-s", name, f"{t0.OUT}/FILES.txt", "..."], ["stop", "-s", name]):
            print("DRY RUN: colab " + " ".join(line))
        if len(shots) > 1:
            print(f"CANARY: {len(shots)} shots; --go needs --canary-proof of one shot of this manifest (a one-shot batch of that shot, "
                  "same settings, then --write-canary-proof --owner-ok)")
        else:
            print("CANARY: none needed (one shot)")
        print(f"MAXBATCH: {a.max_batch_seconds or MAX_BATCH_SECONDS} s cap" + (" (owner --max-batch-seconds)" if a.max_batch_seconds else " (default)"))
        print(f"DEADLINE: {batch_limit({s['id']: s['frames'] for s in shots}, a.deadline_seconds, a.max_batch_seconds)} s used"
              + (" (owner --deadline-seconds)" if a.deadline_seconds else " (dead-man estimate; no --deadline-seconds)"))
        print("dry run printed")
        return 0
    if len(shots) > 1 and a.owner_waives_canary:
        print("CANARY WAIVED BY THE OWNER'S ORDER (--owner-waives-canary): no one-shot proof for this batch; log it")
    elif len(shots) > 1:
        proof = None
        if a.canary_proof:
            try:
                proof = json.loads(Path(a.canary_proof).read_text(encoding="utf-8"))
"""Run the T0 batch on Google Colab with the official `colab` CLI. A DRY RUN unless --go: a real run spends the owner's compute units.
  python run_t0_colab.py                 -> prints the commands only
  python run_t0_colab.py --go --gpu G4   -> runs them
Order: colab usage; colab new; colab exec -f colab_batches/t0/run.py (long timeout); a list script on stdin names the .mp4 files
and timeline.txt, RESULT.json, gpu.csv under /content/out into FILES.txt; colab download of FILES.txt, then of each file it names,
into results/; colab stop in a finally block, always. Clips that finished are downloaded even if the batch fails. No retries.
The Colab CLI README says Linux and macOS only; it installed and signed in on Windows (2026-11-05: usage, new --gpu G4, exec, stop all worked). Never run the CLI with --logtostderr: it prints the bearer token. This script never reads or prints tokens."""
import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN_PY = HERE.parent / "colab_batches" / "t0" / "run.py"
RESULTS = HERE / "results"
OUT = "/content/out"
EXEC_TIMEOUT = 6 * 3600   # seconds; the CLI default is 30 s, far too short for a batch (estimate, not measured)
LIST_CODE = """
import os
out = "/content/out"
names = sorted(os.path.relpath(os.path.join(d, f), out) for d, _, fs in os.walk(out) for f in fs if f.endswith(".mp4"))
names += [n for n in sorted(os.listdir(out)) if n in ("timeline.txt", "RESULT.json", "gpu.csv") or (n.startswith("wgp_") and n.endswith(".log"))]   # wgp logs prove the LoRA load
open(os.path.join(out, "FILES.txt"), "w").write("\\n".join(names) + "\\n")
print("\\n".join(names))
"""
DRY = True


class CliError(Exception):
    pass


def cli(args, stdin=None):
    """One colab command. In a dry run it only prints the command."""
    print(("DRY RUN: " if DRY else "$ ") + "colab " + " ".join(args) + ("  (code on stdin)" if stdin else ""), flush=True)
    if DRY:
        return
    kwargs = {"input": stdin} if stdin is not None else {"stdin": subprocess.DEVNULL}
    if subprocess.run(["colab", *args], text=True, **kwargs).returncode:
        raise CliError(f"colab {args[0]} failed: stopping, no retries")


def fetch(name):
    """FILES.txt first, then each file it names (the CLI downloads one file per call)."""
    if not DRY:
        RESULTS.mkdir(parents=True, exist_ok=True)   # colab download does not create the local folder (T0 run 1 lost 6 clips to this)
    cli(["download", "-s", name, f"{OUT}/FILES.txt", str(RESULTS / "FILES.txt")])
    if DRY:
        cli(["download", "-s", name, f"{OUT}/<each file named in FILES.txt>", "results/<same path>"])
        return
"""Run any built Colab batch (director/colab_batches/<batch>/run.py) with the official `colab` CLI. DRY RUN unless --go (a real run spends units).
  python run_colab_batch.py BATCH --results OUT_DIR                  -> prints the commands only
  python run_colab_batch.py BATCH --results OUT_DIR --go --gpu G4    -> runs them (spends units)
Sequence (render pre-flight review 2026-11-09, blot RULE 28): usage, new, `exec -f run.py` as a background process, PROOF within 180 s that the
script started on the VM (`ls /content` shows out/), else kill the exec and stop the session at once; wait for the run; list + download every
file; stop. The session is stopped on EVERY exit path except one: once the script has started and the clips are still on the VM, a failed
download keeps the session (stopping it would delete the clips) and prints the stop command. Never --logtostderr."""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "t0_pack"))
import run_t0_colab as t0  # noqa: E402
import runner_safety as rs  # noqa: E402
sys.path.insert(0, str(HERE.parent))     # repo root: the h3 package (render_controller, fallback_policy)
import chain_step  # noqa: E402
import post_fetch_qa  # noqa: E402
from h3 import fallback_policy as fp  # noqa: E402
from h3.asset_manifest import atomic_write_json  # noqa: E402
from h3.render_controller import DRIFT_ORDER, record_drift_step, render_allowed  # noqa: E402

# clip_qa knows route S (no end keyframe) and SE only; the start-only and reference variants map onto them
QA_ROUTE = {"S": "S", "REF_S": "S", "SE": "SE", "REF_SE": "SE", "SOFT_SE": "SE"}

ENV = {**os.environ, "MSYS_NO_PATHCONV": "1"}     # Git Bash would turn /content into C:/Program Files/Git/content
EXEC_TIMEOUT = 6 * 3600    # exec --timeout is an IDLE limit (seconds)
PROOF_SECONDS = 180
HF_TOKEN_FILE = "D:/aai work/secrets/huggingface/hf_token.txt"    # one line, never printed or logged; a missing file means no token (429 retries only)
CLI_TIMEOUT = 600               # seconds for any single colab command except the long exec of run.py

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-ChildItem -Path . -Recurse -File -Filter requirements.txt -ErrorAction SilentlyContinue | Where-Object {$_.FullName -notmatch '"'\\\\.venv\\\\|node_modules'} | Select-Object -First 20 -ExpandProperty FullName; Get-ChildItem director\\colab_batches\\reel3_redo_run -Force | ForEach-Object {"'$_.Name}' in D:\aai work\anime_studio_merge
 succeeded in 348ms:
render_manifest.json
run.py
upload_00.py
upload_01.py
upload_02.py
upload_03.py
upload_04.py
upload_wheel.py

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-ChildItem -Path . -Recurse -File -ErrorAction SilentlyContinue | Where-Object {$_.Name -match '"'requirements|reqs'} | Select-Object -First 30 -ExpandProperty FullName; Select-String -Path director\\run_colab_batch.py -Pattern '"'^def free_checks|requirements'"' -Context 0,20" in D:\aai work\anime_studio_merge
 succeeded in 641ms:

> director\run_colab_batch.py:301:def free_checks(batch_dir, results, req_path, min_free_gb, head=None, 
disk_usage=None, wheel=None):
  director\run_colab_batch.py:302:    """One gate for a dry run AND --go: URLs, free disk on the results drive, upload 
parts <= 3 MiB, the chumpy wheel, and the runner's
  director\run_colab_batch.py:303:    settings against the manifest. Returns the failures (empty list = pass). wheel: 
(path, sha256) for tests; default is the verified wheel."""
  director\run_colab_batch.py:304:    import build_h3_batch as bh   # lazy: its imports are heavy
  director\run_colab_batch.py:305:    folder = Path(batch_dir)
  director\run_colab_batch.py:306:    run_py = folder / "run.py"
  director\run_colab_batch.py:307:    try:
  director\run_colab_batch.py:308:        req_text = Path(req_path).read_text(encoding="utf-8")
  director\run_colab_batch.py:309:    except OSError as e:
> director\run_colab_batch.py:310:        return ["requirements unreadable: " + str(e)]
  director\run_colab_batch.py:311:    disk = Path(results).resolve()
  director\run_colab_batch.py:312:    while not disk.exists() and disk != disk.parent:
  director\run_colab_batch.py:313:        disk = disk.parent
  director\run_colab_batch.py:314:    wheel_path, wheel_sha = wheel if wheel is not None else (bh.WHEEL, 
bh.WHEEL_SHA256)
  director\run_colab_batch.py:315:    fails = rs.preflight(preflight_urls(req_text), disk, min_free_gb=min_free_gb, 
script_path=run_py,
  director\run_colab_batch.py:316:                         part_paths=sorted(folder.glob("upload_*.py")), 
max_part_mb=MAX_PART_MB, head=head, disk_usage=disk_usage)
  director\run_colab_batch.py:317:    if not rs.wheel_ok(wheel_path, wheel_sha):
  director\run_colab_batch.py:318:        fails.append("chumpy wheel missing or sha256 differs: " + str(wheel_path))
  director\run_colab_batch.py:319:    return fails + settings_failures(folder, run_py)
  director\run_colab_batch.py:320:
  director\run_colab_batch.py:321:
  director\run_colab_batch.py:322:def canary_problems(manifest, proof):
  director\run_colab_batch.py:323:    """--go with more than one shot needs a one-shot canary proof: a shot of this 
batch, the same settings_sha256, a verified clip, owner_ok."""
  director\run_colab_batch.py:324:    shots = {s["id"]: s for s in manifest.get("shots", [])}
  director\run_colab_batch.py:325:    if len(shots) <= 1:
  director\run_colab_batch.py:326:        return []
  director\run_colab_batch.py:327:    if proof is None:
  director\run_colab_batch.py:328:        return [f"{len(shots)} shots: --go needs --canary-proof (a one-shot canary, 
clip verified, owner_ok)"]
  director\run_colab_batch.py:329:    problems = []
  director\run_colab_batch.py:330:    sid = proof.get("shot")
> director\run_colab_batch.py:429:    ap.add_argument("--requirements", required=True, help="the pinned 
requirements.txt of Wan2GP")
  director\run_colab_batch.py:430:    ap.add_argument("--canary-proof", default=None, help="proof of a one-shot canary 
(required with --go for a batch of more than one shot)")
  director\run_colab_batch.py:431:    ap.add_argument("--write-canary-proof", action="store_true", help="offline: 
write --canary-proof from a one-shot batch whose clip is verified")
  director\run_colab_batch.py:432:    ap.add_argument("--owner-ok", action="store_true", help="with 
--write-canary-proof: the owner has watched the clip")
  director\run_colab_batch.py:433:    ap.add_argument("--owner-waives-canary", action="store_true", help="owner order 
(printed, log it): run a multi-shot --go without a one-shot canary proof")
  director\run_colab_batch.py:434:    ap.add_argument("--deadline-seconds", type=float, default=None, help="wall-clock 
limit of the whole batch; replaces the dead-man estimate; capped by --max-batch-seconds")
  director\run_colab_batch.py:435:    ap.add_argument("--max-batch-seconds", type=float, default=None, help="cap of 
the whole batch for this run (default MAX_BATCH_SECONDS = 10800)")
  director\run_colab_batch.py:436:    ap.add_argument("--fallback-history", default=None, help="fallback_history.json 
of the batch (renders per shot); none = no renders recorded")
  director\run_colab_batch.py:437:    ap.add_argument("--drift-step", default=None, choices=DRIFT_ORDER, help="the one 
variable this re-render changes (required for a re-render)")
  director\run_colab_batch.py:438:    ap.add_argument("--owner-render-flag", action="store_true", help="the owner 
allows a 4th render of a shot")
  director\run_colab_batch.py:439:    ap.add_argument("--qa-plan", default=None, help="post-fetch clip QA plan 
(post_fetch_qa.py); needs --routes and --pack")
  director\run_colab_batch.py:440:    ap.add_argument("--no-qa", action="store_true", help="owner only: --go without 
post-fetch clip QA; recorded in the history")
  director\run_colab_batch.py:441:    ap.add_argument("--routes", default=None, help="routes.json of the shot router 
(route per shot, for the QA)")
  director\run_colab_batch.py:442:    ap.add_argument("--pack", default=None, help="blocking pack folder (chain PNGs, 
for the QA)")
  director\run_colab_batch.py:443:    a = ap.parse_args(argv)
  director\run_colab_batch.py:444:    run_py = HERE / "colab_batches" / a.batch / "run.py"
  director\run_colab_batch.py:445:    if not run_py.exists():
  director\run_colab_batch.py:446:        print(f"missing {run_py}: build it first (build_h3_batch.py or run_kaggle.py 
--target colab)")
  director\run_colab_batch.py:447:        return 1
  director\run_colab_batch.py:448:    name = a.batch.replace("_", "-")
  director\run_colab_batch.py:449:    folder = run_py.parent
> director\run_colab_batch.py:462:    failures = free_checks(folder, Path(a.results), a.requirements, a.min_free_gb)
  director\run_colab_batch.py:463:    if failures:
  director\run_colab_batch.py:464:        for f in failures:
  director\run_colab_batch.py:465:            print("FAILED CHECK:", f)
  director\run_colab_batch.py:466:        return 1
  director\run_colab_batch.py:467:    manifest = json.loads((folder / 
"render_manifest.json").read_text(encoding="utf-8"))
  director\run_colab_batch.py:468:    shots = manifest.get("shots", [])
  director\run_colab_batch.py:469:    history_path = a.fallback_history or str(Path(a.results) / 
"fallback_history.json")
  director\run_colab_batch.py:470:    history = fp.load_history(history_path)
  director\run_colab_batch.py:471:    drift_path = Path(a.results) / "drift_log.json"
  director\run_colab_batch.py:472:    drift_log = json.loads(drift_path.read_text(encoding="utf-8")) if 
drift_path.is_file() else {}
  director\run_colab_batch.py:473:    problems, new_log = render_gate(history, [s["id"] for s in shots if "id" in s], 
a.owner_render_flag, drift_log, a.drift_step)
  director\run_colab_batch.py:474:    if problems:
  director\run_colab_batch.py:475:        for p in problems:
  director\run_colab_batch.py:476:            print("REFUSED:", p)
  director\run_colab_batch.py:477:        return 1
  director\run_colab_batch.py:478:    if not a.go:
  director\run_colab_batch.py:479:        for line in (["usage"], ["new", "-s", name, "--gpu", a.gpu], ["exec", "-s", 
name, "-f", "upload_NN.py (each part, 300 s limit)"],
  director\run_colab_batch.py:480:                     ["exec", "-s", name, "-f", str(run_py), "(background)"],
  director\run_colab_batch.py:481:                     ["ls", "-s", name, "/content", f"(proof within {PROOF_SECONDS} 
s: out/ must appear, else stop)"],
  director\run_colab_batch.py:482:                     ["exec", "-s", name, "(list files)"], ["download", "-s", name, 
f"{t0.OUT}/FILES.txt", "..."], ["stop", "-s", name]):



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem gemini_return\\fixed\\look_plates -File | Where-Object {"'$_.Name -match '"'006B|005|010|011|015A|012A'} | Select-Object Name,Length,LastWriteTime; Get-ChildItem reel3_pack\\refs -File | Where-Object {"'$_.Name -match '"'LOOK_PLATE_006B|LOOK_PLATE_005|LOOK_PLATE_010|LOOK_PLATE_011|LOOK_PLATE_015A|LOOK_PLATE_012A'} | Select-Object Name,Length,LastWriteTime; Get-ChildItem gemini_return\\fixed\\prompts -File | Where-Object {"'$_.Name -match '"'"'^(006B|005|002|010|011|015A|012A|012B|014|015B|016A|016B)'"' } | Select-Object Name,Length" in D:\aai work\anime_studio_merge
 succeeded in 352ms:

Name                        Length LastWriteTime      
----                        ------ -------------      
LOOK_PLATE_005__final.png  6036418 16-11-2026 04:54:57
LOOK_PLATE_006B__final.png 3870053 16-11-2026 16:12:02
LOOK_PLATE_010__final.png  4980822 16-11-2026 16:28:25
LOOK_PLATE_011__final.png  6257390 16-11-2026 16:12:02
LOOK_PLATE_012A__final.png 6522745 16-11-2026 04:54:58
LOOK_PLATE_015A__final.png 4937988 16-11-2026 16:12:02
LOOK_PLATE_005__final.png  4415948 16-11-2026 16:56:15
LOOK_PLATE_006B__final.png 2233301 16-11-2026 16:56:15
LOOK_PLATE_010__final.png  3928468 16-11-2026 16:56:16
LOOK_PLATE_011__final.png  4967391 16-11-2026 16:56:16
LOOK_PLATE_012A__final.png 5433705 16-11-2026 16:56:17
LOOK_PLATE_015A__final.png 3611482 16-11-2026 16:56:17
002.txt                       4803                    
005.txt                       4715                    
006B.txt                      4417                    
010.txt                       5217                    
011.txt                       4723                    
011_audio.txt                 4685                    
012A.txt                      4888                    
012B.txt                      4495                    
014.txt                       4621                    
014_audio.txt                 4316                    
014_audio_presetsound.txt     4231                    
015A.txt                      4266                    
015AB.txt                     4243                    
015AB_audio.txt               4074                    
015A_audio.txt                4235                    
015B.txt                      4181                    
015B_audio.txt                3884                    
016A.txt                      4693                    
016A_audio.txt                4387                    
016B.txt                      4683                    



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem reel3_pack\\refs -File | Where-Object {"'$_.Name -match '"'LOOK_PLATE'} | Select-Object Name,Length; Get-ChildItem director\\colab_batches\\reel3_redo_run | Out-Null; Get-Content director\\colab_batches\\reel3_redo_run\\run.py -TotalCount 43 | Select-Object -Last 10" in D:\aai work\anime_studio_merge
 succeeded in 374ms:

Name                        Length
----                        ------
LOOK_PLATE_003__final.png  4248802
LOOK_PLATE_004__final.png  4868667
LOOK_PLATE_005__final.png  4415948
LOOK_PLATE_006A__final.png 4124108
LOOK_PLATE_006B__final.png 2233301
LOOK_PLATE_007__final.png  3961987
LOOK_PLATE_009__final.png  3842533
LOOK_PLATE_010__final.png  3928468
LOOK_PLATE_011__final.png  4967391
LOOK_PLATE_012A__final.png 5433705
LOOK_PLATE_013__final.png  3640107
LOOK_PLATE_015A__final.png 3611482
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



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib,re
run=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8')
line=next(x for x in run.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(line.split('b64decode(\"',1)[1].split('\")',1)[0]))
for id in ['SHOT-010','SHOT-011','SHOT-015A','SHOT-005S','SHOT-002S','SHOT-016B']:
 p=d[id]['prompt']; m=re.search(r'Opening scene:.*?Action in playback order:',p)
 print('\\n',id,'\\n',m.group(0)[:1200] if m else p[:1000])
 print('special:',[(x,p.lower().count(x.lower())) for x in ['Kshepana','water pot','no crown','four seasons','only the central face','side faces keep their mouths closed','seam','dark black-green scaled cobra'] if x.lower() in p.lower()])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"print('yo')\"" in D:\aai work\anime_studio_merge
 succeeded in 65ms:
yo

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "python -c \"import base64,json,pathlib; f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8'); l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(l.split('b64decode(\\\"',1)[1].split('\\\")',1)[0])); print('rows',len(d)); print(d['SHOT-015A']['prompt'][:2300])\"" in D:\aai work\anime_studio_merge
 exited 1 in 91ms:
<string>:1: SyntaxWarning: "\)" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\)"? A raw string is also an option.
Traceback (most recent call last):
<unknown>:2: SyntaxWarning: "\)" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\)"? A raw string is also an option.
<unknown>:1: SyntaxWarning: "\)" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\)"? A raw string is also an option.
  File "<string>", line 1, in <module>
    import base64,json,pathlib; f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8'); l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(l.split('b64decode(" ,1)[1].split( \)',1)[0]));
                                                                                                                                                                                                                            ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Python314\Lib\json\__init__.py", line 347, in loads
    s = s.decode(detect_encoding(s), 'surrogatepass')
UnicodeDecodeError: 'utf-8' codec can't decode byte 0x8a in position 1: invalid start byte

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib
f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8')
l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x)
e=l.split('b64decode(\"',1)[1].split('\")',1)[0]
d=json.loads(base64.b64decode(e))
print('rows',len(d))
print(d['SHOT-015A']['prompt'][:2200])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 82ms:
rows 12
<Picture 1> is the start frame of [Shot 1] at 0.00 seconds. subject_definitions: <Subject 1> is Lord Brahma from <Picture 2> (a character look reference sheet; its labels and text never appear in the video): the four-headed golden-skinned Creator kneeling on both knees in an 85mm high-angle medium shot with his whole kneeling body in view and three visible white-bearded faces, ornate golden kirita crowns, cream-white silk shawl, only two arms with both palms pressed together at his chest in humble supplication, holding no objects, looking earnestly upward-right toward Yoganidra. <Picture 3> is the side colonnade of the cosmic manifestation stage with vertical gold light columns. <Video 1> is the source reference video for camera path, layout, staging, and timing. summary: [reference generation] A 3.50-second dark mythological anime high-angle 85mm close-up of <Subject 1> making the first half of his earnest plea to Yoganidra (Part 1 of continuous action block 015AB), following <Video 1>. retention_analysis: fully_preserved: <Video 1> 85mm high-angle push-in path and 3.50-second (84 kept frames) timing; <Subject 1> three visible crowned faces, white beards, kneeling two-armed joined palms at his chest from <Picture 2>. partially_preserved: <Picture 3> golden light columns and dark obsidian colonnade in shallow f/1.8 bokeh. attribute_transfer: Cyan and violet starlight from Yoganidra above shimmering across Brahma's upturned faces. weak_reference: <Video 1> surface tones and marker colours, which are not carried into the picture. detailed_description: 2D-animated, dark mythological anime style (Solo Leveling / Demon Slayer / Jujutsu Kaisen influence), cel-shaded, hand-drawn line weight, painted multi-plane depth. Video 1 is a plain grey Blender previs: it defines camera path, layout, staging and timing only. Picture 1 defines the character identity and costume. Picture 2 defines the environment and style. The characters' own subtle movements of breathing, robes, and hair come entirely from this text description. The finished picture shows only the characters of the reference pictures in their environment, with a clean painted floor and background. [Shot 1] Opening

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib
f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8'); l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(l.split('b64decode(\"',1)[1].split('\")',1)[0]))
for id in ['SHOT-015A','SHOT-011','SHOT-010','SHOT-005S','SHOT-002S','SHOT-016B']:
 p=d[id]['prompt']; i=p.find('Opening scene:'); j=p.find('Action in playback order:',i); print('\\n'+id+': '+p[i:j+len('Action in playback order:')]);
 for term in ['Kshepana','water pot','no crown','four seasons','only the central face','side faces keep their mouths closed','seam','dark black-green scaled cobra']:
  if term.lower() in p.lower(): print(term, p.lower().count(term.lower()))
'@; python -c "'$code' in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib
f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8')
l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x)
d=json.loads(base64.b64decode(l.split('b64decode(\"',1)[1].split('\")',1)[0]))
p=d['SHOT-015A']['prompt']
i=p.find('Opening scene:')
print(p[i:i+1300])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 71ms:
Opening scene: Inside the golden-lit obsidian colonnade of <Picture 3>, seen from a high 85mm angle matching Yoganidra's downward perspective, <Subject 1> kneels with his whole body in view and both palms pressed together at his chest and his three visible crowned faces looking earnestly upward-right. Action in playback order: This shot forms the first half of one continuous spoken plea that continues directly into Unit 015B across all 3.50 seconds (84 kept frames). From 0.20 to 3.00 seconds, <Subject 1> lifts his joined palms slightly higher at his chest with a soft silk shawl rustle while his central face delivers the opening half of his plea, speaking with natural lip movements synchronized as his brow creases in earnest supplication. From 3.00 to 3.50 seconds, cool cyan-and-violet starlight from the Goddess above shimmers softly across his golden crowns and white beards with a gentle starlight chime as the continuous sentence bridges directly into Unit 015B. Mouth and expression lock: speaking with natural lip movements synchronized. Only <Subject 1>'s central face moves its lips; his two side faces keep their mouths closed and perfectly still. Camera behaviour: From 0.00 to 3.50 seconds, the camera makes a slow four-percent forward push-in at 1.45 metres height with an 85mm 

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path research\\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md -Pattern 'prompt|blank line|newline|line break|audio|resolution|frame|start frame|image' -Context 0,1 | Select-Object -First 100" in D:\aai work\anime_studio_merge
 succeeded in 351ms:

> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:1:# MiniMax H3 official guide: realistic / hyper-real 
3D prompting (2026-11-13)
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:2:
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:3:Caveat for all sections: every page was read through 
WebFetch, which returns a small model's summary, not raw text. Quotes are under 15 words and are checked against those 
summaries only. Re-check the raw files before a decisive prompt decision.
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:4:
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:10:| 2 | 
https://huggingface.co/MiniMaxAI/MiniMax-H3/resolve/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md | Official base 
guide (T2VA, I2VA, FL2VA, L2VA) | yes, summary |
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:11:| 3 | 
https://huggingface.co/MiniMaxAI/MiniMax-H3/resolve/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md | Official 
full-reference guide (Ref2VA, our mode) | yes, summary |
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:12:| 4 | 
https://platform.minimax.io/docs/guides/video-prompt | Official MiniMax cookbook page for H3 prompting | yes, summary 
(thin: no structure rules, no shot syntax) |
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:13:| 5 | 
https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide.md | Comfy hub copy of the base/ref rules 
(secondary, not MiniMax) | yes, summary |
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:14:| 6 | 
https://fal.ai/learn/devs/minimax-h3-prompting-guide | fal.ai third-party guide with realism, material, VFX words. NOT 
official MiniMax | yes, summary |
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:15:| 7 | Search snippets only (not fetched): 
kapwing.com, morphic.com, learn.rundiffusion.com, help.runwayml.com, hackernoon.com | Third-party write-ups | no |
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:16:| 8 | Official GitHub "skills" folder named on the 
HF card | Official prompt-writing skill packages | no (not located) |
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:17:
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:20:## (b) Official prompt format (template)
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:21:
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:28:                     <Picture 1> only if it is a 
first frame / keyframe / shot anchor
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:29:summary: [reference generation] <one short 
paragraph>
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:40:- Scenes, backgrounds and environments are 
Subjects, not Pictures, unless the image is a frame anchor (3).
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:41:- Dialogue only inside `<d>...</d>`, verbatim; 
voiceover uses "says in an off-screen voiceover" plus a lips-closed line (2, 5).
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:65:- "fine grain, soft highlight halation", "shallow 
depth of field", "subtle frame jitter". Avoid "VHS glitches", "CCTV signal", "scanlines", "chromatic aberration" for a 
clean realistic look (those are off-brief).
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:66:- Official guide names "3D CG" and "cinematic" as 
style words only (source 2). No 3D shader or render vocabulary is official.
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:78:- [UNVERIFIED] Creature or animal in frame: no 
official guidance. Keep creatures in the environment line and a short action.
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:79:- [UNVERIFIED] Crowd or court scenes: the official 
ref guide says new actions and backgrounds are not fidelity losses (3); that helps extra figures but the count is not 
set by any rule.
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:85:2. Length: local says default 124 frames (about 5 
s) from Comfy. The HF card says output is 4-15 s at 24 fps (1). Our 10.8 s and 6.6 s clips fit; 5 s was only a Comfy 
default.
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:86:3. Resolution: local says native 1344x768. HF card 
says default shorter side 768 px, and 2K comes only from H3-Regenerate-2K, which is not open-sourced and needs the API 
(1). New: our 2K idea is not available from the open weights.
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:87:4. New from the HF card: dialogue stable in 11 
languages; initial open-source release is full attention only (1). New from the card: 12 files total limit with 9 
images, 3 videos, 3 audio (1). Local had the first three already.
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:88:5. Speaker IDs: local says characters who never 
vocalize get no ID; the Comfy copy says every voice, including off-screen and singing, gets one (5). Not a clash, but 
local should say both.
> research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:99:"Cinematic live-action 3D CG style. [Shot 1] 
Close-up on <Subject 1>'s calm face seen from the front, filling the frame; soft lighting from the upper left, shallow 
depth of field, a faint dust mote drifts past. The camera is a Static Shot."
  research\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:100:



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content research\\MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md | Select-Object -First 85; Get-Content research\\REEL4_LESSONS_FROM_REEL3_2026-11-16.md | Select-Object -Skip 44 -First 32" in D:\aai work\anime_studio_merge
 succeeded in 329ms:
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

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib
f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8'); l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(l.split('b64decode(\"',1)[1].split('\")',1)[0]))
for sid in ['SHOT-011','SHOT-010','SHOT-005S','SHOT-002S','SHOT-016B']:
 p=d[sid]['prompt']; i=p.find('Opening scene:'); j=p.find('Action in playback order:',i); print('\\n'+sid+' '+p[i:j])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 80ms:

SHOT-011 Opening scene: Against the radiant golden-lit sky of <Picture 3>, <Subject 1> fills the central close-up frame with his three visible white-bearded faces, ornate golden crowns, kneeling on both knees with only two arms, both palms joined in prayer at his chest, eyes reverently closed. 

SHOT-010 Opening scene: On the foreground hermit stone ledge of <Picture 3> before the dark massif of Mount Mandara, <Subject 1> sits centred in unwavering lotus meditation with his eyes sealed shut and all mouths lips closed, relaxed, holding the scroll, blue lotus, and rosary. 

SHOT-005S Opening scene: At the base of the towering golden light columns of <Picture 3>, <Subject 1> stands in the lower third of the vertical frame seen from a low rear-three-quarter angle, his four hands holding the scroll, blue lotus, rosary, and water-pot while his crowned heads tilt upward toward the heavens with lips closed, relaxed. 

SHOT-002S Opening scene: Atop the bare flat dark rock ledge of <Picture 2> before the colossal snow-clad pyramid peak of Mount Kailash under a vast star field and thin cyan crescent moon, <Subject 1> sits centred at the origin in deep lotus meditation, his hands resting on his knees in chin-mudra. 

SHOT-016B Opening scene: Hard-cutting from the warm golden stage to the freezing midnight snow peak of <Picture 2>, <Subject 1>'s slate-blue face fills the tight close-up frame with his eyelids sealed shut, his lips closed, relaxed, three white vibhuti ash stripes across his brow, and his vertical third-eye mark completely dormant. 

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib
f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8'); l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(l.split('b64decode(\"',1)[1].split('\")',1)[0]))
for sid,terms in [('SHOT-010',['Kshepana','index fingers','water-pot','no crown','spring','summer','autumn','winter']),('SHOT-005S',['no-seam','seam']),('SHOT-002S',['dark black-green scaled cobra']),('SHOT-016B',['dark black-green scaled cobra']),('SHOT-011',['only <Subject 1>\\'s central face moves its lips']),('SHOT-015A',['only <Subject 1>\\'s central face moves its lips'])]:
 p=d[sid]['prompt']; print(sid,[(t,p.lower().count(t.lower())) for t in terms])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 77ms:
SHOT-010 [('Kshepana', 1), ('index fingers', 1), ('water-pot', 0), ('no crown', 1), ('spring', 1), ('summer', 0), ('autumn', 3), ('winter', 4)]
SHOT-005S [('no-seam', 0), ('seam', 1)]
SHOT-002S [('dark black-green scaled cobra', 0)]
SHOT-016B [('dark black-green scaled cobra', 1)]
SHOT-011 [("only <Subject 1>'s central face moves its lips", 1)]
SHOT-015A [("only <Subject 1>'s central face moves its lips", 1)]

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib
f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8'); l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(l.split('b64decode(\"',1)[1].split('\")',1)[0]))
for sid,terms in [('SHOT-010',['Kshepana','water pot','water-pot','Spring','Summer','Autumn','Winter','crown']),('SHOT-005S',['seam']),('SHOT-002S',['cobra'])]:
 p=d[sid]['prompt']; print('\\n',sid)
 for term in terms:
  i=p.lower().find(term.lower())
  if i>=0: print(p[max(0,i-120):i+220])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 81ms:

 SHOT-010
ing a rolled scroll and blue lotus in his upper hands while his two lower hands are interlaced in front of his chest in Kshepana mudra, the two index fingers extended straight up and pressed together, the rudraksha rosary looped over his left wrist and the golden water pot resting on his lap. <Picture 3> and <Picture 4> define the Mount M
index fingers extended straight up and pressed together, the rudraksha rosary looped over his left wrist and the golden water pot resting on his lap. <Picture 3> and <Picture 4> define the Mount Mandara hermit ledge transitioning from cold starry night to radiant golden light. <Video 1> is the source reference video for camera path, layou
the ledge, white frost covers the rock and the trees go bare, with a crystalline winter sigh. From 4.10 to 5.50 seconds spring returns: the snow melts away, green shoots and flowers bloom around the ledge, and radiant golden light from <Picture 4> blooms across the summit of Mount Mandara and rises in warm golden sparks around <Subject 1>
shining, low grey clouds hang over lush green moss and grass, with a soft rain whisper. From 1.40 to 2.80 seconds it is autumn: the valley trees turn russet and red, warm leaves swirl and fall across the ledge and settle around him, with a crisp leaf rustle. From 2.80 to 4.10 seconds it is winter: snow falls and settles on his hair, shoul
leaves swirl and fall across the ledge and settle around him, with a crisp leaf rustle. From 2.80 to 4.10 seconds it is winter: snow falls and settles on his hair, shoulders and lap and on the ledge, white frost covers the rock and the trees go bare, with a crystalline winter sigh. From 4.10 to 5.50 seconds spring returns: the snow melts 
n-skinned Creator seated in immovable padmasana on a glowing lotus upon the stone ledge, in penance with bare heads, no crowns and no headgear, his white hair tied in simple topknots, wearing a plain cream-white silk robe, holding a rolled scroll and blue lotus in his upper hands while his two lower hands are interlaced in front of his ch

 SHOT-005S
n luminous splendour through the end of the shot; the arches, vault and sky stay one continuous painted picture with no seam, edge or frame line across the image. Mouth and expression lock: lips closed, relaxed. Camera behaviour: From 0.00 to 6.62 seconds, the camera makes a slow four-percent forward push-in from a low angle at 0.85 metre

 SHOT-002S
ntal white vibhuti ash stripes on his forehead and muscular arms, a dormant vertical third-eye mark, a dark black-green cobra with fine matte individual scales, thick and heavy, coiled calmly around his neck with its broad flared hood resting beside his shoulder, painted like a real serpent in the same cel-shaded style and never like a gl

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Command ffprobe,magick,identify -ErrorAction SilentlyContinue | Select-Object Name,Source; $files=Get-ChildItem gemini_return'"\\fixed\\look_plates -File | Where-Object {"'$_.Name -match '"'LOOK_PLATE_(006B|005|010|011|015A|012A)__final\\.png'}; foreach("'$f in $files){$b=[System.IO.File]::ReadAllBytes($f.FullName); $w=([int]$b[16]*16777216)+([int]$b[17]*65536)+([int]$b[18]*256)+[int]$b[19]; $h=([int]$b[20]*16777216)+([int]$b[21]*65536)+([int]$b[22]*256)+[int]$b[23]; [pscustomobject]@{Name=$f.Name;Width=$w;Height=$h;Bytes=$f.Length}} | Format-Table -AutoSize' in D:\aai work\anime_studio_merge
 exited 1 in 84ms:
At line:2 char:534
+ ... mobject]@{Name=$f.Name;Width=$w;Height=$h;Bytes=$f.Length}} | Format- ...
+                                                                 ~
An empty pipe element is not allowed.
    + CategoryInfo          : ParserError: (:) [], ParentContainsErrorRecordException
    + FullyQualifiedErrorId : EmptyPipeElement
 

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Command ffprobe,magick,identify -ErrorAction SilentlyContinue | Select-Object Name,Source; $out=@(); $files=Get-ChildItem gemini_return'"\\fixed\\look_plates -File | Where-Object {"'$_.Name -match '"'LOOK_PLATE_(006B|005|010|011|015A|012A)__final\\.png'}; foreach("'$f in $files){$b=[System.IO.File]::ReadAllBytes($f.FullName); $w=([int]$b[16]*16777216)+([int]$b[17]*65536)+([int]$b[18]*256)+[int]$b[19]; $h=([int]$b[20]*16777216)+([int]$b[21]*65536)+([int]$b[22]*256)+[int]$b[23]; $out += [pscustomobject]@{Name=$f.Name;Width=$w;Height=$h;Bytes=$f.Length}}; $out | Format-Table -AutoSize' in D:\aai work\anime_studio_merge
 succeeded in 2339ms:
Cannot invoke method. Method invocation is supported only on core types in this language mode.
At line:2 char:274
+ ... ($f in $files){$b=[System.IO.File]::ReadAllBytes($f.FullName); $w=([i ...
+                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : MethodInvocationNotSupportedInConstrainedLanguage
 
Cannot index into a null array.
At line:2 char:322
+ ... .FullName); $w=([int]$b[16]*16777216)+([int]$b[17]*65536)+([int]$b[18 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot index into a null array.
At line:2 char:399
+ ... int]$b[19]; $h=([int]$b[20]*16777216)+([int]$b[21]*65536)+([int]$b[22 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot convert value to type "System.Management.Automation.LanguagePrimitives+InternalPSCustomObject". Only core types 
are supported in this language mode.
At line:2 char:476
+ ... int]$b[23]; $out += [pscustomobject]@{Name=$f.Name;Width=$w;Height=$h ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidArgument: (:) [], RuntimeException
    + FullyQualifiedErrorId : ConversionSupportedOnlyToCoreTypes
 
Cannot invoke method. Method invocation is supported only on core types in this language mode.
At line:2 char:274
+ ... ($f in $files){$b=[System.IO.File]::ReadAllBytes($f.FullName); $w=([i ...
+                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : MethodInvocationNotSupportedInConstrainedLanguage
 
Cannot index into a null array.
At line:2 char:322
+ ... .FullName); $w=([int]$b[16]*16777216)+([int]$b[17]*65536)+([int]$b[18 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot index into a null array.
At line:2 char:399
+ ... int]$b[19]; $h=([int]$b[20]*16777216)+([int]$b[21]*65536)+([int]$b[22 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot convert value to type "System.Management.Automation.LanguagePrimitives+InternalPSCustomObject". Only core types 
are supported in this language mode.
At line:2 char:476
+ ... int]$b[23]; $out += [pscustomobject]@{Name=$f.Name;Width=$w;Height=$h ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidArgument: (:) [], RuntimeException
    + FullyQualifiedErrorId : ConversionSupportedOnlyToCoreTypes
 
Cannot invoke method. Method invocation is supported only on core types in this language mode.
At line:2 char:274
+ ... ($f in $files){$b=[System.IO.File]::ReadAllBytes($f.FullName); $w=([i ...
+                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : MethodInvocationNotSupportedInConstrainedLanguage
 
Cannot index into a null array.
At line:2 char:322
+ ... .FullName); $w=([int]$b[16]*16777216)+([int]$b[17]*65536)+([int]$b[18 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot index into a null array.
At line:2 char:399
+ ... int]$b[19]; $h=([int]$b[20]*16777216)+([int]$b[21]*65536)+([int]$b[22 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot convert value to type "System.Management.Automation.LanguagePrimitives+InternalPSCustomObject". Only core types 
are supported in this language mode.
At line:2 char:476
+ ... int]$b[23]; $out += [pscustomobject]@{Name=$f.Name;Width=$w;Height=$h ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidArgument: (:) [], RuntimeException
    + FullyQualifiedErrorId : ConversionSupportedOnlyToCoreTypes
 
Cannot invoke method. Method invocation is supported only on core types in this language mode.
At line:2 char:274
+ ... ($f in $files){$b=[System.IO.File]::ReadAllBytes($f.FullName); $w=([i ...
+                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : MethodInvocationNotSupportedInConstrainedLanguage
 
Cannot index into a null array.
At line:2 char:322
+ ... .FullName); $w=([int]$b[16]*16777216)+([int]$b[17]*65536)+([int]$b[18 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot index into a null array.
At line:2 char:399
+ ... int]$b[19]; $h=([int]$b[20]*16777216)+([int]$b[21]*65536)+([int]$b[22 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot convert value to type "System.Management.Automation.LanguagePrimitives+InternalPSCustomObject". Only core types 
are supported in this language mode.
At line:2 char:476
+ ... int]$b[23]; $out += [pscustomobject]@{Name=$f.Name;Width=$w;Height=$h ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidArgument: (:) [], RuntimeException
    + FullyQualifiedErrorId : ConversionSupportedOnlyToCoreTypes
 
Cannot invoke method. Method invocation is supported only on core types in this language mode.
At line:2 char:274
+ ... ($f in $files){$b=[System.IO.File]::ReadAllBytes($f.FullName); $w=([i ...
+                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : MethodInvocationNotSupportedInConstrainedLanguage
 
Cannot index into a null array.
At line:2 char:322
+ ... .FullName); $w=([int]$b[16]*16777216)+([int]$b[17]*65536)+([int]$b[18 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot index into a null array.
At line:2 char:399
+ ... int]$b[19]; $h=([int]$b[20]*16777216)+([int]$b[21]*65536)+([int]$b[22 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot convert value to type "System.Management.Automation.LanguagePrimitives+InternalPSCustomObject". Only core types 
are supported in this language mode.
At line:2 char:476
+ ... int]$b[23]; $out += [pscustomobject]@{Name=$f.Name;Width=$w;Height=$h ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidArgument: (:) [], RuntimeException
    + FullyQualifiedErrorId : ConversionSupportedOnlyToCoreTypes
 
Cannot invoke method. Method invocation is supported only on core types in this language mode.
At line:2 char:274
+ ... ($f in $files){$b=[System.IO.File]::ReadAllBytes($f.FullName); $w=([i ...
+                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : MethodInvocationNotSupportedInConstrainedLanguage
 
Cannot index into a null array.
At line:2 char:322
+ ... .FullName); $w=([int]$b[16]*16777216)+([int]$b[17]*65536)+([int]$b[18 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot index into a null array.
At line:2 char:399
+ ... int]$b[19]; $h=([int]$b[20]*16777216)+([int]$b[21]*65536)+([int]$b[22 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (:) [], RuntimeException
    + FullyQualifiedErrorId : NullArray
 
Cannot convert value to type "System.Management.Automation.LanguagePrimitives+InternalPSCustomObject". Only core types 
are supported in this language mode.
At line:2 char:476
+ ... int]$b[23]; $out += [pscustomobject]@{Name=$f.Name;Width=$w;Height=$h ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidArgument: (:) [], RuntimeException
    + FullyQualifiedErrorId : ConversionSupportedOnlyToCoreTypes
 

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import pathlib,struct
for p in pathlib.Path('gemini_return/fixed/look_plates').glob('LOOK_PLATE_*__final.png'):
 if any(x in p.name for x in ['006B','005__','010','011','015A','012A']):
  b=p.read_bytes(); w,h=struct.unpack('>II',b[16:24]); print(p.name,w,h,p.stat().st_size)
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 80ms:
LOOK_PLATE_005__final.png 1536 2752 6036418
LOOK_PLATE_006B__final.png 1536 2752 3870053
LOOK_PLATE_010__final.png 1536 2752 4980822
LOOK_PLATE_011__final.png 1536 2752 6257390
LOOK_PLATE_012A__final.png 1536 2752 6522745
LOOK_PLATE_015A__final.png 1536 2752 4937988

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path director\\build_h3_batch.py,director\\build_reel3_pilot.py -Pattern 'image_start|PIL|resize|crop|MAX_DIM|compress|jpeg|image_refs|png' -Context 2,3 | Select-Object -First 140; Get-Content director\\reel3_preflight.py | Select-Object -Skip 315 -First 35" in D:\aai work\anime_studio_merge
 succeeded in 391ms:

  director\build_h3_batch.py:1:"""Build a Colab batch (director/colab_batches/<batch>/run.py) from an H3 story: FL2VA, 
route pika6 (the proven Pika H3 Flex 6-step preset),
> director\build_h3_batch.py:2:start/end = the boundary frames, prompt = the linted H3 prompt (h3.compile_h3_sing8). 
Builds only; nothing is run or spent.
  director\build_h3_batch.py:3:  python build_h3_batch.py STORY.json PACK_DIR BATCH --routes routes.json --lock 
lock.json [--episode EP1] [--ids SHOT-001,SHOT-002] [--profile 5] [--resolution 768x1344]
> director\build_h3_batch.py:4:PACK_DIR holds keyframes/<SHOT>-A.png and -B.png (the images are embedded relative to 
it). Run on the GPU with run_colab_batch.py."""
  director\build_h3_batch.py:5:import argparse
  director\build_h3_batch.py:6:import base64
  director\build_h3_batch.py:7:import hashlib
  director\build_h3_batch.py:19:import run_kaggle  # noqa: E402
  director\build_h3_batch.py:20:from h3 import shot_mode  # noqa: E402
> director\build_h3_batch.py:21:from h3.compile_h3_sing8 import compile_fl2va_prompt  # noqa: E402
  director\build_h3_batch.py:22:from h3.router import ref_inventory  # noqa: E402
  director\build_h3_batch.py:23:from h3.schema_and_linter import clean_text  # noqa: E402
  director\build_h3_batch.py:24:from timeline_lock_io import load_lock  # noqa: E402
  director\build_h3_batch.py:25:
  director\build_h3_batch.py:26:
> director\build_h3_batch.py:27:def jpeg_b64(path, size=(768, 1344)):
> director\build_h3_batch.py:28:    """The keyframe at the render size as JPEG q90 (about 0.3 MB instead of 2.7 MB as 
PNG; the source is a Flow JPEG anyway).
> director\build_h3_batch.py:29:    Wan2GP opens the file by content, so the .png name run_kaggle gives it does no 
harm. ponytail: monkeypatched into run_kaggle,
  director\build_h3_batch.py:30:    not a run_kaggle option, because only this builder needs it."""
  director\build_h3_batch.py:31:    import base64
  director\build_h3_batch.py:32:    import io
  director\build_h3_batch.py:33:
> director\build_h3_batch.py:34:    from PIL import Image
  director\build_h3_batch.py:35:    im = Image.open(path).convert("RGB")
  director\build_h3_batch.py:36:    w, h = im.size
  director\build_h3_batch.py:37:    tw, th = size
> director\build_h3_batch.py:38:    if Path(path).parent.name == "refs":   # Ref2VA reference pictures keep their own 
aspect: scaled down to the render height, never cropped
  director\build_h3_batch.py:39:        k = min(1.0, th / max(w, h))
> director\build_h3_batch.py:40:        im = im.resize((max(1, round(w * k)), max(1, round(h * k))), Image.LANCZOS)
  director\build_h3_batch.py:41:        buf = io.BytesIO()
> director\build_h3_batch.py:42:        im.save(buf, "JPEG", quality=90)
  director\build_h3_batch.py:43:        return base64.b64encode(buf.getvalue()).decode("ascii")
> director\build_h3_batch.py:44:    if w * th > h * tw:      # centred crop to the target aspect (864x1536 is 0.5625, 
768x1344 is 0.5714), never a stretch
  director\build_h3_batch.py:45:        cw = round(h * tw / th)
> director\build_h3_batch.py:46:        im = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
  director\build_h3_batch.py:47:    elif w * th < h * tw:
  director\build_h3_batch.py:48:        ch = round(w * th / tw)
> director\build_h3_batch.py:49:        im = im.crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch))
> director\build_h3_batch.py:50:    im = im.resize(size, Image.LANCZOS)
  director\build_h3_batch.py:51:    buf = io.BytesIO()
> director\build_h3_batch.py:52:    im.save(buf, "JPEG", quality=90)
  director\build_h3_batch.py:53:    return base64.b64encode(buf.getvalue()).decode("ascii")
  director\build_h3_batch.py:54:
  director\build_h3_batch.py:55:
  director\build_h3_batch.py:56:def jpg_embedder(root, images, base="/kaggle/working"):
> director\build_h3_batch.py:57:    """run_kaggle.embedder that keeps the .jpg suffix (render pre-flight 2026-11-09: 
JPEG bytes under a .png name might be picked by
> director\build_h3_batch.py:58:    extension). images maps flat name -> (relative source, base64 JPEG)."""
  director\build_h3_batch.py:59:    def embed(rel):
  director\build_h3_batch.py:60:        if Path(rel).suffix.lower() == ".wav":   # audio_guide (AS, A): the file's own 
bytes, base64 (no re-encode)
  director\build_h3_batch.py:61:            flat = Path(rel).as_posix().replace("/", "__")
  director\build_h3_batch.py:74:        flat = Path(rel).with_suffix(".jpg").as_posix().replace("/", "__")
  director\build_h3_batch.py:75:        if flat not in images:
> director\build_h3_batch.py:76:            images[flat] = (rel, run_kaggle.png_b64(Path(root) / rel))
  director\build_h3_batch.py:77:        elif images[flat][0] != rel:
  director\build_h3_batch.py:78:            raise ValueError(f"{rel} and {images[flat][0]} would both be {flat}")
  director\build_h3_batch.py:79:        return f"{base}/Wan2GP/inputs/{flat}"
  director\build_h3_batch.py:123:
  director\build_h3_batch.py:124:
> director\build_h3_batch.py:125:BLOB_RE = re.compile(r'b64decode\("([A-Za-z0-9+/=]{100000,})"\)')
  director\build_h3_batch.py:126:
  director\build_h3_batch.py:127:
  director\build_h3_batch.py:128:def split_blobs(script, folder, chunk=3_000_000):
  director\build_h3_batch.py:186:def legacy_rows(story, episode_id, resolution="768x1344", ids=None, routes=None, 
lock=None, env=None, seed_version="1",
  director\build_h3_batch.py:187:                allow_107=False, pack=None):
> director\build_h3_batch.py:188:    """(rows, post_ids) for run_kaggle.build: fl2va + pika6, prompt_override = the 
compiled H3 prompt. routes: the shot_router output
  director\build_h3_batch.py:189:    (a dict with a "routes" map by shot id; required). A POST route is left out and 
its id returned. The mode and strength come from
  director\build_h3_batch.py:190:    the route; every row passes shot_mode.frame_row. A soft end (input_video_strength 
other than None or 1.0) is refused: Wan2GP
  director\build_h3_batch.py:191:    bd1ff59 drops it (research/WAN2GP_SOFT_END_TRACE_2026-11-11.md, owner decision 
D4). lock (optional): the timeline lock; its
  director\build_h3_batch.py:215:            raise ValueError(f"{sid}: {frames} pixel frames < {PIKA_MIN_FRAMES}, the 
Pika preset floor (5.17 s); "
  director\build_h3_batch.py:216:                             "re-lock with --preset pika6 or pass --allow-107")
> director\build_h3_batch.py:217:        if route.get("h3_mode") == "Ref2VA":   # reference sheets (owner 2026-11-12): 
refs/<name>.png in the pack, no start or end frame
  director\build_h3_batch.py:218:            refs = ref_inventory(sh)["images"]
  director\build_h3_batch.py:219:            if not refs:
  director\build_h3_batch.py:220:                raise ValueError(f"{sid}: route {route.get('route')} is Ref2VA but 
the shot lists no reference_images")
  director\build_h3_batch.py:225:            subjects = [f"<Subject {i}> is 
{clean_text(chars[c]['short_disambiguator'])} in <Picture {i}>"
  director\build_h3_batch.py:226:                        for i, c in enumerate(present, 1) if i <= len(refs)]
> director\build_h3_batch.py:227:            prompt = re.sub(r"\n[ \t]*\n+", "\n", compile_fl2va_prompt(sh, 
story["registry"])["compiled_prompt"].replace("\r\n", "\n").replace("\r", "\n"))
  director\build_h3_batch.py:228:            row = {"id": sid, "mode": "ref2va", "route": "pika6", "aspect": "9:16", 
"resolution": resolution,
  director\build_h3_batch.py:229:                   "render_frames": frames, "refs": refs, "subjects": subjects, 
"prompt_override": prompt,
  director\build_h3_batch.py:230:                   "seed": sh["seed"] if "seed" in sh else shot_seed(sid, 
seed_version)}
  director\build_h3_batch.py:242:        strength = route.get("input_video_strength")
  director\build_h3_batch.py:243:        shot = {"id": sid, "image_prompt_type": route.get("image_prompt_type") or 
"S", "pixel_frames": frames,
> director\build_h3_batch.py:244:                "start": f"keyframes/{sid}-A.png", "end": f"keyframes/{sid}-B.png", 
"input_video_strength": strength}
  director\build_h3_batch.py:245:        if lock is not None:
  director\build_h3_batch.py:246:            if sid not in locked:
  director\build_h3_batch.py:247:                raise ValueError(f"{sid}: not in the timeline lock")
  director\build_h3_batch.py:255:                             "which Wan2GP bd1ff59 drops 
(research/WAN2GP_SOFT_END_TRACE_2026-11-11.md); owner decision D4")
  director\build_h3_batch.py:256:        kw = {"start_only": True} if frame["image_prompt_type"] == "S" else {}   # 
M-02: S rows get the start-only prompt
> director\build_h3_batch.py:257:        prompt = compile_fl2va_prompt(sh, story["registry"], **kw)["compiled_prompt"]
  director\build_h3_batch.py:258:        # Wan2GP (multi_prompts_gen_type PG) reads a BLANK line as a second 
generation request and refuses (render attempt 5: every
  director\build_h3_batch.py:259:        # shot rc=1); the proven T0 prompts had single line breaks only
  director\build_h3_batch.py:260:        prompt = re.sub(r"\n[ \t]*\n+", "\n", prompt.replace("\r\n", 
"\n").replace("\r", "\n"))
  director\build_h3_batch.py:276:
  director\build_h3_batch.py:277:
> director\build_h3_batch.py:278:SETTINGS_RE = re.compile(r'for sid, settings in 
json\.loads\(base64\.b64decode\("([A-Za-z0-9+/=]+)"\)\)')
  director\build_h3_batch.py:279:
  director\build_h3_batch.py:280:
  director\build_h3_batch.py:281:WAN2GP_PIN = run_kaggle.WAN2GP_COMMIT
  director\build_h3_batch.py:353:    manifest = {}
  director\build_h3_batch.py:354:    w, h = (int(v) for v in a.resolution.split("x"))
> director\build_h3_batch.py:355:    run_kaggle.png_b64 = lambda path: jpeg_b64(path, (w, h))
  director\build_h3_batch.py:356:    run_kaggle.embedder = jpg_embedder
  director\build_h3_batch.py:357:    script, _ = run_kaggle.build(rows, a.pack, a.batch, None, None, False, "colab", 
a.profile, manifest)
  director\build_h3_batch.py:358:    add_settings_sha(manifest, script, rows=rows, pack=a.pack)
> director\build_reel3_pilot.py:1:"""Build Reel 3 pilot batches from the Reel 3 FIXED manifest 
(director/colab_batches/<batch>/).
  director\build_reel3_pilot.py:2:
> director\build_reel3_pilot.py:3:Same builder path as build_h3_batch.main (run_kaggle.build with the JPEG and .jpg 
embedders, add_settings_sha, harden,
  director\build_reel3_pilot.py:4:split_blobs, the chumpy wheel, render_manifest.json); the rows come from the 
manifest instead of a story:
  director\build_reel3_pilot.py:5:  mode ref2va, route sing8 (Singularity v2 + Pika Turbo 8-step), 9:16, 768x1344, 
render_frames from units_v2,
  director\build_reel3_pilot.py:6:  refs = the manifest images in manifest order (copied to reel3_pack/refs/), 
subjects read from the prompt's
  director\build_reel3_pilot.py:11:Row ids: SHOT-<unit number><take letter>, e.g. SHOT-016A, SHOT-013B (the director's 
SHOT-NNNA pattern).
  director\build_reel3_pilot.py:12:Builds only; nothing is run or spent, no network.
> director\build_reel3_pilot.py:13:  python build_reel3_pilot.py 016A [--seed 1191]
> director\build_reel3_pilot.py:14:  python build_reel3_pilot.py --pilot3          (batch reel3_pilot3: the six takes 
in PILOT3)
  director\build_reel3_pilot.py:15:"""
  director\build_reel3_pilot.py:16:import argparse
  director\build_reel3_pilot.py:17:import json
  director\build_reel3_pilot.py:41:MAX_CHARS = 7000
  director\build_reel3_pilot.py:42:FRAME = 1 / 24
> director\build_reel3_pilot.py:43:AUDIO_PROMPT_OK = re.compile(r"speaking with natural lip movements synchroni[sz]ed")
> director\build_reel3_pilot.py:44:LANG_WORD = 
re.compile(r"\b(english|hindi|marathi|hinglish|bengali|tamil|telugu|language)\b", re.I)
> director\build_reel3_pilot.py:45:FORBIDDEN_AUDIO = re.compile(r"provided audio|supplied audio|audio 
track|<Audio|dialogue|language", re.I)
  director\build_reel3_pilot.py:46:SOUND_DEFAULT = "Soft natural ambience only."   # round 17: soundscape of every 
kept-audio prompt
  director\build_reel3_pilot.py:47:SOUND_PRESET = "The supplied soundtrack."       # only the 014 preset-sound A/B 
row; the only place "soundtrack"/"supplied" may appear
  director\build_reel3_pilot.py:48:SHEET_CLAUSE = " (a character look reference sheet; its labels and text never 
appear in the video)"
  director\build_reel3_pilot.py:49:SHEET_PREFIX = ("SHEET_", "KAMADEVA_")
> director\build_reel3_pilot.py:50:CROP_PREFIX = "CROP_"
> director\build_reel3_pilot.py:51:DIALOGUE = re.compile(r"[\"\u201c\u201d]|\b(says|said|whispers|reads)\b", re.I)
> director\build_reel3_pilot.py:52:DEVANAGARI = re.compile(r"[\u0900-\u097F]")
> director\build_reel3_pilot.py:53:SUBJECT_DEF = re.compile(r"<Subject (\d+)> is (.+?) from <Picture (\d+)>")
> director\build_reel3_pilot.py:54:SHOT_PICTURE = re.compile(r"<Picture (\d+)>")
  director\build_reel3_pilot.py:55:# the director's Ref2VA start-frame line (h3_director.keyframes_of), prepended when 
a look plate is the START frame
  director\build_reel3_pilot.py:56:START_LINE = "<Picture 1> is the start frame of [Shot 1] at 0.00 seconds."
  director\build_reel3_pilot.py:57:START_END_UNITS = {"016C": 2}   # the first two manifest images are START and END; 
the prompt already numbers them 1 and 2 (no shift)
  director\build_reel3_pilot.py:59:FULL_FIRST = ("013", "006A", "016C")   # these three units get their second seed as 
a row too
  director\build_reel3_pilot.py:60:
> director\build_reel3_pilot.py:61:# the six takes of batch reel3_pilot3 (owner round 13). 013 take A and B use the 
narrator-muted wav.
> director\build_reel3_pilot.py:62:PILOT3_BATCH = "reel3_pilot3"
> director\build_reel3_pilot.py:63:PILOT3 = [
  director\build_reel3_pilot.py:64:    {"unit": "013", "take": "A", "mode": "KS", "prompt": "013_audio.txt", "seed": 
1151},
  director\build_reel3_pilot.py:65:    {"unit": "013", "take": "B", "mode": "AS", "prompt": "013_audio.txt", "seed": 
1152},
  director\build_reel3_pilot.py:66:    {"unit": "006A", "take": "A", "mode": "none", "prompt": "006A.txt", "seed": 
1051},
  director\build_reel3_pilot.py:83:
  director\build_reel3_pilot.py:84:
> director\build_reel3_pilot.py:85:ERA_LINE = ("Era: ancient Vedic-Puranic India only, with natural rock, simple 
carved stone pillars, wood, thatch and flowing water, "
  director\build_reel3_pilot.py:86:            "and nothing modern, so no domes, minarets, Mughal, Rajput or European 
architecture and no glass or machines anywhere in the picture.")
  director\build_reel3_pilot.py:87:
  director\build_reel3_pilot.py:88:
  director\build_reel3_pilot.py:149:
  director\build_reel3_pilot.py:150:def prompt_for_images(raw, images):
> director\build_reel3_pilot.py:151:    """The prompt as built for these pictures: CROP_ pictures are single-pose 
crops, so their sheet clause is removed."""
  director\build_reel3_pilot.py:152:    text = raw
  director\build_reel3_pilot.py:153:    for i, name in enumerate(images, 1):
> director\build_reel3_pilot.py:154:        if name.startswith(CROP_PREFIX):
  director\build_reel3_pilot.py:155:            text = text.replace(f"from <Picture {i}>{SHEET_CLAUSE}", f"from 
<Picture {i}>")
  director\build_reel3_pilot.py:156:    return text
  director\build_reel3_pilot.py:157:
  director\build_reel3_pilot.py:158:
  director\build_reel3_pilot.py:159:def check_c7(text, images):
> director\build_reel3_pilot.py:160:    """C7: every SHEET_/KAMADEVA_ picture carries the sheet clause right after its 
'from <Picture N>'; every CROP_ picture does not."""
  director\build_reel3_pilot.py:161:    f = []
  director\build_reel3_pilot.py:162:    for i, name in enumerate(images, 1):
  director\build_reel3_pilot.py:163:        has = f"from <Picture {i}>{SHEET_CLAUSE}" in text
  director\build_reel3_pilot.py:164:        if name.startswith(SHEET_PREFIX) and not has:
  director\build_reel3_pilot.py:165:            f.append(f"Picture {i} ({name}) lacks the sheet clause")
> director\build_reel3_pilot.py:166:        if name.startswith(CROP_PREFIX) and has:
> director\build_reel3_pilot.py:167:            f.append(f"Picture {i} ({name}) is a crop but carries the sheet 
clause")
  director\build_reel3_pilot.py:168:    return f
  director\build_reel3_pilot.py:169:
  director\build_reel3_pilot.py:170:
  director\build_reel3_pilot.py:213:    for name in images:
  director\build_reel3_pilot.py:214:        dst = pack / "refs" / name
> director\build_reel3_pilot.py:215:        src = dst if dst.is_file() else find_image(name)     # round 17: the refs/ 
copies win (CROP_ files and the de-sparkled Kamadeva sheet live there)
  director\build_reel3_pilot.py:216:        if src is None:
  director\build_reel3_pilot.py:217:            raise ValueError(f"image {name} not found under {MASTERS} or {pack / 
'refs'}")
  director\build_reel3_pilot.py:218:        dst.parent.mkdir(parents=True, exist_ok=True)
  director\build_reel3_pilot.py:223:
  director\build_reel3_pilot.py:224:
> director\build_reel3_pilot.py:225:RENDER_AR = (4, 7)   # the render aspect 768:1344 = 4:7 (0.5714): start/end frames 
are centre-cropped to it, never stretched
  director\build_reel3_pilot.py:226:
  director\build_reel3_pilot.py:227:
> director\build_reel3_pilot.py:228:def crop_render_box(w, h):
  director\build_reel3_pilot.py:229:    """Largest centred box of the render aspect 4:7 in a w x h picture: width a 
multiple of 4, height = width * 7 / 4.
  director\build_reel3_pilot.py:230:    1536x2752 -> (0, 32, 1536, 2720) = 1536x2688; 768x1376 -> (0, 16, 768, 1360) = 
768x1344."""
  director\build_reel3_pilot.py:231:    cw = min(w, h * RENDER_AR[0] // RENDER_AR[1]) // RENDER_AR[0] * RENDER_AR[0]
  director\build_reel3_pilot.py:235:
  director\build_reel3_pilot.py:236:
> director\build_reel3_pilot.py:237:def crop_render(src, dst):
> director\build_reel3_pilot.py:238:    """Centre-crop src to the render aspect and write it to dst (PNG). src is only 
read; dst may equal src (in-place is safe)."""
> director\build_reel3_pilot.py:239:    from PIL import Image
  director\build_reel3_pilot.py:240:    with Image.open(src) as im:
> director\build_reel3_pilot.py:241:        out = im.convert("RGB").crop(crop_render_box(*im.size))
  director\build_reel3_pilot.py:242:    if out.size[0] * RENDER_AR[1] != out.size[1] * RENDER_AR[0]:
> director\build_reel3_pilot.py:243:        raise ValueError(f"{src}: crop {out.size} is not the render aspect 
768:1344")
  director\build_reel3_pilot.py:244:    Path(dst).parent.mkdir(parents=True, exist_ok=True)
  director\build_reel3_pilot.py:245:    out.save(dst)
  director\build_reel3_pilot.py:246:    return out.size
  director\build_reel3_pilot.py:249:def is_render_aspect(path, tol=0.001):
  director\build_reel3_pilot.py:250:    """True when the picture is within tol (0.1%) of the render aspect 768:1344."""
> director\build_reel3_pilot.py:251:    from PIL import Image
  director\build_reel3_pilot.py:252:    with Image.open(path) as im:
  director\build_reel3_pilot.py:253:        w, h = im.size
  director\build_reel3_pilot.py:254:    return abs((w / h) / (RENDER_AR[0] / RENDER_AR[1]) - 1) <= tol
  director\build_reel3_pilot.py:310:    if frames:
  director\build_reel3_pilot.py:311:        s_ref, e_ref = copy_refs([start_src, end_src], pack)
> director\build_reel3_pilot.py:312:        for name, rel in ((start_src, s_ref), (end_src, e_ref)):   # start/end 
frames: cropped from the ORIGINAL (masters), never from a refs copy
> director\build_reel3_pilot.py:313:            crop_render(find_image(name), pack / rel)
  director\build_reel3_pilot.py:314:        frame_keys = {"start": s_ref, "end": e_ref, "image_prompt_type": "SE"}
  director\build_reel3_pilot.py:315:    elif plate:
  director\build_reel3_pilot.py:316:        dst = pack / "refs" / Path(plate).name
> director\build_reel3_pilot.py:317:        crop_render(FIXED / plate, dst)               # look plate = start frame: 
centre-cropped to 768:1344 (from the original in gemini_return/fixed)
  director\build_reel3_pilot.py:318:        frame_keys = {"start": f"refs/{Path(plate).name}", "image_prompt_type": 
"S"}
  director\build_reel3_pilot.py:319:    wav = UNIT_AUDIO / lang / f"{unit}.wav"
  director\build_reel3_pilot.py:320:    row = {"id": row_id or f"SHOT-{unit[:3]}{take}", "mode": "ref2va", "route": 
route, "aspect": "9:16", "resolution": RES,
  director\build_reel3_pilot.py:344:    pack = Path(pack)
  director\build_reel3_pilot.py:345:    w, h = (int(x) for x in RES.split("x"))
> director\build_reel3_pilot.py:346:    run_kaggle.png_b64 = lambda path: bh.jpeg_b64(path, (w, h))
  director\build_reel3_pilot.py:347:    run_kaggle.embedder = bh.jpg_embedder
  director\build_reel3_pilot.py:348:    manifest = {}
  director\build_reel3_pilot.py:349:    script, _ = run_kaggle.build(rows, str(pack), batch, None, None, False, 
"colab", profile, manifest)
  director\build_reel3_pilot.py:364:    _, u = load_unit(manifest_path, unit)
  director\build_reel3_pilot.py:365:    row = build_row(unit, u, Path(pack), seed)
> director\build_reel3_pilot.py:366:    return build_batch(f"reel3_pilot_{unit}", [row], pack, profile)
  director\build_reel3_pilot.py:367:
  director\build_reel3_pilot.py:368:
> director\build_reel3_pilot.py:369:def build_pilot3(pack=PACK, manifest_path=MANIFEST, profile=5):
  director\build_reel3_pilot.py:370:    rows = []
> director\build_reel3_pilot.py:371:    for t in PILOT3:
  director\build_reel3_pilot.py:372:        _, u = load_unit(manifest_path, t["unit"])
  director\build_reel3_pilot.py:373:        rows.append(build_row(t["unit"], u, Path(pack), seed=t["seed"], 
take=t["take"], mode=t["mode"],
  director\build_reel3_pilot.py:374:                              prompt_name=t["prompt"]))
> director\build_reel3_pilot.py:375:    return build_batch(PILOT3_BATCH, rows, pack, profile)
  director\build_reel3_pilot.py:376:
  director\build_reel3_pilot.py:377:
  director\build_reel3_pilot.py:378:# round 15: ONE A100 session, in this order (the first clip is watched first). Row 
ids follow SHOT-NNNL (one letter):
  director\build_reel3_pilot.py:394:    {"row": "SHOT-T0-A-S1001", "unit": "001", "mode": "none", "prompt": "001.txt", 
"seed": 1001, "route": "sing8"},
  director\build_reel3_pilot.py:395:    {"row": "SHOT-T0-REF-S1051", "unit": "006A", "mode": "none", "prompt": 
"006A.txt", "seed": 1051, "route": "sing8",
> director\build_reel3_pilot.py:396:     "images": ["CROP_BRAHMA_SEATED.png", "ENV_E2_BRAHMALOKA_9x16_2K__final.png", 
"CROP_DAKSHA_FRONT.png"]},
  director\build_reel3_pilot.py:397:    {"row": "SHOT-T0-D-S1001", "unit": "001", "mode": "none", "prompt": "001.txt", 
"seed": 1001, "route": "pika6"},   # round 18b: pika6 comparison vs row 10 (141 frames, above the 124 floor)
  director\build_reel3_pilot.py:398:]
  director\build_reel3_pilot.py:399:
  director\build_reel3_pilot.py:546:
  director\build_reel3_pilot.py:547:def build_canary(pack=PACK, manifest_path=MANIFEST, profile=5):
> director\build_reel3_pilot.py:548:    """One-shot canary for batch reel3_pilot3: exactly the SHOT-006A take-A row 
(same seed, refs, refvideo and prompt)."""
  director\build_reel3_pilot.py:549:    _, u = load_unit(manifest_path, "006A")
  director\build_reel3_pilot.py:550:    row = build_row("006A", u, Path(pack), seed=1051, take="A", mode="none", 
prompt_name="006A.txt")
  director\build_reel3_pilot.py:551:    return build_batch(CANARY_BATCH, [row], pack, profile)
  director\build_reel3_pilot.py:556:    ap.add_argument("unit", nargs="?")
  director\build_reel3_pilot.py:557:    ap.add_argument("--seed", type=int, default=None, help="default: the 
manifest's first seed for the unit")
> director\build_reel3_pilot.py:558:    ap.add_argument("--pilot3", action="store_true", help="build batch 
reel3_pilot3 (the six takes in PILOT3)")
  director\build_reel3_pilot.py:559:    ap.add_argument("--canary", action="store_true", help="build the one-shot 
canary reel3_canary_006A (SHOT-006A take A)")
  director\build_reel3_pilot.py:560:    ap.add_argument("--all-in", action="store_true", help="build batch 
reel3_all_in (the nine rows in ALL_IN)")
  director\build_reel3_pilot.py:561:    ap.add_argument("--full", action="store_true", help="build batch reel3_full 
(all manifest units; look plates as START frames)")
  director\build_reel3_pilot.py:580:    elif a.canary:
  director\build_reel3_pilot.py:581:        build_canary()
> director\build_reel3_pilot.py:582:    elif a.pilot3:
> director\build_reel3_pilot.py:583:        build_pilot3()
  director\build_reel3_pilot.py:584:    elif a.unit:
  director\build_reel3_pilot.py:585:        build(a.unit, seed=a.seed)
  director\build_reel3_pilot.py:586:    else:
> director\build_reel3_pilot.py:587:        ap.error("give a unit or --pilot3")
  director\build_reel3_pilot.py:588:    return 0
  director\build_reel3_pilot.py:589:
  director\build_reel3_pilot.py:590:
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



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import pathlib,struct
for p in pathlib.Path('reel3_pack/refs').glob('LOOK_PLATE_*__final.png'):
 if any(x in p.name for x in ['006B','005__','010','011','015A','012A']):
  b=p.read_bytes(); w,h=struct.unpack('>II',b[16:24]); print(p.name,w,h,p.stat().st_size)
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 76ms:
LOOK_PLATE_005__final.png 1536 2688 4415948
LOOK_PLATE_006B__final.png 1536 2688 2233301
LOOK_PLATE_010__final.png 1536 2688 3928468
LOOK_PLATE_011__final.png 1536 2688 4967391
LOOK_PLATE_012A__final.png 1536 2688 5433705
LOOK_PLATE_015A__final.png 1536 2688 3611482

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path director\\test_reel3_pilot.py,director\\test_run_colab_batch.py,director\\test_run_colab_batch_w11.py -Pattern 'era|ERA|SILENT_LINE|14500|15500|deadline|no-qa|owner-waives|picture|015A|Kshepana' -Context 1,1 | Select-Object -First 120; Select-String -Path director\\reel3_preflight.py,director\\run_colab_batch.py -Pattern 'MAX_BATCH_SECONDS|def batch_limit|deadline_seconds|settings_failures' -Context 1,2" in D:\aai work\anime_studio_merge
 succeeded in 365ms:

  director\test_reel3_pilot.py:28:    assert all((tmp_path / r).is_file() for r in row["refs"])
> director\test_reel3_pilot.py:29:    assert re.fullmatch(r"<Subject 1> is .+? in <Picture 1>\.?", row["subjects"][0])
  director\test_reel3_pilot.py:30:    assert "\n" not in row["prompt_override"] and "\r" not in row["prompt_override"]
  director\test_reel3_pilot.py:43:    try:
> director\test_reel3_pilot.py:44:        tmp.write_bytes(b"Video 1 Picture 1 Sound effects only: x\n")
  director\test_reel3_pilot.py:45:        assert any("CR or LF" in f for f in pf.check_prompt(tmp))
  director\test_reel3_pilot.py:77:
> director\test_reel3_pilot.py:78:def test_shift_pictures_moves_every_number():
> director\test_reel3_pilot.py:79:    assert bp.shift_pictures("<Picture 1> and <Picture 12>") == "<Picture 2> and 
<Picture 13>"
  director\test_reel3_pilot.py:80:
  director\test_reel3_pilot.py:81:
> director\test_reel3_pilot.py:82:def test_plate_row_is_start_frame_with_shifted_pictures(tmp_path):
  director\test_reel3_pilot.py:83:    u = _unit("006A")
  director\test_reel3_pilot.py:88:    assert text.startswith(bp.START_LINE)
> director\test_reel3_pilot.py:89:    assert "<Picture 0>" not in text
> director\test_reel3_pilot.py:90:    assert max(int(n) for n in re.findall(r"<Picture (\d+)>", text)) == 
len(row["refs"]) + 1   # start + refs
> director\test_reel3_pilot.py:91:    assert "from <Picture 2>" in text and "from <Picture 4>" in text                 
            # Brahma and Daksha moved +1
> director\test_reel3_pilot.py:92:    assert row["subjects"][0].endswith("in <Picture 1>")                             
           # subjects keep refs numbering
  director\test_reel3_pilot.py:93:
  director\test_reel3_pilot.py:94:
> director\test_reel3_pilot.py:95:def test_016c_start_end_pictures_not_shifted(tmp_path):
  director\test_reel3_pilot.py:96:    u = _unit("016C")
  director\test_reel3_pilot.py:101:    assert not text.startswith(bp.START_LINE)
> director\test_reel3_pilot.py:102:    assert max(int(n) for n in re.findall(r"<Picture (\d+)>", text)) == 
len(row["refs"]) + 2
  director\test_reel3_pilot.py:103:
  director\test_reel3_pilot.py:118:    assert {m["unit"] for m in meta} == {u["unit_id"] for u in 
json.loads(bp.MANIFEST.read_text(encoding="utf-8"))["units"]}
> director\test_reel3_pilot.py:119:    assert all(m["mode"] == ("AS" if m["unit"] in ("011", "013", "014", "015A", 
"016A") else "none") for m in meta)
  director\test_reel3_pilot.py:120:
  director\test_reel3_pilot.py:136:def _embedded_size(path):
> director\test_reel3_pilot.py:137:    """(w, h) of the picture as the builder embeds it (jpeg_b64 scales a refs/ 
picture to the render height)."""
  director\test_reel3_pilot.py:138:    import base64
  director\test_reel3_pilot.py:150:def test_start_end_frames_in_built_rows_are_render_aspect(tmp_path):
> director\test_reel3_pilot.py:151:    """Plate start frame (006A) and 016C start/end: the pack copy is within 0.1% of 
768:1344 and the embedded picture is 768x1344."""
  director\test_reel3_pilot.py:152:    rows = [bp.build_row("006A", _unit("006A"), tmp_path), bp.build_row("016C", 
_unit("016C"), tmp_path, seed=1231)]
  director\test_reel3_pilot.py:162:def test_every_full_row_frame_is_render_aspect(tmp_path):
> director\test_reel3_pilot.py:163:    """Gate for the rebuilds: every start/end picture of every reel3_full row (all 
22 units) is 768:1344, pack copy and embedded."""
  director\test_reel3_pilot.py:164:    rows, _ = bp.full_plan(tmp_path)
  director\test_reel3_pilot.py:178:    text = bp.silence_line(raw)
> director\test_reel3_pilot.py:179:    assert text.count(bp.SILENT_LINE) == 1 and "\n" not in text
> director\test_reel3_pilot.py:180:    assert text.index(bp.SILENT_LINE) < text.index(" non_diegetic_music:")
  director\test_reel3_pilot.py:181:    assert bp.silence_line(text) == text                         # idempotent
  director\test_reel3_pilot.py:193:    for r, m in zip(rows, meta):
> director\test_reel3_pilot.py:194:        has = bp.SILENT_LINE in r["prompt_override"]
  director\test_reel3_pilot.py:195:        assert has == (r["audio_mode"] == "none") == m["silent"]
  director\test_reel3_pilot.py:199:
> director\test_reel3_pilot.py:200:def test_redo_rows_carry_era_line_once_before_soundscape(tmp_path):
> director\test_reel3_pilot.py:201:    """2026-11-16 repair: every REDO row (silent and AS alike) has the era sentence 
exactly once, before overall_soundscape, one line, <= 7000 chars."""
  director\test_reel3_pilot.py:202:    rows, meta = bp.redo_plan(tmp_path)
  director\test_reel3_pilot.py:205:        text = r["prompt_override"]
> director\test_reel3_pilot.py:206:        assert text.count(bp.ERA_LINE) == 1, r["id"]
> director\test_reel3_pilot.py:207:        assert text.index(bp.ERA_LINE) < text.index(" overall_soundscape:"), r["id"]
  director\test_reel3_pilot.py:208:        assert "\n" not in text and len(text) <= bp.MAX_CHARS, r["id"]
> director\test_reel3_pilot.py:209:        assert bp.ERA_LINE in m["raw"] and m["raw"].count(bp.ERA_LINE) == 1, r["id"]
> director\test_reel3_pilot.py:210:        assert bp.era_line(text) == text                          # idempotent
  director\test_reel3_pilot.py:211:        if r["audio_mode"] == "AS":
  director\test_reel3_pilot.py:218:    ids = [r["id"] for r in rows]
> director\test_reel3_pilot.py:219:    assert ids == ["SHOT-006S", "SHOT-005S", "SHOT-002S", "SHOT-010", "SHOT-011", 
"SHOT-015A", "SHOT-012A", "SHOT-012B",
  director\test_reel3_pilot.py:220:                   "SHOT-014", "SHOT-015B", "SHOT-016A", "SHOT-016B"]
  director\test_reel3_pilot.py:225:    for r, m in zip(rows, meta):
> director\test_reel3_pilot.py:226:        assert (bp.SILENT_LINE in r["prompt_override"]) == (r["audio_mode"] == 
"none") == m["silent"]
  director\test_reel3_pilot.py:227:        if r["audio_mode"] == "AS":
  director\test_reel3_pilot.py:228:            assert "audio_guide" in r
> director\test_reel3_pilot.py:229:    # plate rows: 006B, 005, 010, 011, 015A, 012A are START-frame plates (Picture 
shift), 002 has no plate
  director\test_reel3_pilot.py:230:    starts = {r["id"]: r.get("start") for r in rows}
  director\test_reel3_pilot.py:231:    assert starts["SHOT-006S"] == "refs/LOOK_PLATE_006B__final.png"
> director\test_reel3_pilot.py:232:    assert starts["SHOT-011"] == "refs/LOOK_PLATE_011__final.png" and 
starts["SHOT-015A"] == "refs/LOOK_PLATE_015A__final.png"
  director\test_reel3_pilot.py:233:    assert "start" not in next(r for r in rows if r["id"] == "SHOT-002S")
  director\test_run_colab_batch.py:62:
> director\test_run_colab_batch.py:63:def test_start_proof_stops_at_the_deadline(monkeypatch):
  director\test_run_colab_batch.py:64:    """W-01 review (Luna): the proof loop slept past 180 s (13 sleeps of 15 s = 
195 s) before stopping."""
  director\test_run_colab_batch.py:92:
> director\test_run_colab_batch.py:93:def test_hard_deadline_fetches_then_stops(monkeypatch):
  director\test_run_colab_batch.py:94:    calls, proc = setup(monkeypatch, [True], rc="hang")
  director\test_run_colab_batch.py:259:
> director\test_run_colab_batch.py:260:def test_deadline_option_replaces_deadman_and_is_capped():
> director\test_run_colab_batch.py:261:    """Round 17: --deadline-seconds replaces the dead-man estimate; default 
unchanged; never above MAX_BATCH_SECONDS."""
  director\test_run_colab_batch.py:262:    ten = {f"SHOT-T0-A-S{i}": 141 for i in range(10)}
  director\test_run_colab_batch.py:269:
> director\test_run_colab_batch.py:270:def test_max_batch_seconds_replaces_the_cap_and_deadline_can_use_it():
> director\test_run_colab_batch.py:271:    """Round 18: --max-batch-seconds replaces MAX_BATCH_SECONDS for one run; 
21600 s deadline needs both options."""
  director\test_run_colab_batch.py:272:    ten = {f"SHOT-T0-A-S{i}": 141 for i in range(10)}
  director\test_run_colab_batch_w11.py:317:    code = r.main(["synth", "--results", str(tmp_path / "res"), "--go", 
*_margs(tmp_path),
> director\test_run_colab_batch_w11.py:318:                   "--canary-proof", str(p), "--no-qa"])
  director\test_run_colab_batch_w11.py:319:    assert code == 0 and seen == {"expected": {"SHOT-001": PF, "SHOT-002": 
PF}, "gpu": "G4"}
  director\test_run_colab_batch_w11.py:407:        elif args[0] == "ls":
> director\test_run_colab_batch_w11.py:408:            return "Picture 1 0.mp4\n"
  director\test_run_colab_batch_w11.py:409:        elif args[0] == "download":
  director\test_run_colab_batch_w11.py:416:    r.fetch_ready("n", tmp_path, got, {"SHOT-001": PF}, probe_frames=lambda 
p: PF)
> director\test_run_colab_batch_w11.py:417:    assert sent == [f"{t0.OUT}/SHOT-001/Picture 1 0.mp4"]
  director\test_run_colab_batch_w11.py:418:
  director\test_run_colab_batch_w11.py:428:        elif args[0] == "ls":
> director\test_run_colab_batch_w11.py:429:            return "Picture 1 0.mp4\n"
  director\test_run_colab_batch_w11.py:430:        elif args[0] == "download":
  director\test_run_colab_batch_w11.py:437:    assert r.fetch_ready("n", tmp_path, got, {sid: PF}, probe_frames=lambda 
p: PF) == 1 and got == {sid}
> director\test_run_colab_batch_w11.py:438:    assert sent == [f"{t0.OUT}/{sid}/Picture 1 0.mp4"]
  director\test_run_colab_batch_w11.py:439:
  director\test_run_colab_batch_w11.py:560:                probe_frames=lambda p: PF, hf_token_file=tmp_path / 
"none.txt")
> director\test_run_colab_batch_w11.py:561:    assert "BATCH DEADLINE 5 s reached" in capsys.readouterr().out
  director\test_run_colab_batch_w11.py:562:
  director\test_run_colab_batch_w11.py:593:def test_no_qa_flag_recorded_in_history(tmp_path, monkeypatch):
> director\test_run_colab_batch_w11.py:594:    code, ran = _g8(tmp_path, monkeypatch, ["--no-qa"])
  director\test_run_colab_batch_w11.py:595:    assert code == 0 and ran == [1]
  director\test_run_colab_batch_w11.py:600:def test_no_qa_flag_with_plan_is_refused(tmp_path, monkeypatch):
> director\test_run_colab_batch_w11.py:601:    code, ran = _g8(tmp_path, monkeypatch, ["--no-qa", "--qa-plan", 
"p.json", "--routes", "r.json", "--pack", "pk"])
  director\test_run_colab_batch_w11.py:602:    assert code == 1 and ran == []
  director\run_colab_batch.py:40:FRAME_SECONDS_ESTIMATE = 0.75   # dead-man estimate in seconds per frame (W-11)
> director\run_colab_batch.py:41:MAX_BATCH_SECONDS = 3 * 3600    # hard wall-clock cap of the whole run (about 2090 
frames is expected to take 1 h): then the clips so far are fetched and the session stopped
  director\run_colab_batch.py:42:
  director\run_colab_batch.py:43:
  director\run_colab_batch.py:142:
> director\run_colab_batch.py:143:def batch_limit(expected, deadline_seconds=None, max_batch_seconds=None):
  director\run_colab_batch.py:144:    """Wall-clock limit of the whole batch. Default: the dead-man estimate. 
--deadline-seconds replaces that estimate (round 17: the
> director\run_colab_batch.py:145:    estimate fired at 1974 s while shot 1 was still at step 5/6 on an A100). Capped 
by max_batch_seconds (--max-batch-seconds, default MAX_BATCH_SECONDS)."""
> director\run_colab_batch.py:146:    cap = max_batch_seconds or MAX_BATCH_SECONDS
> director\run_colab_batch.py:147:    est = deadline_seconds if deadline_seconds else 
rs.deadman_seconds(FRAME_SECONDS_ESTIMATE * max(expected.values()), len(expected))
  director\run_colab_batch.py:148:    return min(cap, est)
  director\run_colab_batch.py:149:
  director\run_colab_batch.py:150:
> director\run_colab_batch.py:151:def batch(name, gpu, run_py, results, proof_seconds=PROOF_SECONDS, poll=15, 
popen=subprocess.Popen, sleep=time.sleep, max_seconds=MAX_BATCH_SECONDS,
> director\run_colab_batch.py:152:          clip_poll=CLIP_POLL_SECONDS, clock=time.monotonic, 
hf_token_file=HF_TOKEN_FILE, expected=None, probe_frames=None, deadline_seconds=None):
  director\run_colab_batch.py:153:    if not expected:
  director\run_colab_batch.py:154:        raise ValueError("batch needs the expected frame count of every shot")
> director\run_colab_batch.py:155:    max_seconds = batch_limit(expected, deadline_seconds, max_seconds)
  director\run_colab_batch.py:156:    run_cli(["usage"])
  director\run_colab_batch.py:157:    try:
  director\run_colab_batch.py:280:
> director\run_colab_batch.py:281:def settings_failures(folder, run_py):
  director\run_colab_batch.py:282:    """The settings in run.py must be the ones render_manifest.json was written from 
(W-09 settings_sha256, per shot and per batch)."""
  director\run_colab_batch.py:283:    import build_h3_batch as bh   # lazy: its imports are heavy
  director\run_colab_batch.py:318:        fails.append("chumpy wheel missing or sha256 differs: " + str(wheel_path))
> director\run_colab_batch.py:319:    return fails + settings_failures(folder, run_py)
  director\run_colab_batch.py:320:
  director\run_colab_batch.py:321:
  director\run_colab_batch.py:434:    ap.add_argument("--deadline-seconds", type=float, default=None, help="wall-clock 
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
> director\run_colab_batch.py:490:        print(f"DEADLINE: {batch_limit({s['id']: s['frames'] for s in shots}, 
a.deadline_seconds, a.max_batch_seconds)} s used"
> director\run_colab_batch.py:491:              + (" (owner --deadline-seconds)" if a.deadline_seconds else " 
(dead-man estimate; no --deadline-seconds)"))
  director\run_colab_batch.py:492:        print("dry run printed")
  director\run_colab_batch.py:493:        return 0
  director\run_colab_batch.py:528:    try:
> director\run_colab_batch.py:529:        batch(name, a.gpu, run_py, a.results, expected=expected, 
deadline_seconds=a.deadline_seconds,
> director\run_colab_batch.py:530:              max_seconds=a.max_batch_seconds or MAX_BATCH_SECONDS)
  director\run_colab_batch.py:531:    except (RunError, OSError) as e:
  director\run_colab_batch.py:532:        stopped = e



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib,re
f=pathlib.Path('director/colab_batches/reel3_redo_run/run.py').read_text(encoding='utf8'); l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(l.split('b64decode(\"',1)[1].split('\")',1)[0]))
for sid,s in d.items():
 p=s['prompt']; terms=['palace','domes','dome','Mughal','Rajput','minaret','jharokha','European architecture','modern object','glass','machine','palatial','arch','court','council hall']
 found=[]
 for t in terms:
  for m in re.finditer(t,p,re.I):
   ctx=p[max(0,m.start()-55):min(len(p),m.end()+75)]
   if 'Era:' in p[max(0,m.start()-220):m.start()]: continue
   found.append((t,ctx))
 if found: print(sid,found[:15])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content director\\build_reel3_pilot.py -TotalCount 42; Get-Content director\\reel3_preflight.py | Select-Object -Skip 295 -First 60; Get-Content director\\build_reel3_pilot.py | Select-Object -Skip 510 -First 33" in D:\aai work\anime_studio_merge
 succeeded in 335ms:
"""Build Reel 3 pilot batches from the Reel 3 FIXED manifest (director/colab_batches/<batch>/).

Same builder path as build_h3_batch.main (run_kaggle.build with the JPEG and .jpg embedders, add_settings_sha, harden,
split_blobs, the chumpy wheel, render_manifest.json); the rows come from the manifest instead of a story:
  mode ref2va, route sing8 (Singularity v2 + Pika Turbo 8-step), 9:16, 768x1344, render_frames from units_v2,
  refs = the manifest images in manifest order (copied to reel3_pack/refs/), subjects read from the prompt's
  "<Subject k> is ... from <Picture N>" definitions, seed = the given seed.
  audio_mode none: refvideo = refvideo/<UNIT>.mp4 (video only).
  audio_mode KS:   refvideo = refvideo/<UNIT>_ks.mp4 (clip video + the unit wav muxed as AAC; the kept soundtrack).
  audio_mode AS:   refvideo video only, audio_guide = audio/<UNIT>.wav (the unit wav, kept soundtrack).
Row ids: SHOT-<unit number><take letter>, e.g. SHOT-016A, SHOT-013B (the director's SHOT-NNNA pattern).
Builds only; nothing is run or spent, no network.
  python build_reel3_pilot.py 016A [--seed 1191]
  python build_reel3_pilot.py --pilot3          (batch reel3_pilot3: the six takes in PILOT3)
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import build_h3_batch as bh  # noqa: E402
import run_kaggle  # noqa: E402

FIXED = ROOT / "gemini_return" / "fixed"
MANIFEST = FIXED / "G_colab_run_manifest_FIXED.json"
UNITS_V2 = ROOT / "blender_kit" / "units_v2"
CLIPS_V2 = ROOT / "blender_kit" / "clips_v2"
UNIT_AUDIO = ROOT / "voice_system" / "unit_audio"
PACK = ROOT / "reel3_pack"
MASTERS = Path("C:/Users/Satvik/reel3_masters")
IMAGE_DIRS = ("environments_clean", "sheets_native_clean", "yoganidra_clean", "")  # "" = the masters root
RES = "768x1344"
MAX_CHARS = 7000
FRAME = 1 / 24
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
# 2026-11-16 REDO session (owner): one take each, in this order, silent line on mode-none rows. Redo plates and Shiva sheets
# are picked up from gemini_return/fixed/look_plates and reel3_pack/refs (refreshed before the build). 016C dropped by owner
# (its tongue is held in post by freezing the last frame). Seed 1043 for 005 is the owner's value (not in the manifest seed list).
REDO_BATCH = "reel3_redo_run"
REDO = [
    ("006B", {"seed": 1062, "take": "R", "mode": "none", "row_id": "SHOT-006S"}),
    ("005", {"seed": 1043, "take": "R", "mode": "none", "row_id": "SHOT-005S"}),
    ("002", {"seed": 1012, "take": "R", "mode": "none", "row_id": "SHOT-002S"}),
    ("010", {"seed": 1111, "take": "R", "mode": "none", "row_id": "SHOT-010"}),
    ("011", {"seed": 1121, "take": "R", "mode": "AS", "row_id": "SHOT-011"}),
    ("015A", {"seed": 1171, "take": "R", "mode": "AS", "row_id": "SHOT-015A"}),
    ("012A", {"seed": 1131, "take": "R", "mode": "none", "row_id": "SHOT-012A"}),
    ("012B", {"seed": 1141, "take": "R", "mode": "none", "row_id": "SHOT-012B"}),
    ("014", {"seed": 1161, "take": "R", "mode": "AS", "row_id": "SHOT-014"}),
    ("015B", {"seed": 1181, "take": "R", "mode": "none", "row_id": "SHOT-015B"}),
    ("016A", {"seed": 1191, "take": "R", "mode": "AS", "row_id": "SHOT-016A"}),
    ("016B", {"seed": 1201, "take": "R", "mode": "none", "row_id": "SHOT-016B"}),
]


def redo_plan(pack=PACK, manifest_path=MANIFEST):
    """Rows of batch reel3_redo_run in run order, each with silent=True (mode-none rows get the silent line). Returns (rows, meta)."""
    m = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    by_id = {u["unit_id"]: u for u in m["units"]}
    pairs = [plan_unit(unit, by_id[unit], pack, silent=True, era=True, **kw) for unit, kw in REDO]
    return [r for r, _ in pairs], [mt for _, mt in pairs]


def build_redo(pack=PACK, manifest_path=MANIFEST, profile=5):
    rows, meta = redo_plan(pack, manifest_path)
    return build_batch(REDO_BATCH, rows, pack, profile), meta



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib,re
root=pathlib.Path('director/colab_batches/reel3_redo_run')
f=(root/'run.py').read_text(encoding='utf8'); l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(l.split('b64decode(\"',1)[1].split('\")',1)[0])); m=json.loads((root/'render_manifest.json').read_text(encoding='utf8'))
for sh in m['shots']:
 s=d[sh['id']]; p=s['prompt']; u=sh['id'].replace('SHOT-','').rstrip('S'); u={'SHOT-005S':'005','SHOT-002S':'002','SHOT-006S':'006B'}.get(sh['id'],u); unit=json.loads(pathlib.Path('blender_kit/units_v2/'+u+'.json').read_text(encoding='utf8')); top=max(map(int,re.findall(r'<Picture (\\d+)>',p))); n=len(s.get('image_refs',[]))+bool(s.get('image_start'))+bool(s.get('image_end')); print(sh['id'],'frames',sh['frames']==unit['render_frames']==s['video_length'],'grid',(unit['render_frames']-107)%17==0,'pics',top==n,'len',len(p)<=7000,'one_line',not any(c in p for c in '\\r\\n'),'era_once',p.count('Era: ancient Vedic-Puranic India only')==1,'silent',p.count('No speech, no voices, no singing, no murmuring or crowd chatter.'),'mode',s.get('audio_prompt_type') or 'none','seed',s['seed']==sh['seed'])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 88ms:
SHOT-006S frames True grid True pics True len True one_line True era_once True silent 1 mode none seed True
SHOT-005S frames True grid True pics True len True one_line True era_once True silent 1 mode none seed True
SHOT-002S frames True grid True pics True len True one_line True era_once True silent 1 mode none seed True
SHOT-010 frames True grid True pics True len True one_line True era_once True silent 1 mode none seed True
SHOT-011 frames True grid True pics True len True one_line True era_once True silent 0 mode AS seed True
SHOT-015A frames True grid True pics True len True one_line True era_once True silent 0 mode AS seed True
SHOT-012A frames True grid True pics True len True one_line True era_once True silent 1 mode none seed True
SHOT-012B frames True grid True pics True len True one_line True era_once True silent 1 mode none seed True
SHOT-014 frames True grid True pics True len True one_line True era_once True silent 0 mode AS seed True
SHOT-015B frames True grid True pics True len True one_line True era_once True silent 1 mode none seed True
SHOT-016A frames True grid True pics True len True one_line True era_once True silent 0 mode AS seed True
SHOT-016B frames True grid True pics True len True one_line True era_once True silent 1 mode none seed True

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem voice_system\\unit_audio\\en -File | Where-Object {"'$_.Name -match '"'"'^(011|014|015A|016A)'"\\.wav"'$'"'} | Select-Object Name,Length,LastWriteTime; Get-ChildItem reel3_pack\\audio -File | Where-Object {"'$_.Name -match '"'"'^(011|014|015A|016A)'"\\.wav"'$'"'} | Select-Object Name,Length" in D:\aai work\anime_studio_merge
 succeeded in 323ms:

Name     Length LastWriteTime      
----     ------ -------------      
011.wav  248044 15-11-2026 18:24:35
014.wav  282044 15-11-2026 18:24:35
015A.wav 214044 15-11-2026 18:24:47
016A.wav 248044 15-11-2026 18:24:35
011.wav  248044                    
014.wav  282044                    
015A.wav 214044                    
016A.wav 248044                    



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import wave,pathlib,struct,math
for u in ['011','014','015A','016A']:
 p=pathlib.Path('voice_system/unit_audio/en')/(u+'.wav')
 with wave.open(str(p),'rb') as w:
  n=w.getnframes(); sr=w.getframerate(); ch=w.getnchannels(); sw=w.getsampwidth(); raw=w.readframes(n)
  vals=struct.unpack('<'+'h'*(len(raw)//2),raw) if sw==2 else []
  bins=[]
  for a in range(0,n,sr//2):
   x=vals[a*ch:min(n,a+sr//2)*ch]; rms=round(math.sqrt(sum(v*v for v in x)/len(x))) if x else 0; bins.append(rms)
  print(u,'sr',sr,'channels',ch,'frames',n,'duration',round(n/sr,3),'rms_0.5s',bins)
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 111ms:
011 sr 24000 channels 1 frames 124000 duration 5.167 rms_0.5s [6684, 7363, 5609, 6364, 5082, 10, 0, 0, 0, 0, 0]
014 sr 24000 channels 1 frames 141000 duration 5.875 rms_0.5s [581, 5284, 4741, 2929, 5063, 2954, 3336, 2016, 2300, 152, 0, 0]
015A sr 24000 channels 1 frames 107000 duration 4.458 rms_0.5s [6329, 7385, 7956, 6894, 5705, 9013, 3786, 0, 0]
016A sr 24000 channels 1 frames 124000 duration 5.167 rms_0.5s [2043, 5462, 4217, 4698, 4120, 3715, 5270, 1303, 0, 0, 0]

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path gemini_return\\fixed\\prompts\\*.txt -Pattern 'palace|domes?|Mughal|Rajput|minarets?|jharokha|modern|glass|machines?|arch(es|itecture)?|vault|temple|council hall' -CaseSensitive:"'$false | Where-Object {$_.Path -match '"'(006B|005|002|010|011|015A|012A|012B|014|015B|016A|016B)'} | ForEach-Object {\""'$($_.Path):$($_.LineNumber): $($_.Matches[0].Value)"}' in D:\aai work\anime_studio_merge
 succeeded in 333ms:
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\002.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\005.txt:1: vault
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\006B.txt:1: arch
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\010.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\011.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\011_audio.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\012B.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\014.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\014_audio.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\014_audio_presetsound.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\015A.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\015AB.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\015AB_audio.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\015A_audio.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\015B.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\015B_audio.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\016A.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\016A_audio.txt:1: architecture
D:\aai work\anime_studio_merge\gemini_return\fixed\prompts\016B.txt:1: architecture

exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import pathlib,re
for name in ['005.txt','006B.txt','010.txt','011_audio.txt','015A_audio.txt']:
 p=pathlib.Path('gemini_return/fixed/prompts')/name; t=p.read_text(encoding='utf8')
 print(name)
 for term in ['palace','arch','vault','dome','Mughal','modern','glass','machine','council hall']:
  m=re.search(term,t,re.I)
  if m: print(' ',term,':',t[max(0,m.start()-70):m.end()+100])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content director\\run_colab_batch.py | Select-Object -Skip 278 -First 45; Select-String -Path director\\build_h3_batch.py -Pattern 'add_settings_sha' -Context 0,40" in D:\aai work\anime_studio_merge
 succeeded in 346ms:


def settings_failures(folder, run_py):
    """The settings in run.py must be the ones render_manifest.json was written from (W-09 settings_sha256, per shot and per batch)."""
    import build_h3_batch as bh   # lazy: its imports are heavy
    try:
        manifest = json.loads((Path(folder) / "render_manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return ["manifest unreadable: " + str(e)]
    try:
        fresh = json.loads(json.dumps(manifest))
        bh.add_settings_sha(fresh, run_text_inline(folder, run_py))
    except (OSError, ValueError) as e:
        return ["settings check failed: " + str(e)]
    recorded = {s.get("id"): s.get("settings_sha256") for s in manifest.get("shots", [])}
    fails = [sh["id"] + ": settings_sha256 differs from the manifest (settings changed after the manifest was written)"
             for sh in fresh.get("shots", []) if recorded.get(sh["id"]) != sh["settings_sha256"]]
    if manifest.get("settings_sha256") != fresh.get("settings_sha256"):
        fails.append("batch settings_sha256 differs from the manifest")
    return fails


def free_checks(batch_dir, results, req_path, min_free_gb, head=None, disk_usage=None, wheel=None):
    """One gate for a dry run AND --go: URLs, free disk on the results drive, upload parts <= 3 MiB, the chumpy wheel, and the runner's
    settings against the manifest. Returns the failures (empty list = pass). wheel: (path, sha256) for tests; default is the verified wheel."""
    import build_h3_batch as bh   # lazy: its imports are heavy
    folder = Path(batch_dir)
    run_py = folder / "run.py"
    try:
        req_text = Path(req_path).read_text(encoding="utf-8")
    except OSError as e:
        return ["requirements unreadable: " + str(e)]
    disk = Path(results).resolve()
    while not disk.exists() and disk != disk.parent:
        disk = disk.parent
    wheel_path, wheel_sha = wheel if wheel is not None else (bh.WHEEL, bh.WHEEL_SHA256)
    fails = rs.preflight(preflight_urls(req_text), disk, min_free_gb=min_free_gb, script_path=run_py,
                         part_paths=sorted(folder.glob("upload_*.py")), max_part_mb=MAX_PART_MB, head=head, disk_usage=disk_usage)
    if not rs.wheel_ok(wheel_path, wheel_sha):
        fails.append("chumpy wheel missing or sha256 differs: " + str(wheel_path))
    return fails + settings_failures(folder, run_py)


def canary_problems(manifest, proof):
    """--go with more than one shot needs a one-shot canary proof: a shot of this batch, the same settings_sha256, a verified clip, owner_ok."""

> director\build_h3_batch.py:284:def add_settings_sha(manifest, script, pin=WAN2GP_PIN, rows=None, pack=None):
  director\build_h3_batch.py:285:    """settings_sha256 for each manifest shot and for the batch: sha256 of 
json.dumps(settings, sort_keys=True) of the effective
  director\build_h3_batch.py:286:    Wan2GP settings (the blob in the runner). W-11 checks it before a canary.
  director\build_h3_batch.py:287:    M-24: render_version per shot = sha256 over {Wan2GP pin, profile presets, that 
shot's settings (steps, cfg, sampler, seed,
  director\build_h3_batch.py:288:    resolution, prompt and the A/B image paths)}. Any change gives a new 
render_version. The batch gets one too.
  director\build_h3_batch.py:289:    M-33: with rows and pack, the A (and, for SE rows only, B) keyframe FILE BYTES 
are hashed too; a missing file raises."""
  director\build_h3_batch.py:290:    m = SETTINGS_RE.search(script)
  director\build_h3_batch.py:291:    if not m:
  director\build_h3_batch.py:292:        raise ValueError("settings blob not found in the runner: no settings_sha256 
can be written")
  director\build_h3_batch.py:293:    settings = json.loads(base64.b64decode(m.group(1)))
  director\build_h3_batch.py:294:    profile_sha = _sha(h3_director.PRESET)
  director\build_h3_batch.py:295:    row_of = {r["id"]: r for r in rows or []}
  director\build_h3_batch.py:296:    for sh in manifest.get("shots", []):
  director\build_h3_batch.py:297:        if sh["id"] not in settings:
  director\build_h3_batch.py:298:            raise ValueError(f"{sh['id']}: no settings in the runner")
  director\build_h3_batch.py:299:        sh["settings_sha256"] = _sha(settings[sh["id"]])
  director\build_h3_batch.py:300:        sh["seed"] = settings[sh["id"]].get("seed", 42)          # M-29: the seed 
that renders (h3_director default 42)
  director\build_h3_batch.py:301:        parts = {"pin": pin, "profile": profile_sha, "settings": 
sh["settings_sha256"]}
  director\build_h3_batch.py:302:        row = row_of.get(sh["id"])
  director\build_h3_batch.py:303:        if row is not None and pack is not None:
  director\build_h3_batch.py:304:            keys = (["start"] if "start" in row else []) + (["end"] if 
row.get("image_prompt_type") == "SE" else [])
  director\build_h3_batch.py:305:            files = [row[k] for k in keys] + list(row.get("refs") or []) + 
([row["refvideo"]] if row.get("refvideo") else []) + ([row["audio_guide"]] if row.get("audio_guide") else [])   # 
Ref2VA rows: the reference sheets and the reference video are hashed too
  director\build_h3_batch.py:306:            parts["keys"] = [hashlib.sha256((Path(pack) / 
f).read_bytes()).hexdigest() for f in files]
  director\build_h3_batch.py:307:        sh["render_version"] = _sha(parts)
  director\build_h3_batch.py:308:    manifest["settings_sha256"] = _sha(settings)
  director\build_h3_batch.py:309:    manifest["render_version"] = _sha({"pin": pin, "profile": profile_sha, 
"settings": manifest["settings_sha256"],
  director\build_h3_batch.py:310:                                       "shots": [sh["render_version"] for sh in 
manifest.get("shots", [])]})
  director\build_h3_batch.py:311:
  director\build_h3_batch.py:312:
  director\build_h3_batch.py:313:WHEEL = Path("D:/aai work/vendor/chumpy_0.71/chumpy-0.71-py3-none-any.whl")        # 
supplied by the owner, verified 2026-11-09 (vendor/chumpy_0.71/VENDOR.md)
  director\build_h3_batch.py:314:WHEEL_SHA256 = "ab6c59c799e2a1011a36f4e080309383c0631354c881689affa4a89b7f9d7925"
  director\build_h3_batch.py:315:
  director\build_h3_batch.py:316:
  director\build_h3_batch.py:317:def write_wheel_upload(folder, wheel=WHEEL, sha=WHEEL_SHA256):
  director\build_h3_batch.py:318:    """upload_wheel.py: writes the vendored chumpy wheel to /content/wheels on the VM 
(the runner uploads every upload_*.py before run.py).
  director\build_h3_batch.py:319:    Refuses a wheel whose sha256 is not the verified one."""
  director\build_h3_batch.py:320:    import base64
  director\build_h3_batch.py:321:    import hashlib
  director\build_h3_batch.py:322:    data = Path(wheel).read_bytes()
  director\build_h3_batch.py:323:    if hashlib.sha256(data).hexdigest() != sha:
  director\build_h3_batch.py:324:        raise ValueError(f"{wheel} is not the verified chumpy wheel (sha256 differs)")
> director\build_h3_batch.py:358:    add_settings_sha(manifest, script, rows=rows, pack=a.pack)
  director\build_h3_batch.py:359:    folder = HERE / "colab_batches" / a.batch
  director\build_h3_batch.py:360:    folder.mkdir(parents=True, exist_ok=True)
  director\build_h3_batch.py:361:    script = split_blobs(harden(script), folder)
  director\build_h3_batch.py:362:    (folder / "run.py").write_text(script, encoding="utf-8")
  director\build_h3_batch.py:363:    write_wheel_upload(folder)
  director\build_h3_batch.py:364:    (folder / "render_manifest.json").write_text(json.dumps(manifest, indent=1, 
ensure_ascii=False), encoding="utf-8")
  director\build_h3_batch.py:365:    print("built", folder, "|", len(rows), "shots,", sum(r["render_frames"] for r in 
rows), "frames,", manifest["embed_mb_total"], "MB embedded")
  director\build_h3_batch.py:366:    return 0
  director\build_h3_batch.py:367:
  director\build_h3_batch.py:368:
  director\build_h3_batch.py:369:if __name__ == "__main__":
  director\build_h3_batch.py:370:    sys.exit(main())



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Select-String -Path director\\build_h3_batch.py -Pattern '"'^def _sha|''^def run_text_inline'"' -Context 0,12; Select-String -Path director\\run_colab_batch.py -Pattern '"'^def run_text_inline'"' -Context 0,14" in D:\aai work\anime_studio_merge
 succeeded in 328ms:

> director\build_h3_batch.py:274:def _sha(obj):
  director\build_h3_batch.py:275:    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode("utf-8")).hexdigest()
  director\build_h3_batch.py:276:
  director\build_h3_batch.py:277:
  director\build_h3_batch.py:278:SETTINGS_RE = re.compile(r'for sid, settings in 
json\.loads\(base64\.b64decode\("([A-Za-z0-9+/=]+)"\)\)')
  director\build_h3_batch.py:279:
  director\build_h3_batch.py:280:
  director\build_h3_batch.py:281:WAN2GP_PIN = run_kaggle.WAN2GP_COMMIT
  director\build_h3_batch.py:282:
  director\build_h3_batch.py:283:
  director\build_h3_batch.py:284:def add_settings_sha(manifest, script, pin=WAN2GP_PIN, rows=None, pack=None):
  director\build_h3_batch.py:285:    """settings_sha256 for each manifest shot and for the batch: sha256 of 
json.dumps(settings, sort_keys=True) of the effective
  director\build_h3_batch.py:286:    Wan2GP settings (the blob in the runner). W-11 checks it before a canary.
> director\run_colab_batch.py:265:def run_text_inline(folder, run_py):
  director\run_colab_batch.py:266:    """run.py text with the split blobs put back: build_h3_batch.split_blobs moves a 
huge base64 literal into upload_NN.py parts that write
  director\run_colab_batch.py:267:    /content/_blobK.txt, and run.py reads that file. Each open("<path>").read() 
becomes the literal "<data>", so SETTINGS_RE finds the settings."""
  director\run_colab_batch.py:268:    text = Path(run_py).read_text(encoding="utf-8")
  director\run_colab_batch.py:269:    parts = {}
  director\run_colab_batch.py:270:    for f in sorted(Path(folder).glob("upload_*.py"), key=lambda p: (len(p.name), 
p.name)):   # numeric order: upload_100 after upload_99
  director\run_colab_batch.py:271:        src = f.read_text(encoding="utf-8")
  director\run_colab_batch.py:272:        p = re.search(r'open\("([^"]+)", "[wa]"\)', src)
  director\run_colab_batch.py:273:        c = re.search(r'^c = "([A-Za-z0-9+/=]*)"', src, re.M)
  director\run_colab_batch.py:274:        if p and c:
  director\run_colab_batch.py:275:            parts[p.group(1)] = parts.get(p.group(1), "") + c.group(1)
  director\run_colab_batch.py:276:    for path, data in parts.items():
  director\run_colab_batch.py:277:        text = text.replace('open("' + path + '").read()', '"' + data + '"')
  director\run_colab_batch.py:278:    return text
  director\run_colab_batch.py:279:



exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$code = @'"'
import base64,json,pathlib,hashlib
root=pathlib.Path('director/colab_batches/reel3_redo_run'); f=(root/'run.py').read_text(encoding='utf8'); l=next(x for x in f.splitlines() if 'for sid, settings in json.loads(base64.b64decode(' in x); d=json.loads(base64.b64decode(l.split('b64decode(\"',1)[1].split('\")',1)[0])); m=json.loads((root/'render_manifest.json').read_text(encoding='utf8'))
sha=lambda x:hashlib.sha256(json.dumps(x,sort_keys=True).encode('utf8')).hexdigest()
print('row hashes',sum(sha(d[s['id']])==s['settings_sha256'] for s in m['shots']),'/',len(m['shots']))
print('batch hash',sha(d)==m['settings_sha256'])
'@; python -c "'$code' in D:\aai work\anime_studio_merge
 succeeded in 108ms:
row hashes 12 / 12
batch hash True

codex
**Not clean.** Two blockers remain.

## Blockers

1. **015A still gives conflicting shot sizes** ([015A_audio.txt:1](D:/aai%20work/anime_studio_merge/gemini_return/fixed/prompts/015A_audio.txt:1)). Its subject definition calls for a high-angle medium shot with the whole kneeling body visible, and the opening scene also says the whole body is in view. But its summary still calls the shot a “high-angle close-up.” That cue can pull the render toward Brahma’s face and crop out the kneeling body, against the plate and the revised framing. Update the summary to match.

2. **The 14,500-second deadline can stop the batch before all 12 rows finish** ([run_colab_batch.py:143](D:/aai%20work/anime_studio_merge/director/run_colab_batch.py:143)). Using the supplied timing range, the upper-end total is about 1,400 + 11×1,300 = **15,700 seconds**. The runner uses the lower of the deadline and cap, so 14,500 seconds is the effective limit; the 15,500-second cap does not extend it. The built batch does not store these runtime limits, so the eventual runner command must pass both flags. Otherwise, the runner’s default cap is 10,800 seconds ([run_colab_batch.py:434](D:/aai%20work/anime_studio_merge/director/run_colab_batch.py:434)).

## Lower-severity findings

- **Environment references differ from the H3 guide’s format.** The guide says to define environments as Subjects, while prompts refer to them directly as Pictures—for example, 015A’s environment is introduced as `<Picture 3>` ([015A_audio.txt:1](D:/aai%20work/anime_studio_merge/gemini_return/fixed/prompts/015A_audio.txt:1); [H3 guide:40](D:/aai%20work/anime_studio_merge/research/MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:40)). This is a guide deviation that could weaken environment tracking.
- I found no positive wording inviting domes, palaces, Mughal/Rajput, or modern objects. The ERA sentence itself appears exactly once in every decoded prompt, before `overall_soundscape`; every prompt is one line and under 7,000 characters. The remaining “arches, vault” wording in 005 and “obsidian colonnade” in 015A may still encourage elaborate architecture; the ERA sentence does not specifically rule those forms out.

## Checks that passed

I decoded the 12 rows from the rebuilt `run.py` settings payload and checked them against the manifest and `units_v2`. IDs, seeds, frame counts, and the 107+17k frame grid match. Picture counts and numbering match the image references, including the +1 shift for start plates. Plate rows use their corresponding unit’s start plate; the packed plates are 1536×2688 and the embedded start frames are resized to 768×1344. These are start-only rows, with no end frame configured.

The four AS rows use the EN WAVs for 011, 014, 015A, and 016A; their sample counts match the row durations. The other eight rows each contain the silent-line clause exactly once. Both multi-face Brahma speaking prompts specify that only the central face moves its lips. The 010 Kshepana, raised index fingers, water pot, bare heads, and four seasonal phases are present; 005 has its no-seam clause; the cobra descriptions in 002 and 016B specify dark, scaled cobras.

I also recomputed the runner’s settings hashes: **12/12 row hashes and the batch hash match** the manifest. The ERA-line checks in `test_reel3_pilot.py` cover the exact-once, placement, one-line, and length requirements, but I did not run the tests or the real runner dry run. The available Python lacks Pillow, and I found no pinned `requirements.txt` in the repo, so the runner’s full preflight—including its environment and upload checks—remains unverified. The deferred `--no-qa`, `--owner-waives-canary`, advisor, and plate-approval steps are not counted as blockers.
tokens used
186,593
**Not clean.** Two blockers remain.

## Blockers

1. **015A still gives conflicting shot sizes** ([015A_audio.txt:1](D:/aai%20work/anime_studio_merge/gemini_return/fixed/prompts/015A_audio.txt:1)). Its subject definition calls for a high-angle medium shot with the whole kneeling body visible, and the opening scene also says the whole body is in view. But its summary still calls the shot a “high-angle close-up.” That cue can pull the render toward Brahma’s face and crop out the kneeling body, against the plate and the revised framing. Update the summary to match.

2. **The 14,500-second deadline can stop the batch before all 12 rows finish** ([run_colab_batch.py:143](D:/aai%20work/anime_studio_merge/director/run_colab_batch.py:143)). Using the supplied timing range, the upper-end total is about 1,400 + 11×1,300 = **15,700 seconds**. The runner uses the lower of the deadline and cap, so 14,500 seconds is the effective limit; the 15,500-second cap does not extend it. The built batch does not store these runtime limits, so the eventual runner command must pass both flags. Otherwise, the runner’s default cap is 10,800 seconds ([run_colab_batch.py:434](D:/aai%20work/anime_studio_merge/director/run_colab_batch.py:434)).

## Lower-severity findings

- **Environment references differ from the H3 guide’s format.** The guide says to define environments as Subjects, while prompts refer to them directly as Pictures—for example, 015A’s environment is introduced as `<Picture 3>` ([015A_audio.txt:1](D:/aai%20work/anime_studio_merge/gemini_return/fixed/prompts/015A_audio.txt:1); [H3 guide:40](D:/aai%20work/anime_studio_merge/research/MINIMAX_H3_OFFICIAL_GUIDE_REALISTIC_3D_2026-11-13.md:40)). This is a guide deviation that could weaken environment tracking.
- I found no positive wording inviting domes, palaces, Mughal/Rajput, or modern objects. The ERA sentence itself appears exactly once in every decoded prompt, before `overall_soundscape`; every prompt is one line and under 7,000 characters. The remaining “arches, vault” wording in 005 and “obsidian colonnade” in 015A may still encourage elaborate architecture; the ERA sentence does not specifically rule those forms out.

## Checks that passed

I decoded the 12 rows from the rebuilt `run.py` settings payload and checked them against the manifest and `units_v2`. IDs, seeds, frame counts, and the 107+17k frame grid match. Picture counts and numbering match the image references, including the +1 shift for start plates. Plate rows use their corresponding unit’s start plate; the packed plates are 1536×2688 and the embedded start frames are resized to 768×1344. These are start-only rows, with no end frame configured.

The four AS rows use the EN WAVs for 011, 014, 015A, and 016A; their sample counts match the row durations. The other eight rows each contain the silent-line clause exactly once. Both multi-face Brahma speaking prompts specify that only the central face moves its lips. The 010 Kshepana, raised index fingers, water pot, bare heads, and four seasonal phases are present; 005 has its no-seam clause; the cobra descriptions in 002 and 016B specify dark, scaled cobras.

I also recomputed the runner’s settings hashes: **12/12 row hashes and the batch hash match** the manifest. The ERA-line checks in `test_reel3_pilot.py` cover the exact-once, placement, one-line, and length requirements, but I did not run the tests or the real runner dry run. The available Python lacks Pillow, and I found no pinned `requirements.txt` in the repo, so the runner’s full preflight—including its environment and upload checks—remains unverified. The deferred `--no-qa`, `--owner-waives-canary`, advisor, and plate-approval steps are not counted as blockers.
