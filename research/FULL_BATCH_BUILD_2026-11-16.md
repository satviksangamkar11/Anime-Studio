# Reel 3 full batch build, 2026-11-16 (agent-full)

## Status
BUILT as TWO real folders (the single folder was 22.9 MB, over the shared 20 MB embed guard; the guard was NOT raised):
- director/colab_batches/reel3_full_a: 12 rows, 14.1 MB embedded. Units 013, 006A, 016C, 001, 002, 003, 004, 005, 006B, 007, 008A, 008B.
- director/colab_batches/reel3_full_b: 10 rows, 11.0 MB embedded. Units 009, 010, 011, 012A, 012B, 014, 015A, 015B, 016A, 016B.
One take per unit (first manifest seed). 22 rows total; order 013, 006A, 016C, then unit order.
Nothing rendered, no Colab, no network, no paid call.

## Start-frame wiring (coordinator decision a, in code only, no prompt file edited)
- Look-plate units (manifest look_plate): row "start" = refs/LOOK_PLATE_<id>__final.png (copied from gemini_return/fixed/look_plates),
  image_prompt_type "S". One sentence is prepended, "<Picture 1> is the start frame of [Shot 1] at 0.00 seconds.", and every
  <Picture N> in the prompt file moves +1. Refs keep the manifest order at Picture 2..n+1. Subjects keep the refs-only numbering
  (settings_for's subject check). A missing plate is a ValueError.
- 016C: START and END are images[0] and images[1] (already Pictures 1 and 2 in its prompt): row start/end, image_prompt_type "SE",
  refs = master + sheet, NO shift (shifting would double-count).
- Audio: manifest audio_mode S = AS with unit_audio/en/<unit>.wav and the manifest prompt_audio_file. 015B is none.

## Tests
director/test_reel3_pilot.py: 11 pass (5 new: shift_pictures, plate start row, 016C no shift, missing plate hard error, full plan
order/count/seeds). director/test_build_h3_batch*.py (5 files): 50 pass. Total 61 pass, 0 fail.

## Preflight (real folders, reel3_preflight.check_full)
C1 frames, C2 files, C3 pictures = highest <Picture N> = len(listed), C4 prompt, C5 settings (sing8, IV-U, image_prompt_type,
audio_prompt_type, seed), C6 clip mode, C7 sheet clause on the final picture order.
- reel3_full_a: 12/0 on every check (0 bad rows).
- reel3_full_b: 10/0 on every check (0 bad rows).
- Total 22/22 rows PASS.

## Open risk
- 016C start+end is wired through settings_for (start/end keys) by build_reel3_pilot, but it is NOT tested in the Wan2GP handler.
- Split: a/b are separate Colab sessions if both are rendered.

## Files changed
- director/build_reel3_pilot.py: START_LINE, START_END_UNITS, shift_pictures, derive_subjects(frames), build_row start-frame logic,
  full_plan (22 rows), build_full(split), FULL_SPLIT_AFTER, --full and --full-split.
- director/reel3_preflight.py: check_full, check_prompt_text, decode_batch reads split upload parts (folder argument).
- director/test_reel3_pilot.py: 5 new tests, plan test updated to 22 rows.
- Batch folders: director/colab_batches/reel3_full_a, director/colab_batches/reel3_full_b.
- reel3_pack refs/refvideo/audio: the plate, frame and wav copies.
- Log lines appended to D:/aai work/anime_studio/PROJECT_LOG.md.
