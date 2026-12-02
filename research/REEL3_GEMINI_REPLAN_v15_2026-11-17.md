# Reel 3 Background Score: Complete Replan From Scratch (Gemini, 2026-11-17)
Source: owner pasted Gemini's answer to research/REEL3_MUSIC_BRIEF_FOR_SECOND_OPINION_2026-11-17.md (saved by main, 2026-11-17).

- Target: Kalika Purana Bhag 1, Reel 3 (The Promise of Yoganidra).
- Duration: 121.667 s (2,920 frames at 24 fps). Final stem trim: 121.653 s, 5,839,344 samples at 48 kHz.
- Master tempo grid: 128.00 BPM, 4/4. 1 beat = 0.46875 s; 1 bar = 1.875 s = 45 frames.
- Home key and mode: D minor / D Phrygian-Harmonic (D Eb F G A Bb C#), pedal-root modal gravity.
- Loudness: -14.0 +/- 0.5 LUFS integrated, <= -1.0 dBTP. FabFilter Pro-L 2 with master l2.vstpreset is LAST on the Master.

## Diagnosis: the 3 unnamed cracks in v14 r7 (Q7)

**1. CRITICAL: harmonic and style collision.** Sentimental melodic-house glides were put under a cosmic goddess.
- r7 mixed Ben Böhmer MPE glides, PianoKorner 4-chord progressions (Dm(add9) > Fmaj7 > C/E > Gm9 > A7b9) and a 142 BPM four-on-the-floor kick.
- Ac Strings Orch is one looped ensemble sample. 5-voice MPE pitch bends (Start 59 %, Curve -65 %) every 1.69 s gave a seasick, out-of-tune accordion warble across 250 Hz-2.5 kHz.
- A chord change every bar destroys Indian mass-hero modal gravity.
- Rule (Make Way For The King + Powerhouse): lock a pedal D root (D1 36.7 Hz / D2 73.4 Hz). Get colour from modal riff movement (D Eb F G A Bb C#) and rhythmic stabs. Retire the MPE glide chords completely.

**2. CRITICAL: the 142 BPM four-on-the-floor trap.** It fights both the picture's stride and the loops' native tempo.
- At 142 BPM the kick fires 2.37 hits/s. Over the slow, regal lion and the deity's speech (73.12-109.08 s), that turns her into a frantic Euro-trance workout and leaves no sub-bass room (28 % below 120 Hz in r2, against 17 % in Powerhouse).
- Fix: a 128.00 BPM master grid.
  - 73.125 / 1.875 = 39.000000 bars, so bar 40 beat 1 = 73.125 s exactly.
  - 105.000 / 1.875 = 56.000000 bars, so bar 57 beat 1 = 105.000 s exactly.
  - The KSHMR Vol 4/5 techno, orchestral, dhol, tabla and Lyra string loops are native 125-130 BPM, so they need only 0 to +/-2 % warp.

**3. HIGH: the MCP track-creation workaround trap, plus masking of Yoganidra's voice.**
- One-shots (Stab - Punch A#, Ac Strings Orch) in MIDI Simplers with robotic note-by-note MIDI.
- Corpus "Kick Tight" + Drum Buss on two layered kicks (Core + Storm) gave a metallic boxiness at 110-180 Hz.
- Yoganidra's voice (014 at 86.33-89.87 s, 016A at 96.71-100.54 s) already has a wide chorus/reverb. Ultra-wide strings (L/R correlation 0.36) and offbeat brass under it made mid-side mud.
- Fix 1: load full produced KSHMR WAV loops into Simpler and trigger each with one bar-long C3 note (velocity 100) per phrase. Settings: Classic mode, Warp ON (Complex for tonal, Beats for drums), Loop OFF. Chop with Start/Length; transpose +/-1-2 st.
- Fix 2: while Yoganidra speaks, mute the wide mid-range brass and leads; keep only a mono sub, a tight techno kick and dry tabla/dhol. Fire the brass/shehnai hook only in voice gaps and in the wordless climax (100.54-109.85 s).

## Score architecture, tempo feel, voice-gap map (Q1, Q4)

One project tempo, 128.00 BPM 4/4 from 0.000 s (1.1.1). The feel changes per act.

**ACT I, HOOK: the cosmic problem.** Bars 1-16, 0.000-30.000 s, shots 001-004.
- Feel: half-time cinematic (64 BPM feel). No techno kick; drone, slow cello/choir swells, sparse taiko/sub hits.
- Under voice: Deep Fog (D) drone + Requiem (Dm) low choir hum (LPF 1.8 kHz) + a sparse Cataclysm orchestral drum pulse.
- Gaps:
  - 6.42-8.38 s: bansuri/flute sigh (Weave) + sub hit (Thunder) into the Shiva cut (8.00 s).
  - 24.78-29.71 s: a 2.5-bar dark orchestral swell (Lyra Saga + War Horn Awakening (D) + a violin run) setting up Yoganidra's name at 29.71 s.

**ACT IIA, BUILD 1: Brahma's plan and Daksha's penance.** Bars 17-30, 30.000-56.250 s, shots 005-008B.
- Feel: ceremonial devotional pulse (128 soft 8ths). Hypnotic tabla + sitar/duduk + a warm sub pulse; no hard kick yet.
- Under voice: Singing Sitars (D) drone + Ancient Voices (Dm) tabla (HPF 150 Hz, LPF 4 kHz) + Foundation sub-bass (LPF 180 Hz).
- Accents and gaps:
  - 005 at 29.29-30.00 s: Golden Nave choir swell.
  - 34.98-36.73 s: Sitar Loop - Peacock (Dm) phrase.
  - 43.26-45.95 s: Duduk Lick - Prophecy (D Phrygian) + Low Impact - Forgotten.
  - 49.47-51.98 s: Violin Regal (Dm) swell.

**ACT IIB, BUILD 2: Mandara and the 100-year summoning.** Bars 31-39, 56.250-73.125 s, shots 009-011.
- Feel: cinematic war march into a double-up riser. Orchestral drums + dhol + staccato Phrygian strings + Reese bass.
- Under voice: Drums of Valor + Dhol Loop 26 + Lyra Saga - Staccato (-4 dB at 2 kHz) + KAAZE Reese (-3 st to D).
- Gaps:
  - 60.81-62.58 s: War Horn 16 (D) + Taiko Heavy.
  - 67.31-68.53 s: Marching Snare - Battalion Beat enters.
- Pre-drop, bar 39 (71.250-73.125 s):
  - Beats 1-3 (71.250-72.656 s): a 16th > 32nd snare/dhol roll + Veil Ascend (D) riser + String Run Up 03 (Dm).
  - Beat 4 (72.656-73.125 s): a 1-beat total vacuum (Utility -inf on all music).

**ACT IIIA, THE DROP: Yoganidra appears, divine dialogue.** Bars 40-54, 73.125-101.250 s, shots 012A-016A.
- Feel: Anirudh techno-orchestral mass groove. Hard short techno kick on 1-2-3-4 + sparse sub/offbeat bass + dhol/tabla + staccato strings.
- Under the narrator/Brahma (012A, 013B, 015A): techno kick + Catalyst (Dm) bass + Dhol 26 + Lyra Titan low staccato.
- Under Yoganidra (014, 016A): strip the strings and pads; ONLY the mono kick + sub + dry Desi Pulse (D) tabla.
- Gaps:
  - Slam at 73.125-73.73 s (bar 40.1): Main Impact - Groundbreaker + War Horn - Cataclysm (D) + Full Orchestra Stab (D) + the hook call.
  - 79.19-80.55 s: hook phrase A.
  - 83.36-86.33 s: the full 5-note hook + a dhol fill.
  - 89.87-92.21 s: answer phrase B + a Dirty Collapse (D) 808 slide.
  - 94.72-96.71 s: Trumpet Crescendo Growl - Drop (D) + a 1-beat stop.

**ACT IIIB, THE CLIMAX: 10-armed Mahakali and the lion roar (no words).** Bars 55-58, 101.250-108.750 s, shot 016C.
- Feel: Anirudh double-up mass climax (128, 16th drive, 105.0 s slam). There is no voice for 9.31 s, so the score is at 0 dB with no ducking.
- Bars 55-56: full hook on brass + shehnai + Serum lead + Lyra Titan accents + Signal (Dm) distorted synth.
- Bar 56 beat 4: a micro-vacuum.
- Bar 57.1 = 105.000 s: War Horn - Sunbreaker (D) + Sub Hit - Hammer, and the rhythm doubles (Phantom II (D) roller + Sacred Fire dhol + octave-up brass hook).

**ACT IV, OUTRO: Shiva's third eye and the cliffhanger.** Bars 59-65, 108.750-121.667 s, shots 016B and END.
- Feel: half-time ominous (64 BPM feel).
- 108.75 s: hard cut of all drums and bass to Sub Drop - Bass Crater + Singularity (D) + Depths (Dm) vocal pad.
- Gap 111.88-115.19 s: Shehnai One Shot (D) - Call + Taiko Heavy on the cut to END (113.67 s).
- Tail 119.05-121.67 s: War Horn - Awakening (D) + Full Orchestra Power Sustain (D) + Low Impact - Titan.

## Sound selection (Q2)
Root path short forms: V5 = D:/Producion class/Dharma Studio - Sounds of KSHMR Vol.5 Complete Edition, V4 = D:/Sounds of KSHMR Vol 4 Complete Edition, V3 = D:/Splice Sounds - Sounds of KSHMR Vol.3.

### A. Beds, drones, pulses (back row)
- Primary sub drone: V5/FX/Ambiance/Ambiance - Drones/KSHMR Drone - Deep Fog (D).wav. 0 st. Shots 001-004, 016B-END. HPF 35 Hz; LPF 1.2 kHz under speech.
- Tanpura/sitar drone: V5/FX/Ambiance/Ambiance - Drones/KSHMR Drone - Singing Sitars (D).wav. 0 st. Shots 005-008B.
- Cosmic icy bed: V5/FX/Ambiance/Ambiance - Texture Beds/KSHMR Texture Bed (D) - Singularity.wav. 0 st. Shots 002S, 004, 016B.
- Tension pulse: V5/FX/Ambiance/Ambiance - Pulses/KSHMR Pulse (120, D) - Thunderbolt.wav. Warp to 128. Shots 004, 009-010.
- Dark choir pad: V5/Vocals/Chants Hums and Chops/Choir Loops/KSHMR Choir Loop - Requiem (90, Dm).wav. Shots 003-004, 016B-END. LPF 2.2 kHz.
- Action choir bed: V5/Vocals/Chants Hums and Chops/Choir Loops/KSHMR Choir Loop - Action Choir (100, Dm).wav. Shots 012A-013B, 016C. Mute during 014 and 016A.

### B. Orchestral strings (replace the stock MIDI strings)
- Phrygian strings: V5/Instruments/Strings/Loops/KSHMR String Loop (125, D Phrygian) - Lyra Saga.wav. 004 gap, 009-010.
- Staccato ostinato: V5/Instruments/Strings/Loops/Extra Content/KSHMR String Loop (125, D Phrygian) - Lyra Saga - Staccato.wav. 009-011.
- Regal strings: V5/Instruments/Strings/Loops/KSHMR String Loop (98, Dm) - Violin Regal.wav. 008A-008B.
- Drop accents: V5/Instruments/Strings/Loops/Extra Content/KSHMR String Loop (135, Dm) - Lyra Titan - Accents.wav. 012A-013B, 015A, 016C. Sidechain -3.5 dB to the kick.
- Climax full layer: V5/Instruments/Strings/Loops/KSHMR String Loop (125, D Phrygian) - Lyra Epic.wav. 016C, END tail.
- Pre-drop run: V3/KSHMR_Live_Instruments/KSHMR_Orchestral_Instruments/KSHMR_Strings/KSHMR_String_Runs/KSHMR_String_Run_Up_03_120_Dm_A_to_D.wav. 69.375-72.656 s, cut dead at 72.656 s.

### C. Drums and percussion
- Primary techno kick: V5/Drums/Kicks/EDM Kicks/Techno Kicks/KSHMR Techno Kick - Bunker.wav. Bars 40-58 only. A single kick source: no layering, no Corpus, no Drum Buss Boom. Peak -8.5 dB.
- Techno room/rumble: V5/Songstarters/Dance/KSHMR Melodic Techno SS - Foundation (128, Dm)/KSHMR Melodic Techno SS - Foundation - Kick (128, Dm).wav. Bars 40-46 and 55-58. HPF 95 Hz, or -6 dB under Bunker.
- Downbeat enhancer: V5/Drums/Kicks/EDM Kicks/Big Kicks/KSHMR Big Kick - Thunder (D).wav. Only at 73.125, 101.25 and 105.00 s.
- Hook drums: V5/Drum Loops/Drum Loops - General/Orchestral Drum Loops/KSHMR Orchestral Drum Loop - 120BPM - Cataclysm.wav. 003-004; LPF 3.5 kHz under speech.
- Build tabla: V5/Drum Loops/Drum Loops - Percussion/Solo - All Hand Drums/Tabla Loops/KSHMR Tabla Loop - 124BPM - Ancient Voices (Dm).wav. 005-008B.
- War drums: V5/Drum Loops/Drum Loops - General/Orchestral Drum Loops/KSHMR Orchestral Drum Loop - 126BPM - Iron Banner.wav. 009-011.
- Marching snare: V5/Drum Loops/Drum Loops - General/Marching Snare Loops/KSHMR Marching Snare Loop - 130BPM - Battalion Beat.wav. 011; chopped 1/8 > 1/16 > 1/32 in bar 39, cut at 72.656 s.
- Drop dhol: V4/Drum Loops/Drum Loops - Main/Percussion Loops (Specific Drums)/Dhol/KSHMR Dhol Loop 26 - 128BPM.wav. Native 128 BPM; not used in Reel 2.
- Dialogue tabla: V5/Drum Loops/Drum Loops - Percussion/Solo - All Hand Drums/Tabla Loops/KSHMR Tabla Loop - 130BPM - Desi Pulse (D).wav. 014, 016A.
- Drop orchestral drums: V5/Drum Loops/Drum Loops - General/Orchestral Drum Loops/KSHMR Orchestral Drum Loop - 135BPM - Battlefront.wav. 012A, 016C.
- Climax roller: V5/Drum Loops/Drum Loops - By Genre/Techno/KSHMR Techno Drum Loop - Roller - 135BPM - Phantom II (D).wav. Bars 57-58.
- Climax dhol: V5/Drum Loops/Drum Loops - Percussion/Region - India/KSHMR Indian Perc Loop - Main - 140BPM - Sacred Fire.wav. Bars 57-58, panned L/R.

### D. Bass
- Build bass: V5/Songstarters/Dance/KSHMR Melodic Techno SS - Foundation (128, Dm)/KSHMR Melodic Techno SS - Foundation - Bass (128, Dm).wav. 006R-008B; LPF 220 Hz under dialogue.
- Reese: V5/VIP Friends of KSHMR/Synth Loops/KSHMR Bass - KAAZE - Reese (135, F).wav. -3 st to D. 004 gap, 009-011.
- Drop bass: V5/Synths/BASS - Loops/Bass Loops - General/KSHMR Bass Loop - General (128, Dm) - Catalyst.wav. 012A-013B, 015A; sidechain -4 dB.
- Offbeat bass: V5/Synths/BASS - Loops/Bass Loops - Offbeat Bass/KSHMR Bass Loop - Offbeat (130, Dm) - Submarine.wav. 014, 016A.
- Growl bass: V5/Synths/BASS - Loops/Bass Loops - House/KSHMR Bass Loop - House (125, Dm) - Growl.wav. Drop gaps + 016C.
- 808 impact: V5/Drums/Kicks/808s/KSHMR 808 - Dirty - Collapse (D).wav. At 73.125, 83.44, 90.00, 101.25 and 105.00 s.

### E. Brass, braams, winds, hook
- Brass hook: V3/KSHMR_Live_Instruments/KSHMR_Orchestral_Instruments/KSHMR_Brass/KSHMR_Brass_Loops/KSHMR_Brass_Loop_08_128_Dm.wav. Native 128, Dm. Drop gaps + 016C; chopped into 3-5 note stabs.
- Trumpet + trombone: V4/Instruments/Brass/Trumpet/Loops/KSHMR Trumpet Loop 16 (100, Dm) - Stack w Trombone.wav. Gaps 83.36-86.33 and 89.87-92.21 s, + 016C.
- Shehnai: V5/Instruments/Winds/Shehnai/Shehnai Loops/KSHMR Shehnai Loop (124, Dm) - Caravan.wav. Gap 83.36-86.33 s + 016C.
- Distorted synth: V5/Synths/SYNTH - Loops/Synth Loops - Distortion/KSHMR Distortion Loop (130, Dm) - Signal.wav. 016C.
- War horns: V5/FX/Hits/War Horns/
  - KSHMR War Horn - Cataclysm (D).wav at 73.125 and 101.25 s;
  - KSHMR War Horn - Sunbreaker (D).wav at 105.000 s, + Orchestral Brass - Sustain - Summon (D);
  - KSHMR War Horn - Awakening (D).wav at 24.78 and 119.05 s.
- Tutti stab: V3/KSHMR_Live_Instruments/KSHMR_Orchestral_Instruments/KSHMR_Full_Orchestra/KSHMR_Full_Orchestra_06_Stab_D.wav. At 73.125, 83.44, 101.25 and 105.00 s.
- Indian winds: Flute Loop (128, D Phrygian) - Weave (gap at 6.4-8.4 s); Sitar Loop (123, Dm) - Peacock (30.0-41.2 s); Duduk Lick (D Phrygian) - Prophecy (43.3-45.9 s).

### F. Risers, impacts
- Riser Veil Ascend: V5/FX/Rises/Risers/KSHMR Riser (128, D) - Veil Ascend.wav. 57.65-72.656 s.
- Riser Dirty Nasty: V5/FX/Rises/Risers/KSHMR Riser (128, D) - Dirty Nasty.wav. 65.625-72.656 and 101.25-104.53 s.
- Main impact: V5/FX/Hits/Impacts/Main Impacts/KSHMR Main Impact - Organic - Groundbreaker.wav. At 73.125 and 105.000 s.
- Sub hit: V5/FX/Hits/Impacts/Low Impacts/KSHMR Low Impact - Sub Hit - Hammer.wav. At 29.29, 73.125 and 105.000 s.
- Sub drop: V5/FX/Falls/Sub Drops/KSHMR Sub Drop - Bass Crater.wav. At 108.750 s.

## Program vs loops, plugin recipes, hook (Q3, Q5, Q6)

**Never program in MIDI:** sustained strings, solo violin/flute/shehnai, dhol/tabla grooves, gliding chords. All of these come from loops.

**Program in MIDI (4 tracks only):**
1. **P_KICK_TECHNO:** Bunker on 4/4 in bars 40-58. Velocity 115 on beats 1 and 3, 98 on beats 2 and 4. A 16th pickup on the last 1/8 of every 4th bar.
2. **P_SUB_808:** Dirty Collapse (D) on beat 1 of each 2- or 4-bar phrase (note 38), with a D2 pickup (note 50) on beat 4.5 before phrase changes.
3. **P_BRAAM_SUB_SAW:** Serum 2 detuned saw on D1 + D2 (notes 26 and 38), only under the war horns at 24.78, 73.125, 101.25, 105.00 and 119.05 s.
   - Osc A: Saw, -2 octaves, 5 voices, detune 0.18, blend 75.
   - Osc B: sub sine, -2 octaves, 85 %, Direct Out.
   - Filter: MG Low 18 at 380 Hz, resonance 15 %, drive 35 %; Env 2 opens the cutoff +18 % with a 450 ms attack.
   - Then Saturn 2 (split at 120 Hz: lows clean; 120-800 Hz at 45 % drive).
   - Then Pro-Q 3: HPF 28 Hz 24 dB/oct, -4 dB at 320 Hz Q 2, LPF 1.6 kHz.
4. **P_HOOK_LEAD:** Serum 2 layered with the sliced Brass_Loop_08 (0 dB), the Shehnai Caravan (-4 dB) and Serum (-5 dB) on one bus, through Saturn 2 (gentle, 25 % mix).
   - Patch: Osc A Saw (7 voices, detune 0.12); Osc B PWM Brass (+1 octave, 3 voices, -6 dB).
   - Mono legato, portamento 35 ms (Always OFF).
   - MG Low 24 at 4.2 kHz, drive 40 %.

**The 5-note Yoganidra hook ("The Lion and The Sword")** in D Phrygian-Dominant / harmonic minor (Bhairav/Kirwani colour). One 2-bar statement = 8 beats = 3.75 s.

| Position | Note (MIDI) | Length | Velocity | Note |
|---|---|---|---|---|
| Beat 1.1 | D4 (62) | 0.75 beat | 120 | lands with the kick + sub |
| Beat 1.4 | A4 (69) | 0.25 beat | 112 | |
| Beat 2.1 | Bb4 (70) | 0.5 beat | 124 | accent |
| Beat 2.3 | A4 (69) | 1.0 beat | 115 | |
| Beat 3.3 | F4 (65) | 0.5 beat | 110 | |
| Beat 4.1 | Eb4 (63) | 0.5 beat | 118 | Phrygian bite |
| Beat 4.3 | D4 (62) | 2.5 beats | 125 | C#4 pickup on beat 4.4 of bar 2 when repeating |

Where it plays (never under speech):
- The call (D4-A4-Bb4) at 73.125-73.73 s and 79.19-80.55 s.
- The full statement at 83.36-86.33 s.
- The answer at 89.87-92.21 s.
- The climax, bars 55-58 (101.25-108.75 s), octave-doubled D4+D5.

## Production plan (Q8)

**16-track warped-Simpler architecture** in a fresh set "Reel3_music_v15_master.als" at 128.00 BPM. Every loop sits in a Simpler (Classic, Warp ON, Complex Pro for tonal, Beats for drums, Loop OFF), triggered by C3 notes on bar lines.

| # | Track | Content | Level / pan | Sidechain |
|---|---|---|---|---|
| 01 | VO_EN | Pro-Q 3 HPF 85 Hz | 0.85 | - |
| 02 | VO_HI | muted for the EN render | 0.85 | - |
| 03 | P_KICK_TECHNO | Bunker + Thunder layer on velocity >122 > Pro-Q 3 (HPF 30, -2.5 dB at 160 Hz Q 3, +1.5 dB at 58 Hz) > Utility Bass Mono 130 Hz | -3 dB (peaks -8.5 dBFS) | KEY SOURCE |
| 04 | L_DRUMS_ORCH | Cataclysm, Iron Banner, Battlefront, Battalion > Pro-Q 3 (HPF 65, -3 dB at 2.2 kHz) > Glue (20 ms, auto, 2:1, 2 dB) | -5.5 dB | 3 dB duck |
| 05 | L_PERC_INDIAN | Ancient Voices, Dhol 26, Desi Pulse, Sacred Fire > HPF 110, -2.5 dB at 2.5 kHz | -4.5 dB, 10 % L/R | 3 dB |
| 06 | L_TECHNO_ROLLER | Foundation kick/tops, Phantom II > HPF 120, LPF 11 kHz | -7 dB | 4 dB |
| 07 | P_SUB_808 | Dirty Collapse > HPF 28, -4 dB at 280 Hz, LPF 900 Hz > Bass Mono 150 Hz | -4 dB | 4.5 dB (1 ms, 60 ms) |
| 08 | L_BASS_SYNTH | Foundation bass, KAAZE Reese (-3 st), Catalyst, Submarine, Growl > HPF 35, -3 dB at 1.8 kHz > Bass Mono 140 Hz | -4.5 dB | 4.5 dB |
| 09 | L_STRINGS_MAIN | Lyra Saga, Saga Staccato, Violin Regal, Titan Accents, Lyra Epic, Run Up 03 > HPF 140, -3.5 dB dynamic at 1.5-3.5 kHz under VO, LPF 9.5 kHz > VintageVerb (18 %, 25 ms, 1.6 s) | -6 dB | 3.5 dB |
| 10 | L_HOOK_BRASS | Brass_Loop_08, Trumpet Loop 16, Full Orchestra Stab D > Saturn 2 (warm tape 20 %) > HPF 130, +2 dB at 2.8 kHz | -3.5 dB, 8 % L; gaps + 016C only | 3 dB |
| 11 | L_HOOK_SHEHNAI | Shehnai Caravan, Shehnai One Shot (D) - Call > VintageVerb (22 %, 30 ms) > HPF 220, -2.5 dB at 3.2 kHz | -6 dB, 12 % R; gaps only | 3 dB |
| 12 | P_HOOK_SERUM | Serum 2 hook + Distortion Loop Signal (in 016C) > HPF 150 | -5.5 dB | 3.5 dB |
| 13 | L_BRAAMS_HORNS | Awakening, War Horn 16, Cataclysm, Sunbreaker | -3.5 dB | none |
| 14 | P_BRAAM_SUB_SAW | Serum 2 > Saturn 2 > LPF 1.6 kHz | -5 dB | 3 dB |
| 15 | L_INDIAN_SOLOS | Weave, Peacock, Prophecy > VintageVerb 25 % | -5 dB, 15 % L | none |
| 16 | L_BEDS_AND_FX | Deep Fog, Singing Sitars, Singularity, Requiem, Action Choir, Veil Ascend, Dirty Nasty, Groundbreaker, Hammer, Bass Crater > LPF 7.5 kHz on beds | -6.5 dB beds / -3 dB impacts | 3.5 dB on beds |

**Stage M1:** set 128.00 BPM and verify 40.1.1 = 73.125 s and 57.1.1 = 105.000 s. Build tracks 03, 05, 07-14 for bars 37-58 (67.50-108.75 s):
- the pre-drop;
- the 1-beat vacuum at 72.656-73.125 s;
- the slam;
- the dialogue call and response (wide tracks muted under Yoganidra, the hook in the gaps);
- the wordless climax with the 105.000 s double-up.

**OWNER CHECKPOINT 1 (mandatory stop):** export REEL3_v15_CHECKPOINT1_DROP_CLIMAX_67s_109s_MUSIC_ONLY.wav + _VOICE_MUSIC_EN.mp4 (mouse export, backup + rename). Do not touch Acts I, II or IV before approval.

**Stage M2:** the full arrangement.
- Bars 1-16: Deep Fog + Singularity + Cataclysm + Weave (6.4-8.4 s) + Lyra Saga + Awakening (24.8-29.7 s).
- Bars 17-30: Singing Sitars + Ancient Voices + Foundation Bass + Peacock (35.0-36.7 s) + Prophecy (43.3-45.9 s) + Violin Regal (45.4-56.25 s).
- Bars 31-36: Iron Banner + Saga Staccato + KAAZE Reese (-3 st) + Veil Ascend.
- Bars 59-65: Bass Crater at 108.75 s + Singularity + Requiem + Shehnai Call (111.9-115.2 s) + Awakening + Full_Orchestra_01_Power_Sustain_D (119.05-121.67 s).

**OWNER CHECKPOINT 2:** the full 121.67 s, music only + voice/music EN.

**Stage M3:** mix and master.
- Voice: music ducks 0.5 dB only. Clarity comes from thinning: mute tracks 10, 11, 12, 13 and 15 during speech, mute track 09 under Yoganidra (014, 016A), plus a -2.5 dB dynamic pocket at 1.5-3.5 kHz on track 09.
- Sidechain: 3.0-4.5 dB (threshold about -12 dB, 2.5:1, attack 1 ms, release 60 ms); never -24 dB.
- Master (by mouse in the UI):
  1. Utility (pre-master peaks -6 to -8 dBFS);
  2. EQ Eight M/S (Mid HPF 30 Hz; Side HPF 120 Hz + 1 dB shelf at 10 kHz);
  3. Glue (30 ms, auto, 2:1, max 1.5 dB);
  4. Saturator (Analog Clip, +1 dB, soft clip, 50 % wet);
  5. Pro-L 2 master l2.vstpreset LAST, -14.0 +/- 0.5 LUFS, <= -1.0 dBTP.
- Delivery:
  - REEL3_v15_FINAL_MUSIC_ONLY.wav (5,839,344 samples if needed);
  - REEL3_v15_FINAL_VOICE_MUSIC_EN.wav + .mp4;
  - REEL3_v15_FINAL_VOICE_MUSIC_HI.wav + .mp4.

## Owner inputs (Q9)
Nothing blocks M1. Three boosters:
1. Start a fresh set Reel3_music_v15_master.als with only the voice tracks and Master (Pro-L 2). The 79-track set risks crashes and fills C: temp.
2. More than 15 GB free on C: before exporting.
3. Optionally, a 5-10 s hummed rhythm for the hook.
