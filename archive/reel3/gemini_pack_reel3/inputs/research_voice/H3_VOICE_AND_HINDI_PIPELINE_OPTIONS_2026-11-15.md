# H3 voice and Hindi pipeline options (2026-11-15)

## TL;DR
- Can H3 keep one voice across clips? NOT PROVEN. A shared reference clip should help timbre (INFERENCE), but nothing in our files or the web measures it. Test 3 clips first.
- Can H3 speak Hindi? NOT FOUND in official or local sources. Treat Hindi speech from H3 as unusable until tested.
- Can H3 follow OUR ready audio so mouths match? Yes in principle: soundtrack-kept mode S keeps our audio (handler code). Not wired in our runner yet; code change needed.
- Recommended order: (1) ElevenLabs voices for both languages, audio laid in post for the 16 closed-mouth units; (2) H3 with our audio in S mode only for the 5 speaking units, if the pilot passes; (3) H3 speaking English with a Hindi dubbing tool is the weakest option.

## 1. H3 voice consistency
Local code and plan (read):
- Standalone audio A / AB / ABD = voice reference (timbre); the words come from the prompt. Each audio needs at least 2 s. [LOCAL] minimax_h3_handler.py lines 1146-1151 (audio A is a reference unless S is set); PLAN_v5_MINIMAL_BLENDER lines 43-44.
- K = a reference video's own soundtrack used as voice reference; needs a Reference Video that has an audio stream. [LOCAL] handler lines 1185-1191; PLAN lines 44 and 41.
- S = soundtrack kept: our audio is kept in the final file and the model conditions on it. [LOCAL] handler lines 1146-1147; prompt rule at line 153: do not write the spoken words, add "speaking with natural lip movements synchronized", do not name the language.
- Audio reference total cap: 15 s (audio_reference_max_total_duration). [LOCAL] handler lines 471 and 883.
- Mickmumpitz (ComfyUI workflow) says a standalone audio does nothing for speech and that dialogue must ride on a video's audio. [LOCAL] REVERSE_ENGINEER_MICKMUMPITZ_1080 line 47. Wan2GP may differ: UNVERIFIED until the pilot (PLAN line 47).
- Official MiniMax model card or docs on voice consistency: NOT FOUND. Third-party pages say up to 9 images, 3 videos and 3 audio clips per request, and reference audio is used for voice matching. [WEB] https://runware.ai/minimax-h3 and https://comfy.org/workflows/46a303cbccf9-46a303cbccf9/ (marketing and reseller pages, not verified)
- Speech start time vs seed: PLAN line 58 says speech start moves with the seed, 1.3-3.0 s. [LOCAL] source of that number not stated in the plan; treat as a planning estimate until measured.
- Community tests of voice similarity across clips: NOT FOUND.

Answers:
- Does a reference audio clip fix timbre across clips? Unknown. Plausible (INFERENCE) if the same clip is passed to every shot. Test: 3 clips, same reference, same prompt, different seeds; judge by ear.
- Does speech start time vary with seed? Yes per our plan (1.3-3.0 s estimate). Fix: place the line in the shot with spare time before the line, or use a longer shot and trim.
- Does H3 follow our ready audio so mouths match? Mode S keeps our audio (code path exists). Whether the mouths match our audio is NOT tested. The pilot is planned on 016A.

## 2. Hindi tools and lip-sync fixers
Hindi speech from H3: NOT FOUND (no official or community evidence in our sources). Our pipeline plan does not depend on it.

Voice tools:
- ElevenLabs Dubbing: Hindi supported (code hi). Keeps timing, voice and background audio. No lip sync. Length matching not documented. Cost per minute on the automatic dubbing product; pricing page not read. [OFFICIAL] https://elevenlabs.io/docs/overview/capabilities/dubbing ; no lip-sync claim. [WEB] https://artlist.io/blog/new-eleven-labs-dubbing/
- ElevenLabs Speech-to-Speech (voice changer): Hindi support NOT FOUND for ElevenLabs. Runway's help page lists Hindi for its own speech-to-speech; that is not ElevenLabs. [WEB] https://help.runwayml.com/hc/en-us/articles/33505227741587-Supported-Languages-in-Generative-Audio
- ElevenLabs TTS with our saved voices (Multilingual v2): our registry already has Hindi voices for Brahma and Yoganidra, and the narrator. Cost: per character (credits; INFERENCE). Quality on our lines: unproven except the owner's ear check pending (registry).
- Sync.so: dubbing flow that uses an ElevenLabs voice and then runs lip sync; its launch post lists Hindi. Vendor claim. [WEB] https://sync.so/blog/introducing-ai-dubbing-in-sync
- Other hosted voice tools: NOT FOUND beyond the above with evidence.

Lip-sync fixers (for a video whose language changes):
- LatentSync (ByteDance): audio-conditioned latent diffusion lip sync; open weights; licence conflicts between sources (OpenRAIL++ vs Apache 2.0) so check the repository. Quality: better than Wav2Lip per the paper (self-report). Needs a GPU for local runs. [WEB] https://arxiv.org/pdf/2412.09262 ; licence [WEB] https://studio.aifilms.ai/blog/latentsync-1-6-musetalk-1-5-open-source-lip-sync-dubbing and https://sync.so/blog/what-is-latentsync
- Wav2Lip: classic baseline; accurate but blurry. [WEB] arXiv 2412.09262 (same paper, comparison section)
- MuseTalk: open weights, local GPU. [WEB] https://studio.aifilms.ai/blog/latentsync-1-6-musetalk-1-5-open-source-lip-sync-dubbing
- Hosted: ByteDance LipSync, Kling LipSync, PixVerse LipSync (cost per run; not priced here). [WEB] same AI FILMS page
- What they need: the video with a clear face, the new audio file, and for local tools a GPU. They keep the picture and change the mouth. They do not keep the original timing of the old speech.
- Independent head-to-head for multilingual dubbing: NOT FOUND.

## 3. Pipeline options (ranked)
Context: only 5 of 21 units show speaking mouths (011, 013, 014, 015A, 016A). The other 16 are closed-mouth and get no audio input (owner rule and plan).

1. Option C: ElevenLabs voice masters laid in post; closed-mouth units stay closed; speaking units loosely matched.
   - Voice consistency: high (one saved voice per character, same settings).
   - Hindi quality: ElevenLabs Multilingual v2, unproven on our lines (owner ear check pending).
   - Lip sync: none needed on 16 units; loose on 5 (visible mismatch risk on close-ups).
   - Cost: ElevenLabs credits only plus one H3 run per unit.
   - Risk: mismatch on the 5 speaking units if the mouth is visible; mitigate with framing (wide or off-screen speaker).
   - Steps: finish the timing tests (Part 3 tests 1-3); generate EN and HI masters; lay audio on the picture; check each speaking unit by eye.

2. Option A: ElevenLabs voice master for both languages fed to H3 as audio (S mode for lip sync; K only with a reference video that has audio).
   - Voice consistency: high (the audio is ours).
   - Hindi quality: same as option C.
   - Lip sync: best possible route; untested with H3 (pilot on 016A is planned).
   - Cost: ElevenLabs credits plus two H3 runs per speaking unit (EN and HI), or one run per language.
   - Risk: code change needed (PLAN S1: allow audio A / K / S and a reference video with audio); H3 may ignore timing; audio must be 2-15 s total; speech start varies with seed.
   - Steps: S1 code and tests; pilot on 016A with the stand-in voice (already in plan); then 011, 013, 014, 015A; owner ear check.

3. Option B: H3 speaks English (its own voice from the prompt); a voice tool converts or dubs Hindi.
   - Voice consistency: unknown (no test). This is the weakest on consistency.
   - Hindi quality: H3 Hindi NOT FOUND; dubbing tools (ElevenLabs dubbing) do not keep the mouth in sync.
   - Lip sync: needs a lip-sync fixer per Hindi speaking unit (LatentSync or sync.so class); extra cost and quality risk.
   - Cost: H3 run plus dubbing plus lip-sync per unit; highest.
   - Risk: highest. Also conflicts with the owner rule that voices come from ElevenLabs.
   - Steps: not recommended unless options A and C fail.

## 4. Decision inputs for the owner
- Pilot result on 016A (H3 S mode with our audio) decides between option A and option C for the 5 speaking units.
- If Hindi speech in H3 is needed later, a test is needed; none is in the plan.
- Owner rule (memory): sound effects come from H3; voices come from ElevenLabs. Option B breaks that rule.

## Gaps
- Official MiniMax H3 docs on voice consistency and Hindi: NOT FOUND.
- Community voice-similarity tests: NOT FOUND.
- Lip-sync quality for Hindi dubs: NOT FOUND (independent).
- Costs: per-run prices for lip-sync tools not read.
