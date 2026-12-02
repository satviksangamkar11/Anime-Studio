# REEL 3 MUSIC: SOUND SELECTION GUIDELINES (for agent R3M-03, Haiku medium)

Written 2026-11-17 by the Fable planner. Guidelines only: nothing was run on audio, no file was chosen, nobody has listened.
Authority: ERRATA R3 > ERRATA R2 > SECTION TABLE > orders > plan body. This file adds the selection detail under them. Where the plan or the orders disagree with the tool source, THE TOOL SOURCE WINS and section 0 says so.

Short names: `ss` = `score/sound_select.py`, `si` = `score/sample_index.py`, `sb` = `score/stem_builder.py`, `eq` = `score/eq_plan.py`, B = `D:/aai work/anime_studio_merge`, S = `B/stories/kalika_puran_bhag1/reel3_score`, PBIBLE = `S/music_bible_r3_proposed.json`, INDEX3 = `B/research/sample_index_reel_libs_r3.json`.

Every number below is marked: **[RULE file:line]** = taken from a rule or the tool; **[PD]** = PLANNER DEFAULT (my proposal, not an owner rule; every PD is repeated in section 8 so the owner can change it). Pool counts were counted on the OLD index (`research/sample_index_reel_libs.json`, 15,216 files, no KSHMR Vol 3, no Ableton library) and are INDICATIVE only; step P2 recounts them on INDEX3.

---

## 0. TOOL FACTS THAT CHANGE THE JOB (tool wins; read before section 2)

| # | Fact (source) | Consequence for selection |
|---|---|---|
| T1 | `kw` only adds rank, at most +0.10 (`ss`:293, :326). It never filters. | "Words to REJECT" cannot be written in the blend. Rejects are done on a filtered copy of the index (step P3) and by post-checks. "Widen keywords" changes nothing: widening means `cats`, `kind` or `indian`. |
| T2 | The tool's ban list is 3 strings: lyric, vox phrase, words (`ss`:58). The old index holds 76 "mantra" names, 509 whole-word "Full", 776 "Fill", 144 "reverse", 80 "riser", 41 "swell". | All of section 3 must be enforced by the agent, not by the tool. |
| T3 | `indian: false` removes every file of the Dharma (Vol 5) and Indian Perc packs by PACK NAME (`ss`:188, :285). `indian: true` needs an instrument word: bansuri, flute, santoor, sitar, sarangi, tanpura, tabla, dhol, ghungroo, pakhawaj, shehnai; and is refused if the name has war horn, choir, hum, didgeridoo, cello, brass, baby piano (`si`:38-41, :132-137). | Each slot below states `true`, `false` or `null` on purpose. Horn, choir, brass, hum slots are `null` (errata R3 F3). |
| T4 | No file twice covers ALL 3 options of every slot, not only the chosen one (`ss`:384-388, :557, :578). | 94 active slots burn up to 282 distinct files. Scarce pools starve (step P2 budget). |
| T5 | Selection is greedy in section order (`ss`:510). C13, C15, C16 would get leftovers. | Priority passes (step P5): the 016C block is selected first. |
| T6 | One file per slot. A `hit` slot plays the SAME file at every `hit` event of its section (`ss`:352-353). | C04 (25.292 + 28.792), C09 (62.000 + 67.958), C11 (85.667 + 91.042) each use one hit file twice. The plan's logo "low D sub hit + bright struck D" cannot be two files in Tier A: one file (section 6, K1). |
| T7 | C18's hit layer must be `kind: "sting"`: only that kind reads the `end_sting` event (`ss`:354-355). `kind: "hit"` there places nothing (the plan has no `hit` event in C18). | Blend C18 hit = sting. |
| T8 | Hits, stings and one-shots are cut HARD at the section end with no fade (`sb`:100-110 `place`, limit = section end, `sb`:445). | Decay rule per slot (section 2 "room" column). A file that still rings at the cut clicks. |
| T9 | A `oneshot` plays once at the section start (`ss`:348-349); tonal `false` means NO pitch shift (`ss`:240-251). A horn that the index detects as "D maj" would be shifted to F major if `tonal: true` (`ss`:217-230). | Horns stay `tonal: false`; the raw file must already be on D (f0 check by the agent, errata E16). |
| T10 | The key target cannot be chosen: a minor source goes to D minor, a major source to F major (`ss`:55, :217-230). | Mood (MU7) is a POST-CHECK on `target_key` per slot (step P7 check C9), followed by reject and re-run. |
| T11 | With `--blend`, `fill_empty_bass` is not run (`ss`:888-890). When called by hand it makes a beat PULSE: one 808 on every beat (`ss`:746, `kind: "pulse"`). `--fill-bass` also runs `fill_s3_pattern` and overwrites S3 (`ss`:857). | Never `--fill-bass`. The hand call is allowed only in pulsed sections (section 2 column "bass fallback"). |
| T12 | BPM in the index comes from the FILE NAME only (`si`:88-97); it is never measured. Loops need whole bars within 0.1 bar at the name BPM (`ss`:265-268). | The agent measures the grid of every chosen loop (check C4). |
| T13 | The builder high-passes by role: bed 180 Hz, chords 180 Hz, lead 250 Hz, perc 120 Hz (`eq`:119); bass is summed to mono (`sb`:466); under speech bass and hit keep only the band below 250 Hz (`sb`:157-159, `sb`:44). | A "low bed" below 180 Hz is filtered away (C14, BREATH2: section 6 K6). A low horn is heard through its harmonics above 250 Hz; its f0 is still checked on the raw file. |
| T14 | The default `--index` is the OLD index (`ss`:38). | Every command passes `--index` explicitly. |
| T15 | `write_board` rewrites SELECTION_BOARD.md on every run and on every `--set`; it keeps only a tail that starts with `## Mix measurements` (`ss`:607-651). | The orders' "add a column why this file" would be lost. The why lines go to a separate file `S/SELECTION_WHY.md` (tool wins over orders R3M-03 step 4). |
| T16 | Old index: 0 files named conch or tanpura; 1 bansuri; 10 santoor; 59 sitar; 247 flute; 111 tabla; 56 dhol; 8 taiko; 75 war horn. Bagal Bachha loops are 100 BPM: 2 of 144 pass the 12 % stretch at 120 (`ss`:45, :257-263). | "Conch" = a war horn that passes the horn test. "Tanpura-like drone" = a sustained drone bed that passes the bed test. Bagal Bachha supplies one-shots (pulse), not loops. |

BPM window at 120 [RULE `ss`:45, :257-263]: a file passes only if its name BPM is 107.2-136.3 (played as written) or 53.6-68.1 (counted double: half-time material). A file with no BPM in its name passes as `bed`, `pulse`, `oneshot`, `hit`, `sting`; it is refused as `loop` (`ss`:253-255).

---

## 1. SELECTION PHILOSOPHY (10 lines)

1. The score keeps a 2-minute viewer by CONTRAST, not loudness (SKILL rule 7; style study "Loud all the time; exhausting"). Every cue must sound different from its two neighbours in at least 2 of: bed family, drum family, lead instrument, brightness (centroid).
2. Style = Anirudh / Sai Abhyankkar hybrid (blot RULE 44, style study "Bottom line"): a hard modern beat + one live Indian sound + one fixed sound per character. Modern carries beat, bass, chords; Indian carries rhythm colour and lead (blot RULE 49(2)).
3. One tempo, 120 BPM, half-time feel (felt 60) in the slow cues; one key world, D minor home and F major for the warm cues C01, C05, C06, C07, C17 (plan c). No ragas (blot RULE 45).
4. Frame 0 is the sonic logo: one clean hit on D before the first word at 0.36 s (plan b LOGO-MAIN, F10). It must be the cleanest file of the reel.
5. Restraint, then release (style study "Restraint for menace", "Deity signature"): SHIVA at 8.000 and 109.083 is one cold held horn on D, nothing bright. The Goddess at 73.125 has weight and NO drum kit (SKILL rule 8).
6. One quiet melodic moment, C07 45.417-56.708: flute over a drone, no drums, no chords (style study "No emotional poignancy"; SKILL "Style").
7. The re-hook at 62.000 (inside the 45-60 % window, plan d) must be heard as a NEW event: groove + flute + low hit enter together, prepared by the pickup hit at 61.500.
8. ONE peak only, 101.167 (plan d, SKILL rule 7): the densest, widest, loudest files of the reel go to C13 and nowhere else. The answer at 107.000 is the same family, 3 dB lower (plan d).
9. The roar 105.000-106.800 belongs to the picture: music is silent before it and only sub during it (plan F7). The end stays unresolved and closes with one sting at 121.208 (SKILL rule 6).
10. Strictness: a slot left EMPTY is better than a slot filled with an off-key, wordy, clipped or film-like file (orders R3M-03 STOP). Every pass is a measured number in a written file, never an opinion (MU4, MU11, blot RULE 49(5)).

---

## 2. BRIEFS

### 2.1 Common rules for every slot

| Rule | Number | Source |
|---|---|---|
| Key | tonal slots: conformed audio measures exactly `D min` or `F maj`, else dropped; shift at most 3 semitones | `ss`:46, :217-230, :563-572; blot RULE 48 |
| Index key is a hint | the agent re-measures the key of the CONFORMED file itself (check C2) | blot RULE 48 "stems re-measured" |
| Tuning | one-shots with a pitch: f0 within 20 cents of D; loops and beds: tuning offset within 20 cents | errata E16 / orders R3M-03 step 2 (one-shots); [PD] for loops |
| Tempo | stretch at most 12 %, half/double feel allowed; preferred at most 8 % for tonal loops (rank only) | `ss`:45, :257-263; [PD] preference |
| Loop length | whole bars within 0.1 bar; preferred within 0.03 bar; loop cycle not longer than its section | `ss`:265-268; [PD] |
| One-shot length | at least as long as the section it plays alone in | errata E16, `sb`:443-445 |
| Clipping | peak below 0.999 | `ss`:549 |
| No file twice | across all options of all slots | `ss`:384-388 |
| Words | no lyrics, words, mantra, spoken, phrase | blot RULE 48, RULE 49(2), plan g.9 |
| Risers | none: no riser, sweep, uplifter, swell, reverse | blot RULE 64(3), MU5, plan g.1 |
| Stereo | file left/right correlation at least 0.35; bass files at least 0.90 or mono | plan F6 (mix rule) applied per file [PD] |
| Under speech | the 1-4 kHz energy share (`mid` of `ss.measure`) at most 0.25 for bed, chords, indian_perc in sections with a voice window | SKILL rule 2; number [PD] |

### 2.2 Archetypes (literal blend values; copy them, change only what the slot row says)

`density` = target onsets per second measured by `ss.measure` (`ss`:427-431). `zone` = target spectral centroid range in Hz (`ss`:301-307). All beds: `kind: "bed"`, `tonal: true`, `density: 1.0`.

| Id | kind | cats | indian | tonal | density | zone | kw (rank only) | Character to pass | Reject (post-check) |
|---|---|---|---|---|---|---|---|---|---|
| BED-WARM | bed | pad, strings, texture | null | true | 1.0 | 250-1500 | warm, pad, strings, sustain, soft | sustained, no restart, soft top | onset rate above 1.5/s; crest above 14 dB [PD]; any "Fill" |
| BED-DARK | bed | texture, strings, pad | null | true | 1.0 | 180-900 | drone, dark, sustain, low | steady dark drone, nothing bright | centroid above 1100 Hz; animal, alarm, siren names |
| BED-HOLY | bed | vocal_chant, vocal_world, pad | null | true | 1.0 | 200-1500 | choir, hum, pad, holy, sustain | wordless choir or hum, held | chops, words (wordless test W1), onset rate above 1.5/s |
| BED-DRONE-TAPAS | bed | texture, instrument, pad | null | true | 1.0 | 180-900 | drone, tanpura, sustain, sitar | tanpura-like: steady, string buzz allowed, no melody | onset rate above 1.5/s; any phrase with more than 2 pitch classes moving |
| BED-THIN | bed | texture, pad | null | true | 1.0 | 180-600 | drone, low, dark, sub | flat level, NO attack in the first 100 ms | first-100-ms RMS more than 3 dB over the file RMS [PD] |
| GRV-HALF | loop | drum_loop | false | false | 2.5 | 500-3000 | half, cinematic, organic, tension, drum | drums only, half-time feel, kick on 1 | Full, SS, tops with synths; flatness test C6 fails |
| GRV-PULSE | loop | drum_loop | false | false | 4.0 | 800-4000 | kick, house, techno, drum | drums only, soft four-on-floor | as above |
| GRV-BIG | loop | drum_loop | false | false | 6.0 | 800-4500 | cinematic, epic, taiko, tom, orchestral, drum | big drums only, tom and taiko weight | as above; dance-drop character (plan g.13) |
| BASS-SUS | bed | bass_loop | null | true | 1.0 | 60-300 | sub, drone, dark, sustain | one held low note on D, steady | slides, plucks, reverse, any falling pitch |
| BASS-LOOP | loop | bass_loop | null | true | 3.0 | 60-400 | bass, sub, dark | one-bar or two-bar line that sits on D | Reverse, Slide, Shot names; SS allowed only if the name ends in Bass |
| CH-PAD | bed | pad, chord_loop, strings, piano | null | true | 1.0 | 300-2000 | pad, strings, chord, sustain | held chords, slow change | Fill, stab, arp, pluck |
| CH-LOOP | loop | chord_loop, arp | null | true | 3.0 | 500-3000 | chord, strings, arp, melodic | a 1-4 bar progression | Full, lead melody on top |
| PERC-TABLA-L | loop | perc, drum_loop | true | false | 4.0 | 600-4000 | tabla, loop | tabla loop, no kick in it | low share (below 120 Hz) above 0.15 when the groove is on (plan g.21) [PD] |
| PERC-DHOL-L | loop | perc, drum_loop | true | false | 4.5 | 400-3500 | dhol, loop | dhol loop | same; clear pitch outside D minor (check C7) |
| PERC-SOFT-P | pulse | perc, drum_oneshot | true | false | 1.0 | 300-2500 | tabla, soft, low | one soft tabla or dhol stroke, placed on every beat by the tool (`ss`:344-347) | ringing pitch outside D minor (check C7); length above 0.5 s |
| LEAD-PLUCK | loop | lead | null | true | 3.0 | 800-4000 | pluck, santoor, harp, kalimba | performed plucked phrase with a labelled key | synth lead, vocal, anything with words |
| LEAD-SITAR | bed | sitar | true | true | 3.0 | 800-4000 | sitar, phrase | performed sitar phrase | bends that end off the scale (check C2 fails) |
| LEAD-FLUTE | bed | flute | true | true | 1.5 | 900-4000 | bansuri, flute, breath | performed flute phrase, breathy, slow | fast runs: onset rate above 4/s [PD] |
| HORN-D | oneshot | war_horn, brass | null | false | 1.0 | 250-1500 | war, horn, low | one held low horn note on D, no melody, no swell-in | f0 not D within 20 cents; shorter than the section; "Swell", "Loop", "Alarm", trumpet stacks |
| VOX-WORDLESS | bed | vocal_world, vocal_chant | null | true | 1.5 | 500-3500 | female, call, hum, aah | one wordless female phrase or held call | any recognised word (test W1); male shout; chop |
| HIT-LOW | hit | impact, sub_drop | null | false | 0.0 | 60-400 | low, sub, boom, hit | short low boom, energy below 250 Hz | onset later than 42 ms (check C8); bright crack; reverse intro |
| HIT-BIG | hit | impact | null | false | 0.0 | 60-800 | impact, boom, cinematic, hit | wide low impact with a controlled tail | same; tail longer than the room |
| STING | sting | impact, sub_drop | null | false | 0.0 | 60-600 | low, hit, sub, end | one short low hit, tail at most 0.445 s (plan d) | tail above 0.445 s; pitch not D (if pitched) |

Why these `indian` values (T3): groove `false` keeps the Indian packs out of the modern drum slot and saves the tabla and dhol loops for `indian_perc` (old index: 365 drum loops still pass). Bass, chords and beds are `null` because `false` would cut the keyed bass pool from 110 to 38 and the chord-loop pool from 161 to 101 (old index).

### 2.3 Slot table (23 sections, 94 active slots, 67 off)

Slot id = `S<row>-<layer>` (`ss`:359-360). "Mood key" = the `target_key` the chosen file must have (T10); "either" = D min or F maj both pass. "Room" = seconds from the placement to the section end (T8). "Bass fallback" = whether the hand call of `fill_empty_bass` may fill this slot (T11). Loop cycle = bars of the loop at 120 BPM (1 bar = 2.000 s).

**S1 C01 0.000-7.583 (warm F major, KAMA-RATI, logo). Must differ from C02 in everything.**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S1-bed | BED-WARM | warmest bed of the reel, centroid 400-1500 | F maj |
| S1-groove | GRV-HALF | density 2.5, light organic percussion; loop cycle 1, 2 or 4 bars (section = 3.79 bars) | - |
| S1-bass | BASS-SUS | sub pedal; bass fallback: yes | either |
| S1-chords | CH-PAD | cats piano, chord_loop, pad; kw piano, harp, warm | F maj |
| S1-indian_perc | PERC-SOFT-P | soft tabla stroke | - |
| S1-indian_lead | LEAD-PLUCK | bouncing F major pluck (KAMA-RATI); loop cycle at most 4 bars | F maj |
| S1-hit | HIT-BIG | THE LOGO: section 6 K1. Room 7.583 s | - |

**S2 DROP0 7.583-8.000: all 7 layers off (write `{}`).**

**S3 C02 8.000-13.292 (cold, SHIVA). Only 3 layers. Must be the darkest and emptiest cue of act HOOK.**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S3-bed | BED-DARK | zone 180-700; no pulse (no loop plays here, plan c.1) | D min |
| S3-bass | BASS-SUS | held sub D; bass fallback: NO (no pulse in this cue) | D min |
| S3-indian_lead | HORN-D | SHIVA horn: section 6 K2. Length at least 5.292 s | - |

**S4 C03 13.292-25.292 (worry, BRAHMA, 6 bars). Darker than C01, busier than C02.**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S4-bed | BED-DARK | kw strings, dark, tension | D min |
| S4-groove | GRV-HALF | half-time tension loop; cycle 1, 2 or 3 bars so that 6 bars close clean | - |
| S4-bass | BASS-LOOP | dark; bass fallback: yes | D min |
| S4-chords | CH-PAD | cats strings, chord_loop, pad; kw strings, tense, dark | D min |
| S4-indian_perc | PERC-TABLA-L | density 3.0 | - |
| S4-indian_lead | LEAD-SITAR | BRAHMA phrase; file at least 4 s [PD] so it repeats at most 3 times | D min |
| S4-hit | HIT-LOW | soft accent at 19.292 under no speech (gap 18.35-19.69); room 6.000 s | - |

**S5 C04 25.292-29.292 (feature, exactly 2 bars, music alone in the 4.84 s gap). Brighter and bigger than C03.**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S5-bed | BED-DARK | zone 200-1200 | D min |
| S5-groove | GRV-PULSE | bigger than S4-groove: density 5.0; cycle 1 or 2 bars only | - |
| S5-bass | BASS-LOOP | cycle 1 or 2 bars; bass fallback: yes | D min |
| S5-chords | CH-LOOP | arp; cats arp, chord_loop; density 4.0; cycle 1 or 2 bars | D min |
| S5-indian_perc | PERC-DHOL-L | dhol; cycle 1 or 2 bars; no festive major colour (MU7) | - |
| S5-indian_lead | LEAD-PLUCK | SAME pluck family as S1-indian_lead but a minor source (KAMA-RATI turned minor); cycle 1 or 2 bars | D min |
| S5-hit | HIT-LOW | one file plays at 25.292 AND 28.792 (T6); room of the second = 0.500 s: decay rule D1 with 0.50 s | - |

**S6 C05 29.292-36.292 (hope, bloom, YOGANIDRA seed, 3.5 bars). Lighter and brighter than C04.**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S6-bed | BED-HOLY | first holy bed (the seed); test W1 | F maj |
| S6-groove | GRV-PULSE | soft kick pulse, density 3.0; cycle 1 bar preferred (section ends on a half bar) | - |
| S6-bass | BASS-SUS | sub; bass fallback: yes | either |
| S6-chords | CH-PAD | warm F major | F maj |
| S6-indian_perc | PERC-SOFT-P | soft | - |
| S6-indian_lead | LEAD-FLUTE | bansuri, bright | F maj |
| S6-hit | HIT-LOW | soft bloom at 29.292: the softest hit of act HOOK/BUILD; room 7.000 s | - |

**S7 C06 36.292-45.417 (resolve, BRAHMA calmer, 4.56 bars: the last bar is short, plan R4).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S7-bed | BED-WARM | kw warm, pad | F maj |
| S7-groove | GRV-HALF | organic percussion; density 3.0; cycle 1 bar; among the 3 options prefer the one with the weakest second half bar (R4): record the RMS of beats 3-4 against beats 1-2 | - |
| S7-bass | BASS-LOOP | cycle 1 bar; bass fallback: yes | either |
| S7-chords | CH-PAD | warm | F maj |
| S7-indian_perc | PERC-TABLA-L | density 3.0; cycle 1 bar | - |
| S7-indian_lead | LEAD-SITAR | calmer than S4: density 2.0; different file, same instrument | either |

**S8 C07 45.417-56.708 (THE QUIET MOMENT, DAKSHA-TAPAS). Only 3 layers. No drums, no chords.**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S8-bed | BED-DRONE-TAPAS | the steadiest file of the reel: level change across the file at most 3 dB [PD] | either |
| S8-bass | BASS-SUS | soft sub; bass fallback: NO | either |
| S8-indian_lead | LEAD-FLUTE | section 6 K9. File at least 5.6 s [PD] (at most 2 plays in 11.292 s) | F maj |

**S9 C08 56.708-62.000 (climb begins, dark mountain, no kit).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S9-bed | BED-DARK | deepest drone; zone 180-600 | D min |
| S9-bass | BASS-SUS | bass fallback: yes | D min |
| S9-chords | CH-PAD | soft tense strings | D min |
| S9-indian_perc | PERC-SOFT-P | sparse soft tabla | - |
| S9-hit | HIT-LOW | pickup at 61.500; room 0.500 s: decay rule D1 with 0.50 s; softer than S10-hit | - |

**S10 C09 62.000-72.708 (RE-HOOK, prayer, 5.35 bars; cut on purpose by DROP1).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S10-bed | BED-HOLY | second holy bed; test W1 | D min |
| S10-groove | GRV-PULSE | soft kick pulse; section 6 K3 | - |
| S10-bass | BASS-LOOP | bass fallback: yes | D min |
| S10-chords | CH-PAD | epic strings, soft; cats strings, chord_loop | D min |
| S10-indian_perc | PERC-DHOL-L | cats and kw as PERC-TABLA-L if fewer than 6 dhol loops remain (step P2) | - |
| S10-indian_lead | LEAD-FLUTE | DAKSHA flute returns: SAME flute family as S8, different file, a minor source | D min |
| S10-hit | HIT-LOW | re-hook hit at 62.000 and accent at 67.958 (same file, T6); section 6 K3 | - |

**S11 DROP1 72.708-73.125: all off.**

**S12 C10 73.125-79.792 (the Goddess arrives: weight, NO groove, NO indian_perc).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S12-bed | BED-HOLY | choir or chant bed, the widest holy bed so far; test W1 | D min |
| S12-bass | BASS-SUS | deep sub; bass fallback: NO | D min |
| S12-chords | CH-PAD | sustained low brass or strings; cats strings, brass, pad; kw low, brass, sustain; zone 250-1200 | D min |
| S12-indian_lead | HORN-D | YOGANIDRA herald ("conch-like"): length at least 6.667 s; a DIFFERENT horn family from SHIVA's (higher: D3 147 Hz preferred where SHIVA is D2, or brighter centroid by at least 25 % [PD]) | - |
| S12-hit | HIT-BIG | low hit at 73.125 after DROP1: section 6 K4 | - |

**S13 C11 79.792-91.542 (intimate, long speech, v8 is near silent 84.9-86.3 and 89.9-92.2: the bed must never thin).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S13-bed | BED-HOLY | third holy bed, soft; longest silent run 0.10 s (plan 0.3, RULE 59(6)) | D min |
| S13-bass | BASS-SUS | bass fallback: yes (soft pulse fits) | D min |
| S13-chords | CH-PAD | soft dark pad | D min |
| S13-indian_perc | PERC-SOFT-P | very soft, the darkest stroke (lowest centroid) | - |
| S13-hit | HIT-LOW | soft bloom 85.667 and pickup 91.042 (same file, T6); room of the second 0.500 s: decay rule D1 with 0.50 s | - |

**S14 C12 91.542-100.750 (plea and promise: drums return and build).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S14-bed | BED-HOLY | fourth holy bed | D min |
| S14-groove | GRV-BIG | cinematic, density 4.5: clearly below S16-groove | - |
| S14-bass | BASS-LOOP | bass fallback: yes | D min |
| S14-chords | CH-LOOP | epic strings; cats strings, chord_loop; density 2.0 | D min |
| S14-indian_perc | PERC-DHOL-L | or tabla loop (step P2) | - |
| S14-hit | HIT-LOW | accent at 96.000; room 4.750 s | - |

**S15 BREATH2 100.750-101.167 (0.417 s, bed only; v8 is digitally silent here, so the file is fully exposed).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S15-bed | BED-THIN | section 6 K6. File at least 0.5 s; energy above 180 Hz (T13); no attack | D min |

**S16 C13 101.167-104.583 (THE PEAK, 1.71 bars; all 7 layers). The biggest file of each layer in the reel.**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S16-bed | BED-HOLY | the widest choir bed: zone 300-2000; correlation may go down to 0.35 | D min |
| S16-groove | GRV-BIG | taiko/epic; density 6.0; cycle 1 bar only (section is shorter than 2 bars) | - |
| S16-bass | BASS-LOOP | cycle 1 bar; bass fallback: yes | D min |
| S16-chords | CH-LOOP | full strings or brass; cats strings, brass, chord_loop; cycle 1 bar | D min |
| S16-indian_perc | PERC-DHOL-L | density 6.0; cycle 1 bar; kw dhol, taiko | - |
| S16-indian_lead | VOX-WORDLESS | section 6 K5; file between 2.0 and 3.4 s preferred [PD] | D min |
| S16-hit | HIT-BIG | PEAK hit: section 6 K5; room 3.417 s | - |

**S17 DROP3 104.583-105.000: all off.**

**S18 C14 105.000-107.000 (the roar alone).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S18-bed | BED-THIN | section 6 K6: energy share in 180-2000 Hz at most 0.10 [PD] | either |
| S18-bass | BASS-SUS | pure sub: energy share in 150-2000 Hz at most 0.10 [PD]; file at least 2.0 s; bass fallback: NO | D min |

**S19 C15 107.000-108.667 (the answer; ring-out, no pulse).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S19-bed | BED-HOLY | same family as S16-bed, different file | D min |
| S19-bass | BASS-SUS | bass fallback: NO | D min |
| S19-chords | CH-PAD | sustained epic chord; cats strings, brass, pad | D min |
| S19-indian_lead | VOX-WORDLESS | the voice alone after the roar; fallback HORN-D of the YOGANIDRA family (plan R5); file at most 1.667 s or decay rule D1 with 1.60 s | D min |
| S19-hit | HIT-BIG | answer hit at 107.000: section 6 K7; room 1.667 s: decay rule D1 with 1.60 s | - |

**S20 DROP4 108.667-109.083: all off.**

**S21 C16 109.083-113.667 (SHIVA again, the question). Only 3 layers.**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S21-bed | BED-DARK | cold drone, same family as S3-bed, different file | D min |
| S21-bass | BASS-SUS | sub D; bass fallback: NO | D min |
| S21-indian_lead | HORN-D | section 6 K8. Length at least 4.583 s | - |

**S22 C17 113.667-119.667 (closing, 3 bars, logo colour returns, unresolved).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S22-bed | BED-HOLY | soft; or BED-WARM if the holy pool is empty (plan R6) | F maj |
| S22-bass | BASS-SUS | bass fallback: NO | either |
| S22-chords | CH-PAD | sparse piano or harp; cats piano, chord_loop; density 1.0 | F maj |
| S22-indian_lead | LEAD-FLUTE | far bansuri: the darkest flute (lowest centroid of the flute options); density 1.0 | either |
| S22-hit | HIT-LOW | soft logo reprise at 113.667: SAME family as S1-hit, softer (plan b LOGO-MAIN); room 6.000 s | - |

**S23 C18 119.667-121.667 (tail + end sting).**

| Slot | Archetype | Deltas and extra checks | Mood key |
|---|---|---|---|
| S23-bed | BED-DARK | soft, no restart | D min |
| S23-bass | BASS-SUS | bass fallback: NO | D min |
| S23-hit | STING | `kind: "sting"` (T7): section 6 K10 | - |

Decay rule D1 [PD, from T8]: for a hit, sting or one-shot whose room is R seconds, the RMS of the window [R - 0.05, R] must be at least 30 dB under the file's loudest 50 ms window. A file that fails is not chosen; if all 3 options fail, write "CUT CLICK RISK" on the slot for the main session (the fix is a fade in `run_r3.py`, not a worse file).

---

## 3. HARD REJECT LIST

A file that matches any row is never an option. Rows marked INDEX are removed from the filtered index copy before the tool runs (step P3). Rows marked POST are checked on the 3 options after each run; a failing option path is added to `S/select/reject_paths.txt` and the pass is re-run.

| # | Reject | How it is tested | Where | Source |
|---|---|---|---|---|
| X1 | lyrics, words, mantra, spoken phrases, vocals with language | whole-word match in path or name: lyric, lyrics, word, words, mantra, spoken, phrase, speech, talk, rap, acapella, vox | INDEX | blot RULE 48, 49(2); plan g.9; `si`:44 |
| X2 | words inside a "wordless" vocal | test W1 on every chosen file with category vocal_chant or vocal_world | POST | plan b rules; SKILL rule 12 |
| X3 | risers, sweeps, uplifters, swells, reverse sounds | category `riser`, or whole word riser, sweep, uplifter, swell, reverse, build | INDEX | blot RULE 64(3), MU5, plan g.1 |
| X4 | "Full" mixed loops | whole word `full` in the name (also `[Full]`) | INDEX | blot RULE 64(4), MU6 |
| X5 | "SS" song-starter files in drum slots | whole word `SS` in the name of any option of a `groove` or `indian_perc` slot | POST | blot RULE 64(4), MU6 (the rule names groove slots only: scope kept, see Q3) |
| X6 | "Fill" files | whole word fill or fills in path or name | INDEX | blot RULE 64(3), MU5 (see Q4: the rule names pads; a global ban is a PD) |
| X7 | clipped files | peak at or above 0.999, or 3 or more consecutive samples at or above 0.999 | tool + POST | `ss`:549; second test [PD] |
| X8 | noisy files | noise floor: the quietest 10 % of 50 ms frames of a one-shot, hit or horn above -50 dBFS [PD] | POST | orders R3M-03 (clean files); number [PD] |
| X9 | pitched percussion outside D minor | check C7 | POST | plan g.20 |
| X10 | wrong key or tempo | checks C2, C3, C4 | tool + POST | blot RULE 48; `ss`:563-572 |
| X11 | anything with a film or song identity | name holds a film, song or artist title, "remake", "cover", "theme from"; folders "VIP Friends of KSHMR" and "Songstarters" in lead and vocal slots | INDEX (names) + POST (folders) | SKILL rule 12; guide section 6; style study "never sample an existing recording" |
| X12 | near duplicates | two options whose names differ only by a number or a suffix (Dry/Wet, 01/02) AND whose first 2 s correlate at 0.90 or more [PD] | POST | orders R3M-03; number [PD] |
| X13 | animal, alarm, siren, laugh, scream names in any tonal slot | whole word in the name | INDEX | plan g.13 (no comic hit); Reel 2 log picked "Animals - Buffalo" as a bed candidate |
| X14 | melodies from repitched one-shots; "low confidence" keys | a tonal option whose `index_key_confidence` is under the 25th percentile of the index [PD]; no `lead` slot of kind `pulse` or `oneshot` except HORN-D | POST | blot RULE 64(2), MU2 |
| X15 | init patches, stock-synth sketches | not a library audio file | - | blot RULE 48 |

Conflict settled here: orders R3M-03 step 3 bans names containing "vocal". The C13 and C15 voice slots and the holy beds need vocal folders. Decision: the "vocal" word in a FOLDER name is allowed for BED-HOLY and VOX-WORDLESS slots only, and only when test W1 passes; X1 stays for every slot.

Test W1 (wordless) [PD]: run the same recogniser as `B/reel3_results/_whisper_check.py` (faster_whisper, model already on disk; no download) on the conformed file with language `en`, then `hi`. PASS = no segment, or every segment has `no_speech_prob` at least 0.6. Any recognised word with segment `avg_logprob` above -1.0 = FAIL. If the model is not on disk: do not download; write "WORDLESS: NOT TESTED" on the slot and list it for the owner (it is then an owner listening item, not a pass).

---

## 4. STRICT PROCEDURE FOR R3M-03 (numbered; each step has a pass number)

Common: run from B in Git Bash; quote every path (they contain a space); never edit `score/`; scripts go to `S/select/` (Write/Edit tool, then `ast.parse`); log every step to PROJECT_LOG.md (orders common rule 3). Available Python: numpy, scipy, soundfile, faster_whisper. NOT installed: librosa, pyloudnorm (do not pip install).

**P0. Inputs exist.** PASS: `S/score_plan.json` has 23 sections; INDEX3 exists; `count` printed; at least 95 % of entries that have a tonal category (`si`:24-25) and `seconds >= 0.5` carry `detected_key`; sha256 of BIBLE and PBIBLE printed. STOP if INDEX3 is missing (never fall back to the old index, T14).

**P1. Write `S/blend_r3.json`.** Shape = `dense_blend_r2.json`: `{"plan": "...", "layers": [7 names], "sections": [23 objects]}`. Each object holds only the ACTIVE layers of that row of section 2.3 with the archetype's literal values plus the deltas; `note` = the motif or cue name. Silent sections are `{}`. PASS: `ss.parse_blend` loads it without error (`ss`:154-179; `indian: null` is accepted, errata R3 F3); 23 sections; 94 specs; layer counts bed 19, groove 8, bass 18, chords 13, indian_perc 10, indian_lead 13, hit 13; every section's active layers equal the SECTION TABLE row; S23-hit kind is `sting`.

**P2. Pool budget (dry count, no audio).** `S/select/pool_count.py`: for every active slot count the INDEX3 entries with `ss.passes_filter(e, spec, spec["indian"])` and `ss.conform_plan(e, spec, 120.0) is not None`; write `S/select/POOL_BUDGET.md` (slot, candidates, and per archetype: candidates against demand = 3 x slots). PASS per archetype: candidates at least 2 x demand. Old-index indication (will change):

| Pool | Slots x 3 | Old-index candidates | Risk |
|---|---|---|---|
| groove drum loops (`false`) | 24 | 365 | none |
| tabla + dhol loops (`true`) | 18 | 39 (tabla 31, dhol 8) | HIGH: dhol loops serve at most 2 slots |
| tabla/dhol one-shots, pulse (`true`) | 12 | 169 | none |
| keyed bass loops (`null`) | 18 | 110 before the key check (Reel 2 log: about 4 of 5 dropped) | HIGH |
| sustained bass beds (`null`) | 36 | 216 before the key check | HIGH: chroma is blind below 65 Hz (blot RULE 49(3)) |
| sitar phrases, bed (`true`) | 6 | 18 | medium |
| flute phrases, bed (`true`) | 12 | 81 | low |
| plucked loops, cat lead (`null`) | 6 | recount | unknown |
| D horns at least 5.3 s (name says D) | 9 | 14 | medium (f0 not yet measured) |
| choir / hum beds in D min or F maj | 24 | 63 (choir 21, hum 42) | medium |
| impacts and sub drops | 39 | 188 before checks C8 and D1 | medium |

A slot with 0 candidates is REPORTED now (errata R3 F3), before any run. If a HIGH pool is under demand, apply the widening ladder P6 to the blend now and recount once.

**P3. Filtered index.** `S/select/make_index.py` copies INDEX3 to `S/select/index_pass<k>.json` minus (a) every INDEX row of section 3 (whole-word matching: `(?<![a-z])word(?![a-z])`, underscores read as spaces), (b) every path in `S/select/reject_paths.txt`, (c) every option path already taken by an earlier pass, (d) pre-qualification: war_horn and brass entries of at least 4.583 s are kept only if check C3 passes (f0 on D within 20 cents); impact and sub_drop entries are kept only if check C8 passes. INDEX3 itself is never changed. PASS: counts removed per rule printed; 0 entries left that match X1, X3, X4, X6, X13.

**P4. Dry run of one slot.** Run pass A (P5) once and read the log: every active slot prints "`<slot>: N candidates measured M`" (`ss`:553). PASS: no active slot shows 0 candidates.

**P5. Priority passes (T5).** Each pass uses a blend copy in which only that pass's sections are filled (all other sections `{}`), its own index (P3 rule c) and its own out-dir. Command per pass:
`python -m score.sound_select --blend "S/select/blend_pass<k>.json" --plan "S/score_plan.json" --bible "S/music_bible_r3_proposed.json" --index "S/select/index_pass<k>.json" --out-dir "S/select/pass<k>" > "S/select/pass<k>.log" 2>&1` (flags: `ss`:828-836; print the exit code; exit 2 = blend and plan length differ, `ss`:880-882).
- Pass A = S16, S18, S19 (C13, C14, C15: the 016C block).
- Pass B = S1, S3, S8, S10, S12, S21, S23 (logo, SHIVA twice, quiet moment, re-hook, Goddess, sting).
- Pass C = all remaining sections.
After each pass run P7 on its options; add failures to `reject_paths.txt`; re-run that pass. At most 3 re-runs per pass, then the widening ladder P6, then EMPTY. Never `--fill-bass` (T11).
Then `S/select/merge.py` builds `S/sound/selection.json` = the pass C selection with the slots of sections in pass A and B replaced by those passes' slot objects (same slot ids, since all blends have 23 sections), copies their snippet mp3 files into `S/sound/snippets/`, and the board is rebuilt by `python -m score.sound_select --set S1-bed=<its chosen rank> --out-dir "S/sound"` (a no-change `--set` rewrites the board, `ss`:864-873). PASS: `python -m score.sound_select --recheck --bible "S/music_bible_r3_proposed.json" --plan "S/score_plan.json" --out-dir "S/sound"` prints `errors 0` (`ss`:842-852); slots 161; warnings are only INDIAN_LAYER_ABSENT (Option B, errata R2 R2).

**P6. Widening ladder (only when a slot has fewer than 3 options after its re-runs; one step at a time, recount after each; write every step into SELECTION_WHY.md).**
1. `cats`: add the next category of the same role (bed: + strings, + texture; chords: + piano, + strings; lead flute: + instrument with `indian: true`; sitar: + instrument with `indian: true`; holy bed: + pad, + strings (plan R6); hit: + sub_drop).
2. `kind`: loop -> bed for a lead or bass phrase without a name BPM; indian_perc loop -> PERC-SOFT-P pulse (allowed in every section that has indian_perc).
3. `indian`: `true` -> `null` ONLY on indian_lead plucks (LEAD-PLUCK is already `null`); never on indian_perc, sitar or flute slots (blot RULE 49(2): Indian slots take only instrument-word files). `false` -> `null` on groove is NOT allowed (it would take the tabla loops).
4. Bass only: the hand call `ss.fill_empty_bass(sel, entries, snip_dir=...)` from `S/select/fill_bass.py` (errata E9), only for slots marked "bass fallback: yes"; for the others the slot stays EMPTY.
5. Vocal only (plan R5): VOX-WORDLESS -> BED-HOLY hum -> HORN-D of the YOGANIDRA family. Record it in MOTIF_MAP.md.
Never widened: the key rule, the 3-semitone shift, the 12 % stretch, the 20-cent rule, the wordless test, any row of section 3. After the ladder: EMPTY, recorded, reported.

**P7. Measure every option (3 per slot), on the CONFORMED audio** (`ss.conform_audio(path, stretch, shift)`, `ss`:453-461). Script `S/select/measure_slots.py` writes `S/select/measure_slots.json` (one record per option, raw numbers) and a PASS/FAIL per check. Measured, never listened.

| Check | What | How (numpy/scipy only) | PASS |
|---|---|---|---|
| C1 | file facts | `sf.info`: sr, channels, seconds | readable; seconds meet the slot's length rule |
| C2 | key (tonal slots) | `score.key_estimate.estimate_key` on up to 30 s of the conformed mono | key equals the slot's `target_key`; confidence at or above the 25th percentile of INDEX3 `detected_confidence` [PD]; `target_key` equals the slot's Mood key |
| C2b | tuning in cents (tonal loops and beds) | 16384-point FFT frames, the 5 strongest peaks per frame between 100 and 2000 Hz with parabolic interpolation, deviation from the nearest equal-tempered note (A = 440), median over frames | absolute value at most 20 cents [PD]. If the script cannot produce a stable number (spread above 15 cents), write "cents: not measured", never PASS |
| C3 | f0 of pitched one-shots (horns, pitched hits, sub one-shots) | `ss.estimate_f0` (first 1 s, 30-200 Hz, `ss`:670-686) on the raw file | cents to the nearest of D1 36.71, D2 73.42, D3 146.83 Hz at most 20 (errata E16). `None` = FAIL for HORN-D |
| C4 | tempo of loops | onset envelope (spectral flux as in `ss.measure`), median distance of onsets to the 0.25 s grid over the conformed loop; bars = seconds x feel / 240 | grid deviation at most 30 ms [PD]; bar error at most 0.1 (`ss`:267), recorded; stretch error at most 12 % |
| C5 | level | peak dBFS, RMS dBFS, crest = peak - RMS | peak under 0.999; beds crest at most 14 dB; hits crest at least 12 dB [PD] |
| C6 | drums only (groove, indian_perc) | spectral flatness (geometric / arithmetic mean of the power spectrum, 200-8000 Hz, median over frames) and `estimate_key` confidence | flatness at least 0.10 [PD] AND key confidence under the 75th percentile of the index (no clear chord inside the drum file); MU6 |
| C7 | pitched percussion | `ss.estimate_f0` extended to 60-400 Hz on the loudest 0.3 s; if a pitch is found with autocorrelation peak at least 0.5 | pitch class is one of D E F G A Bb C within 30 cents, else FAIL (plan g.20) [PD numbers] |
| C8 | hit onset | time of the loudest 10 ms RMS window from the file start | at most 42 ms (one frame, plan F10); logo, 73.125, 101.167, 107.000 and sting: at most 20 ms [PD] |
| C9 | spectrum | centroid, `low` (below 120 Hz share), `mid` (1-4 kHz share) from `ss.measure` (`ss`:409-432); band shares 150-2000 Hz and above 180 Hz for S15, S18 | centroid inside [0.8 x zone low, 1.25 x zone high] [PD]; the slot's share limits |
| C10 | stereo | left/right correlation over the conformed file; mono-fold loss in dB | correlation at least 0.35; bass at least 0.90; fold loss at most 3 dB (plan F6) |
| C11 | noise floor and silence | 50 ms frames: 10th percentile RMS; share of frames under -45 dBFS; longest run under -45 dBFS | one-shots: floor at most -50 dBFS; beds: silent share at most 5 % and longest run at most 0.20 s [PD] (plan F8 allows no span above 0.45 s); loops: silent share at most 40 % |
| C12 | decay (T8) | rule D1 with the slot's room | at least 30 dB down at the cut |
| C13 | density | `onset` of `ss.measure` | within a factor 2 of the slot's `density` [PD] |
| C14 | names | section 3 rows by regex on name and path | no match |
| W1 | wordless | section 3 | PASS, or "NOT TESTED" (listed) |

**P8. Rank and choose.** Among the options that pass EVERY check of P7: (1) smallest absolute shift; (2) smallest stretch error; (3) highest tool `score` (`ss`:310-331); (4) the slot's contrast rule of section 2.3 ("differs from", "same family as"). The tool's own rank 1 is NOT automatically the choice. Set the choice with `--set SLOT=RANK` (one command, several `--set` allowed), then `--recheck`. A slot with 1 or 2 passing options keeps them and is listed as "short shortlist". A slot with 0 passing options is set to EMPTY: edit nothing by hand in selection.json; add the 3 paths to `reject_paths.txt`, re-run the pass (P5), ladder (P6), and if still 0 leave the tool's `status: empty`.

**P9. Why lines and boards.** `S/SELECTION_WHY.md`: one row per active slot: slot, section, chosen file, rank, the measured numbers (key, cents, shift, stretch, bar error, peak, RMS, crest, centroid, correlation), which checks passed, and ONE sentence "why this file" that names the brief it meets and what it must differ from. Then the candidate shortlist: the 3 option files with their snippet paths (`S/sound/snippets/<slot>_<rank>.mp3`, 6 s, conformed, `ss`:435-445) so the owner can swap by listening with `--set`. `S/sound/SELECTION_BOARD.md` is the tool's file, untouched by hand (T15). `S/MOTIF_MAP.md`: per motif of plan b: slots, files, Tier A sound, what is transformed on return, and every fallback taken. Start `S/sample_log.json` (file, pack, layer, cue, time; guide section 6). End every report with "nobody has listened" (blot RULE 64(7)).

**P10. Kick flavour note** for R3M-04a (orders step 4, errata E17): list which sections have an active groove with a kick (expected acts HOOK, BUILD, DROP) in SELECTION_WHY.md.

---

## 5. ACCEPTANCE CHECKLIST (ticked by the main session from written files) AND STOP LIST

| # | Item | File | Number to read |
|---|---|---|---|
| A1 | blend shape | `S/blend_r3.json` | 23 sections; 94 specs; counts 19/8/18/13/10/13/13; S23-hit kind `sting`; S2, S11, S17, S20 are `{}` |
| A2 | right index | pass logs, `POOL_BUDGET.md` | every command line shows `--index`; INDEX3 count printed; old index never named |
| A3 | filtered index | `S/select/index_pass*.json` | 0 names matching X1, X3, X4, X6, X13 (regex count printed) |
| A4 | rule check | `--recheck` output | `errors 0`; slots 161; only INDIAN_LAYER_ABSENT warnings |
| A5 | no file twice | `selection.json` | number of distinct option paths = number of options |
| A6 | every active slot | `selection.json`, `SELECTION_WHY.md` | 94 rows: each has a chosen file that passed ALL checks, or EMPTY with the ladder steps tried |
| A7 | key | `measure_slots.json` | every chosen tonal file: key = `D min` or `F maj`, = Mood key; shift at most 3; cents at most 20 or "not measured" listed |
| A8 | tempo | same | every chosen loop: stretch error at most 0.12; bar error at most 0.10; grid deviation at most 30 ms |
| A9 | horns | same | S3, S12, S21: f0 cents at most 20 from D; seconds at least 5.292, 6.667, 4.583 |
| A10 | hits | same | 13 hit slots: onset at most 42 ms (5 key hits at most 20 ms); decay D1 passed or "CUT CLICK RISK" listed |
| A11 | words | same + W1 output | 0 chosen files with a recognised word; every "NOT TESTED" listed |
| A12 | drums only | same | every groove and indian_perc choice: no `Full`, no `SS`; C6 passed |
| A13 | 016C block | same | S16 choices are the maximum of their layer (RMS or density) across the reel; S18 shares at most 0.10; S19-hit RMS at least 3 dB under S16-hit |
| A14 | bass fallback | `selection.json` | no `route: fallback` (`ss`:746-747) on S3, S8, S12, S18, S19, S21, S22, S23 |
| A15 | untouched | printed sha256 | BIBLE, PBIBLE, INDEX3, every `score/*.py` unchanged before/after |
| A16 | shortlist | `SELECTION_WHY.md`, `S/sound/snippets/` | 3 snippets per slot where 3 options exist; short shortlists listed |
| A17 | log | PROJECT_LOG.md | one line per step P0-P10 and per pass re-run |
| A18 | honesty | every report | "nobody has listened" |

STOP LIST (stop, write the problem, log FAIL, reply FAIL; orders common rule 11):
1. INDEX3 missing, unreadable, or under 95 % of tonal entries measured (P0).
2. `parse_blend` error or blend/plan length mismatch (exit 2).
3. `check_selection` error other than a fixable duplicate after 3 tries.
4. Any of the key slots K1-K10 (section 6) EMPTY after the ladder: stop BEFORE the stem build; the main session decides.
5. More than 9 of the 94 active slots EMPTY [PD] (about 10 %): the blend is wrong for the library; do not patch slot by slot.
6. A needed step would edit `score/`, the BIBLE, INDEX3 or a library folder.
7. Any wish to use `--fill-bass`, a riser, an off-key file, a file with words, or a download.
8. The recogniser for W1 would need a download.

---

## 6. PER-CUE RISK LIST (the places where one wrong file breaks the music)

| K | Where | What breaks | Extra checks (all must pass; else STOP 4) |
|---|---|---|---|
| K1 | Logo hit 0.000 (S1-hit) | a late or muddy hit masks the first word at 0.36 s; the series identity starts weak | onset at most 20 ms; 90 % of the energy inside the first 0.36 s is below 400 Hz or the RMS at 0.36 s is at least 12 dB under the peak window [PD]; if pitched: D within 20 cents; noise floor at most -50 dBFS; ONE file only (T6): the plan's "bright struck D" is Tier B (preset step, section 7) |
| K2 | SHIVA horn 8.000 (S3-indian_lead) | off-key horn is the most audible tuning fault (Reel 2 review, plan g.19); a short horn leaves 002S empty | f0 D within 20 cents; seconds at least 5.292; onset at most 42 ms (it enters 0.37 s before the voice); no vibrato melody: pitch drift over the file at most 30 cents [PD]; decay D1 at 5.292 s or "CUT CLICK RISK" |
| K3 | Re-hook 62.000 (S10 groove, flute, hit) | if C09 sounds like C08 plus drums the re-hook is not felt | S10-groove density at least 2 x the onset rate of S9-indian_perc; S10-hit onset at most 20 ms and louder (RMS of the first 0.2 s) than S9-hit by at least 3 dB [PD]; flute same family as S8, target D min; S10-hit energy below 250 Hz at least 70 % (67.958 lies near speech, SKILL rule 2) |
| K4 | Low hit 73.125 after DROP1 (S12-hit) | the Goddess's arrival must be weight, not a crack; voice starts 73.72 | onset at most 20 ms; energy below 250 Hz at least 70 % [PD]; RMS at 0.6 s at least 10 dB under the peak window; no pitched tone outside D; S12 has NO groove and NO indian_perc in the blend (SKILL rule 8) |
| K5 | PEAK 101.167 (S16, all layers) | the only elevation: a weak peak flattens the reel; a second peak elsewhere breaks SKILL rule 7 | S16-hit: onset at most 20 ms, the highest RMS of all 13 hit choices; S16-groove: the highest onset rate of all groove choices; S16-bed: the highest centroid of the holy beds; S16-indian_lead: W1 PASS, female, target D min, cents at most 20; all loops cycle 1 bar; no choice in any other section exceeds these maxima |
| K6 | BREATH2 100.750-101.167 and roar 105.000-106.800 (S15-bed, S18-bed, S18-bass) | v8 is digital silence at BREATH2: every artefact is heard; in the roar the music must stay out of 150-2000 Hz (plan F7: 10 dB under v8) | S15: no attack, energy above 180 Hz present (the builder cuts below 180 Hz, T13), level change across 0.417 s at most 2 dB. S18-bed: 180-2000 Hz share at most 0.10; S18-bass: 150-2000 Hz share at most 0.10, f0 on D1 or D2 within 20 cents, seconds at least 2.0, onset rate at most 1/s. Note for the main session: after the 180 Hz filter S18-bed is nearly silent, so S18-bass alone must fill the 2.0 s (plan F8). If S18-bass is EMPTY: STOP |
| K7 | Answer 107.000 (S19 hit, voice) | must answer the roar without being a second peak, and ring out clean before DROP4 at 108.667 | S19-hit RMS at least 3 dB under S16-hit (plan d); onset at most 20 ms; decay D1 with 1.60 s on hit AND voice; W1 PASS; same family as C13 (holy bed, voice) but different files |
| K8 | SHIVA horn 109.083 (S21-indian_lead) | must be heard as the SAME sound as 8.000; the tool forbids the same file (T4, T9) | a second horn that matches S3's: f0 same octave, within 20 cents of D; centroid within 15 % of S3's [PD]; same pack folder and name series where possible; seconds at least 4.583; listed for the owner (Q1) |
| K9 | Quiet moment 45.417-56.708 (S8 flute, drone) | a wrong flute or a restarting drone is exposed: nothing else plays | flute: target F maj, cents at most 20, shift at most 2 [PD], file at least 5.6 s, onset rate at most 4/s; drone: silent share 0, level change at most 3 dB, no "Fill"; nothing rhythmic in the blend for S8 |
| K10 | End sting 121.208 (S23-hit) | the last sound of the reel; cut hard at 121.667 and faded by the trim | onset at most 20 ms; decay D1 with 0.445 s (plan d tail); energy below 250 Hz at least 70 %; same family as S1-hit ("resolves to the logo D", plan section row C18); if pitched: D within 20 cents |

Also watch (not STOP items): S5-hit, S9-hit, S13-hit have 0.500 s of room (T8); S7-groove last short bar (plan R4); S13-bed must not thin (v8 near silent); the two files of each motif family (pluck S1/S5, sitar S4/S7, flute S6/S8/S10/S22, horn S3/S21) must match in centroid within 25 % [PD].

---

## 7. PRESET SHORTLIST PROCEDURE (Ableton pass, agent R3M-10; NOT part of R3M-03)

Why separate: `sound_select` reads audio files only; presets (Serum, Xfer, Ableton Wavetable / Operator / Drift / Meld / Analog, and the owner's own) make sound only inside Live. Nothing here starts before `S/ABLETON_GO.txt` exists and v9 is approved at M2 (orders R3M-10 gate). Tier B themes sit on their own mutable THEME tracks (plan b).

Roles to shortlist (one row per role; 3 presets each):

| Role | For | Character to find | Reject |
|---|---|---|---|
| PR-LOGO-STRUCK | LOGO-MAIN cell D4-A4-Bb4-A4 over D2 at 0.000; reprise 113.667 an octave lower | bright struck or plucked tone, fast attack (under 10 ms), decay under 1.5 s, clear pitch | pads, slow attacks, detuned unison, long delay tails |
| PR-KAMA-PLUCK | KAMA-RATI F4-A4-C5-A4 in C01; minor in C04 | golden pluck or santoor-like, short, bouncy | supersaw, formant, any arpeggiator on |
| PR-SHIVA-HORN | SHIVA D2+D3 held, step to Eb3 (the Eb exists only here) at 8.000 and 109.083 | low brass or conch-like horn, slow steady sustain, dark | vibrato deeper than 20 cents, pitch envelopes, bright saws |
| PR-BRAHMA-STR | BRAHMA D4-E4-F4-A4 in C03, C06 | sitar- or santoor-like plucked string, or a warm low brass per the bible | generic synth lead |
| PR-DAKSHA-FLUTE | DAKSHA-TAPAS A4-G4-F4-D4 in C07, C09, C17 | breathy flute-like lead, soft attack, no vibrato LFO synced to tempo | whistle leads, portamento above 100 ms |
| PR-YOGA-VOX | YOGANIDRA D4-F4-A4-D5-A4 in C13, C15 | wordless female "aah" or choir pad; formant allowed (blot RULE 45(2): a stand-in is marked TEMPORARY) | any preset with words or phrase samples |
| PR-YOGA-HORN | herald at 73.125 | conch-like horn, brighter than PR-SHIVA-HORN | same as PR-SHIVA-HORN |
| PR-SUB | bass support where Tier A is empty | mono sub with one mid harmonic (SKILL rule 11) | wide stereo bass, reese in quiet cues |

Steps for R3M-10 (each with a pass number):
1. `get_session_info` first; new Live set; clock mode 60 BPM (SKILL "Tempo"). List presets only through `get_browser_tree` / `get_browser_items_at_path` / `list_external_plugins`; write the lists to `S/ableton/preset_lists/`. PASS: lists on disk; nothing loaded yet.
2. Shortlist by NAME and folder: up to 10 candidates per role. Reject by name: Init, Default, Basic, Template, any preset whose name holds a film, song or artist title (X11), any "arp", "seq", "gate", "riser", "sweep" (blot RULE 64(3); clock mode forbids tempo-synced motion, plan g.18).
3. Audition by RENDER, never by ear and never by fader: load one candidate on a scratch MIDI track, play the role's note cell once (plus a held D for 4 s), record or export to `S/ableton/preset_audition/<ROLE>__<preset name>__r1.wav` (never replaced, blot RULE 50(2)). Read levels from the written file (MU4).
4. Measure each render with the same script as P7: f0 of the held D within 10 cents [PD] (a preset has no excuse to be detuned); every note of the cell within 20 cents; attack time; decay time; centroid; correlation at least 0.35 (sub: mono); no motion at a tempo-synced rate (the level envelope of the held D has no periodic component at 0.25, 0.5 or 1.0 s above 1 dB [PD]); peak under 0.999; noise floor at most -60 dBFS.
5. Keep the best 3 per role that pass all of step 4; write `S/ableton/PRESET_SHORTLIST.md`: role, motif, cue times, preset name, device, browser path or uri, the measured numbers, one "why" sentence, rank. Naming on the track: `THEME_<MOTIF>_<ROLE>__<preset name>`. The owner picks by listening to the three renders.
6. Macros: for Serum presets Macros 1-4 are brightness, motion, width, space (SKILL step 6); a preset without routed macros is listed "macros missing", not rejected.
7. `score.harmony_check` on the Tier B notes before the owner hears them (blot RULE 48, 49(4)).
8. MASTER RULE (blot RULE 67; orders common rule 14): before ANY export of the mix, the Master channel carries FabFilter Pro-L 2 with the owner's saved preset `master l2.vstpreset` (browser path `plugins/VST3/FabFilter/Pro-L 2/master l2.vstpreset`) as the LAST device; never another limiter, never edited. AbletonMCP cannot address Master: it needs the owner's computer-use approval; without it STOP. Proof (screenshot or readback) goes into `S/MIX_PLAN.md` before the export. The single-preset audition renders of step 3 are also made through the Master with Pro-L 2 in place, so the numbers match the delivery chain; if Pro-L 2 is not yet loaded, step 3 does not start.
9. STOP: no `ABLETON_GO.txt`; a dialog needs the owner (MU15); a preset needs a download or a licence prompt; fewer than 1 passing preset for PR-SHIVA-HORN or PR-LOGO-STRUCK.

---

## 8. QUESTIONS THE FILES DO NOT ANSWER (for the owner) AND ALL PLANNER DEFAULTS

Questions:
- Q1. SHIVA horn: plan b says "016B: same horn" as 002S, but the tool forbids one file in two slots (`ss`:384-388). Default: two matched D horns (K8). Do you want the identical file (it needs a small copy of the tool in S, as errata R2 R2 allows for another case)?
- Q2. Logo: the plan wants a low D sub hit PLUS a bright struck D at 0.000; Tier A can place one file in the hit slot (T6). Default: one low clean hit in v9, the struck D arrives with Tier B. Acceptable for v9?
- Q3. "SS" song-starter stems: RULE 64(4) and MU6 ban them in groove slots. Are SS stems that are a single instrument (for example "... SS - Ganges - Bass") allowed in bass and chord slots? Default: yes (they are most of the keyed bass and chord material).
- Q4. "Fill": RULE 64(3) and MU5 name PADS. Default here: every Fill file is removed, drums too (776 files in the old index). Too strict?
- Q5. Bagal Bachha (100 BPM) cannot be looped at 120 (T16). Default: its one-shots only. Or should the two folk-feel cues (C04, C09) get a 100 BPM-derived loop by another route?
- Q6. There is no file named conch or tanpura in the old index. Default: war horn on D as "conch-like", a sustained drone as "tanpura-like". Does KSHMR Vol 3 or the Ableton library hold a real one you want used by name?
- Q7. The wordless female voice (C13, C15): is a hum or an "aah" with a clear vowel enough, or must it be a sung phrase? And is a choir BED under narration (C05, C09-C12, C17) acceptable to you as "no human-voice sample under narration" (plan g.14 against plan b "choir beds may sit under speech")?
- Q8. C14 (roar): the SECTION TABLE keeps the bed active, but the builder filters beds below 180 Hz (T13), so a "low bed" is either silent or inside the roar band. Default: a bed with almost no energy above 180 Hz (in effect silent) and the sub alone. Or switch the C14 bed off in the blend?
- Q9. Mood key: are D-minor-source files allowed in the warm cues' bed and bass (the default "either"), or must every tonal layer of C01, C05, C06, C07, C17 be a major source?
- Q10. Hit hierarchy in dB (logo, re-hook, 73.125, peak, answer, soft hits): the plan fixes only "answer 3 dB under the peak". Who sets `level_db` per hit slot: R3M-04a by measurement, or you by ear at M2?
- Q11. Ableton factory library and KSHMR Vol 3 are not in the old index: I could not count them. If INDEX3 gives them different category words (folder names), some briefs may need a `cats` change; step P2 will show it.
- Q12. Whether the faster_whisper model used by `_whisper_check.py` is on disk for an offline W1 test was not checked (read-only job, nothing run on audio).
- Q13. The synth preset list (Serum, Xfer, Wavetable, Operator, Drift, Meld) was not available as a file and Ableton may not be touched: section 7 is a procedure only; no preset is named.

Planner defaults [PD] (none is an owner rule; change any by number):
tuning of loops/beds within 20 cents; preferred stretch 8 % and bar error 0.03; loop cycle not longer than the section; file correlation 0.35 / bass 0.90; `mid` share 0.25 under speech; bed crest 14 dB, hit crest 12 dB; flatness 0.10; pitched-percussion test numbers; key confidence 25th percentile; onset 20 ms for the 5 key hits; decay rule D1 (30 dB at the cut); noise floor -50 dBFS; bed silent share 5 % and run 0.20 s; grid deviation 30 ms; density within a factor 2; centroid window 0.8-1.25 of the zone; share limits 0.10 for S18; flute at least 5.6 s and sitar at least 4 s; near-duplicate correlation 0.90; W1 thresholds; family match 15 % / 25 % centroid; at most 9 EMPTY slots; preset f0 within 10 cents and the 1 dB motion test; the global Fill ban; the three priority passes; groove `indian: false`.

Nobody has listened. Nothing was run on audio. This file is the only file written by the planner.
