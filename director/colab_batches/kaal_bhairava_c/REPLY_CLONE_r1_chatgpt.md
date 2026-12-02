time: 12-01 01:50 (local)
account: sangeeta (ChatGPT account shown as "Hey, sangeeta" on chatgpt.com; the Satvik account was not the one signed in, owner rule allows either)
Thinking level: High (top of slider)
web search: on (Web search chip set on composer)
chat URL: https://chatgpt.com/c/6b0dda43-7214-83e8-b47f-279e984c5747

---

MiniMax H3 — Strict dance-cloning prompt audit

Compared your prompt against the official MiniMax H3 Ref2VA guide, Runware's dance-transfer example, fal.ai's motion-recreation examples, WaveSpeed's reference guide and WeShop's dance-cloning workflow.

Your six-section structure, reference assignments, fully_preserved markers and [reference generation] classification are correct. The published examples support your overall approach. I recommend five targeted changes, not a complete rewrite.

| Section | Current text | Replace with | Why / source URL |
|---|---|---|---|
| 1. subject_definitions | whose complete dance, hand and finger gestures and movement timing come from <escape><Video 1></escape> | whose choreography, body orientation, joint trajectories, hand and finger gestures, foot placement, weight shifts, ground contact and movement timing come exclusively from <escape><Video 1></escape>. All appearance and costume attributes come exclusively from the three reference pictures. | More explicit separation of motion and identity. Runware motion-transfer guide / Runware Docs |
| 2. subject_definitions | Picture 1, 2 and 3 appearance assignments | Retain existing assignments and append: Picture 1 controls full-body proportions and costume. Picture 2 controls facial identity and markings. Picture 3 controls three-dimensional appearance and costume consistency during turns. These references depict the same individual, not different characters. | Explicitly prevents competing reference roles. fal.ai prompting guide / fal.ai |
| 3. detailed_description — camera | The camera is static (fixed), a wide full-body vertical framing... | The camera remains completely locked, matching the viewpoint, subject scale, screen position and full-body framing of <escape><Video 1></escape>. His entire body remains visible throughout. No zoom, pan, tilt, reframing or cuts. | Preserves spatial choreography instead of merely requesting generic full-body framing. WeShop dance-cloning example / weshop ai |
| 4. detailed_description — choreography | His movement follows <escape><Video 1></escape> through the first 14.7 seconds... | From the opening frame, match the source dancer's initial pose and reproduce the complete choreography at its original speed, preserving anatomical left and right, movement direction, gesture duration, transitions and pauses. No mirroring, improvisation, omitted gestures or retiming. After 14.7 seconds, maintain the source's final balanced pose until the shot ends. | Strengthens temporal and spatial fidelity. fal.ai motion-recreation example, WaveSpeed reference guide / fal +1 |
| 5. detailed_description — hands | every gesture shows distinct fingers, a correct wrist angle and natural joint motion | Match the source dancer's visible finger configurations, palm orientations, wrist rotations and hand trajectories. Preserve the original gesture shapes and transitions without substituting alternative hand poses. Maintain consistent five-finger anatomy without duplicated or fused fingers. | Prioritizes source-specific gestures over generic anatomical interpretation. WeShop dance guide / weshop ai |

Minor format correction included in change 3: Move the opening photorealistic style sentence before [Shot 1], as specified in the official MiniMax Ref2VA guide, §5.2. GitHub

Verification limitation: Runware explicitly acknowledges that delicate hand gestures captured in wide shots can drift. These changes are source-supported prompting improvements, not guarantees of frame-exact cloning. The actual reference footage, three pictures and WanGP render were not supplied for this audit.

VERDICT: CHANGE (5 items)
