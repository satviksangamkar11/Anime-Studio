time: 12-01 (round-2 answer captured after send)
account: Satvik Sangamkar (Gemini, Pro)
mode: Neon
chat URL: https://gemini.google.com/app/0032a9bfe1dc6035

---

Round-1 check & "NOT APPLIED" judgment

Round-1 items: All fixed. The motion bindings, style-before-[Shot 1] opening, static camera lock, positive limb/timing locks, and clean soundscape are in place.

Keeping <Video 1> in subject_definitions and retention_analysis: Valid. Official ref-en.txt explicitly allows tracking a source video's structure as a separate reference label.

Positive locks instead of negative lists: Better than negatives and avoids drawing unwanted artifacts.

Keeping "five separate fingers on each hand": Short enough that it adds no meaningful prompt noise.

Remaining concrete change

section current text replace with why (source URL)
retention_analysis <Video 1> (choreography, timing and framing structure): fully_preserved - the choreography, the timing of every move and the static full-body vertical framing; the original dancer, wardrobe and background are replaced. <Video 1> (choreography, timing and framing structure): partially_preserved - only the choreography, the timing of every move and the static full-body vertical framing are preserved; the original dancer, wardrobe and background are replaced. In H3's official visual retention taxonomy (fully_preserved, partially_preserved, attribute_transfer, weak_reference), fully_preserved signals keeping a reference intact without changes, which risks leaking the source dancer or background from <Video 1>, whereas partially_preserved explicitly tells the model to extract only selected elements ([https://www.rundiffusion.com/minimax-h3-prompt-guide](https://www.rundiffusion.com/minimax-h3-prompt-guide), [https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/ref-en.txt](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/ref-en.txt)).

VERDICT: CHANGE (1 item)
