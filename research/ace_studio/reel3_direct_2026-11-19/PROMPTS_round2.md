# Reel 3 direct prompts, round 2 (2026-11-19)

Owner verdict on round 1: all 4 bad: "only drums and one single note, no other instruments, no chords, no emotion change".
Diagnosis (one line each):
- Captions asked for drones, pulses and "alone" sections: the model gave exactly that (drone + drums).
- Leads were rare instruments (nadaswaram, veena) that the training data barely has (0 of 200 templates): the model dropped them and kept the drums.
- No harmony was asked for: no chords, no progression, no melody hook, no emotional change.
- Tags said "alone", "drone", "pulse": thin sections by design.
Fix: harmony-first captions (chord progression, melody hook, emotional chord changes), well-known harmony instruments (string section, horns, piano, pads, choir-free), one Indian colour instrument only, dense full-band tags. Same host settings as round 1 (turbo, thinking on, all four fields, wav). Grid tempos from round 1 search: 130, 145, 160 (act cuts within 42 ms of a beat).

## E1: Hybrid orchestral mass-hero (130 BPM, E minor, seeds 3130, 4130)
Caption:
Emotional mass-hero hybrid orchestral score for a goddess's rise, full and melodic, with rich chord changes that move from sorrow to triumph. Built on a short hard techno kick, a deep distorted bass and driving taiko and tom grooves. A soaring string section and bold French horns carry a memorable heroic melody over a lush minor chord progression, with grand piano and warm synth pads filling the harmony and an electric violin answering each phrase. Opens soft with piano and strings, builds layer by layer, drops into a massive full-band climax, ends on a tender piano and strings resolution. Wide, dense, polished modern film-score mix.

## E2: Melodic cinematic drum and bass anthem (160 BPM, C minor, seeds 3160, 4160)
Caption:
Euphoric melodic drum and bass anthem with a cinematic heart, emotional and uplifting, with big chord changes and a singable instrumental hook. Built on fast rolling breakbeats, a tight punchy kick and a warm growling bass. Lush supersaw chords, a full string section and sparkling piano arpeggios carry a soaring lead melody, with a sitar playing a bright counter-melody between phrases. Opens with piano chords and strings, builds with rising filtered drums, drops into full-power drum and bass with the main theme, breaks down to emotional piano and strings, returns bigger, ends on a warm chord resolution. Bright, wide, festival-ready mix.

## E3: Grand devotional hybrid epic (145 BPM, G major, seeds 3145, 4145)
Caption:
Grand devotional hybrid epic for a goddess's triumph, joyful and powerful, with sweeping chord changes from hopeful major to dramatic minor and back. Built on a short hard kick, booming dhol and taiko patterns and a deep sub bass. A shehnai plays the main melody over a rich harmonium and string section chord progression, with bold brass swells and a grand piano doubling the theme. Opens with harmonium and strings, builds with rising brass and drums, explodes into a full celebratory climax, breaks down to piano and strings, returns with the full theme, ends on a majestic final chord. Big, warm, dense film-score mix.

## Tags (same skeleton for all three, 9 tags, one modifier each)
[Intro - piano and strings, gentle chords]
[Verse - main melody over full chords]
[Build - strings rise, chords climb]
[Breakdown - emotional piano and strings]
[Build - drums return, tension grows]
[Drop - full band with the main theme]
[Chorus - main theme, bigger chords]
[Climax - full power, every instrument]
[Outro - piano and strings resolve]
