Time: 2026-12-01 (round 2 answer captured by haiku-gpt-clone-r2)
Account: not shown in the page (round-1 chat reused)
Thinking level: High (web search on)
Chat URL: https://chatgpt.com/c/6b0dda43-7214-83e8-b47f-279e984c5747

---

Round 2 — MiniMax H3 v5 final verification

All five findings from Round 1 are fixed. I cross-checked v5 against the official MiniMax full-reference guide, camera vocabulary and published dance-transfer examples.

Section | Verification | Status
subject_definitions | Motion and appearance sources are explicitly separated. | PASS
Picture assignments | Three pictures are identified as the same character, with individual reference responsibilities. | PASS
Camera | Static framing, viewpoint, subject scale and screen position are locked to the reference video. | PASS
Choreography | Opening pose, original speed, limb orientation, transitions, pauses and final pose are preserved. | PASS
Hand gestures | Finger configurations, palm directions, wrist rotations and hand trajectories are explicitly referenced. | PASS
Prompt structure | All six sections are correctly ordered, with the style description preceding [Shot 1]. | PASS

Verification of the three rejected suggestions

Rejected suggestion | Decision | Reason and source
Remove standalone video-reference entries | Correctly rejected | Official Ref2VA sections 2.3 and 4.1 explicitly permit standalone video-structure references. fully_preserved is appropriate because the defined role is motion timing and framing, not original appearance. Official guide (GitHub)
Add extensive negative instructions | Correctly rejected | Positive camera and motion locks adequately communicate the intended result. Official camera guide, section 4.3 (GitHub)
Remove finger-count instruction | Correctly rejected | Retaining one concise anatomical constraint is reasonable. Runware identifies delicate hand gestures as a potential motion-transfer weakness, although it does not establish that finger-count wording improves accuracy. Runware motion guide (Runware Docs)

New concrete changes

Section | Current text | Replace with | Why
None | — | — | No new source-supported defect requiring correction.

The reference assignments also match the published street-dance motion-transfer example. (MiniMax H3 Prompt)

Final recommendation: Generate v5 exactly as written. Further prompt modifications are not justified without inspecting a generated result.

Verification limitation: This approves the prompt, not the actual render. Frame-exact choreography, finger fidelity and ornament consistency remain dependent on reference quality and model performance.

VERDICT: GO
