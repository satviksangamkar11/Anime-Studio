# Reel 3 per-part generation (2026-11-19, round 3)

Owner: rounds 1-2 "still very shit"; generate DIFFERENT PARTS with separate API calls and join them, keeping the SAME FORMULA in every part.
Formula (same in every part): same bpm 130 (act cuts within 13/42 ms of a beat, grid anchored at the drop 73.125 s), same key E minor, 4/4; caption = [part opener sentence] + [part foundation sentence] + SHARED LEAD+HARMONY sentence + SHARED PRODUCTION sentence. Only the opener and foundation change with the act's energy.
Settings (guide v2, mode C): turbo, thinking on, all four fields set (no caption rewrite), wav, tags only, no [Intro] except part 1, no [Outro] except part 4 (so parts start and end full for joining).
Each part is generated longer than its window (lead-in + tail), then cut beat-aligned to the picture grid and joined (assemble_parts.py). Silent drop-outs from the section table are applied at 7.583, 72.708, 104.583, 108.667 s (0.417 s each).

SHARED LEAD+HARMONY: A full string section and bold French horns carry one memorable heroic theme over a lush, moving minor chord progression, with grand piano, warm synth pads and an electric violin answering each phrase.
SHARED PRODUCTION: Wide, dense, polished modern film-score mix.

## P1 HOOK (picture 0-29.292 s; generate 36 s)
Caption: Opening of a mass-hero devotional film score for a goddess's awakening, mysterious and expectant, growing steadily. Built on sustained low pads, soft taiko pulses and a deep sub bass swell. A full string section and bold French horns carry one memorable heroic theme over a lush, moving minor chord progression, with grand piano, warm synth pads and an electric violin answering each phrase. Wide, dense, polished modern film-score mix.
Tags:
[Intro - piano and strings state the theme]
[Verse - theme with pads and low taiko]
[Build - strings rise, drums grow]

## P2 BUILD (picture 29.292-73.125 s; generate 50 s)
Caption: Rising middle section of a mass-hero devotional film score, hypnotic and driving, tension climbing to a breaking point. Built on a short hard techno kick locked into a steady groove, a deep distorted bass and driving taiko and tom patterns. A full string section and bold French horns carry one memorable heroic theme over a lush, moving minor chord progression, with grand piano, warm synth pads and an electric violin answering each phrase. Wide, dense, polished modern film-score mix.
Tags:
[Verse - kick and bass lock in under the theme]
[Build - layers stack, horns join]
[Breakdown - piano and strings, chords move]
[Build - drums return, tension climbs]

## P3 DROP (picture 73.125-109.083 s; generate 44 s)
Caption: Climax of a mass-hero devotional film score, ferocious and triumphant, at full power. Built on a short hard techno kick, fast double-time breakbeat drums, thunderous taiko and a huge distorted bass. A full string section and bold French horns carry one memorable heroic theme over a lush, moving minor chord progression, with grand piano, warm synth pads and an electric violin answering each phrase. Wide, dense, polished modern film-score mix.
Tags:
[Drop - full orchestra and drums, main theme]
[Chorus - horns blast the theme, bigger chords]
[Climax - full power, every instrument]

## P4 OUTRO (picture 109.083-121.667 s; generate 20 s)
Caption: Ending of a mass-hero devotional film score, calm and reverent after the battle, resolving warmly. Built on soft sustained low strings, a gentle heartbeat taiko and a warm sub bass. A full string section and bold French horns carry one memorable heroic theme over a lush, moving minor chord progression, with grand piano, warm synth pads and an electric violin answering each phrase. Wide, dense, polished modern film-score mix.
Tags:
[Verse - piano and strings play the theme gently]
[Outro - warm final chord]
