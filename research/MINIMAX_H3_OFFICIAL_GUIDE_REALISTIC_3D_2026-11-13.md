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
