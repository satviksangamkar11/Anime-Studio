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
