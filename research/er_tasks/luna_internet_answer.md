P1 RECOMMENDATION: Keep MO-03 and the 80-frame default for impact edits; allow 60 only when the trim still preserves the impact-result span and valid tail handle.

EVIDENCE:

- [VERIFIED] Local M-12 probe: 60- and 70-frame edits fail; 80 passes with a 27-frame tail. `research/card_results/M-12.md`.
- [VERIFIED] Wan2GP’s H3 handler specifies 24 fps and the 107-frame minimum with 17-frame steps and offset 5: valid window counts follow `17n+5`, starting at 107. Current page accessed 2026-11-12; pinned values recorded in local upstream notes. https://github.com/deepbeepmeep/Wan2GP/blob/main/models/minimax_h3/minimax_h3_handler.py
- [VERIFIED] Wan2GP documents an end-image snap when motion misses the anchor; discarding about five frames hides snaps between windows, while the final window still ends on its anchor. Page undated; accessed 2026-11-12. https://github.com/deepbeepmeep/Wan2GP/blob/main/models/minimax_h3/minimax_h3_handler.py
- [UNKNOWN] I found no documented universal minimum for a *trimmed edit* or evidence of a general “render long, then cut” creator rule; H3’s documented 4–15 seconds refers to generation windows. Page undated; accessed 2026-11-12. https://github.com/deepbeepmeep/Wan2GP/blob/main/models/minimax_h3/minimax_h3_handler.py

CHANGE TO OUR PLAN: None; retain `h3/schema_and_linter.py::MO-03` and `h3/v4_to_h3.py::TAIL_HANDLE=(24,47)`; 80 frames is the impact-edit floor.

CONFIDENCE: med

P2 RECOMMENDATION: Use natural-language motion stages and H3 camera terms; timecode shot cuts only, keep profile limits at 600–4000 characters pending E1, and do not impose 120–300 motion words.

EVIDENCE:

- [VERIFIED] H3’s guide timestamps later *shot cuts* and describes camera motion in natural English with motion type, amplitude, and speed; it gives no prompt word-count target. Guide snapshot Aug 6, 2026; accessed 2026-11-12. https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/ce18b0e8462a05d7dbf960e3e3a3517570f20b07/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- [UNKNOWN] The guide does not establish exact compliance with “at second 3” action beats inside one continuous shot. Page snapshot Aug 6, 2026; accessed 2026-11-12. https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/ce18b0e8462a05d7dbf960e3e3a3517570f20b07/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- [VERIFIED] H3 recommends `overall_soundscape` in 1–4 English sentences for ambience/action sounds, and `non_diegetic_music` in 1–3 sentences. Page snapshot Aug 6, 2026; accessed 2026-11-12. https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/ce18b0e8462a05d7dbf960e3e3a3517570f20b07/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- [INFERRED] Current Wan2GP H3 encoding tokenizes and appends the prompt without visible truncation or a character cap; actual context ceiling is unknown, and no separate H3 negative-prompt field was found. Page undated; accessed 2026-11-12. https://github.com/deepbeepmeep/Wan2GP/blob/main/models/minimax_h3/text_encoder.py
- [VERIFIED] MiniMax’s Hailuo-02/2.3 guide lists bracketed camera commands and a 2,000-character limit; Wan 2.2’s community guide recommends 60–200 words, under 100 from an image, and notes that its clips are silent. Neither limit transfers to H3. Mage guide updated Oct 26, 2026; MiniMax guide undated, both accessed 2026-11-12. https://github.com/MiniMax-AI/skills/blob/main/skills/frontend-dev/references/minimax-video-guide.md · https://www.mage.space/models/wan-video-v2-2/prompting-guide

CHANGE TO OUR PLAN: `research/IMPLEMENTATION_CHECKLIST_2026-11-12.md::V-06, PR-05, PR-09` — keep 600–4000 until E1; use 900–2600 only if E1 supports it; no hard motion-word or within-shot timestamp rule.

CONFIDENCE: med

P3 RECOMMENDATION: Keep SE as Reel 2’s default; run one matched S-vs-SE canary on a scale-reveal shot before making S the default.

EVIDENCE:

- [VERIFIED] Pinned Wan2GP notes record `"S"` as allowed and a start-only pipeline branch that adds no end image; the pin is bd1ff59, dated 2026-11-04. Local source notes; permalink: https://github.com/deepbeepmeep/Wan2GP/blob/bd1ff59/models/minimax_h3/pipeline.py
- [VERIFIED] MiniMax defines I2VA as developing forward from a first frame and FL2VA as connecting first and last frames. Guide snapshot Aug 6, 2026; accessed 2026-11-12. https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/ce18b0e8462a05d7dbf960e3e3a3517570f20b07/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- [INFERRED] With no end image, the end-anchor snap mechanism should not apply; that does not establish that identity drift is lower. Page snapshot Aug 6, 2026; accessed 2026-11-12. https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/ce18b0e8462a05d7dbf960e3e3a3517570f20b07/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- [VERIFIED] One Wan2GP issue reports isolated one-frame exposure flashes on first-frame H3 I2V; the reporter later said they disappeared at 24 fps. It is a single report, not a route comparison; opened Sep 17, 2026, updated Sep 21. https://github.com/deepbeepmeep/Wan2GP/issues/2330

CHANGE TO OUR PLAN: `h3/shot_mode.py::SHOT_MODE_S_ALLOW` stays gated; Reel 2 remains SE by default; run E3 as a same-prompt, same-seed, 24-fps, 107-frame S-vs-SE comparison.

CONFIDENCE: med

P4 RECOMMENDATION: Set burned captions to y=0.50–0.62, centered near 0.56; keep faces/key action above 0.48 and use platform-specific ad overlays as conservative organic previews.

EVIDENCE:

- [VERIFIED] Meta’s Reels ad guidance is 14% top, 35% bottom, 6% sides: on 1080×1920 that is 269 px, 672 px, and 65 px. Meta page undated; accessed 2026-11-12; figures cross-checked Oct 22, 2026. https://www.facebook.com/business/ads-guide/update/video/instagram-reels · https://terrads.com/glossary/safe-zone
- [VERIFIED] TikTok says safe-zone size varies by format, caption length, and add-ons; its current standard template measures 240 px top, 660 px bottom, 120 px sides, with a wider lower-right action rail. Official page last updated June 2026; template measured Aug 7, 2026. https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?lang=en-GB-5 · https://www.solidlabs.com/social-safe-zones
- [VERIFIED] Google’s Shorts-only ad guidance marks the top 10%, bottom 25%, and right 10% unsafe: 192 px, 480 px, and 108 px at 1080×1920. Page undated; accessed 2026-11-12. https://business.google.com/us/ad-solutions/youtube-ads/shorts-ads/
- [INFERRED] The current y=0.62–0.74 band partially enters Meta’s and TikTok’s reserved bottom zones; it stays above the Shorts-only bottom boundary, but wide text can meet TikTok’s right rail. Sources dated as above. https://terrads.com/glossary/safe-zone · https://www.solidlabs.com/social-safe-zones · https://business.google.com/us/ad-solutions/youtube-ads/shorts-ads/
- [UNKNOWN] The numeric guidance found is ad-specific; I found no universal official organic-post safe-zone values. Sources accessed 2026-11-12. https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?lang=en-GB-5 · https://support.google.com/google-ads/answer/13547298?hl=en

CHANGE TO OUR PLAN: `core/core.json::safe_zone_frac.caption_band=[0.50,0.62]`; revise `safe_zone_templates` to platform-specific ad values and use TikTok’s current template for its lower-right mask.

CONFIDENCE: med

P5 RECOMMENDATION: Keep −14 LUFS-I and ≤−1 dBTP as the shared master, warn above 11 LU LRA, and make the 0.3-second silence check a warning unless an unintentional gap is confirmed.

EVIDENCE:

- [VERIFIED] Meta says Reels/Stories playback uses contextual loudness management; its engineering note gives no upload LUFS target. Posted Apr 11, 2023. https://engineering.fb.com/2023/04/11/video-engineering/high-quality-audio-xhe-aac-codec-meta/
- [VERIFIED] YouTube’s Stable Volume feature balances quiet/loud playback continuously; the help page gives no delivery LUFS target. Page undated; accessed 2026-11-12. https://support.google.com/youtube/answer/14106294?co=GENIE.Platform%3DDesktop&hl=en
- [VERIFIED] TikTok’s commercial-content standard asks for clear, audible, synced sound without prolonged noise or distortion, with no LUFS target. Last updated May 2026. https://ads.tiktok.com/resources/help/article/about-tiktoks-content-quality-standard-for-creator-commercial-content?lang=en
- [VERIFIED] One author’s FFmpeg measurement of 135 videos from 20 accounts reports Instagram near −14 LUFS, TikTok median −21.2, and Shorts median −19.6; it is a small, non-independent sample. Posted ~Nov 11, 2026. https://www.reddit.com/r/VideoEditing/comments/1xe5pj6/i_measured_135_reels_tiktoks_and_shorts_instagram/

CHANGE TO OUR PLAN: `core/core.json::delivery.audio` — retain `lufs=-14.0`, `true_peak_db=-1.0`, `lra=11`; change `h3/gate_d_audio.py::check_no_silence` from hard fail to warning for >0.3 s below −50 dBFS, with an intentional-pause exemption.

CONFIDENCE: med

OPEN QUESTIONS FOR THE OWNER:

- Should organic exports use the conservative ad-safe zones, or should organic and paid exports have separate caption templates?
- Should intentional dramatic silence be tagged so audio QA can exempt it?
- Should 60-frame edits be allowed when the impact-result span still passes MO-03?