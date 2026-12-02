# Worked example: Reel 3 (Brahma asks Yoganidra; 121.667 s; drop 73.125 s)

Picture: HOOK 0-29.292 (narration), BUILD 29.292-73.125 (narration, quiet stretch 45.4-56.7), DROP 73.125-109.083 (reveal of the goddess on her lion; wordless climax 101.17-109.08, peak 101.167), OUTRO 109.083-121.667 (end card). Voice windows cover most of the reel (see the brief); busy parts go in the gaps.
Owner bans: flute, chants/sung hooks/shouts, phonk/808/cowbell, copying Reel 2. Liked: Reese riff, hard short techno kick that sits in the mix, bass-heavy, Anirudh-style mass energy.

## R1 diagnosis of the 2026-11-18 prompts (ACE_REEL3_PROMPTS_v4)
(a) four captions = one tag soup ("cinematic orchestral, strings, deep bass, hard kick") -> one default sound; (b) no tag skeleton -> no act changes in 122 s; (c) "no vocals, no flute" negations; (d) BPM 136-150 by habit; (e) use_cot_caption on; (f) one genre for four acts.

## Grid search (rules F2)
Tempos where the act cuts land within about 0.1 s of a bar line when the grid is anchored at 73.125 s: 153 (0.05 s), 120 (0.06 s), 93 (0.10 s), 126 (0.15 s). One tempo per direction.

## Shared tag plan (8 tags / 122 s = one per ~15 s)
Intro (hook start) / Verse (rest of hook, narration) / Build (build act) / Breakdown (quiet stretch 45-57 s) / Build (57-73 s) / Drop (73 s reveal) / Climax (101-109 s wordless peak) / Outro (109-122 s end card). Exact times are conformed in Ableton; the 0.417 s drop-outs are cut in the edit.

## Directions (axis values: lead / rhythm / tempo / mode / space)
| id | name | lead | rhythm | bpm | key | space |
|---|---|---|---|---|---|---|
| D1 | Iron-temple mass hero | electric violin with gamaka (bowed) | four-on-the-floor techno kick + thavil/kanjira | 120 | C# minor | modern hybrid trailer |
| D2 | Bronze ritual industrial (wildcard, no strings) | temple bells + sarangi (struck/bowed) | half-time toms + ghatam/mridangam | 93 | E minor (Phrygian) | industrial, stone reverb |
| D3 | Cosmic sitar drum and bass | sitar (plucked) | breakbeat + tabla -> DnB | 153 | F minor | deep space reverb |
| D4 | Bright goddess march (major) | santoor + unison horns (hammered/brass) | taiko march + tight kick | 126 | A major | 1970s film-score hall |

### D1 caption
Mass-hero action underscore for a goddess reveal, driven by a short punchy four-on-the-floor techno kick, thavil and kanjira rolls and a distorted Reese bass that growls under every bar. An electric violin with fast Carnatic gamaka bends carries a five-note hook, answered by staccato low brass stabs and chugging palm-muted guitar. Opens with a pulsing sub and ticking kanjira, sparse under the narration, builds with layered hand drums and string ostinato, explodes into full kick, bass and brass at the drop, then strips back to the violin alone. Modern hybrid trailer mix, tight low end, instrumental.
### D1 lyrics
[Intro - pulsing sub, ticking kanjira]
[Verse - sparse groove, violin answers in the gaps]
[Build - hand drums and string ostinato]
[Breakdown - kick drops out, low drone only]
[Build - rising toms, brass swells]
[Drop - full kick, Reese bass, brass hook]
[Climax - violin hook over everything]
[Outro - violin alone, fading]

### D2 caption
Dark ritual industrial score for a mythic summoning, built on slow heavy half-time toms, a struck clay ghatam and mridangam pattern, and a deep saturated sub drone. Bronze temple bells and tuned gongs, processed with metallic distortion, ring the hook while a bowed sarangi slides between long notes. Opens with a single bell and stone-courtyard echo, adds hand drums one by one under the narration, drops into crushing distorted toms and a grinding bass, then falls away to bells ringing out in silence. Industrial processing, wide stone reverb, instrumental.
### D2 lyrics
[Intro - single temple bell, stone echo]
[Verse - ghatam and mridangam, low drone]
[Build - hand drums layer one by one]
[Breakdown - bells and sarangi only]
[Build - toms gather, gongs swell]
[Drop - crushing distorted toms, grinding bass]
[Climax - bells and toms at full force]
[Outro - bells ring out into silence]

### D3 caption
Cosmic drum and bass score for a divine apparition, starting from a tanpura drone and floating granular pads, then a rolling broken breakbeat layered with fast tabla, and a deep moving Reese bass. A sitar carries the melody with ringing harmonics and quick meend slides, doubled at the climax by soaring high strings. Opens weightless and half-time under the narration, the breakbeat rolls in for the build, the drop hits as full-speed drum and bass with sitar riffs in the voice gaps, and ends on the sitar alone over the drone. Wide modern mix, deep space reverb, instrumental.
### D3 lyrics
[Intro - tanpura drone, granular pads]
[Verse - half-time pulse, sitar phrases]
[Build - breakbeat and tabla roll in]
[Breakdown - drone and sitar harmonics only]
[Build - snare roll, rising Reese bass]
[Drop - full-speed drum and bass, sitar riffs]
[Climax - high strings double the sitar]
[Outro - sitar alone over the drone]

### D4 caption
Triumphant devotional march for a goddess riding a lion, in a bright major mode, built on a taiko ensemble and a tight modern kick with marching snare rolls. A hammered santoor plays a fast shimmering ostinato while unison French horns and trombones state a proud four-note theme, with pizzicato strings bouncing underneath. Opens with solo santoor and soft frame drum, keeps the middle light under the narration, swells into full horns, taiko and kick at the reveal, then settles into warm cello and santoor at the end. Big hall reverb, 1970s film-score warmth, instrumental.
### D4 lyrics
[Intro - solo santoor, soft frame drum]
[Verse - light march, pizzicato strings]
[Build - taiko enters, snare rolls]
[Breakdown - santoor and pizzicato only]
[Build - horns gather, taiko swells]
[Drop - full horns, taiko and kick]
[Climax - horn theme at full power]
[Outro - warm cello and santoor]

## Fields (all directions)
duration 122, time_signature 4/4, bpm and key_scale from the table. Take A: use_cot_caption=false (exact caption); take B: default (LM may rewrite the caption). thinking on for both.
