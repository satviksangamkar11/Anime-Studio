# Approval plan for the Reel 3 redo session (2026-11-16)
Nothing runs until the owner says yes. All checks below are done.

## What gets rendered (ONE session, 12 shots, 1,556 frames)
Order: 015A, 011, 010, 002S, 006S, 005S, 012A, 012B, 014, 015B, 016A, 016B.
- 015A and 011 first: the three-face lip sync in close-up is still unproven. STOP RULE: if the side faces of Brahma talk, or an invented prop appears, I stop the session at once and re-plan (loss = setup + 1 shot).
- 002S = Shiva with the NEW dark scaled cobra (new sheets). 006S = new plate (Daksha sharp, crowned Brahma blurred in front). 005S = no-seam sky. 010 = Brahma in penance with NO crowns, four clear seasons. 016B = Shiva close-up with the new cobra.
- 016C is NOT re-rendered: its last frame is held about 2 s in post (tongues out), clip SHOT-016R_finale_tongue_hold.mp4.
- Kept as they are: 001, 003, 004, 006A, 007, 008A (palace left, owner order), 008B, 009, 013.

## Cost and time
About 2.7-3.2 hours on the A100, about 18-22 compute units (balance now 118.73, so about 97-101 left). Deadline flags: --deadline-seconds 16500 --max-batch-seconds 17500 (worst case 15,700 s).

## What I need from you (3 answers)
1. CROWN in 011 (Brahma kneeling, concluding the hymn right after the penance)? 010 is bare-headed; the new 011 plate has crowns. My recommendation: keep crowns in 011/013/015A (kneeling praise, after the penance), bare only in 010. If you want 011 bare too, I redo that plate first.
2. PLATES approved? 006B, 010, 011, 015A (sheet APPROVAL_PLATES_OLD_vs_NEW) and the repainted Shiva sheets (APPROVAL_SHIVA_SHEETS_OLD_vs_NEW).
3. COLAB GO, with these exact choices: GPU = try G4 first, if Colab says Service Unavailable then A100 (all my timings are A100; a G4 may be slower); flags --owner-waives-canary and --no-qa (owner-only: no one-shot canary, no automatic clip QA; I review every clip by hand, first 015A and 011); I stop and report on any error.

## Checks done
Codex Luna HIGH reviewed the batch four times (the last one says CLEAN), the Fable advisor reviewed once, 185 tests pass, preflight 12/12 rows, runner dry run OK, silent clips verified free of speech, voice files match their prompts' speech windows.

## Known and accepted
Environments are given as pictures, not subjects (worked in Reel 3). 008A palace stays. Prompts keep a few negative phrases that implement owner rules.
