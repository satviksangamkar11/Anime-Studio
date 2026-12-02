# Flow (Google Flow / Nano Banana) rules learned on Reel 3 (use when writing look-plate prompts)
- Flow image system: Nano Banana, 2 images per generation; character sheets and environment plates are already FINAL (watermark-free); do not regenerate them.
- Merged look plate = one 9:16 image per unit (character + environment), generated from Blender frame 1 (the stand-in positions) with 2-3 reference chips, one job each. Edit-style prompt ('place the character from chip 1 at the position of the placeholder, in the environment of chip 2, same painted style') works better than a fresh image.
- A and B frames of a shot are NOT two options; but start/end keyframes are no longer used (they morph). Only the look plate is used.
- Never ask for one open and one closed eye. Rework prompts: one reference chip, exact change list.
- Flow re-labels tile ids after reload: identify tiles by title/position/look, never by id tail. Never run two agents in one Flow project. Avoid the three-dots menu (mis-clicks).
- Export: 2K download, then the watermark tool (LaMa-first); check the result at full size. Images are opened at full size before approval.
- Image size: environments 1536x2752 (9:16); sheets 1376x768 native (Shiva 2752x1536); Yoganidra master 1536x2752.
