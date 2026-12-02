# Reel 3 PLAN v5: minimal Blender -> MiniMax H3 (2026-11-15). Supersedes v2, v3, v4 (one clean file, no corrections).
Status: DRAFT for owner. Nothing rendered, no Colab, nothing bought. Sources: research/blender_h3/* (12 transcripts, Mickmumpitz 1080p reverse engineering, Singularity V2 notes, Kdj9 frames), Wan2GP source in D:\aai work\kaggle_h3_test\wan2gp_src, our director code, pack h3_prompts_r3_v1.json.

## 0. Aim (owner's words, kept short)
- Reel 3: 90 s, 21 units, same characters every shot (Solo-Leveling look), Hindi/English voice.
- MiniMax H3 makes the FINAL picture. Our sheets/plates give identity and look.
- Blender is ONLY a reference video (camera, layout, timing, later fight motion). Never identity, never final render, never a Flow-keyframe hybrid.
- Write the least possible Blender code. Consistency comes from fixed inputs, not from Blender.

## 1. What the 21 units actually need (read from h3_prompts_r3_v1.json)
- 18 of 21 camera lines are "slow small push-in". 3 are different: 005 tilt up, 006A truck right, 009 pedestal up. 011 and 008B are special (eye-swap, time-lapse).
- Almost every unit is 1 character (2 in 001, 006A, 006B), standing/seated, almost still. No fights in Reel 3.
- Only 5 units speak (mouth_mode PHONEME_ALIGNED: 011, 013, 014, 015A, 016A). The other 16 are closed-mouth (14 LOCKED_CLOSED + 2 OTS_LISTENER_CLOSED): they get NO audio input; the model makes their sound effects (owner rule 2026-11-06).
- So Blender is needed far less than the earlier plans assumed. Fights come later (section 8).

## 2. The ladder (main route = Blender clay camera clip; the pilot checks whether a cheaper rung is enough)
- Tier 1 = MAIN ROUTE. Blender CAMERA only: Workbench grey clay, grid floor, 1-3 static colour-coded stand-ins, camera on a keyframed path, one frozen tiny script + JSON. This is the method the sources prove (Mickmumpitz, Kdj9, Mae, Bilto) and what the owner chose.
- Tier 2 = Blender MOVING stand-ins (fights, god movements). Not needed for Reel 3. Same script, more keyframes in the JSON.
- Tier 0 = ONE CONTROL clip only (not a route yet): ffmpeg zoompan push-in of our look plate as the reference video. NOT in any source (Mickmumpitz says the look plate is a still, not the video); it may freeze the subject and copies the plate too literally; it is close to what the owner rejected (still-image tricks), so it is only a cost-saving test: if it equals Tier 1 for slow push-ins, we skip Blender for those units. Owner decides after seeing P2 vs P3.
- Evidence for the ladder: Mae test (psEtMEct_SA): previs helped push-in, orbit, pull-out; on tilt and crane words alone were as good; H3 overshoots camera 1.4x median (crane 3x, orbit 2x), truck failed. Veteran AI (iRG44lC6yeo) / Bilto (trigmv53ZuI): H3 cannot tell camera motion from subject motion: the prompt must say the camera makes the move. "If the movement exists, reference it; if not, build it."

## 3. The tiny Blender kit (only when Tier 1/2 is needed)
ONE frozen script + ONE small JSON per shot. Rules:
- Script <= about 150 lines, written by a coder agent from this spec (not by me), reviewed, frozen. Blender 5.2.3 (D:\tools\blender), headless, Workbench only. NO EEVEE, NO shader nodes, NO scene.node_tree, NO action.fcurves (those broke the old 4.x pack under 5.2.3). Keyframes via keyframe_insert only. Never touch an open scene.
- JSON per unit (generated from the pack, not hand-typed): id, render frames (107+17k), kept frames, fps 24, size 768x1344, stand-ins [{colour, shape, x, y, height}] (static, no rotation keys), camera = the pack's cam_start/cam_end, target_start/target_end, lens_mm keyed over the KEPT frames (+ lock frame where the pack has one), optional audio file. ONE generic camera, no move presets. One small marks JSON per location (7) so eyelines/scale stay the same across cuts. Full per-unit table: BLENDER_SHOT_SPEC_REEL3_2026-11-15.md.
- Camera numbers are the pack's STARTING values (written for cut-out planes); amplitude is not blindly scaled 0.7x: the pilot logs asked vs got and then scales up or down.
- Output: mp4 H.264, 24 fps, correct length, optional audio muxed (ffmpeg -nostdin). Optional second pass: outline (MatCap -> Flat, black, white outlines) when proxies leak.
- Test (one, runnable): render 1 frame; assert frame count = grid length, size 768x1344, file exists.
- Not in the kit: cutouts, mattes, mouth states, textures, lights, EEVEE. The old 114 KB 2.5D builder (build_reel3_blender_25d*.py) and the 16 weak cutouts LEAVE the critical path. (Owner earlier said "follow the Gemini pack: yes"; this replaces it. Owner must confirm. Files stay, nothing deleted.)
- Stand-in choice for Tier 1/2: plain capsules or one articulated mannequin (clean, Mickmumpitz) vs boxes (leak, Kdj9). Test only if Tier 1 is reached.

## 4. Consistency lives outside Blender (the fixed kit, same for all 21 units)
1. Identity: the frozen character sheets/crops (FINAL_SHEETS, Yoganidra FROZEN v2). Max 2-3 reference images per shot, one job each, named in the prompt.
2. Look: ONE look plate per shot = merged character + environment still (made in Flow from our sheets and env plates). The plate is a still, not a Blender frame.
3. One model + settings for all units: route sing8 = Singularity V2 pruned Ref2VA, Turbo 8 step, euler, flow_shift 12, guidance 1, 768x1344 (already proven on Leap, arm C). Fixed seed per take number.
4. One prompt template (section 6) filled per unit by a script from the pack JSON.
5. Same voice ids per speaker (Narrator, Brahma, Yoganidra) from ElevenLabs.

## 5. Runner facts (verified in our code and in Wan2GP source)
- Our director already supports ONE Ref2VA reference video, video-only, 2-15 s, settings "IV-U" + video_guide (director/h3_director.py:360; build_h3_batch.py:154-167).
- It sets audio_prompt_type "" and REFUSES a reference video that has an audio stream. So voice is not wired yet.
- Wan2GP source in kaggle_h3_test/wan2gp_src = our pinned commit bd1ff5903cbc (wan2gp_commit.txt equals PIN in test_wan2gp_pin_trace.py). Ref2VA audio modes (minimax_h3_handler.py:891-902, validation 1146-1212, pipeline.py:1080-1096):
  - A / AB / ABD = standalone audio = a VOICE REFERENCE (timbre); the spoken text comes from the prompt. Validation needs each audio >= 2 s.
  - K = the reference video's own soundtrack used as the voice reference (requires "V-U" with "-" and a video that HAS an audio stream). This is the Mickmumpitz mechanism (voice rides on the video).
  - AS = our audio is the SOUNDTRACK: the model conditions on it and keeps it (our exact line; may drop model sound effects: check against the SFX rule).
  - KS = ref-video soundtrack kept (not needed).
- Mickmumpitz (ComfyUI) says a standalone audio does nothing for speech. Wan2GP may differ. UNVERIFIED until the pilot. Only the 5 speaking units depend on it.
- Min clip 107 frames (4.46 s); director frames_for_shot accepts render_frames in LEGAL (107+17k) with edit_frames 1..render (checked in h3_director.py:129-142), so "render 107, keep the first N" is supported. Valid lengths 107/124/141/158/175/192, 24 fps, reference video 2-15 s, canvas 768x1344. One reference video per run.
- Needed code change (small, tested, coder agent, after owner OK): allow audio_prompt_type A / K / AS and a ref video with an audio stream, behind explicit per-shot fields. Today it sends "" and refuses a ref video with audio.

## 6. Prompt template (from the Mickmumpitz screen, one per shot)
"<Video 1> is [an untextured grey clay render from Blender | a slow zoom of our look plate]; it defines layout, staging and camera only. Follow its composition, subject positions and timing exactly, frame by frame; give material, colour and lighting from the description. Proxy shapes, boxes, grid, capsules must NOT appear. [Picture 1 = identity sheet; Picture 2 = look plate/environment.] [scene + subject] Timeline: [0s-Ns] <what the subject does>. The camera move comes entirely from <Video 1>; match its path, speed, height, framing; one continuous take. Audio: ... Keep geometry, layout and animation of <Video 1> unchanged. Render every frame fully. No on-screen text."
Our existing 3-part h3_prompts_r3_v1.json text is reused for the scene/subject part. Six-part structure only for Tier 2.

## 7. Frame grid vs the locked 90.00 s score (do NOT retime the score)
Unit lengths in the pack are 3.0-5.5 s; H3 minimum is 107 frames. Render the next grid length UP and TRIM in the edit:
001 124 | 002 107 | 003 141 | 004 141 | 005 141 | 006A 107 (trim 35 f) | 006B 107 | 007 107 | 008A 107 | 008B 107 | 009 107 | 010 141 | 011 124 | 012A 107 | 012B 107 | 013 141 | 014 141 | 015A 107 | 015B 107 (trim 35 f) | 016A 124 | 016B 107.
The camera move and the speech window must sit inside the kept frames (edit_frames); check per unit. Risk: audio shorter than the clip makes the model repeat the line (Mickmumpitz). Speech start moves with the seed (1.3-3.0 s). Pilot item: measure on a short SPEAKING unit, 015A (3.5 s, Brahma), after 016A.

## 8. Fights later (not Reel 3)
Same kit, Tier 2: stand-ins with keyframed motion + camera spline, colour named in the prompt, 1-3 stand-ins max. From YXDc3E_bq3E: H3 Combat V2 LoRA exists for kung-fu style; animatic not followed 1:1 (good); 15-20 min per generation, 2-10 takes per segment, 20 steps without Turbo. From 3-person tests: say in the prompt exactly how the camera passes. Optional later: SAM 3D Body motion capture (iRG44lC6yeo) if hand-keyframing is too slow.

## 9. Pilot (G3): ONE unit, 016A, one Colab G4 session (about 3 units), 4 clips
Same plate, same sheets, same prompt, same model/settings, render 124 frames (edit_frames 120), speech window 0.3-4.6 s.
VOICE LINE: Yoganidra has no ElevenLabs voice yet (owner designs it; credits not asked). For the mechanism test use an EXISTING line as a stand-in (Brahma or Narrator hi/en from Reel 2 voices_cast, trimmed to about 4 s) and label the clips "stand-in voice, mechanism only". Real Yoganidra voice is a separate gate before any final 016A.
| clip | reference video | audio mode | answers |
|---|---|---|---|
| P1 | Tier 1 Blender clay push-in (capsule or mannequin + lion proxy, grid), video only | none (prompt dialogue only) | BASELINE: does Blender give the camera, identity from sheets, no leakage? |
| P2 | same clay clip WITH the stand-in line muxed in | K (voice rides on the video) | does she speak the prompt line in that voice? (Mickmumpitz mechanism) |
| P3 | same clay clip (video only) + standalone line | A | does a standalone voice reference work in Wan2GP? |
| P4 | CONTROL: Tier 0 zoom of the look plate, video only | none | does the cheap control equal P1? frozen subject? |
Second seed of the best of P2/P3 if the session allows (speech-start scatter). Optional extra: AS (our exact audio as soundtrack, no ref video) as dialogue fallback.
Judge each clip: identity (4 arms, third eye, lion, Yoganidra sheet match), proxy/grid leakage, camera amplitude vs asked (log ratio), mouth/voice sync, whose voice and words come out, whether the model's sound effects survive (owner rule: model makes all SFX; AS may drop them), brightness/colour drift, subject motion. Save each clip to the PC the minute it ends; stop the Colab session; check usage (blot rules).
Decision after pilot: pick the Blender tier and audio mode per unit type. If P4 equals P1, the owner may drop Blender for the 18 push-in units; Blender stays for 005 / 006A / 009 only if words alone fail.

## 10. Gates and checklist (owner decides; nothing runs before G1)
[ ] G0 Owner confirms: (a) Blender = reference only, minimal kit (one script + JSON); (b) the old 2.5D builder and 16 cutouts stop; (c) pilot = 016A with 4 clips incl. one cheap Tier 0 control.
[ ] G1 Owner says GO for one Colab pilot (about 3 units).
[ ] S1 Coder agent: director patch for audio modes A / K / AS + ref video with an audio stream, per-shot fields, tests (existing suite stays green).
[ ] S2 Look plate for 016A (merged Yoganidra + E6 stage, 9:16) from the frozen sheets; owner OK. Stand-in voice line chosen and trimmed.
[ ] S2b Gate A: contact sheet of frame 1 + last kept frame of all 21 units from the generated JSONs (free, local); owner approves layout/scale/camera; look plates are then composed FROM Blender frame 1. Spec: BLENDER_SHOT_SPEC_REEL3_2026-11-15.md (also gates B, C: asserts, 011 kept = 108 -> render 124).
[ ] S3 Coder agent: ref_kit.py + 016A.json per section 3 (Blender 5.2.3 headless), 1-frame test, then a 124-frame clip; ffmpeg mux of the stand-in line for P2.
[ ] S4 Tier 0 control clip for P4 (ffmpeg zoompan of the plate).
[ ] S5 Prompt for 016A from the template; review with the current reviewers per blot (Nemotron + Xing; Opus only if owner asks).
[ ] S6 Pilot run P1-P4, one clip looked at first; save clips at once; stop session; check usage.
[ ] S7 Judge, write PILOT_RESULT.md, choose tier + audio mode per unit type.
[ ] S8 Second pilot on 015A (short, speaking, Brahma): 107-frame trim, audio repeat, speech start; and one of 005 / 006A / 009 for non-push moves.
[ ] S9 Generate 21 prompts from JSON by script; POC 5 units; then the rest (2-3 takes each).
Open (not blocking the pilot): H3 community licence text (Abiray page vs Apache-2.0 card) before publishing; Patreon free workflow not needed if our runner works; 016A wording fixes; -14 vs -16 LUFS; Brahma hi voice id.
