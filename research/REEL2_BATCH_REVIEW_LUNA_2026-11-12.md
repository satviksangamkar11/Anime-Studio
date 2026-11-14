BLOCKERS: `settings_SHOT-01N.json`, `settings_SHOT-02N.json`, and `prompt_*.txt` are absent from the folder; manifest settings hashes can’t be verified against standalone files.
BLOCKERS: `run.py` requires `/content/_blob0.txt` and source assets under `/content/wheels`; these aren’t in the batch folder, so confirm the Colab upload step provides them.
BLOCKERS: No Drive mount/save or clip-copy-to-PC step is present in `run.py`; clips are written under `/content/out`.
WARNINGS: Embedded settings show 277 and 175 frames at 768×1344; at 24 fps these are about 11.54 s and 7.29 s. No explicit fps field found.
WARNINGS: Embedded reference order matches the requested Picture 1–3 opening and Picture 1–4 closing; opening has motion-only video guidance, closing has no video guide.
WARNINGS: Prompt text appears embedded as single-line JSON strings, so no blank prompt lines are evident; standalone prompt files were unavailable to check.
WARNINGS: GPU type is not validated; `nvidia-smi` is assumed at startup. No explicit G4 default or A100 allowlist found.
WARNINGS: Setup failure exits immediately; no `finally` cleanup or stop of the GPU monitor. Render failure is recorded, but monitor cleanup is absent.
WARNINGS: Opening prompt explicitly limits video reference to camera movement, cut timing, scale changes, and rhythm; it excludes reference characters, appearance, colour, and location. No reference-video look/character copying language found.
VERDICT: FIX (missing inputs and output/cleanup path gaps before paid render).