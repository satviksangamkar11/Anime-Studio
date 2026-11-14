# Blender local assets: reuse for H3 previs blockout (2026-11-13)

Read-only inventory. No render, no API call. GranthStudio read only. NOTE: this file is in the scratchpad because D: has 0 bytes free (see section 9).

## 1. Blender install (D:\tools\blender)
- blender.exe exists; `--version` runs: **Blender 5.2.3 LTS** (build 2026-10-22). GUI not opened.
- Bundled Python: python313.dll, so **Python 3.13**.
- addons_core: rigify, io_scene_fbx, io_scene_gltf2, io_anim_bvh, io_curve_svg, io_mesh_uv_layout, node_wrangler, pose_library, cycles. No third-party add-ons. Rigify not needed for grey proxies.

## 2. GranthStudio Blender code (D:\aai work\granthstudio)
- scripts\blender\p1_scene.py (86 lines): painted still on unlit emission plane, keyframed camera push-in, frame-addressed, 24 fps.
- scripts\blender\p1_run.py (136 lines): same-frame-twice repeatability check, ffmpeg encode, receipt.json.
- scripts\image_trials\v5_blender.py (120 lines): guarded runner. check() = AST allowlist (bpy/math/mathutils/random only). build() = headless `blender -b --factory-startup --disable-autoexec`, injects ASSET() and SHOT. render() = 48-frame EEVEE chunks joined by ffmpeg. Hard-coded BLENDER path, FPS 24, FRAMES 144, RES 1280x720.
- v5_shots.py / v5_shots2.py: drivers that call Kimi (paid). Not needed for render.
- Tests: tests\test_v5_guards.py (ledger, guard, schema), tests\test_flat_presets.py (camera bounds, runs motion.py).
- assets\v5_presets: 17 JSON presets (01-11 Blender v2 layered; 12-17 flat camera for motion.py), README.md, index.json. Camera format: camera.start/end {zoom, cx, cy}, ease, bounds.

## 3. Frozen Builder v2 (outside repo)
- D:\kaggle_upload\v5_phase1_v2\builder.py, 634 lines, Kimi-authored 2026-10-25.
- APPROVED.json: sha256 eb996528...927ff, owner "Yes", scope "this hash only", Codex "SAFE TO EXECUTE". Re-hash with LF endings: MATCH. Raw CRLF bytes differ, so compare LF-normalised only.
- D-017 (docs/DECISIONS.md): Builder v2 FROZEN. Change needs a demonstrated missing capability, owner yes, new Codex review.
- Builds: 2.5D image planes (unlit emission), layered drawings with breathing/sway, procedural backdrop, dust motes, vignette, camera rig (lens 360 mm, BASE_DISTANCE 20, keyframed dolly per segment, ease), pan_bridge whip, compositor riso finish.
- Inputs: SHOT dict (frames, segments with camera start/end, transitions, atmosphere, backdrop) + ASSET(name) images. Output: flat colour, no grey proxies.
- Earlier Codex note (research_notes\codex_builder.md) flagged BLENDER_EEVEE_NEXT (obsolete in 5.2) and float frames in range(). Approved file uses BLENDER_EEVEE. Float issue not confirmed fixed.
- No evidence of a run on Blender 5.2.3 today. Runtime status unverified (this check did not render).

## 4. anime_studio / anime_studio_merge
- No bpy scripts. grep hits: Colab upload run.py files (base64 payloads, false positive), Blender H3 research docs (BLENDER_H3_A/B/C_*.md, BLENDER_STEP_COST_AND_STEPS_2026-11-13.md), tools\auto_log.py (regex only).
- H3 research plan: 864x480, 24 fps, 121 or 125 frames, one camera move, 40-50 mm lens, grey/colour proxies, proxies must not leak into final video. UNVERIFIED on our hardware.

## 5. Character reference pictures (names and counts)
- Brahma: 6 frames (BRAHMA_01..06) + CONTACT_BRAHMA (anime_studio_merge\stories\kalika_puran_bhag1\reel2_ref_frames\brahma); CHAR-BRAHMA.png, CHAR-BRAHMA-REF-v2_2K.png (+ clean 2K); 6 REF-BRAHMA-f01..f06 in flow_outputs\...\reel2\flow_uploads; 2 sheets (A, B).
- Kamadeva: 6 frames (KAMADEVA_01..06) + CONTACT; CHAR-KAMADEVA.png, CHAR-KAMADEVA-REF-v2_2K.png (+ clean 2K); 6 REF-KAMADEVA-f01..f06; 2 sheets.
- Rati: CHAR-RATI.png, CHAR-RATI-LOOK crop (pack refs); 2 sheets + neighbours + review files; 2 crops in D:\aai work\scratch_rati.
- Daksha: 2 sheets (CHAR-DAKSHA__v01_A, _B). No 2K clean, no standalone PNG.
- Shiva: CHAR-SHIVA.png, CHAR-SHIVA-HERO_2K.png (+ clean 2K), sheets A/B/B_edit1; reel1 keyframe and shiva_search.png in reel2_ref_candidates.
- These are 2D flat-colour identity art. Useful for H3 identity, not for geometry.

## 6. Verdict
- REUSE: harness pattern from v5_blender.py (headless build, chunked EEVEE render, ffmpeg join); p1_run.py (repeat check, receipt); camera dolly logic (builder.py lines 214-298); preset camera JSON format.
- DO NOT adapt builder v2: frozen (D-017), tied to image planes, riso and compositor. Grey proxies would strip most of it, and any edit changes the sha and needs owner yes plus Codex review.
- RECOMMEND: a NEW small previs_blockout.py in the p1_scene.py style. Primitive meshes (cube, capsule/cylinder, floor plane) with grey diffuse or emission, one keyframed camera from a preset-style camera block, SHOT-like input (frames, fps, resolution, camera start/end). Copy render and ffmpeg steps from v5_blender.py / p1_run.py. Use new paths; no AI calls.

## 7. Effort (one person, rough)
- New previs script + one test render at 864x480: 3-4 agent-hours (about 1 h waiting on renders).
- Harness reuse on top: about 1 agent-hour.
- Adapting builder v2 to proxies: 6-10 agent-hours + owner yes + Codex review. Not recommended.

## 8. Files to read before building
1. D:\aai work\granthstudio\scripts\blender\p1_scene.py
2. D:\aai work\granthstudio\scripts\blender\p1_run.py
3. D:\aai work\granthstudio\scripts\image_trials\v5_blender.py
4. D:\kaggle_upload\v5_phase1_v2\builder.py lines 1-30 and 214-298
5. D:\aai work\granthstudio\assets\v5_presets\README.md and 12_flat_push_in.json
6. D:\aai work\anime_studio_merge\research\BLENDER_H3_C_BLOCKOUT_AND_THIRD_PARTY_2026-11-13.md and BLENDER_STEP_COST_AND_STEPS_2026-11-13.md
7. D:\aai work\granthstudio\docs\DECISIONS.md (D-014, D-015, D-017)

## 9. Problems
- D: drive is FULL (df: 0 Avail of 182G). The required output file could not be written there (ENOSPC). The PROJECT_LOG.md append also failed (ENOSPC). Nothing was deleted or freed.
- Builder v2 runtime on Blender 5.2.3 is unverified.
- Runner hard-codes D:/ paths; copy, do not edit the frozen file.
- No grey-proxy asset or previs script exists in our folders.
