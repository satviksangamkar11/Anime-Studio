# BRIEF (Haiku LOW Flow agent): START frames ("look plates") for Reel 3 units - generic, one prompt per unit
Owner approval 2026-11-16. Generation and review ONLY. No download, no rename, no delete, no edits of other tiles.
Template and proven example: BRIEF_006A_START_FRAME.md (same folder). Read it first; its Hard rules, Where, Chips and Report rules apply to every unit below.

## Why
The video model draws Brahma with FIVE faces (and mangles groups) when it only has sheets. A START frame with the correct look is handed to it as the first frame. Brahma has FOUR heads; from the front exactly THREE faces are visible; he has four arms (scroll + blue lotus above, rosary + golden water pot below). Five faces = FAIL. Daksha: bronze, tied grey-streaked topknot, full beard, saffron-ochre robe, NO crown, one person. Yoganidra: exactly FOUR arms, white pupilless eyes, golden vertical third-eye mark, bare head (no crown), violet nebula lion.

## Where
Open ONLY https://flow.google.com/u/0/project/9d936443-27e4-4192-a040-a72aa77f086f ("Anime Kalika Puran R1", PRO). Wrong project/not found: STOP and report. Own tab (tabs_create), tabId on EVERY action. Screenshot before every click. Model "Nano Banana 2.1", "x2". Max 3 submits PER UNIT. Same failure twice: stop that unit, report NEEDS_REVIEW. Close your tab at the end.

## How to build the prompt for your unit
1. Read blender_kit/units_v2/<id>.json (characters, set, camera at t=0, framing, what each figure does at the FIRST frame) and gemini_return/fixed/prompts/<id>.txt (Opening scene sentence = the first-frame staging; use ONLY the opening frame, not later actions).
2. Prompt = the exact 006A wording pattern: "Edit-style 9:16 vertical painted dark-mythological anime illustration, cel-shaded with clean line work, not photorealistic. Using chip 1 (...) [and chip 2 (...)] as identity references, compose ONE <shot size and angle from the unit's lens/camera> scene ... [each character: pose and position at frame 0, with the identity details above] ... Behind them: <set from the Opening scene sentence> ... The picture contains no text, no labels and no watermark." One paragraph, no blank lines.
3. Chips (attach with "+", pick from the project's tiles; confirm in a screenshot BEFORE submitting): the BRAHMA body sheet (golden, 5 poses, labels FRONT 3/4 FRONT 3/4 BACK SEATED BOWING) for every unit with Brahma; the sheet of every other named character (Daksha body sheet, Shiva sheet, Yoganidra master image, sages group sheet); the matching ENV tile (environment image of the set) if it exists in the project. Max 3 chips per submit; for 003 add the frozen 006A plate tile only if it is in the project.
4. Unit table (id: characters, set): 003 Brahma+Shiva, Brahmaloka hall | 004 Brahma, close seat | 005 Brahma looking up | 006B Daksha+Brahma over-the-shoulder, close seat | 007 Daksha, Marichi, sages, sage grove | 009 Brahma, Mandara | 010 Brahma seated, low ledge Mandara | 011 Brahma speaking, golden light Mandara | 012A Yoganidra on lion, wide, cosmic stage | 013 Brahma bowing + Yoganidra, stage side | 015A Brahma speaking close, stage side.

## Review rubric (open each tile at full size, screenshot, zoom the faces)
PASS only if: (a) Brahma, where present, has exactly 3 visible faces in front view (count; 5 or 2 = FAIL), golden skin, 4 arms with scroll+lotus above and rosary+pot below if the arms show; (b) every other character matches its identity details (Daksha no crown; Yoganidra 4 arms, white eyes, third eye, no crown); (c) pose, position and framing match the unit's first frame; (d) set matches; (e) painted anime cel look; (f) no text, labels, extra heads, extra limbs, grey capsule/grid. If both tiles fail: ONE edit submit with only the better tile as the single chip and an exact change list.

## Report (EXACTLY this template, one block per unit, max 4 lines per unit)
UNIT <id> | ACCOUNT_OK | SUBMITS n | CHIPS_CONFIRMED yes/no | TILE_1 look PASS/FAIL + letters | TILE_2 same | BEST tile 1/2/none (describe position in the grid + one-line look) | NEEDS_REVIEW yes/no
End with: PROBLEMS: none or one line | TAB_CLOSED yes/no. Log: echo "$(date +%m-%d\ %H:%M) | <agent id> | <TYPE> | <files> | <result>" >> "D:/aai work/anime_studio/PROJECT_LOG.md" after every unit.

## NAMING (owner 2026-11-16, mandatory, no confusion)
After each submit, open each new tile in its own edit page and rename it with the FIRST "Editable text" (the tile title at top of the edit page; NOT the three-dots menu, NOT the project title). Names: PLATE_<unit>_v1 and PLATE_<unit>_v2 for the two tiles of the first submit, PLATE_<unit>_v3 / _v4 for the edit submit, and so on (example: PLATE_003_v1). Never reuse a name; never rename any tile that is not yours. Do it only with YOUR tabId, then re-read the title to confirm it saved (saves fail half the time: retry once). Put the exact names in the report line for each tile (TILE_1 = PLATE_003_v1 ...). If the rename fails twice, report the tile by position and look instead and do not keep trying.

## STYLE v2 (owner 2026-11-16, OVERRIDES "How to build the prompt" above): plates are EDITS of the frozen plates
- Chip 1 = the FROZEN look-plate tile (project tile titled "Brahma and Daksha meeting" = 006A meeting plate (Brahma on gold lotus left, Daksha standing right, sages behind; do NOT use "Brahma and Daksha in council" or "Daksha facing Brahma in hall"); if you cannot find it, STOP and report) so the painted look, Brahma's 3-face design and lighting are inherited. Chip 2 = the character sheet(s) the unit needs. Max 3 chips.
- Prompt = "Edit the first picture: keep the exact painted style, line work, colours, Brahma identity (3 visible faces, 4 arms) ... change the scene to <unit first-frame staging>". Never describe a new art style.
- YOUR TAB: the coordinator gives you a fixed tabId in your task. Use ONLY that tabId on every action. You cannot create tabs. Never touch tab "seed" or another agent's tab. If your tabId does not work, STOP and report.
- Tile names: PLATE_<unit>_v1, _v2 (and your agent letter is NOT part of the name). Re-read each title after saving.

## ASPECT (owner 2026-11-16, HARD RULE): every plate is VERTICAL 9:16
Before EVERY submit open the settings chip in the prompt bar (shows "Nano Banana 2.1 / aspect / x2"), screenshot it and confirm 9:16 is selected (portrait icon, not 16:9). If it shows 16:9, select 9:16, re-screenshot, then submit. A landscape tile = FAIL, never keep it, report it. (A relaunched tab had reverted to 16:9 and an earlier agent made landscape "Brahma bowing before Yoganidra" tiles.)

## HUMBLE BRAHMA (owner 2026-11-16, HARD RULE for units 011, 013, 015A ONLY)
In 011, 013 and 015A Brahma is humble: he is ON HIS KNEES (both knees on the ground, upright torso, or bowing forward in 013) with ONLY TWO ARMS, both palms joined together at his chest (namaste, anjali). NO scroll, NO lotus, NO rosary, NO water pot, NO extra arms. Still golden skin, white beards, ornate golden crowns, and exactly THREE visible faces in front view. Same painted look as the frozen plate. PASS needs: kneeling, exactly 2 arms (count), palms joined, 3 faces. All other units keep Brahma's four arms. Unit 011 already has 4-armed plates PLATE_011_v1/_v2: do not reuse; make new ones named PLATE_011_v3/_v4.

## 006B REDO (2026-11-16): the first 006B tiles had the ROLES SWAPPED
Required: 85mm over-the-shoulder. FOREGROUND-LEFT, softly blurred: DAKSHA's cream-shawled LEFT shoulder and raised instructing hand (bronze skin, tied grey topknot, beard, NO crown). In sharp focus at CENTRE-RIGHT: BRAHMA (golden, crowned, exactly 3 visible faces, listening, looking toward camera-left at Daksha). Celestial hall behind. FAIL if Brahma is the blurred foreground figure.
