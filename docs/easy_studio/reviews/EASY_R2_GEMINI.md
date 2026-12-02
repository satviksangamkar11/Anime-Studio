# Easy Studio review round 2 - Gemini (Neon), 2026-12-03
Verdict: not ready; 3 blockers, then READY TO BUILD.
- BLOCKER (new): Step 1 makes previs before Step 2 picks characters. Move character pick into Step 1; Step 2 = confirm sheets.
- BLOCKER (S7 test 1): no partial-batch resume. E3 skips clips already saved for (prompt_version, seed); button "बाकी X क्लिप फिर से बनाएं".
- BLOCKER (new): "थोड़ा काटकर ठीक" has no crop-box source. CLI/VLM proposes crop box + cropped preview frame for her approval, else needs_owner.
- MAJOR: E6 vision model unnamed. Name exact model, hard timeout, fail-open.
- MAJOR: Devanagari typing slow. Say Hinglish/Roman Hindi is fine; 3-5 one-click story templates.
- MINOR: WhatsApp button = explorer /select on phone mp4 + Hindi hint to drag it.
- Rejections: all acceptable (crop-later only with blocker 3 fixed; 5 GB ok if E4 deletes temp files).
