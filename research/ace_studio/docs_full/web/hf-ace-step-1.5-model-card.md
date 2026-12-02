# ACE-Step 1.5 Hugging Face model card
Source: https://huggingface.co/ACE-Step/Ace-Step1.5
Retrieved: 2026-11-19 via WebFetch (extraction by model, not raw HTML). Exact quotes only where marked.

- Text2Music model; "a highly efficient open-source music foundation model" for consumer hardware.
- LM = planner (blueprint: metadata, lyrics, captions). DiT = generator.
- License: listed as MIT. License text not on page. Quote: "You can strictly use the generated music for commercial purposes."
- DiT variants:
  - acestep-v15-base: pre-training, CFG yes, 50 steps, all six tasks, quality Medium / diversity High / fine-tune Easy
  - acestep-v15-sft: pre-training + SFT, CFG yes, 50 steps, Text2Music/Cover/Repaint, quality High
  - acestep-v15-turbo: pre-training + SFT, CFG no, 8 steps, Text2Music/Cover/Repaint, quality Very High
  - acestep-v15-turbo-rl: adds RL, CFG no, 8 steps, listed "To be released"
- NO xl-* variants on this page (repo docs list xl-turbo/xl-sft/xl-base; conflict noted in report).
- LM variants: acestep-5Hz-lm-0.6B, 1.7B, 4B (Qwen3-based). 4B rated Strong for composition and melody copying.
- Tasks: Text2Music, Cover, Repaint, Extract, Lego, Complete. Only base does all six.
- Steps: 50 base/SFT; 8 turbo. CFG: on base/SFT, off turbo. Guidance value and shift NOT stated.
- Duration: "from short loops to 10-minute compositions". No explicit duration parameter given.
- Languages: 50+ listed.
- Speed: full song < 2 s on A100, < 10 s on RTX 3090. Runs < 4 GB VRAM.
- Usage: pipeline("text-to-audio", model="ACE-Step/Ace-Step1.5", trust_remote_code=True).
- NOT on page: example prompts/captions/lyrics, caption or lyrics format rules, guidance/shift values, API params, full license text.
