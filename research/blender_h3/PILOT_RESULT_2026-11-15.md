# Reel 3 pilot result (one A100 session, 12 renders, 2026-11-15 21:07-23:34)
Run: director/colab_batches/reel3_all_in, results reel3_pack/results_all_in_run (clips/ rows 1-12, strips, mouth strips). Cost 16.65 units (162.13 -> 145.48), A100 6.73 units/h. All 12 renders ok. Clips carry an H3 SFX bed unless a kept soundtrack is used.

| row | unit | route / mode | verdict |
|---|---|---|---|
| 1 | 006A | sing8, none (sheets) | layout, camera, no leakage OK; Brahma shows 5 faces; painted/semi-real style |
| 2 | 016A | sing8, none | EXCELLENT: 4 arms, sword, lotus, eyes, third eye, lion, halo |
| 3 | 016A | sing8, KS | voice kept (corr 0.9997), mouth follows voice |
| 4 | 016A | sing8, AS | voice exact (corr 1.0), mouth follows voice |
| 5 | 014 | sing8, KS | beautiful close-up, voice kept (0.9998), mouth moves, loose sync |
| 6 | 014 | sing8, AS | same as KS, exact level |
| 7 | 014 | sing8, AS + preset soundscape | identical to row 6: soundscape wording does not matter |
| 8 | 013 | sing8, KS | staging excellent; blocky artifact on Brahma 3.7-4.5 s; mouth open at 5.7 s after speech |
| 9 | 013 | sing8, AS | as KS but mouth closes after speech, smaller artifact |
| 10 | 001 | sing8, none | gorgeous, layout + env faithful; painted/semi-real style |
| 11 | 006A | sing8, single-pose crops | same as row 1 (5 faces, same style): sheets are not the cause |
| 12 | 001 | pika6 (proven route) | flatter anime look, strong outlines, BUT environment drifts + black wisps |

## Decisions the run supports
- Singularity 8-step + one reference video WORKS on an A100 (never run before).
- Audio: use AS (audio_guide kept as soundtrack): exact audio, full level, no mux; KS works too but is no better. Mouth follows the voice loosely (not syllable-exact), closed in silence.
- Soundscape in kept-soundtrack prompts: "Soft natural ambience only." (wording makes no difference).
- English picture used for both finals (owner decision B): Hindi voice laid in post.
- Open: Brahma 5 faces (006A, seed 1051; 013 shows 2 in profile) needs seed/prompt tests; style choice sing8 (faithful env, semi-real) vs pika6 (anime outlines, env drifts); 013 face artifact at fast motion; Yoganidra loses white eyes/sword in the wide 013 shot.
## Infrastructure lessons
- Runner's local URL check (10 s) flaky on the GitHub CDN host from this PC (IPv6 dead, IPv4 hangs 1 in 5): add retries. Upload parts need retries. A100 503s are Colab capacity: spaced retries worked (try b4). Runner exited without stopping the session after the last fetch: stop it by hand (done).
- 6 manifest units still lack the sheet clause (003 004 005 006B 007 011).
