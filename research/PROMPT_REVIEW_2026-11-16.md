# Prompt review, 2026-11-16 (read-only)

## Limits of this review (read first)
- The decoded batch (`reel3_final_run`, via `reel3_preflight.decode_batch`) could NOT be run: every shell tool (Bash, PowerShell) was refused by the auto-mode classifier. Review is against the source prompt files in `gemini_return/fixed/prompts/*.txt`. These are believed to match the batch but are not proven to.
- Not reviewed at all: SHOT-013B, SHOT-006R, SHOT-016R (no source .txt; only in the encoded batch blob). Re-run once the shell works.
- Plates opened and read: 006B, 015A (pro). Plates 004, 005, 010, 011 use the existing audit (`research/PROMPT_PLATE_AUDIT_2026-11-16.md`), not re-opened.
- No log lines written: shell unavailable. Log entries still owed (see end).

## Per unit

**006B (SHOT-006B) HIGH: plate/prompt contradiction, confirmed.** Prompt: "<Subject 1> [Daksha] ... in sharp focus at centre-right" and "<Subject 2> [Brahma] ... softly blurred ... at the left edge". Plate `LOOK_PLATE_PLATE_006B__final.png`: Brahma seated on the lotus at centre-right, sharp and large; Daksha in the left foreground, back to camera, the one blurred-looking shoulder. The roles are swapped. This is the known duplicated-Daksha cause.
- Also HIGH (H3 guide, sec (c) "Owner rule: faces, eyes, hands: no glow/light words"): "a warm golden light shimmer across <Subject 1>'s bearded cheek and red-gold forehead tilak" and attribute_transfer "illuminating Daksha's cheekbones".
- MED (guide sec (d) "[OFF] Off-screen speakers ... says in an off-screen voiceover"): "while off-screen Brahma speaks" has no voiceover wording and no speaker line; a speaking-implied unit with no mouth/audio mode.

**001 (Kamadeva/Rati, no plate reviewed) MED:** "a sudden cold Himalayan wind gust sweeps from right to left" at 4.00-5.66 s. Conflicts with the owner decision "no cold-wind bridge" (NOW block; lessons item 10). Owner must confirm whether an end-of-shot wind is allowed.
- MED: no "No speech, no voices..." line in soundscape (mode-none units need it; builder adds it per audit, but the source file does not).

**002 (Shiva, silent) LOW:** no "No speech" line in source (builder adds per audit; verify in decoded batch).

**003 (Brahma + Shiva apparition) LOW:** "visually communicating Brahma's recollection of Shiva's past rebuke" is an abstract concept the model cannot render. Summary says "upper background", detail says "upper-right": minor placement wording.

**004 (Brahma, silent) HIGH:** prompt "high-angle medium close-up", cupped hands "at chest height"; plate `PLATE_004_edit_a` (audit) is a full-figure eye-level standing shot with hands at waist level (audit CONFLICT, not re-opened by me).
- MED: "warm amber light upward onto his white beards" (face-area light).

**005 (Brahma, silent) LOW:** no "No speech" line in source. Audit says plate OK. "representing his remembrance of Vishnumaya Yoganidra" is story intent the model cannot show.

**007 (Daksha + rishis/Marichi, silent) MED:** "Subject 2 ... the group of ascetic rishis and Sage Marichi" reads two ways: one figure (Marichi) or a crowd. Also "bows in acceptance before <Subject 2>" leaves the object of acceptance unclear.

**008A (Daksha, silent) OK.** No light-on-face, no text in prompt.

**008B (Daksha, silent) MED:** "a warm golden dawn light ... shimmers across the milky waves and his bearded face" (face light, owner rule). "dissolve smoothly" used inside a shot (guide sec (c) Transitions: "cut phrases only; dissolves ... only if the owner asks"). "environmental time-lapse ... to represent three thousand divine years": concept the model cannot render; dawn to dusk to night in 4.5 s is several changes per second.

**009 (Brahma standing, silent) MED:** prompt "stands at centre-lower third" vs audit plate description "lower-right valley ledge": placement disagrees (audit called it OK; re-check).
- LOW: "1:12 figure-to-mountain ratio" is a number the model cannot apply.

**010 (Brahma, Kshepana, silent) HIGH:** prompt lists scroll, lotus, rosary and interlaced lower hands; plate `PLATE_010_v4` shows a golden kamandalu water-pot in the lap (audit CONFLICT). Owner decision: Kshepana only in 010, so this unit must keep it.
- MED: "praising Yoganidra" and "concluding his hundred-year hymn" in summary, but mouths are "lips closed": a hymn with closed lips is ambiguous, and a silent unit must say no voices.
- LOW: "seasons sweep past" time-lapse is hard for H3.

**011 (Brahma kneeling, speaking) HIGH:** missing "only the central face moves its lips" line in the closed and audio prompts (audit pattern (a)). Also "85mm close-up from chest" vs plate knee-up medium shot (audit CONFLICT).
- MED: "glowing with radiant golden divine light" and "golden eyes" (eye/face light, owner rule).

**012A (Yoganidra, silent) OK.** Plate extras (lightning, galaxy) are not contradictions.

**012B (Yoganidra, silent) OK.** No face-light words. Mode none, builder adds silent line (verify).

**013 (gemini source, Brahma + Yoganidra, closed) HIGH:** "Beat 1 (from 0.00 to 2.75 seconds, the narrator beat)" uses a voice-role term the video model cannot read as a visual action. Missing "only the central face moves its lips" line (audit pattern (a)). Owner's clip review already found 013 first render had all faces talking.
- NOT REVIEWED: SHOT-013B (batch row) which carries the Brahma line.

**014 (Yoganidra, speaking) HIGH:** contradiction on the lotus: subject_definitions "the glowing cyan-blue lotus held at the right edge" vs opening scene "the cyan-blue lotus glowing beside her left shoulder". Also "her lower-right hand raised in an open-palm Abhaya gesture at lower-left" (right hand, left side, one sentence).
- MED: "glowing vertical golden forehead third-eye mark" in subject definitions (face glow, owner rule).

**015A (Brahma, speaking, closed/audio) HIGH:** prompt names Brahma alone, "high-angle", gaze "upward-right toward Yoganidra". Plate `LOOK_PLATE_PLATE_015A_pro__final.png` (opened by me) shows Brahma kneeling centre, eye level, and Yoganidra clearly visible blurred in the upper-right with her sword and lotus. A second character the prompt does not place. Audit CONFLICT confirmed.
- HIGH: missing "only the central face moves its lips" (audit pattern (a)). Prompt says "all his mouths remain lips closed" in the closed variant, which is fine there, but the audio variant must carry the central-face line.
- MED: attribute_transfer "Cyan and violet starlight ... across Brahma's upturned faces" (face light).

**015B (Yoganidra, silent listener) MED:** owner decision is "silent listener", and the prompt says "listens in silence", which is good. But the sound cue "as Brahma's off-screen plea concludes" and "listens to the conclusion of his plea" describe an off-screen voice without a voiceover line (guide sec (d)); this may make the model voice a plea.
- MED: "her vertical golden forehead third-eye mark and white pupilless eyes glow softly" and attribute "illuminating her cheek" (face light, owner rule).

**016A (Yoganidra, speaking) HIGH:** "a sudden cold Himalayan wind breath sweeps ... heralding the cut back to Mount Kailash", "a sudden cold Himalayan mountain wind gust ... to bridge into the final cut", "chill wind breath at 4.60s" in attribute_transfer. Explicit cold-wind bridge: conflicts with the owner decision "no cold-wind bridge" (task list item 7).
- MED: "elevated at base_z=0.20 m, height=2.60 m" leaks internal numeric fields into the prompt text.
- MED: "cut back to" inside a single clip (guide sec (b): cut phrases only, with a timestamp for later shots).

**016B (Shiva, silent) MED:** "Hard-cutting from the warm golden stage to the freezing midnight snow peak" in Shot 1 (guide sec (b): Shot 1 has no timestamp; a cut phrase belongs to a later timed shot). Also "Unit 016A's warm gold" names another unit the model cannot see.
- LOW: opening wind "desolate Himalayan wind whisper" is consistent with lessons item 10 (016B opens with wind), but confirm against the no-bridge decision.

**016C (original gemini prompt, Yoganidra end form) HIGH:** owner decision "no wind bridge in 016C": the prompt contains no wind, good. But end state "colossal goddess with five faces, crown and arms fanned like a halo" and "about sixteen arms" conflicts with the lock "Yoganidra has EXACTLY FOUR arms" (rule 02 sec C) and with "four-armed" in the same prompt. Owner's frozen end frame 4a460a9d must be checked against this.
- MED: "a tiny kneeling Brahma with folded hands ... drawn from Picture 4" does not state "two arms": kneeling-unit rule (identity) requires two arms; lessons item 5 says the four-arm body sheet did not bring back 4 arms in 013.
- MED: "the lion roars ... a deep thunderous lion roar" is a sound, fine, but the source has no "No speech" line for the "she does not speak" unit.
- LOW: "lightning spreads across the sky" and "stage columns shrink away" are heavy for 5.9 s.

**001 (Kamadeva/Rati) also see above.**

**013B, 006R, 016R (batch rows, not in source files): NOT REVIEWED.**

**Unit 001 vs 016C end:** no wind bridge in 016C (confirmed). 015B silent-listener (confirmed, with the off-screen plea caveat above). Kshepana mudra only in 010 (confirmed, 011/013/015A kneeling use joined palms, not Kshepana). No cold-wind bridge in 016C (confirmed).

## Totals (this review)
- HIGH: 006B (face light is MED; the HIGH is the plate swap), 004, 010, 011, 013, 014, 015A, 016A, 016C
- MED: 001, 006B (face light, voiceover), 007, 008B, 009, 010 (hymn), 011 (eye light), 014 (third-eye glow), 015B, 016A (base_z, cut), 016B (hard-cut), 016C (kneeling 2 arms)
- LOW: 002, 003, 005, 008B (time-lapse), 009 (ratio), 010 (time-lapse), 016B (wind confirm), 016C (lightning)
- NOT REVIEWED: 013B, 006R, 016R

## Owed (not done)
- PROJECT_LOG lines in `D:/aai work/anime_studio/PROJECT_LOG.md` (shell unavailable). Suggested line: `echo "$(date +%m-%d\ %H:%M) | agent-prompts | CHECK | 001,002,003,004,005,006B,007,008A,008B,009,010,011,012A,012B,013,014,015A,015B,016A,016B,016C | 14 HIGH/MED issues, see research/PROMPT_REVIEW_2026-11-16.md" >> "D:/aai work/anime_studio/PROJECT_LOG.md"`
- Re-run decode_batch for the 21 rows and check 013B, 006R, 016R plus the silent lines.
