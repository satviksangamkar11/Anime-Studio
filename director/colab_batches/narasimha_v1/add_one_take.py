"""Canary lesson (11-27, S1 draft showed a hidden cut): add one line to the end of detailed_description of every shot.
Writes <S>_prompt_v2.txt; an existing v2 (S1, S3, S8A owner fixes) is edited in place only if the line is missing."""
from pathlib import Path

SHOTS = Path("D:/aai work/anime_studio/research/narasimha_reel_render_ready_2026-11-27/unpacked/shots")
LINE = " The whole shot is one continuous take with no cut and no jump to a different angle."
for d in sorted(p for p in SHOTS.iterdir() if p.is_dir()):
    s = d.name
    v2 = d / f"{s}_prompt_v2.txt"
    text = (v2 if v2.exists() else d / f"{s}_prompt.txt").read_text(encoding="utf-8")
    if "one continuous take" in text:
        print(s, "already has it")
        if not v2.exists():
            v2.write_text(text, encoding="utf-8")
        continue
    head, sep, tail = text.partition("\n\noverall_soundscape:")
    assert sep, s
    v2.write_text(head.rstrip() + LINE + sep + tail, encoding="utf-8")
    print(s, "line added")
