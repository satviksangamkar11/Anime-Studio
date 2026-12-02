# Blender tools survey for AI-driven blockout (2026-11-13)

Question: do we need a coder for the Blender blockout step, or do ready tools exist that an agent can drive?
Target: Blender 5.2.3 LTS portable, run via `blender -b -P script.py`. Output = grey proxy shapes + camera move, rendered to short video, used as MiniMax H3 reference.
Tags: VERIFIED = seen on a fetched or search-result page. UNVERIFIED = not confirmed, check before use.

## 1. Tools table

| # | Tool | URL | License | Last update | What it does | Fit for us |
|---|------|-----|---------|-------------|--------------|------------|
| A | ahujasid "BlenderMCP" (now repo `mcp-for-blender`) | https://github.com/ahujasid/blender-mcp | MIT (VERIFIED) | UNVERIFIED (page showed 272 commits, no release number; date not read) | Live-Blender MCP add-on + Python server. 9 tools: `execute_blender_code` (arbitrary Python), `look` (viewport/camera/renders), `get_scene_info`, asset search/import (Poly Haven, Sketchfab, Poly Pizza), 3D-generation APIs (Tripo, Hunyuan3D, Rodin, Meshy), telemetry flags. ~34k stars (VERIFIED). | Good for interactive driving inside a running Blender GUI. Weak fit for us: it is a socket to a live session, needs Blender 3.0+ / Python 3.10+ / uv, and its 3D-generation and asset tools call paid or external APIs (not allowed in our research/paid rules if used). Socket has no auth. Safe mode env var exists (`BLENDER_MCP_SAFE_MODE=1`, VERIFIED). |
| B | Blender Lab official MCP add-on | https://projects.blender.org/lab/blender_mcp ; doc https://www.blender.org/lab/mcp-server/ (doc returned HTTP 403 to our fetch) | GPL-3.0 per secondary sources only (UNVERIFIED; check LICENSE in repo) | Add-on v1.0.3 released 2026-09-11 per one secondary source (UNVERIFIED) | Official Blender Lab MCP server, ~15 tools per secondary source (UNVERIFIED). | Matches our Blender 5.2 target (needs 5.1+). Preferred over A if it covers scene build + render. Verify tool list before adopting. |
| C | Community MCP servers (glama/pypi listings: blendmcp, blender-mcp-server, djeada/blender-mcp-server, blender-studio-pro-mcp, mcp-blender 218 tools) | e.g. https://pypi.org/project/blendmcp/1.4.0/ , https://github.com/djeada/blender-mcp-server | mixed, mostly MIT/GPL (UNVERIFIED per project) | UNVERIFIED | Same pattern as A: add-on socket + tool list, several with 175-220 tools. | Too many, unvetted. Do not adopt one without a licence and commit check. Large tool counts cost context tokens. |
| D | Add Camera Rigs (bundled Blender add-on) | https://extensions.blender.org/add-ons/add-camera-rigs/ | GPL (bundled with Blender) | Ships with Blender 5.x (VERIFIED as bundled per docs) | Dolly, crane and 2D camera rigs with widgets; camera panel in 3D viewport. | Free, already on our machine. Use for the camera move. Not a character tool. |
| E | Rigify (bundled) | https://docs.blender.org/manual/en/dev/addons/rigify/introduction.html | GPL (VERIFIED as bundled) | Bundled with Blender | Generates rigs from a metarig. Does not attach to a mesh by itself. | Only needed if we want a posable stand-in figure. Metarig can serve as a proxy skeleton. |
| F | MPFB (MakeHuman plugin, Blender Extensions) | https://extensions.blender.org/add-ons/mpfb/ | Code GPL-3.0+; bundled assets CC0 (VERIFIED from release notes) | UNVERIFIED | Parametric human generator, produces mesh + skeleton. | Best free proxy-human candidate. Commercial use of output is stated as allowed (press report, VERIFIED secondary). Check asset terms once more before a paid release. |
| G | Human Generator (Ultimate) | https://superhivemarket.com/products/humgen3d | Paid, tiered (commercial vs personal). Metadata also shows "GPL" (conflict) | UNVERIFIED | Human generator with rigs and clothing. | Paid. Not allowed without owner OK. Do not use until licence confirmed. |
| H | Mixamo (Adobe) | not fetched | UNVERIFIED: Adobe account + Adobe terms; retargeting is free to use but terms must be read | UNVERIFIED | Auto-rig and motion library for humanoids. | Only as a motion source if the owner accepts Adobe terms. Not a blockout tool. Not checked this session. |
| I | PlayRig (Superhive) | https://superhivemarket.com/products/playrig | Shown as "GPL" on listing; price UNVERIFIED | v1.4, Blender 4.5+ (VERIFIED) | Plays and keys humanoid rigs (Mixamo, Rigify, UE, VRoid). | Not previs. Skip unless we need posing. |
| J | Marionette (Animatica) | not fetched in detail | UNVERIFIED (price changed from free) | UNVERIFIED | Blocking and posing for humanoid rigs. | Maybe for posing. Check price first. |

Verdict on what is NOT found: no free add-on that combines camera planning, blocking and a proxy mannequin in one package (VERIFIED by search gap, not exhaustive).

## 2. Build vs reuse verdicts

- Camera move: REUSE Add Camera Rigs (D) plus Blender's built-in camera keyframes. Build nothing.
- Proxy human: REUSE MPFB (F) for the figure, or a plain primitive capsule figure. Do not build a mannequin.
- Rig/pose: REUSE Rigify metarig (E) only if a pose is needed. Otherwise skip.
- Driving Blender from an agent: REUSE the official Blender Lab MCP (B) if its tools cover scene build + render, else A. Do not adopt C without checks.
- Scene spec to Blender: BUILD. No ready tool maps our shot JSON (shot list, durations, camera keys) to proxy objects. Small script is enough.
- Render to video: BUILD a 10-line wrapper around Blender's own render/ffmpeg step (we already run `blender -b -P`).

## 3. Minimum script we must still write

One file, roughly 80-150 lines, run as `blender -b -P build_blockout.py -- shot.json`:
1. Read shot JSON (times, camera keyframes, proxy list with name, primitive type, position, scale).
2. Clear default scene. Create primitives (cube/capsule/cylinder/plane) with flat grey material, no textures.
3. Create camera, keyframe location/rotation/focal length from JSON. Set scene frame range and fps.
4. Set render engine to the one we already use in Blender 5.2 (UNVERIFIED which we use; check project), resolution, output path.
5. Render image sequence, then ffmpeg to mp4 (ffmpeg use per our existing toolchain).
6. Print one line of JSON with frame count and output path (for the pipeline log).

Plus one self-check: assert the output mp4 exists and has the expected frame count. Per ponytail rule, one runnable check only.

Keep the API surface to: `bpy.ops.wm.read_factory_settings`, `bpy.data.objects`, `bpy.data.cameras`, `obj.keyframe_insert`, `scene.render`. Avoid the Action API (section 4).

## 4. Blender 5.x API changes that break older scripts (VERIFIED from docs.blender.org/developer.blender.org 5.0 notes)

- `action.fcurves`, `action.groups`, `action.id_root` removed. Use channelbags per slot: `bpy_extras.anim_utils.action_get_channelbag_for_slot(action, slot)` or `action_ensure_channelbag_for_slot(...)`. `channelbag.fcurves.ensure()` added.
- `fcurves.new()` arg `action_group` renamed to `group_name`; `find`/`new` must be called on the channelbag.
- `INSERTKEY_XYZ_TO_RGB` removed from `keyframe_insert()` flags.
- Dict-style access to `bpy.props` values removed: `scene['cycles']` no longer works. Use `property_unset` instead of `del obj[key]`.
- EEVEE: `BLENDER_EEVEE_NEXT` renamed to `BLENDER_EEVEE`; `scene.eevee.gtao_distance` moved to `view_layer.eevee.ambient_occlusion_distance`; `gtao_quality`/`use_gtao` removed.
- Driver creation via Python now makes 2 keyframes, not an F-Curve modifier (secondary source, UNVERIFIED against official text).
- Blender 5.1 and 5.2 changes NOT read (fetched change log was truncated at 100k of 255k chars). UNVERIFIED for 5.1/5.2.
- Blender 4.x scripts using Action.fcurves for keyframing will fail on first call in 5.x.

## 5. Reliability of LLM-written bpy scripts

- No peer-reviewed bpy-specific study found (VERIFIED by search gap).
- General code-LLM studies: 39-54% of API-oriented examples fail (Java study); hallucinated and misused APIs, parameter errors dominate (VERIFIED, general not Blender).
- Blender anecdotes (non-academic): models trained mostly on 2.8-4.x, so 5.x API drift causes errors; enum value errors common; same mistake recurs after a fix (UNVERIFIED community claims).
- Practical implication: keep the LLM away from the Action API and enum strings; give it a fixed template script and let it fill only the JSON. Run the script headless, and check the output file.

## 6. Risks

1. Arbitrary code execution: BlenderMCP A and similar run any Python in Blender. Socket has no auth. Do not run on the main project machine with open network ports.
2. Licence drift: Human Generator and Mixamo terms are unclear. MPFB and Rigify are GPL with CC0 assets (commercial use stated, VERIFIED secondary).
3. API drift: Blender 5.x removed Action fcurves and dict props; LLM output trained on old API breaks silently or loudly.
4. Paid/external calls: A's generate and asset tools call Tripo, Meshy, Rodin, etc. Must be disabled to stay within our no-paid-calls rule.
5. Disk space: C: nearly full (per memory). Blender portable is on D:; keep renders on D:/Drive, not C:.

## 7. Questions for the owner

1. Do you want the official Blender Lab MCP (needs Blender 5.1+, GPL, add-on v1.0.3) for interactive driving, or only a headless script? My pick: headless script (we already run `blender -b`), no MCP.
2. Is a plain grey capsule figure enough for the reference video, or do you want MPFB proxy humans (CC0 assets)?
3. Which Blender render engine do we standardise on for the blockout (EVEE or Cycles), and is ffmpeg on D: already?
4. OK to keep camera work to Blender's built-in camera plus Add Camera Rigs (bundled, no install)?
5. Should I check the official Blender Lab repo LICENSE and tool list (needs WebFetch on projects.blender.org, which we have not read) before any adoption?
6. Mixamo or Human Generator: skip both for now, yes/no?

Not verified in this survey: Blender 5.1/5.2 API changes, BlenderMCP last commit date, Blender Lab tool list and licence (only secondary sources), Human Generator licence, Mixamo terms, Marionette price.
