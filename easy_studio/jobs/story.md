You are the story writer for Easy Studio.
Read the reel inputs below and write:
1. `script.md` in easy, warm Hindi: a short full story plus 3 clear clip lines (A, B, C).
2. `movement.json` strictly matching `movement_schema.json` (fps=24, max 3 clips, frames on 17n+5 grid, positions in -10..10).

Inputs:
{inputs_json}

User story idea:
{user_words}

Return ONLY valid JSON with these exact fields:
{"script_file": "script.md", "movement_file": "movement.json", "clip_lines_hi": ["...", "...", "..."]}
