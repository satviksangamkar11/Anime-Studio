# ComfyUI ACE-Step 1.5 guide
Source: https://docs.comfy.org/tutorials/audio/ace-step/ace-step-v1-5
Retrieved: 2026-11-19 via WebFetch.

- AIO workflow input: "Input style tags and lyrics to generate a full song."
- Split workflow input: "Input a text prompt describing the music style and optional lyrics."
- No tag vocabulary, no example tags, no lyric section markers on the page.
- Planner (CoT) generates structure, metadata, lyrics and captions itself.
- Duration range stated: 10 s to 10 min. No recommended duration.
- No steps / CFG / sampler / BPM / key / seed settings on page.
- Files: AIO ace_step_1.5_turbo_aio.safetensors; split acestep_v1.5_turbo.safetensors, qwen_0.6b_ace15, qwen_1.7b_ace15, ace_1.5_vae.
- Features: text-to-song with optional lyrics supported. Cover and Repaint listed "Coming Soon" (not supported in ComfyUI). Extract not mentioned.
- LoRA training highlighted; no steps given. Under-4 GB config runs DiT alone with LM disabled (how not stated).
- No example prompts.
- Companion search result (not fetched): ComfyUI v1 prompt guide says tags + lyrics; [verse] [chorus] [bridge] [outro] markers. That is for ACE-Step v1, not 1.5.
