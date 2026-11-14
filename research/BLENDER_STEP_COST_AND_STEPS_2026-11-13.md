# Blender step before H3: steps and extra cost for our system (2026-11-13). Synthesis of the 3 reports BLENDER_H3_A/B/C in this folder. Nothing bought or rendered.

## Verdict
Feasible, not yet proven for us. Third-party sources (ai-muninn guide, ComfyUI videos) show a Blender blockout video steering H3 camera/motion while identity comes from images. The OFFICIAL text says a reference video carries whole-video structure only (camera, cuts, rhythm) and NO official page accepts a 3D blockout or depth pass for the API/Diffusers (only ComfyUI Fun ControlNet Union: depth/pose/canny). Our Colab route already uses one reference video (video_guide), so no new infrastructure is needed to try it.

## Steps to add (per shot)
1. Blockout in Blender 5.2.3 (have it): grey/colour proxies (capsules, boxes, simple set), ONE camera move, 24 fps, about 864x480, frames on the 17k+5 grid (e.g. 121 or 125), 40-50 mm lens. Proxies must be big enough: faces under about 150 px blur (use medium shot blockouts).
2. Render PNG sequence (CPU is enough, minutes), encode previs.mp4 with ffmpeg (write on C:, D: is full).
3. Realistic character images (identity): front/3/4 views per character, from Flow / Nano Banana or H3-Image. Max 9 images + up to 3 reference videos (2-15 s, total 15 s), 12 files total.
4. H3 prompt: official six sections; state that the previs video gives camera and motion only and the proxy shapes must NOT appear (otherwise proxies leak).
5. One shot first, look at it, then the batch (existing rules RULE 59-60). Max 3 renders per shot.

## Extra cost vs our current flow (estimates, UNVERIFIED where marked)
| Item | Extra |
|---|---|
| Blender build per shot | author time (agents + me); time per shot unknown: measure in a pilot (guess 15-45 min the first shots, less with reusable proxies/rigs) |
| Previs render | local CPU minutes, tiny files (MB) |
| Realistic character art | new sheets per character (Flow images, same count as now but realistic style); Brahma's 4 faces and divine multi-arm forms are the hard cases |
| H3 render | speaker claims 5 s clip 3-10 min, 15 s about 13 min (ComfyUI); ai-muninn 82-90 s per 5.2 s on an RTX 5090. A 60 s reel is about 12 clips: about 0.6-2 h of GPU, about 4-13 Colab units at the A100 rate (6.73 u/h), times 2-3 for retries. Fit on our G4 is UNVERIFIED |
| Hosted API alternative | DX Builder credits per second: H3 13 (768p) / 21 (2K), reference video +13 per second; Hailuo estimate about USD 0.07-0.12 per second at 2K, about USD 4-7 per 60 s before retries; credit to USD and H3-Image prices NOT FOUND; no official API price page found |
| Disk | previs + keyframes need C: (D: has 256 KB free) |
| Licence | H3 community licence: form needed for USA/EU/UK/KR; commercial local output may need a Comfy licence: CHECK before publishing |

## Risks found
Proxy shapes leaking into the video; identity drift on animals/creatures (tiger test); faint line artefacts; input-count limits differ between sources (12 total vs 9 images + 3 clips); min duration 4 s vs 5 s; blockout adherence shown in only one run; no official depth/normal support outside ComfyUI.

## What I recommend
Run ONE pilot shot on Reel 3 (e.g. the goddess appearing on the lion): 20-30 s blockout in Blender, one Colab render, compare against the same shot without Blender. Cost: about 1-2 Colab units (A100) plus authoring time. Decide the Blender step for all shots only after that.

## Open (needs owner)
Which shot for the pilot; go for one Colab render; realistic character sheets for Brahma / Yoganidra (new Flow images); licence check.
