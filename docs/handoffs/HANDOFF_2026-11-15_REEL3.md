# Reel 3 handoff, 2026-11-15 (everything done in the long session of 11-14/11-15)

Copy also at C:\Users\Satvik\reel3_masters\HANDOFF_2026-11-15_REEL3.md. Step-by-step log: D:\aai work\anime_studio\PROJECT_LOG.md. Earlier character handoff: C:\Users\Satvik\reel3_masters\HANDOFF_REEL3_CHARACTERS_2026-11-14.md.

## 0. Open decisions for the owner
1. Approve the Reel 3 script: v3 (research/REEL3_SCRIPT_V3_OWNER_PACKET_2026-11-14.md) or the v4.4/v4.4.2 trilingual lines (pack_reel3_v442). Neither is approved yet. v4.4 word maths verified (see 6). Two wording fixes pending: 015A Hindi "उन्हें मोहिए" is non-standard; 008B English "holding Ambika in heart" drops "his".
2. Method: follow the Gemini/Kimi Blender 2.5D pack (owner: yes, follow it) but run a 2-unit pilot first (016A Yoganidra, 006B), then the 5-unit POC, then the rest.
3. Re-send agents: (a) Yoganidra mouth MID/OPEN via a fresh lips-states sheet (edits drifted 3 times), (b) 16 weak cutouts.
4. Colab/H3 render go, ElevenLabs credits for Yoganidra voices: not asked yet.

## 1. Final character sheets (watermark-free)
- 3 overview images (png + jpg): C:\Users\Satvik\reel3_masters\FINAL_SHEETS\ : 1_CHARACTER_BODY_SHEETS, 2_FACE_AND_PROPS_SHEETS, 3_ENVIRONMENT_PLATES (all *_no_watermark).
- Clean sources: reel3_masters\sheets_native_clean\ (11 sheets at 1376x768 native + SHEET_SHIVA_BODY_2K__final.png 2752x1536), reel3_masters\yoganidra_clean\YOGANIDRA_MASTER_FROZEN_v2__final.png (1536x2752), Kamadeva = owner sheet KAMADEVA_FROZEN_owner_sheet_2026-11-14.jpg (2576x1438).
- Finals (Flow project R1 = https://flow.google.com/u/0/project/9d936443-27e4-4192-a040-a72aa77f086f, FULL id, /u/0/): Shiva body ('Lord Shiva character design turn...' Ganga on front view) + face ('Character design sheet edit'); Brahma body ('Character design editing instruc...'), head expressions ('Lord Brahma character expression...'), head+props ('Edit Brahma head sheet design', glowing-eye panel + swan); Daksha body 'Edit character sheet of sage' + face 'Character design model sheet layout'; Marichi body 'Character model sheet of sage' + face 'Marichi character design layout'; Sages 'Ascetic sages model sheet'. Rati (own project 'Reel3 Rati' 2efe02e8-21ee-455e-980c-ef31948f1900): turnaround + face 'Character model sheet layout'.
- Gaps: Brahma pure back/side, Yoganidra turnaround (only the master), Yoganidra face sheet.
- Flow re-labels tile ids after reload: identify tiles by title/position/look, never by id tail.

## 2. Yoganidra
- FROZEN v2 (owner OK): reel3_masters\YOGANIDRA_MASTER_FROZEN_v2_2026-11-14.jpg (from owner reference image redesigned in Flow project bfd4de99-9bad-4115-a449-4e72286b7541). Plain cosmic lion, no armour, calm; white pupilless eyes + golden vertical third eye; 4 arms; leftovers: hair touches edges, third eye pale, matte skin. v1 renamed ..._SUPERSEDED.
- Close-up face (mouth CLOSED) generated: Flow edit 6bdd8133-8708-47dd-a154-f7ee38bc6356 in project bfd4de99 (good). MID/OPEN mouth edits FAILED 3x (hair/sari/framing drift). Next: fresh lips-states sheet, not edits.
- Owner refs saved: reel3_masters\yoganidra_refs\ (owner image, armoured lion image, v1 frozen, FINAL_CANDIDATE_4).

## 3. Environments (9:16, 1536x2752, watermark-free)
- 7 masters + variants, 20 plates: reel3_masters\environments_clean\<name>__final.png (originals with sparkle in environments\). Alt spiky Mandara file is NOT in the set.
- Places: E0 garden (Indian arch), E1 Kailash (+close ledge, low hold), E2 Brahmaloka (+close seat, look-up), E3 grove (+reverse), E4 Ocean of Milk (night master, dusk, dawn, close shore), E5 Mandara flat-top (+low ledge, golden light), E6 stage (+hold, close, side).
- Flow projects: 'Reel3 Env A' dd6b2a85-5ddb-46a5-80db-c12c69261e75, Env B 93427073-28d9-4a73-aa1a-2ca8d58f4e1e. Plan: research\REEL3_ENVIRONMENT_PLAN_V2_2026-11-14.md (+ addendum: 9:16, set packs). Weak: Kailash close ledge ~ master; Brahmaloka look-up added arches.
- Watermark tool facts: director\watermark_auto.py (LaMa-first). Its own "clean" check passed images that still had residue on dark plates with two stars and on 3 native sheets: fixes done by hand (brightness mask + inpaint; exact-outline LaMa). Native sheets: sparkle centre ~89 px from right, ~95 px from bottom. Harden the checker if time.

## 4. Flow technical lessons (new)
- Outside uploads DO work: fetch a local file (CORS server) in the page and dispatch dragenter/dragover/drop with a DataTransfer on document.elementFromPoint(400,300).
- Reliable export without menus: in the project page JS fetch the tile image src (=s0, native 1376x768) and POST the blob to a local receiver (scratchpad recv.py on 127.0.0.1:8766). Agents mis-clicked 'Move to trash' twice in the tile menu (both undone; trash empty); avoid the three-dots menu.
- 2K download via menu works but needs the in-page hook + save_dl.py (patched: any title, either field order).
- Never run two agents in one Flow project; create projects yourself before parallel agents (both agents clicking New project collided).
- Browser pane: only act on tabId 'seed'; the owner's Drive upload tab must not be touched; pane may close by itself.

## 5. Git / disk / Drive
- Pushed to origin merge-v4-universal-2026-11-07: commit 5a74a91 (77 files: Ableton score tools + tests (571 pass), director/h3 changes, save_dl fix, Reel 2/3 research). Repo https://github.com/satviksangamkar11/Anime-Studio (public: no art, clips, transcripts, secrets, logs).
- After D: was freed the missing local objects were copied from C:\Users\Satvik\gittmp (can now be deleted) and origin ref fixed.
- Copied into the merge worktree, NOT committed: stories\kalika_puran_bhag1\pack_reel3_v442\ (3 files), research\ELEVENLABS_*.md.
- Drive move: Drive for desktop mounted as G: (account Satvik Sangamkar). Compared D:\local model (230,931 files, 77.4 GB) to G:\My Drive\local model: 137,927 files (62.85 GB) same path+size; hash sample 145/145 + the 4 GB file identical. Deleted 134,678 files from D (61.92 GB freed); 2,782 already absent, 467 errors (reel3_masters\drive_compare\deleted.log). Not uploaded and kept on D: ~9.9 GB (laya-audit, .claude, .venv, python, tools...). D: free ~57 GB.

## 6. v4.4.2 pack (from Gemini/Kimi) and checks
- Files: reel3_masters\pack_reel3_v442\ : score_plan_r3_v1.json, h3_prompts_r3_v1.json (sha256 + size match the pack's claims, valid JSON; 21 units, 20 seams, 7 arcs), build_reel3_blender_25d.py (owner paste, dry-run passes, unit data matches JSON; 114,421 B vs 114,220 claimed: +2 comment lines).
- Word maths (my Python tokenizer, hyphenated = 1 word): 66 final lines in v4.4 all <= 3.20 WPS, 0 count mismatches (scripts in the session scratchpad: wps.py, wps44.py). The earlier table had 6 real breaches (002 HI, 006A HI, 008B HI, 008B alt EN, 015A HI, 015A MR) now fixed in v4.4. Timing arithmetic fine (90.00 s, 2160 frames, 17n+5).
- Problems found: (1) tiny crops (53x153 px figures from 1024-wide grids), (2) alpha masks missing, (3) Yoganidra MID/OPEN mouth art does not exist, (4) script targets Blender 4.x API (EEVEE_NEXT, scene.node_tree, action.fcurves, blend_method) but ours is Blender 5.2.3 (D:\tools\blender): compat fix + 1-frame test needed, (5) asset_dir is the other AI's sandbox path.
- Real-asset rebuild (haiku medium, report PARTIAL): reel3_masters\pack_reel3_v442\assets\ (chars, faces, mouths, envs, _QC_*.png, registry_real.json) + build_reel3_blender_25d_real.py (dry-run pass). 33 OK, 2 MISSING (Yoganidra mouth MID/OPEN), 16 NEEDS_REVIEW: weak = Yoganidra cutout (dark hair/lion merge with bg), Brahma mouths (crop lands on beard), face panels need mattes. Agent log: assets\_agent_log.txt.

## 7. Voices (Hindi + English now; Marathi dropped for the research)
- Speakers: Narrator (nearly all shots), Brahma (shots 6, 11, 13, 15), Yoganidra (14, 16; NEW voice needed). Others silent. Existing ids (pack_reel2_v24/voices_cast_reel2.json): Narrator en XTdzBt8oIEvodkwhxeA0, hi kZKm3BYbXfahOLAxYZG0, mr 4mCfn38CsM9hGLvDrPxv; Brahma en qNkzaJoHLLdpvgh5tISm, hi cPoqAvGWCPfCfyPMwe4z (note: memory has another hi id NWJeAzKaFXnGAdseGUGV from owner 11-13: confirm), mr WkJcHHkxVUZl4ua7fWlW.
- Saved docs: reel3_masters\ELEVENLABS_VOICE_PROMPTING_GUIDE_2026-11-15.md (full guide + 13 examples), ELEVENLABS_VOICE_DESIGN_PAGE_NOTES_2026-11-15.md (page notes; fetch tool returned a condensed rewrite). Voice Design: 3 candidates per preview, v4/v3 compatible, PVC preferred if one fits.
- Owner request 11-15: deep research of the Naruto / Naruto Shippuden Hindi dub (+English) casts and tonality; deliverable = report + 3 Voice Design prompts per voice per language (Yoganidra, Brahma, Narrator; Hindi + English), style only, no cloning of a named actor. Agents R1-R5 (haiku medium, web research) write to reel3_masters\voice_research\R1_NARUTO_DUB_CASTS.md, R2_YOUNG_HERO_TONALITY.md, R3_ELDER_DIVINE_NARRATOR_TONALITY.md, R4_HINDI_DUB_FORMAT_AND_DIRECTION.md, R5_ELEVENLABS_HINDI_ENGLISH_DEEP.md. Main then writes the final report and the 18 prompts.

## 8. Next steps (in order)
1. Collect R1-R5, write the voice report + 18 prompts; owner picks; design Yoganidra voices.
2. Fresh Yoganidra lips-states sheet (closed/mid/open) in Flow; extract native images via in-page fetch.
3. Fix the 16 weak cutouts (mattes, Brahma mouths, Yoganidra cutout).
4. Blender 5.2.3 compat patch + 1-frame render test of unit 016A; then the 2-unit pilot; then the 5-unit POC.
5. Owner decisions in section 0; commit the pack files and research docs to the repo when ready.
6. Optional: delete C:\Users\Satvik\gittmp; remove stale tab-3 in the pane only if the owner OKs.

## 9. CORRECTION (owner, 2026-11-15, said more than once): what Blender is for
Blender = the REFERENCE VIDEO generator for MiniMax H3 (camera path, motion, composition, timing; the pack's Picture 1 / Picture 2 / Video 1 CamGuide). MiniMax makes the FINAL image quality, with our character sheets and plates as reference images. Flow start/end keyframes morphed, which is why Blender is used. Fights later use the same: Blender previs -> H3. So: cutout resolution only has to be good enough for H3 to read the silhouette/pose (faces >= ~150 px, per research/BLENDER_STEP_COST_AND_STEPS_2026-11-13.md); no upscaling/depth/segmentation model downloads needed (question withdrawn). The prompt must say the previs video gives camera and motion only and proxy shapes must not appear. Pilot = 016A: Blender 5.2.3 compat patch -> render previs + Picture 1 -> one H3 render on Colab (needs owner go) -> compare.

## 10. Update 2026-11-15 (late): Blender -> H3 research and plan v4 (everything since the voice report)
READ FIRST in research/blender_h3/: PLAN_v4_COMBINED_2026-11-15.md (with CORRECTIONS), REVERSE_ENGINEER_MICKMUMPITZ_1080_2026-11-15.md, SINGULARITY_V2_RESEARCH_2026-11-15.md, KDJ9_ANALYSIS_FOR_REEL3_2026-11-15.md, BLENDER_H3_LINKS_FULL_REPORT_2026-11-15.md. Also voice_research/VOICE_REPORT_AND_PROMPTS_2026-11-15.md.
Route (owner, final): Blender renders a clay REFERENCE VIDEO; MiniMax H3 ref-to-video makes the final. No Flow start/end keyframes (they morph; also cannot be combined with ref video in one request).
Key facts: (1) voice only works as the audio track of the reference video (ref_video_audio_0), NOT as standalone audio - so dialogue shots need a clay clip with the ElevenLabs line muxed in, about the same length, 2 seeds; no mouth-state art needed. (2) Stand-ins = plain mannequins (clean) vs boxes (Kdj9; leak as frames) - test both. (3) 24 fps; lengths 90/107/124/141/158/175/192 (016A 120 f invalid -> 124); canvas 768x1344 for 9:16; ONE reference video per run. (4) Look plate = a style still, not a Blender frame. (5) Settings: Turbo LoRA v4 8 steps (20 without), seed fixed, res_multistep/simple, sigma shift 12/5, EasyCache 0.20/0.15/0.95; model = H3 ref2va pruned int8 convrot (21 GB) or Singularity V2 pruned (Abiray, 21.0 GB / w4a8 12.5 GB). (6) Prompt template verbatim in the reverse-engineering file (6-part structure also in RunDiffusion guide). (7) Owner: max 10 people only in the summary shot; usual 1-3.
Shot types: T1 dialogue/close-up, T2 camera-move, T3 action, T4 summary (see plan v4).
Owner's workflow file (Drive singularity patreon.json) = image/text-to-video graph, no video input. Mickmumpitz FREE workflow (has the ref-video input) is on Patreon: https://www.patreon.com/Mickmumpitz/posts/166463119 (owner login; not in hand).
Gates: G0 owner approves 016A; G1 where to run (Colab ComfyUI / hosted H3 service / check our current runner first); G2 Blender kit v4 + one moving-stand-in test shot; G3 pilot A/B/C/D 2-3 takes; G4 winner -> rewrite 21 prompts, 016A + 006B pilot, 5-unit POC, rest. NO Colab or paid service before owner go.
YouTube access: transcript API works when not IP-blocked; yt-dlp 1080p download worked (output videos_1080/); built-in browser hit Google captcha earlier; bypass attempts (alt player clients) are not allowed. 12 transcripts in transcripts_v2 (3 are JA/FA untranslated; 5 EN not read in full: trigmv53ZuI, psEtMEct_SA, OUuYKiX1mLQ, YXDc3E_bq3E, d_wEd-fZcdg_new).
Open: owner approval of 016A; run location; Patreon workflow; H3 community licence (Abiray page says minimax-h3-community, Singularity card says Apache-2.0) unread; -14 vs -16 LUFS; rewrite 21 prompts; 016A wording fixes; Brahma hi voice id (cPoq... vs NWJe...); Yoganidra voice generation by owner; pack files + research docs not committed.

## 11. Update 2026-11-15 (latest): PLAN v5 supersedes v4
Read research/blender_h3/PLAN_v5_MINIMAL_BLENDER_2026-11-15.md (minimal Blender kit, tier ladder, Wan2GP audio modes A/K/AS verified in source, 016A pilot P1-P4 with stand-in voice, grid table for 21 units, gates G0/G1). Only 5 units speak (011,013,014,015A,016A). Nothing run; owner must confirm G0 then G1.

(2026-11-15 latest) Per-unit Blender content: research/blender_h3/BLENDER_SHOT_SPEC_REEL3_2026-11-15.md (camera = pack numbers as starting values, framing computed, wide units 002/005/008A/009/012A and 016A face-size risk, 011 renders 124).

(2026-11-15 latest, after Fable review) FROZEN plan: research/blender_h3/NEXT_STEPS_REEL3_COMPLETION_PLAN_v1_FROZEN_2026-11-15.md (pilot before plates, 4 clips 016A/014/014/015A, KS restored, 4 music cues, hook drafts). Supersedes plan v5 section 9.

## 12. FULL UPDATE 2026-11-15 (afternoon/evening): voices, script, Blender kit, Fable decisions (read this first)
### Decisions (owner)
- E3 = Reel 3 "The Promise of Yoganidra". Finals EN + HI (Marathi PARKED). Original hook kept (Fable's hook rejected). Loudness settled (Reel 2 pipeline). Advisor = Fable always, but ASK before Fable / Opus / ElevenLabs / Colab runs.
- Blender = minimal reference video only (kit built; nothing about identity in Blender). ElevenLabs = voice master for EN and HI (not H3). Voices: Narrator = Reel 2 voices; Brahma + Yoganidra = new Voice Design voices.
- Voice rendering FROZEN BY EAR: eleven_multilingual_v2, speed 1.0, stability 0.5, similarity 0.75, style 0, boost on; speed 1.15 only where a line overruns (Brahma EN 011, 013B; HI 013B). v3 speed unreliable, v4 ignores speed (and is slower), remix did not speed, dubbing rejected.
### Voices (saved in the ElevenLabs account, Starter plan, 4 of 10 slots)
- Brahma EN Reel3_Brahma_EN TJsu61TYSbb2hrtPp7TL (pick en_A_g33_3); Brahma HI EJMih4h81enXY1ILzKCL (hi_A_g33_1); Yoganidra EN VeV8IoxbADc8xj3peM80 (en_P_g35_1); Yoganidra HI qLAlclTMbzo2SuZRQNBZ (hi_Q_g35_3). Narrator en XTdzBt8oIEvodkwhxeA0, hi kZKm3BYbXfahOLAxYZG0 (Reel 2; model eleven_v4 + language_code).
- Registry: anime_studio_merge/voice_system/voices/voice_registry.json. Prompts/previews: voice_research/ (VOICE_ELEVENLABS_GENERATION_LIST, VOICE_FINAL_PICKS, voice_prompts*.json, R7-R10 research, checklist).
### Script
- Final lines v5 (full meaning, grammar fixed, owner cross-check pending): voice_system/reels/reel3/lines_v5_1_windows_from_pack.csv (windows fixed from pack: 008A 2.8, 013B 2.8 so 013 = 4.8). Maths: voice_system/reports/reel3_v5_meaning_kept_word_maths.*. Hindi grammar notes: 015A कीजिए, 015B ताकि वे विवाह करें, 016A दक्ष-पुत्री बनूँगी; शिव को मोहित कर वरूँगी. v4 (cut) is withdrawn: do not cut meaning to fit.
### Tools (voice_system/)
- wordmath.py (budgets), calibrate.py (measure pace), save_voices.py, tts_lines.py (--model --takes --speeds), remix_voice.py, design_hook.py (voice_research/), run_reel3_voice.py + build_voice_track.py (being built by agent a4f167: narrator + gods, 2 takes, 015A+015B one take, 90 s track per language at pack offsets). Measured rule: judge by SECONDS, not words.
### Fable plan (order)
v5 approval -> ONE paid run (about 4,500 chars) + 90 s voice track per language, approved by ear -> staging sheets approved + runner patch + unit files from locked frames -> Colab pilot (016A, 014 K/S mode, 015A; add a second Yoganidra sample for H3 voice consistency) -> POC 5 (011, 005, 006A, 012A, 001) + character board -> rest -> assembly, 4 music cues (0-25.5, 25.5-55.1, silence, 56-86.5, 86.5-90), captions. Biggest risk: identity across clips (Brahma in 10 units).
### Blender
- blender_kit/: gen_units.py, ref_kit.py, contact_sheet.py, 21 unit JSON, 5 variants (012A L35, 013 L50, 016A L50/L70, 016B L100), clips 016A/014/015A. Pack camera numbers are starting values. Spec: research/blender_h3/BLENDER_SHOT_SPEC_REEL3_2026-11-15.md.
### Open for owner
v5 edits; staging approval (+ tighter lenses 012A/013/016B); v4.4.2 pack approval; music reference sheet path; H3 English consistency clips in pilot; narrator speed; human-delivery tests (trim silence, 015A+B one take, v2 break tag test dropped by Fable).
### Rules
Haiku medium agents, the same voice agent only; TL;DR bullet replies; log every step in PROJECT_LOG.md; never expose keys; ask before paid runs.

## 12b. Update 2026-11-15 18:31 (after compaction)
- Done: 21 clips (clips_v2) viewed at full strip size, no leakage/black frames; unit_audio EN/HI built, 18 tests pass; fixed prompts + G_colab_run_manifest_FIXED.json.
- Advisor (Fable) says render NOT ready. Free gates: 008B headroom re-render; 006B sliver vs prompt; camera motion vs prompt sentence; preflight script (CR/LF, image count vs Picture N, frames/grid, settings = last good Reel 2 run); muxed S/K audio copies (silent originals for none), K/S letters vs wan2gp_src; separate pilot manifest 016A none, 014 S, 014 K, 015A.
- Owner open: approve contact_sheet_v2, go for step 3, lip-language decision. No paid run started.

## 12c. Colab run started 2026-11-15 ~20:50
- Batch director/colab_batches/reel3_all_in: 12 renders (rows in reel3_pack/results_all_in/ROW_MAP.md), A100, session name reel3-all-in, results reel3_pack/results_all_in_run. Estimates: ~1.7 h typical, ~20 units (cap 6 h, <=72 units); balance 162.13 before.
- Gates passed: advisor x3, Luna x3 (round 3 NO-GO on the 6 h cap rejected, reasons in PROJECT_LOG 20:50), preflight 12/12, my decode of all rows, audio docs read, Reel 2 sheet-clause evidence.
- If lost: colab sessions / colab usage; fetch clips by hand; ALWAYS colab stop -s reel3-all-in.
- After run: PILOT_RESULT.md, fix prompts for 003 004 005 006B 007 011 (sheet clause), choose sing8 vs pika6, KS vs AS, soundscape wording, crops vs sheets.

## 12d. Pilot run finished 2026-11-15 23:34
- 12 renders ok in one A100 session, cost 16.65 units (balance 145.48), session stopped by hand. Summary: research/blender_h3/PILOT_RESULT_2026-11-15.md; clips reel3_pack/results_all_in_run/clips.
- Key facts: sing8 + ref video works; AS = audio mode; Brahma 5-face issue open; look choice sing8 vs pika6 open; runner flaky URL check + upload retry fixes pending; 6 prompts lack sheet clause.

## 12e. State 2026-11-16 00:50 (read this first after a compaction)
- DONE: pilot run (12 renders, one A100 session, 16.65 units, balance 145.48): FINAL METHOD = Singularity V2 pruned int8 + Pika Turbo 8-step LoRA, euler/8/shift 12/cfg 1, one Blender reference video "IV-U", 2-3 reference pictures with the sheet clause, speaking units audio mode AS (audio_guide kept soundtrack, English voice file), soundscape "Soft natural ambience only." (wording tested: irrelevant). Details: research/blender_h3/PILOT_RESULT_2026-11-15.md, reel3_pilot_clips/METHODOLOGY_AND_STEPS.md, results reel3_pack/results_all_in_run.
- Clips usable: 016A (clip 4 speaking / 2 no speech), 014 (6), 001 (10; look sing8 painted vs pika6 flatter = owner choice), 013 (9, reseed needed). 006A: Brahma 5 faces -> FROZEN Flow start frame (flow/reel3_lookplates/FROZEN) to test in a render.
- Flow: look-plate method = Haiku LOW agent, own tab, brief flow/reel3_lookplates/BRIEF_*.md, project R1 /u/0/; 2K download via editor menu, capture the blob in page (hook URL.createObjectURL), decode, LaMa watermark removal (auto finder fails on jpg: locate the sparkle manually, bottom-right).
- PLAN CHANGE: 013 stays ONE scene. New unit 016C = Yoganidra finale between 016A and 016B: silent, 141 frames not trimmed, she expands (scale 1 -> 3) then the lion roars (end frame), start frame = her vow pose, end frame = an EDIT of the start; wind transition moves to the end of 016C; reel +5.875 s. Spec research/blender_h3/SPLIT_013_SPEC_2026-11-16.md. Blender: blender_kit/units_v2/016C.json, clips_v2/016C.mp4 (round 25 in progress: growth must read), shape GODDESS_LION_GRAND, animated scale in ref_kit.py.
- RULES (owner): no unnatural cuts (trim only where the action is finished; memory feedback_no_unnatural_cuts); ask before Colab/ElevenLabs/Fable/Opus; English picture for both finals; Flow agents Haiku LOW.
- PENDING: Flow 016C start frame (agent running) then end frame; 6 prompts without sheet clause (003 004 005 006B 007 011); runner fixes (URL-check retry, upload-part retry, stop session at exit); animatic + whole-reel contact sheet v3 for owner approval; render test (006A with plate; 016C with start+end) = ask owner first; fix per-unit endings per the no-cut rule; Brahma units may need plates (003 004 005 006A 006B 009 010 011 013 015A).

## 12f. Update 2026-11-16 02:10 (016C finale details)
- Owner's grand Yoganidra image = a tile generated in project R1 (id 04cf96b4-7e43-411a-9e73-22f38de06352; open with https://flow.google.com/u/0/project/9d936443-27e4-4192-a040-a72aa77f086f/edit/<id>); a Remix duplicate also exists (shared link > Remix > project picker). Original saved at flow/reel3_lookplates/OWNER_END_FRAME_016C_reference.png (768x1376 preview).
- 016C end frame = that image edited (lion mouth CLOSED, more COLOSSAL); start frame = a second edit (no crown/mandala/flames, simple jewellery, mouth closed, same pose). The roar is a PROMPT action (about 4.0-5.4 s) and returns to the calm state. Crown/jewellery/flames = cosmic-form exception only. Inspiration: research/blender_h3/REEL3_COSMIC_FORM_INSPIRATION_2026-11-16.md (Vishvarupa art: extension past the borders, miniature landscapes in the garment, worlds inside the body, tiny devotee lower-left, sun+moon, cosmic ocean).
- Flow agent (Haiku low) brief: flow/reel3_lookplates/BRIEF_016C_END_AND_START_EDITS.md. Agent reviews at low zoom have been WRONG (006A and 016C start): always view the tiles myself at natural resolution (canvas overlay trick) before accepting.
- Frames in the H3 prompt: start image = <Picture 1>, end image = <Picture 2>, references after; add the alignment sentence; 016C kept = render = 141 (end anchored at the exact end).

## 12g (2026-11-16) 016C END frame FROZEN = owner's Flow image 4a460a9d (1K 768x1376, sha 9d3aaf9ba26178825668833c3f933641c2c8dd234191e54f3ca73d462e3e9e2b), file FROZEN/FRAME_016C_END_OWNER_v2__FROZEN_2026-11-16.png. Start frame = FRAME_016C_START__FROZEN. Next: 016C prompt (end=<Picture 2>, roar 4.0-5.4 s then mouth closed), 006A start-frame prompt, test batch + preflight, then ask A100 go.

## 12h (2026-11-16) plan to the A100 run
- Audit: research/blender_h3/START_FRAME_AUDIT_2026-11-16.md. 016C = start+end (frozen). One start plate only for 003 004 005 006B 007 009 010 011 012A 013 015A (006A done). No plate: 001 002 008A 008B 012B 014 015B 016A 016B. Only 016A->016C chains.
- 016C prompt + batch (reel3_016C_test, seeds 1231/1232, SE start+end, untested in Wan2GP). Open owner call: add cold-wind bridge at end of 016C?
- Flow plate agents (4x Haiku LOW) running; then my full-size review, 2K, LaMa, save LOOK_PLATE_<id>__final.png.
- Then: fix manifest/prompts (list in audit PROBLEMS), preflight, ONE A100 session (006A test, 013, 016C first); ask owner for go.

## 12i (2026-11-16 05:10) state before the A100 run
- READY: 12 look plates (gemini_return/fixed/look_plates, from flow/reel3_lookplates/plates_final, raw 2K in plates_2k_raw, picks in PLATE_PICKS_2026-11-16.md); manifest 22 units, 013A/013B do_not_render; preflight 22/22 + 12 shots PASS; Codex luna medium review done (real findings fixed).
- Decisions today: plates = edits of frozen plate (vertical 9:16); humble Brahma kneeling TWO arms palms joined in 011 013 015A only; 010 seated lotus + Kshepana lower hands (PLATE_010_v4); 015B silent listener (audio none, voice in post via 015AB_full); 016C no wind bridge; 2K + LaMa for plates; units_v2 + clips_v2 FROZEN (kneeling stand-ins KNEEL/KNEEL_BOW, lens 012A 35 / 013 50 / 016B 100 live only there).
- Open: Brahma 4-arm sheets still in Picture refs of 011/013/015A (test in render; fallback = kneeling ref tile 'Brahma kneeling with joined hands' in Flow, needs 2K + LaMa); 006A plate test; first A100 order 013, 006A, 016C, then rest; ask owner for go; always colab stop.
- Flow lessons: agents cannot create tabs (main creates, gives tabId); picker needs 2 s waits; never batch menu clicks without a guard (trash click happened once, undone).
