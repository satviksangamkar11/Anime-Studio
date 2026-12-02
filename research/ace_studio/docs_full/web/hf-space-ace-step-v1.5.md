# Hugging Face Space ACE-Step/Ace-Step-v1.5 (README)
Sources: https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5 (header only, WebFetch returned nav) and https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5/blob/main/README.md (full extraction), retrieved 2026-11-19.

- Gradio app, SDK 6.2.0, Python 3.11, app.py. License MIT with usage disclaimer (check originality, disclose AI involvement, permission for protected styles).
- Metadata models: ACE-Step/Ace-Step1.5 and ACE-Step/acestep-v15-xl-turbo. Commit message: XL (4B DiT) turbo now default.
- DiT table: base 50 steps CFG yes (Extract, Lego, Complete); sft 50 CFG yes; turbo 8 no CFG; turbo-rl 8 not yet released.
- LM: 0.6B, 1.7B (Qwen3), 4B not yet released.
- Tasks: Text2Music, Cover, Repaint, Extract, Lego, Complete. Also reference audio, track separation, multi-track, Vocal2BGM, metadata control (duration, BPM, key/scale, time sig), simple mode, query rewriting, audio understanding, LRC generation, quality scoring.
- Duration 10-600 s. Batch up to 8. Speed 0.5-10 s on A100.
- Gradio port 7860; REST API port 8001 (uv run acestep-api). Install: uv sync.
- No example captions, lyrics, lyric tags or prompt advice in README. No caption/BPM defaults listed.
- Warns against look-alike domains; official site = GitHub Pages.
