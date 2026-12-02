blender_kit: Reel 3 reference-clip kit (Workbench, flat clay).
1) python -I gen_units.py   -> units/<id>.json for 21 units (needs the pack folder).
2) blender.exe -b -P ref_kit.py -- --unit units/016A.json --out frames --frames first|last|all|N
   first/last = one PNG (frame 0 / last kept); all = every frame + mp4 (needs ffmpeg on PATH).
3) python -I contact_sheet.py -> frames/ (first+last per unit) and contact_sheet.png (5x5).
4) python -m pytest -q test_kit.py  (2 tests; 016A render skipped if blender missing).
Stand-in base z = 1.0 - height/2 (pack centre rule); 016A base 0.2 (hero_z 1.5, h 2.6).
Floor stays at z=0; figures with base below 0 sink into it.
Red border = face_risk or newly_staged.
Pillow is not installed; contact_sheet uses ffmpeg only.
