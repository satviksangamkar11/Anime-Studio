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
WARNING (2026-11-16): units_v2/*.json and clips_v2 are hand-patched and FROZEN. Never run gen_units.py --timeline or any rebuild over them. Backup: units_v2_backup_0516. Kneeling Brahma stand-ins 011/013/015A and lens 012A 35, 013 50, 016B 100 live only in units_v2.
