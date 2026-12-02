# inputs/ index
- timeline/: COMBINED voice-first timeline (md/csv: per unit pack length, EN need, HI need, combined seconds, frames, render frames, longer-render flag, start) and the two per-language RELOCK timelines (json/md with the audio placement per line).
- lines/: reel3_final_lines_v5_1_EN_HI.csv (FROZEN spoken lines, unit/speaker/lang/line/window_s) and the word-maths report.
- blender/: units_v2/*.json (our Blender unit files for the new lengths; REVIEW them), BLENDER_SHOT_SPEC (what is in Blender), contact sheets when present.
- old_pack/: h3_prompts_r3_v1.json (first pack prompts: story content and style prefix; fix the problems of file 03), score_plan_r3_v1.json (pack timing and unit audio windows).
- bible/: story + character bible (V3 owner packet), environment list and plan, file lists of sheets and plates (FILES_*.txt), overview jpgs of sheets and plates, Yoganidra frozen master, Kamadeva owner sheet.
- rules/: H3 SPEC (compiler and linter locks), audio plan (frozen 2026-11-06, partly superseded: Reel 3 has 5 speaking units; voices are ElevenLabs), Blender/H3 plans, Mickmumpitz prompt template, Flow rules.
- audio/: README of the unit audio files for the 5 speaking units (the wav files themselves are made by us).

- research_blender_h3/: ALL our Blender + H3 research (11-13 and 11-15): video syntheses, previs how-others-do-it, tools survey, costs and steps, links report, the Mickmumpitz reverse engineering, Singularity V2 notes, Kdj9 analysis, plans v2-v5, and transcripts_v2/ (12 video transcripts).
- reference_repos/grawwww_ep08_8_camera_moves/: the GitHub repo "8 camera moves" (MIT): H3 prompts with and without previs, previs recipes (previs_params.json), the Blender previs script, shot list, metrics, and diy-previs/prompt.md (the prompt that makes an AI assistant write a Blender previs). REFERENCE ONLY (Blender 4.5; do not run; we use our own generator).
- first_gemini_pack/: the earlier Gemini direction (FIRST_PROMPT_FOR_GEMINI.md etc.) so you can see how the earlier prompt was written, and the 0.7 MB data pack.
- research_voice/: ElevenLabs models/pace research, human-delivery research, H3 voice and Hindi options (context only).
- LINKS_ALL.md: every link found (GitHub, YouTube, Hugging Face, ElevenLabs, others).
