# H3 audio modes with a reference video: official documentation check (2026-11-15)

Source: Wan2GP pinned commit bd1ff59, `models/minimax_h3/minimax_h3_handler.py` (the handler's own `deepy_infos` / user docs, lines 77-153, 242-245, 892-905, 1127-1146) and the shipped presets `shared/deepy/settings/gen_video_with_speech/*`.
Singularity V2 pruned (`defaults/minimax_h3_singularity_v2_pruned.json`) has architecture `minimax_h3_ref2va_pruned`, so it gets exactly the Ref2VA audio choices.

## What the docs say (Ref2VA, one reference video + reference images, video_prompt_type "IV-U")
| audio_prompt_type | meaning | output audio |
|---|---|---|
| "" | no audio input | H3 generates its own sound (our SFX bed) |
| A / AB / ABD | 1-3 audio files = voice/sound REFERENCES | H3 makes NEW audio that reuses the voice (not our exact take) |
| K / K1 | soundtrack of the reference video(s) (or up to 3 excerpts) = voice REFERENCE | new audio reusing that voice (not exact) |
| AS | `audio_guide` file = KEPT soundtrack; the video follows it | our file is the output audio when it covers the whole video |
| KS | the reference video's own audio track = KEPT soundtrack | our track inside the clip is the output audio |

- "If the soundtrack covers the whole video, WanGP uses the original audio in the final file. If it ends early, H3 generates the remaining sound." So pad the voice to the clip length (our unit_audio wavs are exactly render_frames/24 s).
- A kept soundtrack is not a reference: no `<Audio N>` label in the prompt, never mention an audio track or its language.
- For visible speech: name the speaker and write "speaking with natural lip movements synchronized" (or equivalent). Do NOT write the spoken words (no `<d>`); a written line makes H3 voice its own dialogue and the mouth stops following the soundtrack. Keep the action to speaking: smiles/gestures compete with the mouth. Exact lip sync is not guaranteed.
- Limits: one reference video keeps its first 15 s; reference videos at least 2 s; image+video count must cover audio REFERENCE count (A/K), not kept soundtracks.
- A reference video that carries audio is therefore allowed and useful: with KS the voice rides inside the Blender clip (the owner's idea). Our director's `check_refvideo` rejected any audio stream: that is the patch.

## Plan
- Patch (audio patch first): director accepts `audio_mode` none / AS / KS (A and K kept as optional voice-reference modes). AS embeds the wav as `audio_guide`; KS uses a muxed copy of the reference clip (voice inside). `check_refvideo` allows an audio stream only for KS/K.
- Pilot: 013 take 1 = KS, take 2 = AS (same prompt_audio, same images), so one run answers which kept-soundtrack route gives better mouth and exact voice.
