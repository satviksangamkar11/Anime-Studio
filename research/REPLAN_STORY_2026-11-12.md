# Replan of the whole Kalika Puran story under the 2026-11-12 rules

Date 2026-11-12. Author: opus-replan2 (Opus medium, ordered by the owner). Brief: `research/er_tasks/replan_story_brief.md`.
Machine-readable plan: `stories/kalika_puran_bhag1/story_plan_v2.json` (schema story_plan/2). Continuity ledger: `stories/kalika_puran_bhag1/continuity_ledger.json` (schema continuity_ledger/1). The old plan (`pack_opus_high_20261108_v4_deva/story_plan.json`, 13 episodes at about 68 s) is NOT changed.

Inputs read: SOURCE.md (reading rules; part 1 chars 11k-41.5k in full, part 2 in full; part 1 0-11k only through Reel 1, which is locked), WEB_NOTES.md, the v4_deva pack (story_plan.json, stage_1_raw.json, REEL1_FULL.md, shots.json SHOT-010, bible.json), voices_cast.json, music_bible.json, story.json, blot RULE 52-59, OPUS_FINAL_REVIEW sections F and decisions, OPUS_CALIBRATION_REVIEW sections 0 and 6.1, director/story_shape.py, director/script_pacing.py, director/write_pack.py (plan handling), core/core.json (retention).

**Short answer:** the story becomes **22 reels** (Reel 1 locked + 21 new), 34-56 s each, median 44 s, 950 s new (1023 s with Reel 1) against the old 13 reels and 900 s. Each old episode 2-13 held two premises; each premise is now its own reel with one 4-beat arc.

## A. Reel 1 as locked context

Reel 1 "Kama's First Arrow": 10 shots, edit plan 70.0 s, published cut final_reel1_v8b (72.833 s measured). Never rebuilt or edited (rule 53(1)).

| Shot | s | What it showed |
|---|---|---|
| 001 | 6.0 | Adya Kali's three eyes open in the void ("Before the world began, she was already there.") |
| 002 | 5.0 | Her khadga and boon hand; the void dims |
| 003 | 7.0 | Dawn ashram: the Himalayan munis ask; Markandeya: "Brahma told this story first." |
| 004 | 8.0 | Brahma creates gods, sages and Daksha; Sandhya is born, gaze lowered |
| 005 | 8.0 | Kamadeva born golden with the flower bow; kneels, asks for work, a home and a wife |
| 006 | 7.0 | Brahma: "Your flower arrows win every heart. Mine, Vishnu's, even Shiva's."; the sages name him; he notches an arrow |
| 007 | 7.0 | "Let's see if it's true": the arrow on Brahma's own court; Sandhya turns away; Brahma struggles (restraint) |
| 008 | 8.0 | Shiva steps out of the cloud shadow and rebukes Brahma; Brahma and the sages bow in shame |
| 009 | 8.0 | Brahma's curse: "Fire from Mahadeva's eye will burn you."; Kamadeva's hands shake |
| 010 | 6.0 | Kamadeva kneels: "You said aim at everyone. Why blame me?"; hold |

**Last shot:** SHOT-010, close-up on Kamadeva, slow push in. **Open question:** "Can a curse be undone?" (narration: "Would Brahma ever take it back?").

**State at the last frame** (from shots.json SHOT-010 continuity_handoff and reference_anchors):

| Who / what | State |
|---|---|
| Kamadeva | near, centre-right on the petal step; kneeling, palms pressed together, looking up at Brahma; eyes glistening, barely breathing; charcoal dhoti, gold ornaments, flower garland; bow at his knee with one petal on it; arrows gathered, none notched |
| Brahma | far, centre, standing in front of the lotus throne (he rose in SHOT-009); arm lowered; silhouette turning toward Kamadeva; anger cooling, face unreadable |
| Sandhya | left side of the court, veil drawn, face turned away (last seen SHOT-007) |
| Shiva | released after SHOT-008 (not in the last two shots) |
| Sages (manasa putras) | released after SHOT-008, heads bowed in shame |
| Daksha | created in SHOT-004, not singled out |
| Kali, Markandeya | cold open (void) and frame (ashram, dawn) only |
| Place | ENV-BRAHMA-SABHA: lotus throne, four Charcoal Iron pillars, concentric petal steps; petals scattered |
| Light | morning key dimmed by a cloud shadow (OUTRO look), wind almost still, thin Kavach Glow rim keeps Kamadeva lightest |
| Props | PROP-KAMA-BOW at his knee; PROP-PUSHPA-BANA gathered; Shiva's third eye never opened |
| Music | OUTRO 60 bpm, D minor, unresolved; MAIN theme on piano |

Check before Reel 2's writer runs: the lines above come from shots.json (v4 text of 2026-11-09). Compare them with the published v8b captions/SRT; if they differ, append a correction entry to the ledger.

## B. The new reel list

**Why 22 reels.** The owner's rule is that length follows the story (RULE 59(3)) and every reel has one premise and a 4-beat arc (SHAPE-01..06). Read that way, each old episode 2-13 carried two premises (example: old ep 3 held both "Brahma wins Yoganidra's promise" and "Daksha wins the boon and hears its condition"; each has its own goal, obstacle and payoff). Splitting by premise gives 21 new reels. I merged nothing back because every merge would put two payoffs in one reel and push it past 75 s.

**Why 34-56 s.** Evidence (calibration review 0 and 6.1): the 32 proven reels have median 21 s, batch 1 median 30.1 s, but none is narrated (max speech 2.06 s), so they do not bound a 3-language katha reel. The review recommends 30-45 s with 60-75 s as an allowed upper class. Each reel here carries 2-4 voice lines in three languages plus a 2-4 s voice rest, a short impact shot and a 10 s centrepiece (SHAPE-07); that floor is about 34 s. The ceiling is the story beat: no reel needs more than 56 s. Median 44 s. Runtime grows 14 percent over the old plan (950 s vs 830 s for old eps 2-13), mostly from the extra hooks and payoffs; the gain is one complete arc per reel.

**Shape rules checked by the builder for every reel** (story_plan_v2.json `check_report` is empty): sum of shots = target; one shot 3.3-4.4 s (impact edit floor 80 frames, RULE 59(4)); one centrepiece >= 10 s; no neighbours within 0.5 s (SHAPE-08); last shot >= 5 s (payoff covers the last 5 s); a shot starts inside 45-60 percent of the reel (re-hook, core.json); voice_rest 2-4 s inside its shot. Shot counts and lengths are estimates: the writer may change them inside these rules.

Every reel defaults to route S (start frame only); SE only where a shot needs an exact end pose (the writer marks it in blocking). Narration is off-screen voiceover with closed mouths.

| # | Title | Old ep | Target s | Shots (s), short / centrepiece | Hook | Restraint | Ends on |
|---|---|---|---|---|---|---|---|
| 2 | The Curse Bends | 2 (first half) | 40 | 3.8 + 9.0 + 6.4 + 11.2 + 9.6; 3.8 / 11.2 | voice_call | yes | Who could ever make Shiva take a wife? |
| 3 | Spring Cannot Move Him | 2 (second half) | 52 | 4.2 + 7.6 + 11.0 + 6.8 + 9.4 + 13.0; 4.2 / 13.0 | kinetic | yes | If spring itself cannot move him, who can? |
| 4 | The Dark Goddess Says Yes | 3 (first half) | 44 | 6.0 + 4.0 + 10.2 + 12.0 + 5.2 + 6.6; 4.0 / 12.0 | scale_tableau | no | In whose house will the goddess be born? |
| 5 | The Boon and Its Condition | 3 (second half) | 38 | 3.6 + 8.4 + 6.6 + 12.0 + 7.4; 3.6 / 12.0 | kinetic | no | Will Daksha ever break her condition? |
| 6 | Born Singing His Name | 4 (first half) | 42 | 4.0 + 6.8 + 10.8 + 5.6 + 8.2 + 6.6; 4.0 / 10.8 | kinetic | no | Will the ascetic who refuses every woman accept her? |
| 7 | Her Vigil, His Conditions | 4 (second half) + 5 (first half) | 50 | 6.4 + 4.2 + 12.0 + 8.0 + 10.6 + 8.8; 4.2 / 12.0 | scale_tableau | yes | He said yes to her name. Will he come to her? |
| 8 | The Boon She Could Not Say | 5 (second half) | 52 | 4.2 + 7.0 + 13.0 + 3.8 + 9.6 + 14.4; 3.8 / 13.0 | kinetic | yes | Will proud Daksha give his daughter to a yogi of the cremation grounds? |
| 9 | The Groom with Serpents | 6 (first half) | 56 | 4.0 + 7.6 + 6.2 + 12.4 + 8.6 + 9.6 + 7.6; 4.0 / 12.4 | voice_call | yes | Why can't Brahma look away? |
| 10 | The Trident at the Wedding | 6 (second half) + 7 (first half) | 46 | 3.6 + 7.0 + 4.2 + 11.8 + 8.4 + 11.0; 3.6 / 11.8 | kinetic | yes | What will Shiva see behind closed eyes? |
| 11 | Three Are One | 7 (second half) | 50 | 6.6 + 8.4 + 12.2 + 7.4 + 3.8 + 11.6; 3.8 / 12.2 | scale_tableau | no | Shiva has seen her leave. When will it happen? |
| 12 | Above the Clouds | 7 (bull ride) + 8 (first half) | 44 | 4.4 + 7.0 + 6.2 + 8.2 + 12.6 + 5.6; 4.4 / 12.6 | kinetic | yes | Why has Daksha lit a great fire, and not invited them? |
| 13 | The Yajna Without Him | 8 (second half) + 9 (first half) | 38 | 5.6 + 8.0 + 4.0 + 12.4 + 8.0; 4.0 / 12.4 | scale_tableau | no | Will she keep the vow? |
| 14 | The Vow Kept | 9 (second half) | 40 | 3.4 + 8.8 + 7.0 + 13.0 + 7.8; 3.4 / 13.0 | kinetic | yes | What will Shiva do when he hears? |
| 15 | The Cry on the Mountain | 10 (first half) | 34 | 3.4 + 5.0 + 8.6 + 6.8 + 10.2; 3.4 / 10.2 | voice_call | yes | What will his anger do to Daksha's yajna? |
| 16 | Virabhadra | 10 (second half) | 50 | 4.0 + 6.4 + 10.4 + 4.4 + 7.6 + 5.8 + 11.4; 4.4 / 11.4 | kinetic | yes | With the yajna gone, what is left for Shiva but grief? |
| 17 | Grief Across the Sky | 11 (first half) | 40 | 6.0 + 7.4 + 10.4 + 4.2 + 5.2 + 6.8; 4.2 / 10.4 | scale_tableau | yes | What will Vishnu's chakra do? |
| 18 | Lights upon the Earth | 11 (second half) | 42 | 4.0 + 6.6 + 12.6 + 3.6 + 7.0 + 8.2; 3.6 / 12.6 | kinetic | yes | Who can wake him now? |
| 19 | Born to the Mountain | 12 (first half) | 40 | 4.2 + 6.6 + 11.2 + 7.6 + 10.4; 4.2 / 11.2 | kinetic | no | How can a son be born to a god who will not open his eyes? |
| 20 | The Flower Arrow Burns | 12 (second half) | 55 | 4.0 + 8.2 + 6.4 + 9.6 + 3.6 + 12.4 + 10.8; 3.6 / 12.4 | kinetic | yes | If not beauty, what will win him? |
| 21 | Her Own Tapasya | 13 (first half) | 52 | 6.2 + 9.4 + 4.0 + 10.6 + 7.8 + 14.0; 4.0 / 10.6 | scale_tableau | no | Shiva has said yes. Can the gods now be saved? |
| 22 | The Son Who Ends the Dark | 13 (second half) | 45 | 4.0 + 9.0 + 7.6 + 10.4 + 3.6 + 10.4; 3.6 / 10.4 | kinetic | yes | (series end) none; end card only |

### Reel 2: The Curse Bends (40 s)
- **Premise:** Kamadeva wants to get Brahma to take back the curse; obstacle: a creator's word cannot be unsaid; stakes: his body will burn in Shiva's eye-fire; payoff: the curse bends, not breaks: he will burn, but return when Shiva takes a wife; Daksha gives him Rati, and fear turns to bold hope.
- **Source span:** P1 chars ~11.6k-14.3k: Kamadeva's plea, Brahma's pity, the softened curse, Brahma vanishes, Shiva leaves, Rati from Daksha's sweat given to Kamadeva, his joy and boast (Brahma's worry at 14.3k is the open question).
- **Length:** 40 s. One question in, one answer out (plea -> softened curse -> Rati). Four beats fit 5 shots; 40 s leaves room for two dialogue lines in 3 languages plus a 3 s voice rest on Rati's reveal. Longer would pad Brahma's speech.
- **Arc:** HOOK Kamadeva, still kneeling, cries out 'Please, take it back!' (0.4 s) / SETUP Brahma's anger cools: 'She is my daughter. I was angry.' / ESCALATION The curse cannot be undone, only bent: 'Shiva's third eye will burn you, but by his grace you will live again, when Shiva takes a wife.' Brahma vanishes in light; Shiva is gone. / PAYOFF Daksha leads forward Rati, born of his sweat; Kamadeva takes her hand, fear turns to a bold smile: 'With her, I will move even Shiva.' Both look up to a far snow peak.
- **Hook:** voice_call: Reel 1's last frame continues: Kamadeva's plea is the first sound; a petal slides off the bow on the cry.
- **Shot shape (5 shots):** SHOT-001 3.8 s hook CU plea (impact on the cry); SHOT-002 9.0 s Brahma cools, speaks; SHOT-003 6.4 s the bent curse: a saffron spark in Brahma's palm, he vanishes; SHOT-004 11.2 s centrepiece: Daksha brings Rati, slow reveal, Kamadeva rises; SHOT-005 9.6 s payoff: hand taken, the boast, both look to the far peak. Short impact = SHOT-001 3.8 s; centrepiece = SHOT-004 11.2 s; re-hook shot starts at 19.2 s.
- **Voice rest:** SHOT-004 2.0-5.0 s (shot-relative).
- **Last 5 s:** Kamadeva and Rati side by side, looking up at a far snow peak where clouds part; his smile, her calm eyes; the bow back in his hand.
- **Ends on:** Who could ever make Shiva take a wife?
- **Restraint:** yes. Rati's beauty is described sensually in the source (rule 5): modest bronze sari, dignified pose, reveal by light and Kamadeva's face, no body close-ups.
- **Canon flags:** The pitri ganas born from the sweat of Brahma and the sages are cut (no purpose for the arc). Third eye NOT shown opening here: only a saffron spark (the first real opening is reel 20).

### Reel 3: Spring Cannot Move Him (52 s)
- **Premise:** Kamadeva wants to move the yogi Shiva toward a wife, as Brahma asks for the good of the world; obstacle: Shiva never leaves samadhi and cannot bear even the word 'woman'; stakes: creation cannot go on, and Kamadeva's curse can never end; payoff: with Rati and newborn Spring he floods Shiva's peak with blossoms and still fails: 'Without Maya, this cannot be done.'.
- **Source span:** P1 chars ~14.3k-16.6k (Brahma's worry, his mission to Kamadeva, the request for a helper, Vasanta born of Brahma's sigh, they go to Shiva) + ~29.3k-31.6k (Kamadeva's own account of his attempt and failure).
- **Length:** 52 s. This is the first 'attempt and fail' set piece: the arrival of Spring needs a held tableau (centrepiece) and the failure needs a beat of stillness. 52 s gives 6 shots; cutting below 45 s would drop either Vasanta's birth or the failure, and the reel would lose its turn.
- **Arc:** HOOK Brahma's swan chariot sweeps down to Kamadeva and Rati (motion before 1 s) / SETUP Brahma: 'For the world's good, make Shiva take a wife; then your curse ends.' Kamadeva: 'Give me a helper.' / ESCALATION Brahma sighs, and Vasanta is born: trees burst into flower, cuckoos sing. Kamadeva, Rati and Vasanta fill Shiva's peak with spring; the arrow is drawn. / PAYOFF Shiva sits on, eyes half-closed, untouched; the arrow does not even leave the string. Kamadeva lowers the bow: 'Without Maya, this cannot be done.'
- **Hook:** kinetic: The hamsa ratha dives out of the clouds and brakes in a storm of white feathers.
- **Shot shape (6 shots):** SHOT-001 4.2 s hook: swan chariot lands; SHOT-002 7.6 s Brahma gives the mission; Kamadeva asks for a helper; SHOT-003 11.0 s Brahma's sigh: Vasanta born, the world blooms; SHOT-004 6.8 s the three fly to Shiva's peak; SHOT-005 9.4 s spring floods the grove, chakravaka pair, Rati's graceful turn, bow drawn; SHOT-006 13.0 s centrepiece: Shiva unmoved in samadhi; the bow lowers; the line. Short impact = SHOT-001 4.2 s; centrepiece = SHOT-006 13.0 s; re-hook shot starts at 29.6 s.
- **Voice rest:** SHOT-006 1.0-4.0 s (shot-relative).
- **Last 5 s:** Petals fall on Shiva's still shoulders and slide off; Kamadeva lowers the bow, Rati's hand on his arm; Vasanta's flowers begin to close.
- **Ends on:** If spring itself cannot move him, who can?
- **Restraint:** yes. The 'mood of desire' is shown only as blossoms, birds, wind and music; Rati moves with graceful, modest gestures; no bodily focus.
- **Canon flags:** Part 1 tells the attempt only as Kamadeva's own report to Brahma: staging it is VISUAL_STAGING. Brahma's sigh creating the Mara ganas (P1 ~25k-27.5k) is cut; Kamadeva's ganas are not introduced. The chakravaka pair (speech-to-text 'चक्रवाग') is UNVERIFIED as a word: use only as a pair of birds.

### Reel 4: The Dark Goddess Says Yes (44 s)
- **Premise:** Brahma wants to find the one power that can move Shiva; obstacle: no god, not Vishnu, not Lakshmi, not Kamadeva, can; only Vishnu's Mahamaya, who is beyond form; stakes: without Shiva's marriage creation stops; payoff: after a hundred years of praise on Mandara, Yoganidra appears, dark as kajal on a lion, and promises: 'Shiva himself will be helpless before me.'.
- **Source span:** P1 chars ~16.6k-24.5k: Brahma to Daksha and the sages ('none but Mahamaya'), Daksha vows to do it, Brahma's 100-year praise on Mandara (hymn, voice-over only), Yoganidra appears, her questions, Brahma's request, her promise, she vanishes.
- **Length:** 44 s. A devotional reveal: the hymn is long in the source but becomes one voice-over line; the reel lives on one scale tableau and one reveal. 44 s gives the reveal a 10 s centrepiece and keeps the promise as a clean payoff.
- **Arc:** HOOK Scale tableau: tiny Brahma before the vast Mandara mountain, stars wheeling (a hundred years pass) / SETUP Brahma to Daksha and the sages: 'None but Mahamaya can move him.' Daksha: 'Then let my daughter be her.' / ESCALATION His praise rises; the sky goes dark as kajal; a lion's roar; the goddess on the lion: 'Why have you praised me?' / PAYOFF Brahma asks; she answers: 'Without me no one can move Shankara. He will take a wife, helpless before me.' She vanishes; Brahma bows, then looks toward Daksha's hermitage.
- **Hook:** scale_tableau: Frame 0: Brahma a tiny gold dot at the foot of Mandara under a turning star sky.
- **Shot shape (6 shots):** SHOT-001 6.0 s hook: scale tableau on Mandara, star trails; SHOT-002 4.0 s Brahma's words to Daksha (impact: Daksha's vow); SHOT-003 10.2 s the praise rises, kajal dark spreads; SHOT-004 12.0 s centrepiece: Yoganidra on the lion appears; SHOT-005 5.2 s her promise; SHOT-006 6.6 s payoff: she vanishes, Brahma bows and turns. Short impact = SHOT-002 4.0 s; centrepiece = SHOT-004 12.0 s; re-hook shot starts at 20.2 s.
- **Voice rest:** SHOT-004 1.0-4.0 s (shot-relative).
- **Last 5 s:** An afterglow where she sat; Brahma rises from his bow, his front face turns toward a small fire far below: Daksha's tapovan.
- **Ends on:** In whose house will the goddess be born?
- **Restraint:** no. Reverent framing of the goddess at all times (style lock); low angle, centred.
- **Canon flags:** Hymn is commentary: compress to one voice-over line (SOURCE note 1). 'आप चार मुखों वाली काली हैं' is a possible speech-to-text error: do not use it. Brahma tells Daksha before his praise in P1 order; order kept.

### Reel 5: The Boon and Its Condition (38 s)
- **Premise:** Daksha wants to have the goddess born as his own daughter; obstacle: years of tapasya on air, then water, then leaves; stakes: the goddess sets her own price; payoff: Chandika grants the boon, and adds the condition the whole saga turns on: 'The day you disrespect me, I will leave this body at once.'.
- **Source span:** P1 chars ~31.6k-35.6k: Daksha's tapasya (also told at ~15.9k), Chandika appears as a dark girl with four arms, Daksha's hymn (voice-over), the boon asked, the boon and the condition, she vanishes, Daksha's joy.
- **Length:** 38 s. Short, sharp reel built to land one line. Tapasya is a time-lapse, the appearance a single reveal, the condition the payoff. 38 s keeps the condition inside the last 5 s with a voice rest before it.
- **Arc:** HOOK A single dry leaf falls into Daksha's open palm: his only food (kinetic at 0.5 s) / SETUP Seasons wheel over the thin, bare-chested Daksha; air, then water, then leaves. / ESCALATION A young dark goddess with four arms stands before him: 'Ask your boon.' 'Be my daughter, and Shiva's wife.' 'So be it.' / PAYOFF Her eyes redden slightly: 'But the day you disrespect me, I will leave this body at once.' She vanishes; Daksha smiles, not hearing the warning.
- **Hook:** kinetic: ECU on Daksha's cupped palm, a leaf spins into it.
- **Shot shape (5 shots):** SHOT-001 3.6 s hook: leaf into palm; SHOT-002 8.4 s time-lapse tapasya; SHOT-003 6.6 s Chandika appears; SHOT-004 12.0 s centrepiece: the boon asked and granted, the condition; SHOT-005 7.4 s payoff: she vanishes, Daksha's joyful smile. Short impact = SHOT-001 3.6 s; centrepiece = SHOT-004 12.0 s; re-hook shot starts at 18.6 s.
- **Voice rest:** SHOT-004 5.0-7.5 s (shot-relative).
- **Last 5 s:** Empty air where she stood; Daksha rises, joyful, walking home; his shadow long behind him.
- **Ends on:** Will Daksha ever break her condition?
- **Restraint:** no. Chandika is shown only in dignified frontal or three-quarter staging (bible); the source's body description is not rendered.
- **Canon flags:** Daksha's sons sent wandering by Narada (P1 ~36k) are cut. The condition is CANON (P1 ~35.2k); it is the plant for reels 13-14.

### Reel 6: Born Singing His Name (42 s)
- **Premise:** Sati (the goddess as a child) wants to grow into the bride of Shiva she was born to be; obstacle: she is a small girl in a proud father's house; stakes: the promise of reel 4-5 rests on her; payoff: flowers rain at her birth, she grows like the waxing moon singing Shambhu, Hara, Rudra; Brahma and Narada bless her: 'He who has no equal will be your husband.'.
- **Source span:** P1 chars ~35.9k-38.9k: Daksha marries Virini, the goddess is born (flower rain, rain, conches), Daksha's praise (voice-over), she becomes a crying infant, grows, sings Shiva's names with friends, named Sati, Brahma and Narada's blessing.
- **Length:** 42 s. A growth montage needs a time-lapse centrepiece (infant to girl) and one dialogue beat (the blessing). 42 s gives 6 shots; shorter would cut the naming or the blessing.
- **Arc:** HOOK Flower rain bursts from a clear sky over Daksha's palace (kinetic) / SETUP Virini holds the newborn, glowing; she turns into an ordinary crying baby. / ESCALATION She grows like the waxing moon; with her friends she sings 'Shambhu, Hara, Rudra'; Daksha names her Sati. / PAYOFF Brahma and Narada visit; she bows; Brahma: 'May he who has no equal be your husband.' Sati's eyes lift, shining.
- **Hook:** kinetic: Petals and warm rain fall through sunlight onto the palace roof.
- **Shot shape (6 shots):** SHOT-001 4.0 s hook: flower rain; SHOT-002 6.8 s the birth glow becomes a crying baby in Virini's arms; SHOT-003 10.8 s centrepiece: waxing moons, the girl grows, playing and singing; SHOT-004 5.6 s naming; SHOT-005 8.2 s Brahma and Narada's blessing; SHOT-006 6.6 s payoff: Sati's lifted eyes. Short impact = SHOT-001 4.0 s; centrepiece = SHOT-003 10.8 s; re-hook shot starts at 21.6 s.
- **Voice rest:** SHOT-003 6.5-9.5 s (shot-relative).
- **Last 5 s:** Sati (young girl) looks up from her bow at Brahma, cheeks glowing; behind her Daksha smiles, not yet worried.
- **Ends on:** Will the ascetic who refuses every woman accept her?
- **Restraint:** no. Child and young-girl staging only; the adult body description in the source is not used.
- **Canon flags:** Birth from Virini (P1) vs Daksha's sweat (other sources): keep P1 (WEB_NOTES). Spelling: वीरणी / विरणी variants -> Virini.

### Reel 7: Her Vigil, His Conditions (50 s)
- **Premise:** Sati wants to win Shiva by devotion alone; obstacle: Shiva sits alone on his peak and wants no wife; stakes: her life's wish, and the world's order; payoff: the power of her vigils draws Brahma and Vishnu with their wives to Shiva; seeing them, Shiva names the wife he could accept, and Brahma names Sati..
- **Source span:** P1 chars ~38.9k-40.9k (her month-by-month worship, the river vigil in wet clothes on the Magha full moon, bilva vigil on Krishna chaturdashi; use once, the paragraph is repeated) + P2 chars ~0.9k-4.9k (her vrats, Brahma with Savitri and Vishnu with Lakshmi visit Shiva, Brahma's case, Shiva's conditions, Brahma proposes Sati).
- **Length:** 50 s. Two linked places (river, peak) joined by cause and effect; each needs one held image. The river vigil is the series' ending anchor (reused in reel 21), so it earns a full centrepiece. 50 s.
- **Arc:** HOOK Scale tableau: Sati alone, waist-deep in a moonlit river under the full Magha moon, a diya in her hands / SETUP Her vigils across the months: bilva leaves at night, the diya never out. / ESCALATION On the Himalaya, Brahma with Savitri and Vishnu with Lakshmi arrive; seeing the couples, a first thought of a wife stirs in Shiva. Brahma: 'For the world's sake, take a wife.' / PAYOFF Shiva: 'Only one who can bear my fire: a yogini when I meditate, my beloved when I return.' Brahma: 'Daksha's daughter, Sati. She already wants only you.' Shiva is silent, then nods.
- **Hook:** scale_tableau: Frame 0: the river a silver band, Sati a small crimson figure with one flame.
- **Shot shape (6 shots):** SHOT-001 6.4 s hook: the moonlit river; SHOT-002 4.2 s impact: a bilva leaf placed on the linga stone; SHOT-003 12.0 s centrepiece: vigil montage then match cut from her diya to the Himalaya sun; SHOT-004 8.0 s the two couples arrive; Shiva sees them; SHOT-005 10.6 s Brahma's case and Shiva's conditions; SHOT-006 8.8 s payoff: Brahma names Sati; Shiva's nod. Short impact = SHOT-002 4.2 s; centrepiece = SHOT-003 12.0 s; re-hook shot starts at 22.6 s.
- **Voice rest:** SHOT-003 3.0-6.0 s (shot-relative).
- **Last 5 s:** Shiva's half-closed eyes open fully for the first time in the series and look down the mountain toward the river.
- **Ends on:** He said yes to her name. Will he come to her?
- **Restraint:** yes. The source says wet clothes at the river: fully draped crimson sari, filmed wide or from the shoulders up, never clinging cloth. Shiva's 'kamini' condition is worded modestly ('my beloved').
- **Canon flags:** P1 and P2 list different months for her vrats: show only the river and the bilva night (no month names on screen). The worship-months paragraph appears twice in P1: used once.

### Reel 8: The Boon She Could Not Say (52 s)
- **Premise:** Sati wants to ask Shiva to be her husband when he offers her a boon; obstacle: shyness stops her tongue; stakes: the moment may pass and never return; payoff: Kamadeva's arrows strike them both; Shiva says 'Be my wife again'; Sati finds one sentence: 'Ask my father.'.
- **Source span:** P2 chars ~4.9k-6.4k: Kamadeva with Vasanta and Rati near Shiva, Sati's ashtami fast, Shiva appears, asks her to choose a boon, her shy silence, the Harshana then Mohana arrows, 'Be my wife again', 'ask my father', Shiva returns to his ashram in longing.
- **Length:** 52 s. The silence is the drama: it needs a long held two-shot (centrepiece) and a voice rest. Six shots, 52 s, so the arrow can land as an impact and the answer can be the payoff.
- **Arc:** HOOK At the end of her fast, Shiva steps out of the dawn light before her (kinetic) / SETUP She bows at his feet; he: 'Your vrat is complete. Ask your boon.' / ESCALATION She cannot speak; the silence stretches. Hidden in the trees, Kamadeva draws: the Harshana arrow into Shiva's heart, the Mohana arrow at both. / PAYOFF Shiva forgets his meditation: 'Be my wife again.' Sati, glowing, shy, finds her voice: 'Ask my father for me.' He agrees and is gone; she holds the bilva leaf to her heart.
- **Hook:** kinetic: A pillar of dawn light condenses into Shiva striding forward; the diya flame bends.
- **Shot shape (6 shots):** SHOT-001 4.2 s hook: Shiva appears; SHOT-002 7.0 s her bow, his offer; SHOT-003 13.0 s centrepiece: the held silence, two-shot, then reveal of Kamadeva in the trees; SHOT-004 3.8 s impact: the two arrows (cut on the hit); SHOT-005 9.6 s 'Be my wife again'; SHOT-006 14.4 s payoff: 'Ask my father'; he leaves; the leaf to her heart. Short impact = SHOT-004 3.8 s; centrepiece = SHOT-003 13.0 s; re-hook shot starts at 24.2 s.
- **Voice rest:** SHOT-003 4.0-7.5 s (shot-relative).
- **Last 5 s:** Sati alone on the bank at sunrise, the bilva leaf pressed to her heart, her lowered eyes lifting with a small smile.
- **Ends on:** Will proud Daksha give his daughter to a yogi of the cremation grounds?
- **Restraint:** yes. The arrows' effect is shown as warm light, petals and Shiva's eyes softening; 'shringara' is not shown; no touch beyond his raised blessing hand.
- **Canon flags:** Arrow names Harshana and Mohana are CANON in P2 here; other arrow names are UNVERIFIED (WEB_NOTES). 'नंदा व्रत' is unclear (WEB_NOTES); call it 'her fast' on screen. Place: P2 does not say where she worships; staging at the vigil riverbank is VISUAL_STAGING (keeps the anchor and saves a set).

### Reel 9: The Groom with Serpents (56 s)
- **Premise:** Shiva wants to make Sati his wife the proper way, by asking her father; obstacle: his own doubt, and Daksha's pride; stakes: the promise of reel 8; payoff: Brahma brings Daksha's yes ('My daughter is meant for Shiva alone'), and the wildest wedding procession in the three worlds reaches Daksha's palace; Daksha gives Sati's hand..
- **Source span:** P2 chars ~6.4k-11.2k: Shiva's longing ('Where is Sati?'), Brahma and Savitri to Daksha on the swan chariot, Daksha's yes, Brahma back, Shiva's doubt, the procession of ganas, Shiva on Nandi, arrival, welcome, the wedding (pani-grahana), Vishnu and Lakshmi bless.
- **Length:** 56 s. Two movements (the yes, the procession and wedding) but one premise; the procession is the series' big joyous set piece and needs a 12 s centrepiece. 56 s is the upper end of the plan; splitting would leave a weak 'Brahma asks' reel.
- **Arc:** HOOK Shiva to his ganas: 'Where is Sati?' (voice call at 0.4 s) / SETUP Brahma on the swan chariot to Daksha; Daksha, joyful: 'My daughter is meant for Shiva alone.' / ESCALATION Conches, drums, dancing ganas pour out of the ashram; Shiva rides Nandi with serpents, tiger skin and crescent; the sky fills with flowers. / PAYOFF In Daksha's hall, Daksha places Sati's hand in Shiva's; Vishnu and Lakshmi bless them. One guest keeps looking at the bride's face.
- **Hook:** voice_call: Shiva's call cuts through the silence of the ashram; the ganas turn at once.
- **Shot shape (7 shots):** SHOT-001 4.0 s hook: 'Where is Sati?'; SHOT-002 7.6 s Brahma at Daksha's palace; SHOT-003 6.2 s Daksha's yes (Daksha's pride glows); SHOT-004 12.4 s centrepiece: the procession on the road; SHOT-005 8.6 s arrival and welcome; SHOT-006 9.6 s the wedding: hands joined; SHOT-007 7.6 s payoff: blessing, then Brahma's gaze held on Sati. Short impact = SHOT-001 4.0 s; centrepiece = SHOT-004 12.4 s; re-hook shot starts at 30.2 s.
- **Voice rest:** SHOT-004 4.0-8.0 s (shot-relative).
- **Last 5 s:** Sati with sindoor, hand in Shiva's; flowers falling; the camera drifts to Brahma's front face, his eyes not leaving her face (restraint: only the eyes).
- **Ends on:** Why can't Brahma look away?
- **Restraint:** yes. The lapse is only a too-long gaze; no bodily focus on Sati; she stays dignified and unaware.
- **Canon flags:** Gana instruments in the source are partly garbled ('पटडिभ', 'भेरी सूर्यवंशी'): use conches, drums, bells only. Daksha's line 'My daughter is meant for Shiva alone' is the first half of the relationship turn (old gate check).

### Reel 10: The Trident at the Wedding (46 s)
- **Premise:** Shiva wants to keep his vow to Vishnu: kill anyone who looks at Sati with desire; obstacle: the offender is Brahma, the creator, and Vishnu stands in the way; stakes: if Brahma dies, creation dies; payoff: Vishnu stops the raised trident: 'We three are one.' Shiva, still burning, closes his eyes to see for himself..
- **Source span:** P2 chars ~11.2k-13.3k: Brahma's lapse (his tejas falls, clouds Samvarta, Avarta, Pushkara, Drona roar), Shiva remembers Vishnu's word, raises the trishula, sages cry out, Daksha raises his hands, Vishnu intervenes, Shiva: 'I will create alone', Vishnu's smile, 'Brahma is not different from you'.
- **Length:** 46 s. A single confrontation with a raise, a block and a turn; the trident raise is the impact, Vishnu's block the centrepiece. 46 s; the long cosmology is held back for reel 11.
- **Arc:** HOOK Thunderclouds crack open over the wedding fire (kinetic) / SETUP Brahma's shame: a burning ember of light falls from him to the ground; he covers his face. / ESCALATION Shiva remembers Vishnu's words; the trishula rises; the sages cry out; Daksha throws up his hands. / PAYOFF Vishnu steps between them: 'Do not. He creates, I protect, you dissolve. We three are one.' Shiva: 'Then show me.' He closes his eyes, trishula still raised.
- **Hook:** kinetic: Lightning splits the evening sky above the courtyard; lamps gutter.
- **Shot shape (6 shots):** SHOT-001 3.6 s hook: thunder; SHOT-002 7.0 s Brahma's shame, the falling ember; SHOT-003 4.2 s impact: the trishula rises (shake <= 1 s); SHOT-004 11.8 s centrepiece: Vishnu steps in, the argument; SHOT-005 8.4 s Shiva's 'I will create alone', Vishnu's smile; SHOT-006 11.0 s payoff: 'We three are one', Shiva closes his eyes. Short impact = SHOT-001 3.6 s; centrepiece = SHOT-004 11.8 s; re-hook shot starts at 26.6 s.
- **Voice rest:** SHOT-003 0.8-3.6 s (shot-relative).
- **Last 5 s:** Shiva's face in close-up, eyes closing, the trishula tip still high in frame; Vishnu's hand resting on the shaft.
- **Ends on:** What will Shiva see behind closed eyes?
- **Restraint:** yes. Brahma's lapse is shown ONLY as shame and a falling ember of light (the source's literal detail is not rendered); no violence lands.
- **Canon flags:** 'Vishnu's word before the wedding' is told only here as a memory (P2): voice-over, no flashback scene. Cloud names are kept off screen.

### Reel 11: Three Are One (50 s)
- **Premise:** Shiva wants to see for himself whether Brahma is truly part of him; obstacle: Maya has clouded his own knowledge; stakes: Brahma's life, and Shiva's vow; payoff: Vishnu enters him as light; Shiva sees creation from one golden egg, the three gods as one body, and Sati leaving and returning as Parvati; he opens his eyes and lowers the trident..
- **Source span:** P2 chars ~13.3k-20.4k: Vishnu's teaching on creation (voice-over only), Shiva meditates, Vishnu enters as light, the inner vision (cosmic egg, three bodies, Shiva with Sati on Meru and Kailash, Sati vanishing and reborn as Parvati, Narasimha, dissolution), Shiva wakes, spares Brahma.
- **Length:** 50 s. A vision reel: almost no dialogue, so it can carry the series' biggest scale images. One 12 s centrepiece (the egg) and a short impact (the trident lowered). 50 s; the cosmology lecture is cut to two voice-over lines.
- **Arc:** HOOK Scale tableau: inside Shiva's mind, a tiny Shiva before a vast golden cosmic egg in dark water / SETUP Vishnu's light enters Shiva's chest; the egg cracks, Meru rises, the world forms. / ESCALATION One body splits into Brahma (gold, four faces), Vishnu (blue) and Shiva (crystal, five faces), then they melt back into one. He sees himself with Sati on Kailash; she fades, and a girl of the mountains rises in her place. / PAYOFF Shiva opens his eyes, lowers the trident: Brahma is spared. He looks at Sati with new knowledge and a flicker of sorrow.
- **Hook:** scale_tableau: Frame 0: a golden egg filling the frame, a tiny meditating silhouette at its foot.
- **Shot shape (6 shots):** SHOT-001 6.6 s hook: the cosmic egg; SHOT-002 8.4 s Vishnu's light enters; SHOT-003 12.2 s centrepiece: creation and the three-in-one; SHOT-004 7.4 s Sati on Kailash fades, Parvati rises (silhouette); SHOT-005 3.8 s impact: eyes open, trident lowers; SHOT-006 11.6 s payoff: Brahma spared, Shiva's look at Sati. Short impact = SHOT-005 3.8 s; centrepiece = SHOT-003 12.2 s; re-hook shot starts at 27.2 s.
- **Voice rest:** SHOT-003 5.0-9.0 s (shot-relative).
- **Last 5 s:** Shiva lowers the trishula to the floor; Brahma bows his four heads; Shiva's gaze rests on Sati, tender and a little sad.
- **Ends on:** Shiva has seen her leave. When will it happen?
- **Restraint:** no. Reverent; Parvati appears only as a silhouette in amber light (her face is first seen in reel 19).
- **Canon flags:** Narasimha and the battles in the vision are cut (no purpose for the arc). Shiva's five faces in the vision vs one face in the rest of the series: show five only inside the vision (P2).

### Reel 12: Above the Clouds (44 s)
- **Premise:** Sati wants to a home with Shiva safe from the storms; obstacle: the monsoon: clouds swallow sun and moon and frighten her; stakes: their happiness; payoff: Shiva smiles: clouds never climb above the Himalaya's waist; she chooses the Himalaya peak, and they live above the clouds. Far below, her father lights a fire..
- **Source span:** P2 chars ~20.4k-25.6k: Shiva seats Sati on Nandi to the Himalaya peak, sends the ganas away, the wildflower garland, the mirror, Kamadeva's spring again (cut), the monsoon and her fear, Shiva's three mountains, she chooses the Himalaya, the peak above the clouds; ~25.6k Daksha starts his yajna.
- **Length:** 44 s. A quiet love reel with one threat (the storm) and a gentle payoff, then a cliff. 44 s; the long mountain descriptions become one centrepiece climb through the clouds.
- **Arc:** HOOK Nandi bounds up the mountain road with Sati on his back, Shiva beside (kinetic) / SETUP On the slopes: Shiva hangs a wildflower garland on her; they look into one mirror. / ESCALATION The monsoon rolls in: black clouds, lightning, wind; Sati afraid: 'Make us a home where these cannot reach.' / PAYOFF Shiva smiles: 'Clouds never climb above the Himalaya's waist.' She chooses the Himalaya; they rise through the clouds to a sunlit peak. Cut: far below, Daksha lights a great fire.
- **Hook:** kinetic: Nandi's hooves strike stone, snow flies, Sati's pallu streams.
- **Shot shape (6 shots):** SHOT-001 4.4 s hook: Nandi's climb; SHOT-002 7.0 s the wildflower garland, the mirror; SHOT-003 6.2 s the monsoon rolls in; SHOT-004 8.2 s her fear, her request; SHOT-005 12.6 s centrepiece: Shiva's answer, the rise through the clouds to the sunlit peak; SHOT-006 5.6 s payoff cliff: Daksha's yajna fire far below. Short impact = SHOT-001 4.4 s; centrepiece = SHOT-005 12.6 s; re-hook shot starts at 25.8 s.
- **Voice rest:** SHOT-005 7.0-10.0 s (shot-relative).
- **Last 5 s:** From the sunlit peak, down through a gap in the clouds: a pinpoint of yajna fire; then a close-up of Daksha lighting it, his face hard.
- **Ends on:** Why has Daksha lit a great fire, and not invited them?
- **Restraint:** yes. 'Ramana' is shown only as companionship: the garland, the mirror, walking together; no embrace beyond a hand on a shoulder.
- **Canon flags:** Kamadeva's second spring at the Himalaya (P2 ~22k) is cut here (it repeats reel 3). Mani-kuhas and Sumeru descriptions are cut to one line.

### Reel 13: The Yajna Without Him (38 s)
- **Premise:** Sati wants to understand why she and Shiva alone were not invited to her father's yajna; obstacle: Daksha calls Shiva 'the skull-bearer' and her 'too proud to be asked'; stakes: the condition she set at her birth; payoff: she wants to curse her father, holds it back, and remembers her own vow: disrespect her, and she leaves her body..
- **Source span:** P2 chars ~25.6k-27.4k: Daksha's great yajna (88,000 rishis, 64,000 udgatas and adhvaryus, Vishnu presiding, Brahma directing, everything invited) except Shiva the skull-bearer and Sati; Sati hears, her face and eyes redden, the urge to curse, the vow remembered; + Vijaya's report at ~29.4k for Daksha's words.
- **Length:** 38 s. One blow and one decision. The yajna tableau is the hook, Sati's face the centrepiece. 38 s; the decision itself is kept for reel 14 so this ends on the remembered vow.
- **Arc:** HOOK Scale tableau: rows of fires to the horizon, 88,000 sages chanting / SETUP Everyone is invited, rivers, mountains, oceans as figures of light; Daksha to the priests: 'He carries skulls. He has no place at my yajna.' / ESCALATION On the peak, Sati hears it; she sits down on the ground; her face darkens, her eyes go red; a curse rises to her lips. / PAYOFF She stops. Her own voice from long ago: 'The day you disrespect me, I will leave this body at once.'
- **Hook:** scale_tableau: Frame 0: an aerial plane of a thousand fire pits, Daksha a small bronze figure at the centre.
- **Shot shape (5 shots):** SHOT-001 5.6 s hook: the yajna tableau; SHOT-002 8.0 s the invitations, Daksha's line; SHOT-003 4.0 s impact: the word reaches Sati (the garland stops swaying); SHOT-004 12.4 s centrepiece: Sati's anger, she sits, eyes redden, the curse held; SHOT-005 8.0 s payoff: the vow remembered (echo of reel 5). Short impact = SHOT-003 4.0 s; centrepiece = SHOT-004 12.4 s; re-hook shot starts at 17.6 s.
- **Voice rest:** SHOT-004 3.0-6.0 s (shot-relative).
- **Last 5 s:** Extreme close-up of Sati's reddened eyes closing slowly; over it, Chandika's line from reel 5 in Sati's own voice.
- **Ends on:** Will she keep the vow?
- **Restraint:** no. Anger in eyes, breath and cloth only (style lock).
- **Canon flags:** P2 detail: Sati does not go to the yajna; she hears of it at home. P1 recap says she went and burned in the fire: FLAGGED, P2 used. Who tells her is not said in P2: staging it as a messenger's whisper is VISUAL_STAGING; or she hears it in meditation (writer's choice).

### Reel 14: The Vow Kept (40 s)
- **Premise:** Sati wants to answer the insult without cursing her father, and keep the world's work alive; obstacle: she loves Shiva, and leaving him is the price; stakes: her life; payoff: she chooses to be reborn as the daughter of Himavan and Mena, closes every gate of her body by yoga, and leaves through the crown as light; Vijaya's cry rises over the mountain..
- **Source span:** P2 chars ~27.4k-29.0k (her thought of rebirth as Parvati, the yogic departure, Vijaya's grief) + ~33.0k-33.7k (her prior resolve: Himavan, Mena as her mother).
- **Length:** 40 s. The series' emotional centre. It needs stillness, a long centrepiece of the departure and a voice rest; dialogue is one inner line. 40 s, no more, so it never lingers on death.
- **Arc:** HOOK Sati presses her palm flat on the ground; the wind stops dead (kinetic, 0.6 s) / SETUP Inner voice: 'Shiva loves now because of me. For the world I must return: as the daughter of Himavan and Mena.' / ESCALATION She closes her eyes; one by one the lamps around her go still; light gathers at her crown. / PAYOFF A column of Rani Pink light rises from her crown into the sky; her body rests, fully draped, eyes closed. Vijaya runs in and cries out.
- **Hook:** kinetic: Palm to earth; every flame and hair stops moving in the same frame.
- **Shot shape (5 shots):** SHOT-001 3.4 s hook: palm to earth, wind stops; SHOT-002 8.8 s the resolve (inner voice), a glimpse of the snow palace of Himavan; SHOT-003 7.0 s the gates close: lamps still, breath slows; SHOT-004 13.0 s centrepiece: the crown-light rises (voice rest); SHOT-005 7.8 s payoff: Vijaya runs in, kneels, cries out. Short impact = SHOT-001 3.4 s; centrepiece = SHOT-004 13.0 s; re-hook shot starts at 19.2 s.
- **Voice rest:** SHOT-004 4.0-8.0 s (shot-relative).
- **Last 5 s:** Vijaya kneels by Sati's resting body and touches her face; her cry ('Mausi!') rings out over the cloud sea, a far figure on a path turns.
- **Ends on:** What will Shiva do when he hears?
- **Restraint:** yes. SOURCE rule 8 and bible: no wound, no skull split shown; the departure is a crown-light; the body is fully draped, eyes closed, face serene.
- **Canon flags:** 'मस्तक का स्फोट' (skull burst) is CANON in P2 but never shown: only light. P1 recap (yogic fire at the yajna) is FLAGGED and not used.

### Reel 15: The Cry on the Mountain (34 s)
- **Premise:** Shiva wants to find what the cry means; obstacle: he comes too late; stakes: everything he had; payoff: he finds Sati gone, hears Vijaya's words, and rises like a fire at the end of an age; meteors fall from his anger..
- **Source span:** P2 chars ~28.2k-29.9k: Shiva returning from sandhya hears Vijaya, rushes on the wind, finds Sati, will not let her go, touches her face, asks; Vijaya tells everything; Shiva rises like fire, meteors.
- **Length:** 34 s. A short, fast reel between two stillnesses: run, find, learn, rise. 34 s with 5 shots; the rise is one held centrepiece.
- **Arc:** HOOK Vijaya's cry: 'Mausi!' (voice call at 0.4 s) as Shiva turns on the path / SETUP He runs on the wind up the mountain. / ESCALATION He kneels by Sati, touches her face again and again: 'Sati?' Vijaya: 'Daksha called you a skull-bearer. She left her body.' / PAYOFF Shiva rises, burning like the sun at the end of an age; meteors tear across the sky.
- **Hook:** voice_call: The cry heard from far away; Shiva's head snaps toward it.
- **Shot shape (5 shots):** SHOT-001 3.4 s hook: the cry, Shiva turns; SHOT-002 5.0 s the run on the wind; SHOT-003 8.6 s he finds her, touches her face; SHOT-004 6.8 s Vijaya tells him; SHOT-005 10.2 s centrepiece: he rises in wrath, meteors. Short impact = SHOT-001 3.4 s; centrepiece = SHOT-005 10.2 s; re-hook shot starts at 17.0 s.
- **Voice rest:** SHOT-005 2.0-5.0 s (shot-relative).
- **Last 5 s:** Low angle: Shiva standing over Sati's body, jata lifting like flame, meteors streaking behind him; his two eyes burn, the third stays a closed mark.
- **Ends on:** What will his anger do to Daksha's yajna?
- **Restraint:** yes. Grief shown through his hands on her face and his breath; her body remains draped and serene; meteors are light, not destruction.
- **Canon flags:** P2: he was at sandhya vandana; keep the dusk path.

### Reel 16: Virabhadra (50 s)
- **Premise:** Shiva (through Virabhadra) wants to destroy the yajna that insulted Sati; obstacle: the gods and the dikpalas guard it; stakes: the order of the worlds; payoff: Virabhadra and the ganas wreck the yajna; Shiva strikes Bhaga and Surya down; the gods flee; the yajna itself flees as a deer and, sent back by Brahma, enters Sati's body..
- **Source span:** P2 chars ~29.9k-31.7k: Shiva at the yajna, sees the dikpalas and Vishnu, sends Virabhadra, the ganas destroy it, the gods resist, Shiva enters, Bhaga's eyes, Surya's teeth, the gods flee, the yajna as a deer to Brahma's realm, it returns and enters Sati's body.
- **Length:** 50 s. The only full action reel: it needs a kinetic hook, two impacts and one centrepiece of destruction, all without gore. 50 s with 7 shots.
- **Arc:** HOOK Virabhadra lands in the middle of the yajna ground; fire pits burst (kinetic) / SETUP Shiva, arriving above, sees the dikpalas with their weapons and Vishnu at the centre; he sent Virabhadra first. / ESCALATION The ganas tear down banners and altars; the gods resist; Shiva strides in. Bhaga rushes him: a flick of Shiva's finger and Bhaga reels, blinded. Surya challenges: one blow and Surya staggers back. The gods run. / PAYOFF The yajna becomes a golden deer and leaps into the sky; Shiva follows; from Brahma's realm the deer returns and melts into Sati's resting body as light.
- **Hook:** kinetic: A dark giant drops into the fire field; a ring of flame blows out from his landing.
- **Shot shape (7 shots):** SHOT-001 4.0 s hook: Virabhadra lands; SHOT-002 6.4 s Shiva surveys the yajna; SHOT-003 10.4 s the ganas wreck it; SHOT-004 4.4 s impact: Bhaga blinded (light flash, no wound); SHOT-005 7.6 s Surya struck, the gods flee; SHOT-006 5.8 s the yajna-deer leaps; SHOT-007 11.4 s centrepiece: the chase and the deer's return into Sati's body as light. Short impact = SHOT-004 4.4 s; centrepiece = SHOT-007 11.4 s; re-hook shot starts at 25.2 s.
- **Voice rest:** SHOT-003 4.0-8.0 s (shot-relative).
- **Last 5 s:** On the dark peak, the golden deer-light settles into Sati's resting body; Shiva, arriving, stops and looks down at her.
- **Ends on:** With the yajna gone, what is left for Shiva but grief?
- **Restraint:** yes. SOURCE rule 8: no gore. Bhaga's eyes and Surya's teeth are shown as a flash and a recoil, never wounds. Daksha is not beheaded (P1 recap variant FLAGGED, not used).
- **Canon flags:** Virabhadra is SENT by Shiva in P2; P1 recap says born from his jata with Mahakali: FLAGGED, P2 used. Daksha's fate is not told in P2; do not show him harmed (he grieves in reel 17).

### Reel 17: Grief Across the Sky (40 s)
- **Premise:** Shiva wants to hold on to Sati; obstacle: she is gone, and his grief shakes the worlds; stakes: the balance of creation; payoff: he lifts her onto his shoulder and wanders all the worlds; Daksha mourns; the gods decide in secret that the body must leave him, and Vishnu raises his chakra..
- **Source span:** P2 chars ~31.7k-34.0k: Shiva's lament over Sati (her face, teeth, lips, brows: voice-over memory), he carries her body across the sky through all worlds, the worlds suffer, Daksha mourns, the gods confer, Vishnu decides on a secret plan.
- **Length:** 40 s. The grief needs one long sky image (centrepiece) and a short decision; no dialogue for Shiva, so the voice rest can be long. 40 s.
- **Arc:** HOOK Scale tableau: a giant Shiva striding across the star sky, Sati draped on his shoulder, worlds tiny below / SETUP Before that, on the peak, he kneels and remembers her smile; he lifts her. / ESCALATION Mountains crack, seas rise, the sun dims as he passes; at the wrecked yajna Daksha sits among ashes, mourning. / PAYOFF Vishnu, Brahma and the gods in a dark council; Vishnu lifts one finger and the Sudarshan chakra begins to spin.
- **Hook:** scale_tableau: Frame 0: worlds as small lit bowls far below a striding silhouette.
- **Shot shape (6 shots):** SHOT-001 6.0 s hook: the sky stride; SHOT-002 7.4 s on the peak: he lifts her; SHOT-003 10.4 s centrepiece: the wandering, the worlds suffer; SHOT-004 4.2 s short: Daksha mourns at the ashes; SHOT-005 5.2 s the council decides; SHOT-006 6.8 s payoff: the chakra begins to spin. Short impact = SHOT-004 4.2 s; centrepiece = SHOT-003 10.4 s; re-hook shot starts at 23.8 s.
- **Voice rest:** SHOT-003 3.0-7.0 s (shot-relative).
- **Last 5 s:** Close-up of the Sudarshan chakra waking on Vishnu's finger, its teeth catching starlight; Vishnu's eyes full of sorrow, not anger.
- **Ends on:** What will Vishnu's chakra do?
- **Restraint:** yes. Sati's body always fully draped, face serene, held with care; no decay; grief in Shiva's eyes and breath.
- **Canon flags:** Daksha mourning is CANON (P2 ~32.7k).

### Reel 18: Lights upon the Earth (42 s)
- **Premise:** Vishnu wants to free Shiva from grief without waking his wrath; obstacle: Shiva will not let go of her; stakes: the worlds; payoff: the chakra gently parts the body, and where each part falls a light blooms on earth: the Shakti Peethas; Shiva's arms are empty, his grief eases, and he sits down in tapasya..
- **Source span:** P2 chars ~34.0k-35.6k: Vishnu's secret chakra, the parts fall, Shakti Peethas arise, Shiva's attachment eases, his arms empty, he grows calm and returns to yoga.
- **Length:** 42 s. A visual reel of falling lights; one centrepiece of the lights blooming across the land, one short impact as the last light leaves his shoulder. 42 s.
- **Arc:** HOOK The chakra flies out of Vishnu's hand in a silver arc (kinetic) / SETUP It follows Shiva across the sky, silent, unseen by him. / ESCALATION Petal-shaped lights drop from the draped form, one by one, and where they touch the earth lotus-lights bloom: temples of the goddess. / PAYOFF The last light falls; Shiva's arms are empty. He looks at his hands, then sits on a snow peak, eyes closing in tapasya.
- **Hook:** kinetic: The chakra leaves the finger with a ring of light; the camera rides behind it.
- **Shot shape (6 shots):** SHOT-001 4.0 s hook: the chakra flies; SHOT-002 6.6 s it follows Shiva unseen; SHOT-003 12.6 s centrepiece: lights fall and bloom across the land; SHOT-004 3.6 s impact: the last light leaves; SHOT-005 7.0 s empty hands; SHOT-006 8.2 s payoff: he sits in tapasya. Short impact = SHOT-004 3.6 s; centrepiece = SHOT-003 12.6 s; re-hook shot starts at 23.2 s.
- **Voice rest:** SHOT-003 4.0-8.0 s (shot-relative).
- **Last 5 s:** Shiva seated alone on a bare snow peak, eyes closing, his empty hands resting on his knees; far below, the lotus-lights glow across the dark land.
- **Ends on:** Who can wake him now?
- **Restraint:** yes. SOURCE rule 8: no dismemberment is shown; the body is a draped form from which lights fall; the chakra never touches it on screen.
- **Canon flags:** Sudarshan chakra: speaker's telling (P2); the classical Kalika Purana is said to differ (gods enter the body): UNVERIFIED, flagged for the owner (old stage 1 note). No Peetha names or counts on screen (not in the source).

### Reel 19: Born to the Mountain (40 s)
- **Premise:** Parvati wants to become Shiva's wife again, as Sati vowed; obstacle: Shiva is lost in tapasya and wants nothing; stakes: a new demon, Tarakasura, can be killed only by Shiva's son; payoff: born to Mena and Himavan, she grows, asks her father's leave and quietly serves Shiva without ever disturbing him: the yogini he once asked for. Far away, Tarakasura's shadow falls over the worlds..
- **Source span:** P2 chars ~35.6k-37.9k: Sati's portion born from Mena, named Parvati, childhood with the mountain girls, her resolve, Shiva's hard tapasya, she grows up, asks Himavan's leave, serves Shiva without disturbing him; Tarakasura's boon and terror, the gods' council.
- **Length:** 40 s. Birth, growth and service as one movement, then the threat as a cliff. 40 s; the growth montage is the centrepiece, mirroring reel 6 on purpose.
- **Arc:** HOOK A falling light streaks down the snow mountains into Himavan's palace (kinetic) / SETUP Mena holds the newborn; Himavan names her Parvati; she grows playing with the mountain girls. / ESCALATION Grown, she bows to Himavan: 'Let me serve him.' At Shiva's peak she sweeps the stone, brings flowers and water, and sits apart in silence while he meditates. / PAYOFF Cut: a giant shadow over burning lands: Tarakasura, who can be killed only by a son of Shiva. The gods look toward the meditating Shiva.
- **Hook:** kinetic: The light from reel 18 drops like a star into a snow palace; windows flare.
- **Shot shape (5 shots):** SHOT-001 4.2 s hook: the light falls into the palace; SHOT-002 6.6 s Mena, Himavan, the newborn; SHOT-003 11.2 s centrepiece: Parvati grows (mirror of reel 6), her resolve; SHOT-004 7.6 s her silent service at Shiva's peak; SHOT-005 10.4 s payoff cliff: Tarakasura's shadow, the gods look to Shiva. Short impact = SHOT-001 4.2 s; centrepiece = SHOT-003 11.2 s; re-hook shot starts at 22.0 s.
- **Voice rest:** SHOT-004 3.0-6.0 s (shot-relative).
- **Last 5 s:** Tarakasura's silhouette over a burning plain, amber eyes; then the gods in a huddle looking up toward a far peak where Shiva sits unmoving.
- **Ends on:** How can a son be born to a god who will not open his eyes?
- **Restraint:** no. Child and young-woman staging; serving look fully draped.
- **Canon flags:** Mena 'best among Shiva's ganas' and 'like a mother to Sati before' (P2 ~35.9k): unclear, not used. Tarakasura's boon is CANON here (P2 ~37.7k).

### Reel 20: The Flower Arrow Burns (55 s)
- **Premise:** Kamadeva wants to break Shiva's tapasya so he turns to Parvati; obstacle: the curse of reel 1: Shiva's eye-fire is waiting for him; stakes: his own body, and the gods' hope against Tarakasura; payoff: his arrow works for one moment, Shiva's eyes fall on Parvati, then the third eye opens and Kamadeva burns to ash; Rati falls weeping; Parvati learns beauty and service cannot win him..
- **Source span:** P2 chars ~37.9k-39.6k: the gods ask Kamadeva again, his fear, he goes with Vasanta and Rati, permanent spring, Parvati serving, the arrow, Shiva's samadhi wavers toward Parvati, his anger, the third eye, Kamadeva to ash (Ananga), Rati's plea, the gods flee, Shiva back in samadhi, Parvati's realisation.
- **Length:** 55 s. The payoff of the whole Kamadeva thread (reels 1-3): it needs room for his fear (callback), a spring tableau, the arrow, and the series' only third-eye fire as the centrepiece. 55 s with 7 shots.
- **Arc:** HOOK Spring explodes across the snow grove: blossoms burst through the frost (kinetic) / SETUP The gods beg Kamadeva; he hesitates, remembering Brahma's words; Rati grips his arm; he goes, with Vasanta. / ESCALATION Parvati serves near the meditating Shiva; Kamadeva draws and lets fly; Shiva's eyes open, fall on Parvati for one breath, then turn and find Kamadeva. / PAYOFF The third eye opens: saffron fire; Kamadeva turns to ash (no pain shown, a golden form dissolving). Rati falls weeping. Shiva closes his eyes. Parvati stands alone with her flowers: beauty and service were not enough.
- **Hook:** kinetic: Frost cracks on a branch and a blossom bursts open in the same frame.
- **Shot shape (7 shots):** SHOT-001 4.0 s hook: spring breaks the frost; SHOT-002 8.2 s the gods ask; Kamadeva's fear (callback to reel 1-2); SHOT-003 6.4 s Parvati serving; Kamadeva hides; SHOT-004 9.6 s the arrow; Shiva's eyes open on Parvati; SHOT-005 3.6 s impact: the third eye opens (shake <= 1 s); SHOT-006 12.4 s centrepiece: the burning, ash drifting (voice rest); SHOT-007 10.8 s payoff: Rati weeps, Shiva re-enters samadhi, Parvati alone. Short impact = SHOT-005 3.6 s; centrepiece = SHOT-006 12.4 s; re-hook shot starts at 28.2 s.
- **Voice rest:** SHOT-006 4.0-8.0 s (shot-relative).
- **Last 5 s:** Ash drifts across the snow; Rati kneels over it, hands folded in plea; Shiva's eyes are closed again; Parvati stands apart, the flowers slipping from her basket.
- **Ends on:** If not beauty, what will win him?
- **Restraint:** yes. The burning is light and ash, never a burning body; Rati's grief is dignified (kneeling, folded hands).
- **Canon flags:** The source does not narrate Kamadeva's restoration; do not show it (old plan agreed). Order (P2): Parvati born and serving BEFORE Kamadeva burns; P1 recap order differs: FLAGGED, P2 used.

### Reel 21: Her Own Tapasya (52 s)
- **Premise:** Parvati wants to win Shiva by her own power, not by any arrow; obstacle: years of fasting, and Shiva's own test in disguise; stakes: her life, and the world's hope; payoff: she keeps Sati's vigil alone; a young brahmachari mocks her choice; she does not bend; he shows his true form and accepts her, and this time she answers him herself..
- **Source span:** P2 chars ~39.6k-40.6k: Parvati renounces all comforts, years of tapasya without food or water, her body thin; Shiva pleased, comes as a brahmachari to test her, satisfied, appears in his real form and accepts her.
- **Length:** 52 s. The series' answer to reel 8: the same vigil composition (reel 7) now kept alone, then a test scene with two voices. 52 s; the test needs a held two-shot centrepiece; the acceptance is the payoff.
- **Arc:** HOOK Scale tableau: Parvati alone at night by a frozen river, one diya, under the full moon (the reel 7 composition) / SETUP Seasons pass over her: snow, rain, sun; she thins, the diya never goes out, a bilva leaf between two fingers. / ESCALATION A young brahmachari with a staff: 'Why waste yourself on an ash-smeared beggar?' She: 'Say no more. My heart is his.' / PAYOFF The brahmachari's form melts into Shiva; he holds out his hand: 'Will you be my wife?' This time she answers herself: 'Yes.'
- **Hook:** scale_tableau: Frame 0 reuses reel 7's river vigil frame, but the river is frozen and the figure wears bark.
- **Shot shape (6 shots):** SHOT-001 6.2 s hook: the vigil composition (anchor); SHOT-002 9.4 s the seasons over her, she thins; SHOT-003 4.0 s impact: the brahmachari's staff strikes the ice; SHOT-004 10.6 s centrepiece: the test, two-shot; SHOT-005 7.8 s the reveal: Shiva's true form; SHOT-006 14.0 s payoff: 'Will you be my wife?' 'Yes.'. Short impact = SHOT-003 4.0 s; centrepiece = SHOT-004 10.6 s; re-hook shot starts at 30.2 s.
- **Voice rest:** SHOT-002 3.0-6.5 s (shot-relative).
- **Last 5 s:** Parvati's eyes lift to meet his and she speaks the word she could not say in reel 8; her hand in his; the diya flame steadies.
- **Ends on:** Shiva has said yes. Can the gods now be saved?
- **Restraint:** no. Tapasya look: amber bark garment shaded crimson, matted hair knot, thinned frame, but never emaciated or shocking.
- **Canon flags:** The brahmachari's words are not in the source: lines are VISUAL_STAGING written by the writer, kept short and respectful; mark them. The river vigil echo is VISUAL_STAGING (old plan ending anchor).

### Reel 22: The Son Who Ends the Dark (45 s)
- **Premise:** Parvati and Shiva wants to complete the marriage the gods waited for; obstacle: Tarakasura, whom only their son can defeat; stakes: the three worlds; payoff: the grand wedding at Himavan's palace, Kartikeya is born, Tarakasura falls, balance returns; and the eyes that opened before the world began close in peace..
- **Source span:** P2 chars ~40.6k-41.6k: the wedding at Himavan's palace with all gods, sages and ganas, life on Kailash, Kartikeya's birth, Tarakasura slain, balance restored (the closing 'moral' paragraphs ~41.6k-43.6k are commentary: one voice-over line at most).
- **Length:** 45 s. The finale is told briefly in the source, so it must stay brief: three set pieces (wedding, birth, victory) and a bookend. 45 s.
- **Arc:** HOOK Conches and a storm of flowers over Himavan's snow palace (kinetic) / SETUP Himavan gives Parvati's hand; gods, sages and ganas fill the hall; Nandi and the ganas dance. / ESCALATION On Kailash a light is born: Kartikeya, a radiant boy-warrior; he takes up the shakti spear; on the burning plain Tarakasura roars. / PAYOFF One throw: the spear of light; Tarakasura falls (no gore, he dissolves into ash-light); the sky clears. Last image: Adya Kali's three eyes, as in reel 1, close slowly in peace.
- **Hook:** kinetic: A wall of conches blows at once; petals whirl in the snow.
- **Shot shape (6 shots):** SHOT-001 4.0 s hook: conches, flower storm; SHOT-002 9.0 s the wedding: Himavan gives her hand; SHOT-003 7.6 s Kartikeya born on Kailash; SHOT-004 10.4 s Kartikeya vs Tarakasura; SHOT-005 3.6 s impact: the spear throw; SHOT-006 10.4 s centrepiece + payoff: Tarakasura falls, the sky clears, Shiva and Parvati on Kailash, Kali's eyes close (bookend). Short impact = SHOT-005 3.6 s; centrepiece = SHOT-006 10.4 s; re-hook shot starts at 20.6 s.
- **Voice rest:** SHOT-004 5.0-8.0 s (shot-relative).
- **Last 5 s:** Shiva and Parvati seated on Kailash with Kartikeya; dissolve to Adya Kali's three eyes in the void (reel 1 SHOT-001 framing), which close slowly; MAIN theme ends on its first note.
- **Ends on:** (series end) none; end card only
- **Restraint:** yes. Tarakasura's defeat without gore (light and ash); the wedding modest and grand; the Kali bookend reverent.
- **Canon flags:** Kartikeya and Tarakasura are told only in summary (P2): keep brief (old plan). The Kali bookend is VISUAL_STAGING: it reuses reel 1 SHOT-001 framing (owner to approve). Single-faced Kartikeya is UNVERIFIED (the six-faced form is traditional); bible note.


## C. Context packet per reel

Each block is the writer's input for that reel, together with the LAST entry of the continuity ledger. Packets are in `story_plan_v2.json` reels[].context with the same fields; previous_reel_end_state is copied mechanically from the previous reel's end_state_out, so the chain cannot drift. The global en/hi/mr name table is `story_plan_v2.json` names.

### Context packet: reel 2, The Curse Bends
- **story_so_far:**
  - Before the world, Adya Kali was there; Markandeya tells the sages a story Brahma told first.
  - Brahma made the gods, the sages, Daksha and Sandhya; then golden Kamadeva with a flower bow.
  - Kamadeva tested his arrow on Brahma's own court; Shiva rebuked Brahma; shamed, Brahma cursed Kamadeva to burn in Mahadeva's eye-fire.
  - Reel 1 ended with Kamadeva on his knees: can a curse be undone?
- **previous_reel_end_state** (from reel 1):
  - place: ENV-BRAHMA-SABHA (lotus assembly in the clouds): raised lotus throne centre, four Charcoal Iron pillars, concentric petal steps; petals scattered on the steps; time: morning light dimmed by a passing cloud shadow (OUTRO look: brightness 0.15-0.40, low saturation); wind almost still
  - CHAR-KAMADEVA: near, centre-right, on the petal step before the throne; kneeling on both knees, palms pressed together, looking up; facing toward Brahma (up, screen left-centre); charcoal dhoti, gold ornaments, flower garland, pomegranate-flower earrings; flower bow (PROP-KAMA-BOW) lying at his knee with one petal on it; arrows gathered, not notched; fear, pleading, eyes glistening, barely breathing
  - CHAR-BRAHMA: far, centre, in front of the lotus throne; standing (rose in SHOT-009), cursing arm lowered, silhouette turning toward Kamadeva; facing toward Kamadeva; white dhoti with gold border, uttariya, gold crown band, four heads with white beards; a bead of sweat earlier on the brow; anger cooling, face unreadable
  - CHAR-SANDHYA: left side of the court (last seen SHOT-007); standing, veil drawn close, face turned away; facing away from Brahma; four arms, fully draped twilight-violet sari, veil over both shoulders; shame, dignity
  - off screen: CHAR-SHIVA released after SHOT-008 (appeared from the cloud shadow on the left, rebuked Brahma)
  - off screen: CHAR-MANASA-PUTRAS (sages) released after SHOT-008, heads bowed in shame
  - off screen: CHAR-DAKSHA created in SHOT-004 among the mind-born, not singled out on screen
  - off screen: CHAR-KALI only in the cold open (ENV-COSMIC-VOID); CHAR-MARKANDEYA frame (ENV-MARKANDEYA-ASHRAM, dawn) last seen SHOT-003
  - last frame: Close-up on Kamadeva's eyes, locked on Brahma; a last petal lands on the bow at his knee; Brahma's still silhouette far behind; caption 'Can a curse be undone?'
- **open_question_in:** Can a curse be undone? (narration: 'Would Brahma ever take it back?')
- **must_not_repeat:** the arrow on Brahma's court and Sandhya's turn-away (reel 1 SHOT-007); Shiva's rebuke line 'she's your own daughter' (reel 1 SHOT-008); the curse line 'Fire from Mahadeva's eye will burn you' word for word: refer to it, do not replay it; caption 'Can a curse be undone?'; Kamadeva's birth and naming
- **cast_present:** CHAR-KAMADEVA, CHAR-BRAHMA, CHAR-DAKSHA, CHAR-RATI, CHAR-MANASA-PUTRAS
- **locations_used:** ENV-BRAHMA-SABHA
- **props_in_play:** PROP-KAMA-BOW, PROP-PUSHPA-BANA
- **continuity_flags:** Open on the reel 1 last frame: Kamadeva kneeling centre-right, bow at his knee with one petal, Brahma standing far centre; Same court lighting: cloud shadow lifting during the payoff (BUILD -> HOOK brightness); Daksha: bronze silk dhoti, white uttariya, tall gold crown band (not the tapasya look yet); Rati: bronze sari with gold border, golden-lotus eyes, rain-cloud hair knot; Kamadeva's red tint stays faint (palms, soles, cheeks only)
- **end_state_out:**
  - place: ENV-BRAHMA-SABHA, edge of the petal steps, looking out to a far snow peak; time: morning, cloud shadow lifted, warm key back
  - CHAR-KAMADEVA: near, screen right; standing, bow in left hand, right hand holding Rati's; facing three-quarter away, up toward the far peak; charcoal dhoti, garland, bow and five arrows in sash; bold hope, a playful smile back
  - CHAR-RATI: near, screen left of Kamadeva; standing, hand in his, other hand at her pallu; facing up toward the far peak; bronze sari with gold border, gold ornaments; calm, devoted
  - CHAR-DAKSHA: mid, behind them, left; standing, palms joined in blessing; facing toward the couple; bronze silk dhoti, white uttariya, crown band; pleased
  - off screen: CHAR-BRAHMA vanished in light (antardhana) mid-reel
  - off screen: CHAR-SHIVA gone to his own place (said, not shown)
  - last frame: Two figures from behind, small against a vast cloud sea, a snow peak lit far away
- **mood:** Starts in the OUTRO hush of reel 1 (60 bpm, D minor, unresolved Dsus2), lifts into warm awe (D Lydian) on Rati's reveal; MAIN theme fragment on the payoff.
- **language_notes (en / hi / mr):** Kamadeva (short: Kama) / कामदेव (काम) / कामदेव (काम); Brahma / ब्रह्मा जी / ब्रह्मदेव; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Daksha / दक्ष / दक्ष; Rati / रति / रती; Mahadeva / महादेव / महादेव

### Context packet: reel 3, Spring Cannot Move Him
- **story_so_far:**
  - Kamadeva was born of Brahma's mind with a flower bow and tested it on Brahma's own court.
  - Shiva rebuked Brahma; Brahma cursed Kamadeva to burn in Shiva's eye-fire.
  - Brahma softened it: he will burn, but live again when Shiva takes a wife.
  - Daksha gave Kamadeva Rati, and Kamadeva boasted he would move even Shiva.
- **previous_reel_end_state** (from reel 2):
  - place: ENV-BRAHMA-SABHA, edge of the petal steps, looking out to a far snow peak; time: morning, cloud shadow lifted, warm key back
  - CHAR-KAMADEVA: near, screen right; standing, bow in left hand, right hand holding Rati's; facing three-quarter away, up toward the far peak; charcoal dhoti, garland, bow and five arrows in sash; bold hope, a playful smile back
  - CHAR-RATI: near, screen left of Kamadeva; standing, hand in his, other hand at her pallu; facing up toward the far peak; bronze sari with gold border, gold ornaments; calm, devoted
  - CHAR-DAKSHA: mid, behind them, left; standing, palms joined in blessing; facing toward the couple; bronze silk dhoti, white uttariya, crown band; pleased
  - off screen: CHAR-BRAHMA vanished in light (antardhana) mid-reel
  - off screen: CHAR-SHIVA gone to his own place (said, not shown)
  - last frame: Two figures from behind, small against a vast cloud sea, a snow peak lit far away
- **open_question_in:** Who could ever make Shiva take a wife?
- **must_not_repeat:** the curse speech of reel 2; Rati's first reveal (reel 2 centrepiece); Brahma on the lotus throne in the court (now he comes down in the swan chariot)
- **cast_present:** CHAR-BRAHMA, CHAR-KAMADEVA, CHAR-RATI, CHAR-VASANTA, CHAR-SHIVA, CHAR-GANAS
- **locations_used:** ENV-BRAHMA-SABHA (edge, cloud sea), ENV-SHIVA-PEAK, ENV-TAPAS-GROVE
- **props_in_play:** PROP-HAMSA-RATHA, PROP-KAMA-BOW, PROP-PUSHPA-BANA, PROP-TRISHULA
- **continuity_flags:** Kamadeva and Rati start where reel 2 ended (edge of the cloud court, hand in hand); Shiva's look must match reel 1 SHOT-008: crystal-ash skin, jatajut with crescent, serpents, tiger skin, third eye a closed mark; Shiva's eyes half-closed in yoga throughout; no saffron in this reel; Vasanta: bright youth wreathed in blossoms, petals drift from his hands (first appearance; becomes Kamadeva's permanent friend)
- **end_state_out:**
  - place: ENV-TAPAS-GROVE below ENV-SHIVA-PEAK, a snow summit with blossoming trees; time: clear high-altitude afternoon, cool Moon Silver rim on Shiva
  - CHAR-SHIVA: mid, centre, on a rock seat; seated in padmasana, eyes half-closed, trishula planted at his right; facing front; tiger skin, serpents, crescent; petals on his shoulders; untouched calm
  - CHAR-KAMADEVA: near, screen left, foreground; standing, bow lowered to his side, arrow back in the sash; facing toward Shiva, head bowing; charcoal dhoti, garland; defeat, awe
  - CHAR-RATI: near, beside Kamadeva; standing, hand on his bow arm; facing toward Kamadeva; bronze sari; concern
  - CHAR-VASANTA: mid, screen right; standing, hands open, flowers closing around him; facing toward Shiva; flower crown and sash; puzzled
  - last frame: Shiva small and still at centre, the three helpers in the foreground, petals sliding off his shoulders
- **mood:** Hook 60 bpm ambient, then BUILD 128 hypnotic techno with birdsong colour as spring floods in; it cuts to a single drone at the failure (the music itself is 'unmoved').
- **language_notes (en / hi / mr):** Kamadeva (short: Kama) / कामदेव (काम) / कामदेव (काम); Brahma / ब्रह्मा जी / ब्रह्मदेव; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Rati / रति / रती; Vasanta (spring) / वसंत / वसंत. Maya = 'माया' in hi/mr; keep 'Mahamaya' for reel 4.

### Context packet: reel 4, The Dark Goddess Says Yes
- **story_so_far:**
  - Brahma cursed Kamadeva, then softened it: he will burn, but return when Shiva takes a wife.
  - Daksha gave him Rati; Brahma gave him Vasanta, the spring.
  - Together they filled Shiva's peak with spring, and failed: 'Without Maya, this cannot be done.'
- **previous_reel_end_state** (from reel 3):
  - place: ENV-TAPAS-GROVE below ENV-SHIVA-PEAK, a snow summit with blossoming trees; time: clear high-altitude afternoon, cool Moon Silver rim on Shiva
  - CHAR-SHIVA: mid, centre, on a rock seat; seated in padmasana, eyes half-closed, trishula planted at his right; facing front; tiger skin, serpents, crescent; petals on his shoulders; untouched calm
  - CHAR-KAMADEVA: near, screen left, foreground; standing, bow lowered to his side, arrow back in the sash; facing toward Shiva, head bowing; charcoal dhoti, garland; defeat, awe
  - CHAR-RATI: near, beside Kamadeva; standing, hand on his bow arm; facing toward Kamadeva; bronze sari; concern
  - CHAR-VASANTA: mid, screen right; standing, hands open, flowers closing around him; facing toward Shiva; flower crown and sash; puzzled
  - last frame: Shiva small and still at centre, the three helpers in the foreground, petals sliding off his shoulders
- **open_question_in:** If spring itself cannot move him, who can?
- **must_not_repeat:** spring and blossom imagery as the main look (reel 3); this reel is night, stone and kajal dark; Shiva on screen (he is only spoken of); the reel 1 Kali cold-open framing (eyes ECU); Yoganidra is shown full figure on the lion
- **cast_present:** CHAR-BRAHMA, CHAR-DAKSHA, CHAR-MANASA-PUTRAS, CHAR-YOGANIDRA
- **locations_used:** ENV-BRAHMA-SABHA, ENV-MANDARA
- **props_in_play:** PROP-KHADGA, PROP-NEELKAMAL, PROP-KAMANDALU, PROP-AKSHARA-MALA
- **continuity_flags:** Yoganidra: dark as kajal, four arms, on a lion, khadga and blue lotus, open hair; lit ground so she reads darkest in frame; She must read as the same goddess as reel 1's Adya Kali (same three-eye calm, Midnight Indigo, Rani Pink accent), but a different form; Brahma's hamsa/swan chariot may be parked at the foot of Mandara
- **end_state_out:**
  - place: ENV-MANDARA summit at night, afterglow fading; time: night, star sky
  - CHAR-BRAHMA: mid, centre; rising from a full bow, palms joined; facing three-quarter toward screen right, down the mountain; white dhoti, crown band, kamandalu set beside him; joy, relief, resolve
  - off screen: CHAR-YOGANIDRA vanished
  - off screen: CHAR-DAKSHA begins his tapasya at ENV-DAKSHA-TAPOVAN (told by voice)
  - off screen: Kamadeva, Rati, Vasanta remain near Shiva (not shown)
  - last frame: Empty lion seat of light dissolving; Brahma tiny against the stars, a small fire glowing far below
- **mood:** HOOK ambient 60 bpm, D Dorian awe; choir pad swells on the reveal; the KALI theme (from music_bible themes) enters on the lion's roar; no techno in this reel.
- **language_notes (en / hi / mr):** Brahma / ब्रह्मा जी / ब्रह्मदेव; Daksha / दक्ष / दक्ष; Mahamaya / महामाया / महामाया; Yoganidra / योगनिद्रा / योगनिद्रा; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं). Shankara = शंकर / शंकर. Mandara = मंदराचल / मंदार पर्वत.

### Context packet: reel 5, The Boon and Its Condition
- **story_so_far:**
  - Brahma cursed Kamadeva, then softened it: he burns, but returns when Shiva takes a wife.
  - Kamadeva, Rati and Spring failed to move Shiva: 'Without Maya, this cannot be done.'
  - Brahma praised Mahamaya on Mandara for a hundred years; Yoganidra promised to move Shiva.
  - Daksha vowed his daughter would be her.
- **previous_reel_end_state** (from reel 4):
  - place: ENV-MANDARA summit at night, afterglow fading; time: night, star sky
  - CHAR-BRAHMA: mid, centre; rising from a full bow, palms joined; facing three-quarter toward screen right, down the mountain; white dhoti, crown band, kamandalu set beside him; joy, relief, resolve
  - off screen: CHAR-YOGANIDRA vanished
  - off screen: CHAR-DAKSHA begins his tapasya at ENV-DAKSHA-TAPOVAN (told by voice)
  - off screen: Kamadeva, Rati, Vasanta remain near Shiva (not shown)
  - last frame: Empty lion seat of light dissolving; Brahma tiny against the stars, a small fire glowing far below
- **open_question_in:** In whose house will the goddess be born?
- **must_not_repeat:** Yoganidra on the lion (reel 4): Chandika is a standing young girl, no lion; the long hymns (one voice-over line at most)
- **cast_present:** CHAR-DAKSHA, CHAR-CHANDIKA
- **locations_used:** ENV-DAKSHA-TAPOVAN
- **props_in_play:** PROP-NEELKAMAL, PROP-KHADGA
- **continuity_flags:** Daksha tapasya variant: bare-chested, clay-brown loincloth, matted hair, thin frame (bible); Chandika: a young girl, dark, four arms, blue lotus, khadga, boon hand, eyes slightly reddened, open hair; The condition line must be written so reels 13-14 can echo it word for word in all three languages
- **end_state_out:**
  - place: ENV-DAKSHA-TAPOVAN at dusk; time: dusk, long shadows
  - CHAR-DAKSHA: mid, screen left, walking away from camera toward his ashram; upright, energy back, palms joined at chest; facing away (screen left); tapasya loincloth, matted hair; joy, pride
  - off screen: CHAR-CHANDIKA vanished
  - last frame: The empty clearing where Chandika stood; a blue lotus petal on the ground
- **mood:** Sparse: low drone, wind, one bell on her appearance; the condition lands on silence (voice rest), then the 'unresolved' Dsus2 colour.
- **language_notes (en / hi / mr):** Daksha / दक्ष / दक्ष; Chandika / चंडिका / चंडिका; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं). Condition line, keep fixed: en 'The day you disrespect me, I will leave this body at once.' hi 'जिस दिन तुम मेरा अनादर करोगे, मैं उसी पल यह शरीर छोड़ दूँगी।' mr 'ज्या दिवशी तू माझा अनादर करशील, त्याच क्षणी मी हे शरीर सोडेन.'

### Context packet: reel 6, Born Singing His Name
- **story_so_far:**
  - Kamadeva's curse will end only when Shiva takes a wife, and spring could not move him.
  - Mahamaya promised Brahma she would move Shiva.
  - She told Daksha she would be born his daughter and Shiva's wife, and warned: if he ever disrespects her, she leaves her body.
- **previous_reel_end_state** (from reel 5):
  - place: ENV-DAKSHA-TAPOVAN at dusk; time: dusk, long shadows
  - CHAR-DAKSHA: mid, screen left, walking away from camera toward his ashram; upright, energy back, palms joined at chest; facing away (screen left); tapasya loincloth, matted hair; joy, pride
  - off screen: CHAR-CHANDIKA vanished
  - last frame: The empty clearing where Chandika stood; a blue lotus petal on the ground
- **open_question_in:** Will Daksha ever break her condition?
- **must_not_repeat:** the condition line itself (reel 5) - only a glance of foreboding at most; Chandika's adult four-armed form (she is now a human baby)
- **cast_present:** CHAR-DAKSHA, CHAR-VIRINI, CHAR-SATI-CHILD, CHAR-SAKHIS, CHAR-BRAHMA, CHAR-NARADA
- **locations_used:** ENV-DAKSHA-PALACE
- **props_in_play:** PROP-VINA, PROP-PUJA-THALI
- **continuity_flags:** Daksha back in palace look (bronze silk dhoti, white uttariya, crown band), hair groomed again; Sati-child carries Sati's face key (lotus face, arched brows, braid) so the adult in reel 7 matches; Narada: vina (PROP-VINA)
- **end_state_out:**
  - place: ENV-DAKSHA-PALACE courtyard; time: late morning
  - CHAR-SATI-CHILD: near, centre; rising from a bow, hands folded; facing up toward Brahma (screen right); small crimson skirt and wrap, braid; joy, shy hope
  - CHAR-BRAHMA: mid, screen right; standing, blessing palm raised; facing down toward Sati; white dhoti, crown band; kind
  - CHAR-NARADA: mid, beside Brahma; standing, vina on shoulder; facing toward Sati; -; smiling
  - CHAR-DAKSHA: far, screen left; standing, arms folded; facing toward Sati; palace look; proud
  - last frame: The girl's shining eyes in medium close-up; blessing light on her face
- **mood:** Warm D Lydian 'wonder', light percussion, children's song motif built on the MAIN theme degrees; no BUILD techno.
- **language_notes (en / hi / mr):** Daksha / दक्ष / दक्ष; Virini / वीरणी / वीरणी; Sati / सती / सती; Brahma / ब्रह्मा जी / ब्रह्मदेव; Narada / नारद / नारद; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं). Shambhu = शंभू / शंभू; Hara = हर; Rudra = रुद्र.

### Context packet: reel 7, Her Vigil, His Conditions
- **story_so_far:**
  - Kamadeva's curse ends only when Shiva takes a wife; spring could not move him.
  - Mahamaya promised to move Shiva and was born as Daksha's daughter, warning him never to disrespect her.
  - She grew up singing Shiva's names; Brahma blessed her: 'May he who has no equal be your husband.'
- **previous_reel_end_state** (from reel 6):
  - place: ENV-DAKSHA-PALACE courtyard; time: late morning
  - CHAR-SATI-CHILD: near, centre; rising from a bow, hands folded; facing up toward Brahma (screen right); small crimson skirt and wrap, braid; joy, shy hope
  - CHAR-BRAHMA: mid, screen right; standing, blessing palm raised; facing down toward Sati; white dhoti, crown band; kind
  - CHAR-NARADA: mid, beside Brahma; standing, vina on shoulder; facing toward Sati; -; smiling
  - CHAR-DAKSHA: far, screen left; standing, arms folded; facing toward Sati; palace look; proud
  - last frame: The girl's shining eyes in medium close-up; blessing light on her face
- **open_question_in:** Will the ascetic who refuses every woman accept her?
- **must_not_repeat:** Sati as a child (she is now a young woman); Brahma's blessing line from reel 6; Kamadeva's arrows (they come in reel 8)
- **cast_present:** CHAR-SATI, CHAR-SHIVA, CHAR-BRAHMA, CHAR-SAVITRI, CHAR-VISHNU, CHAR-LAKSHMI, CHAR-GANAS
- **locations_used:** ENV-VIGIL-RIVERBANK, ENV-SHIVA-PEAK
- **props_in_play:** PROP-BILVA-PATRA, PROP-VIGIL-DIYA, PROP-PUJA-THALI, PROP-TRISHULA
- **continuity_flags:** ESTABLISH THE ANCHOR: the riverbank set, the diya, the bilva leaf between two fingers, the Magha full moon; reel 21 must reuse this exact composition; Adult Sati: crimson sari, Rani Pink border, amber ornaments, long braid, NO sindoor yet; Shiva's peak = same summit as reel 3 (snow rock seat), spring gone, cold clear light
- **end_state_out:**
  - place: ENV-SHIVA-PEAK summit; time: day, cold clear light
  - CHAR-SHIVA: mid, centre, rock seat; seated, eyes now fully open, chin lowered; facing down the mountain, screen left; tiger skin, serpents, crescent, trishula at his side; a first stir of longing under calm
  - CHAR-BRAHMA: mid, screen right; standing beside Savitri, palms joined; facing toward Shiva; -; hopeful
  - CHAR-VISHNU: mid, screen left; standing beside Lakshmi, hand raised in support; facing toward Shiva; -; gentle smile
  - off screen: CHAR-SATI at ENV-VIGIL-RIVERBANK continuing her vrat (shukla ashtami fast next)
  - off screen: Kamadeva, Rati, Vasanta hide nearby on the slope (said in P2, shown in reel 8)
  - last frame: Shiva's open eyes in close-up, the far river glinting below
- **mood:** River: unplugged piano MAIN theme, 60 bpm, moon hush. Peak: low brass and choir; a single held note on Shiva's nod.
- **language_notes (en / hi / mr):** Sati / सती / सती; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Brahma / ब्रह्मा जी / ब्रह्मदेव; Vishnu / विष्णु / विष्णू; Lakshmi / लक्ष्मी / लक्ष्मी; Savitri / सावित्री / सावित्री; Daksha / दक्ष / दक्ष; Himalaya / हिमालय / हिमालय. yogini = योगिनी / योगिनी. bilva = बेलपत्र / बेलपान.

### Context packet: reel 8, The Boon She Could Not Say
- **story_so_far:**
  - Born as Daksha's daughter, the goddess Sati grew up singing Shiva's names and kept vigils for him.
  - Her vigils drew Brahma and Vishnu to Shiva; Shiva named the wife he could accept, and Brahma named Sati.
  - Kamadeva, Rati and Spring still wait near Shiva; Kamadeva's curse ends only if Shiva takes a wife.
- **previous_reel_end_state** (from reel 7):
  - place: ENV-SHIVA-PEAK summit; time: day, cold clear light
  - CHAR-SHIVA: mid, centre, rock seat; seated, eyes now fully open, chin lowered; facing down the mountain, screen left; tiger skin, serpents, crescent, trishula at his side; a first stir of longing under calm
  - CHAR-BRAHMA: mid, screen right; standing beside Savitri, palms joined; facing toward Shiva; -; hopeful
  - CHAR-VISHNU: mid, screen left; standing beside Lakshmi, hand raised in support; facing toward Shiva; -; gentle smile
  - off screen: CHAR-SATI at ENV-VIGIL-RIVERBANK continuing her vrat (shukla ashtami fast next)
  - off screen: Kamadeva, Rati, Vasanta hide nearby on the slope (said in P2, shown in reel 8)
  - last frame: Shiva's open eyes in close-up, the far river glinting below
- **open_question_in:** He said yes to her name. Will he come to her?
- **must_not_repeat:** the moonlit river-vigil hook composition (reel 7): this is dawn, not night; Shiva's conditions speech (reel 7); spring flooding the grove as the main image (reel 3)
- **cast_present:** CHAR-SATI, CHAR-SHIVA, CHAR-KAMADEVA, CHAR-RATI, CHAR-VASANTA
- **locations_used:** ENV-VIGIL-RIVERBANK
- **props_in_play:** PROP-BILVA-PATRA, PROP-VIGIL-DIYA, PROP-KAMA-BOW, PROP-PUSHPA-BANA
- **continuity_flags:** Riverbank set exactly as reel 7 but at dawn (east key, warm); Kamadeva's look as reels 1-3; arrow flight is the only Arrow Energy neon; Sati: no sindoor yet; the bilva leaf she holds in reel 7 is the same prop; Shiva arrives on foot, no Nandi
- **end_state_out:**
  - place: ENV-VIGIL-RIVERBANK; time: sunrise
  - CHAR-SATI: near, centre-left; kneeling, bilva leaf pressed to her heart; facing toward the river (screen right), eyes lifting; crimson sari, Rani Pink border, no sindoor; shy joy, resolve
  - CHAR-KAMADEVA: far, in the trees, screen right edge; lowering the bow, grinning at Rati; facing toward Rati; -; triumph, relief
  - off screen: CHAR-SHIVA returned to his Himalaya ashram, longing, sits in meditation and remembers Brahma's words
  - last frame: Sati in medium close-up with the sunrise in the river behind her; a tiny glint of the flower bow in the trees
- **mood:** Dawn ambient; the KALI/MAIN theme in a tender major lift on 'Be my wife again'; the silence before the arrows is true quiet (voice rest, low drone only).
- **language_notes (en / hi / mr):** Sati / सती / सती; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Kamadeva (short: Kama) / कामदेव (काम) / कामदेव (काम); Rati / रति / रती; Vasanta (spring) / वसंत / वसंत; Daksha / दक्ष / दक्ष. Harshana = हर्षण, Mohana = मोहन (same in mr).

### Context packet: reel 9, The Groom with Serpents
- **story_so_far:**
  - The goddess was born as Daksha's daughter Sati, with a warning: disrespect her and she leaves her body.
  - Her vigils brought Shiva to her; Kamadeva's arrows struck them both; Shiva said 'Be my wife again.'
  - Sati asked him to ask her father properly.
- **previous_reel_end_state** (from reel 8):
  - place: ENV-VIGIL-RIVERBANK; time: sunrise
  - CHAR-SATI: near, centre-left; kneeling, bilva leaf pressed to her heart; facing toward the river (screen right), eyes lifting; crimson sari, Rani Pink border, no sindoor; shy joy, resolve
  - CHAR-KAMADEVA: far, in the trees, screen right edge; lowering the bow, grinning at Rati; facing toward Rati; -; triumph, relief
  - off screen: CHAR-SHIVA returned to his Himalaya ashram, longing, sits in meditation and remembers Brahma's words
  - last frame: Sati in medium close-up with the sunrise in the river behind her; a tiny glint of the flower bow in the trees
- **open_question_in:** Will proud Daksha give his daughter to a yogi of the cremation grounds?
- **must_not_repeat:** Kamadeva's arrows (reel 8); the river vigil; Brahma's lapse itself shown beyond the gaze (reel 10 opens on it)
- **cast_present:** CHAR-SHIVA, CHAR-GANAS, CHAR-NANDI, CHAR-BRAHMA, CHAR-SAVITRI, CHAR-DAKSHA, CHAR-VIRINI, CHAR-SATI, CHAR-NARADA, CHAR-MANASA-PUTRAS, CHAR-VISHNU, CHAR-LAKSHMI
- **locations_used:** ENV-SHIVA-PEAK, ENV-DAKSHA-PALACE, ENV-PROCESSION-ROAD
- **props_in_play:** PROP-HAMSA-RATHA, PROP-TRISHULA, PROP-PINAKA, PROP-KAPALA, PROP-VINA
- **continuity_flags:** SINDOOR starts here, at the wedding, and stays on Sati in every later reel up to her departure; Shiva's groom look = his ascetic look (serpents, tiger skin, crescent, kapala); no crown; Ganas: joyous and rowdy, never monstrous; 5-7 visible; Daksha is joyful here: his warmth must be clear so reel 13's turn hurts
- **end_state_out:**
  - place: ENV-DAKSHA-PALACE wedding hall, sacred fire burning; time: evening, many lamps
  - CHAR-SATI: mid, centre-left; standing beside Shiva, hand in his, head slightly bowed; facing front; crimson bridal sari, Rani Pink border, SINDOOR, wedding garland; joy
  - CHAR-SHIVA: mid, centre-right; standing, hand holding Sati's; facing toward Sati; tiger skin, serpents, crescent, wedding garland; tender
  - CHAR-BRAHMA: mid-far, screen right; seated as officiant, front face turned to Sati; facing toward Sati; -; unable to look away
  - CHAR-DAKSHA: mid, screen left; standing, palms joined; facing toward the couple; palace look; proud joy
  - CHAR-VISHNU: far, screen left; blessing hand raised, Lakshmi beside him; facing toward the couple; -; serene
  - last frame: Over the couple's shoulders, Brahma's face in soft focus behind the fire, eyes fixed on the bride
- **mood:** BUILD 128 bpm club_folk_groove for the procession (ganas' drums), gana chants; wedding in warm D Lydian; the last bar drops to a single uneasy low note on Brahma's gaze.
- **language_notes (en / hi / mr):** Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Sati / सती / सती; Brahma / ब्रह्मा जी / ब्रह्मदेव; Daksha / दक्ष / दक्ष; Nandi / नंदी / नंदी; Vishnu / विष्णु / विष्णू; Lakshmi / लक्ष्मी / लक्ष्मी; Narada / नारद / नारद

### Context packet: reel 10, The Trident at the Wedding
- **story_so_far:**
  - Sati, the goddess born as Daksha's daughter, won Shiva by her vigils; Kamadeva's arrows did the rest.
  - Brahma carried Daksha's yes; the ganas danced Shiva to Daksha's palace; Daksha gave Sati's hand.
  - At the wedding, Brahma could not look away from the bride.
- **previous_reel_end_state** (from reel 9):
  - place: ENV-DAKSHA-PALACE wedding hall, sacred fire burning; time: evening, many lamps
  - CHAR-SATI: mid, centre-left; standing beside Shiva, hand in his, head slightly bowed; facing front; crimson bridal sari, Rani Pink border, SINDOOR, wedding garland; joy
  - CHAR-SHIVA: mid, centre-right; standing, hand holding Sati's; facing toward Sati; tiger skin, serpents, crescent, wedding garland; tender
  - CHAR-BRAHMA: mid-far, screen right; seated as officiant, front face turned to Sati; facing toward Sati; -; unable to look away
  - CHAR-DAKSHA: mid, screen left; standing, palms joined; facing toward the couple; palace look; proud joy
  - CHAR-VISHNU: far, screen left; blessing hand raised, Lakshmi beside him; facing toward the couple; -; serene
  - last frame: Over the couple's shoulders, Brahma's face in soft focus behind the fire, eyes fixed on the bride
- **open_question_in:** Why can't Brahma look away?
- **must_not_repeat:** the procession (reel 9); the hand-giving ritual (reel 9); Shiva's third eye: it stays CLOSED (only his two eyes burn)
- **cast_present:** CHAR-SHIVA, CHAR-BRAHMA, CHAR-VISHNU, CHAR-DAKSHA, CHAR-SATI, CHAR-MANASA-PUTRAS, CHAR-NARADA, CHAR-LAKSHMI
- **locations_used:** ENV-DAKSHA-PALACE
- **props_in_play:** PROP-TRISHULA, PROP-SUDARSHAN-CHAKRA
- **continuity_flags:** Same hall and lamps as the reel 9 end; Sati keeps her sindoor and garland; Vishnu: Sky Teal, conch, chakra and mace; the Sudarshan chakra is only seen resting on his finger (it is used for real in reel 18); Shiva's wrath colour = Neel Cyan energy and Moon Silver, not saffron
- **end_state_out:**
  - place: ENV-DAKSHA-PALACE wedding hall, storm clouds above; time: night, lightning
  - CHAR-SHIVA: mid, centre; standing, trishula raised high in right hand, eyes closed; facing front; tiger skin, serpents, wedding garland; wrath held still, turning inward
  - CHAR-VISHNU: mid, screen right; standing close, one hand resting on the trishula shaft; facing toward Shiva; -; calm smile
  - CHAR-BRAHMA: near-left, low; kneeling, face half-covered by his hands; facing down; -; shame
  - CHAR-SATI: far, screen left; standing, hands at her pallu; facing toward Shiva; sindoor, garland; worry
  - CHAR-DAKSHA: far, screen left; hands raised; facing toward Shiva; -; fear
  - last frame: Close-up of Shiva's closed eyes and the raised trident tip, lightning behind
- **mood:** DROP colour without full DnB: half_time_dnb pulse under the trident raise (176 bpm feel), cut to silence on Vishnu's block; Phrygian 'dark' colour.
- **language_notes (en / hi / mr):** Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Brahma / ब्रह्मा जी / ब्रह्मदेव; Vishnu / विष्णु / विष्णू; Daksha / दक्ष / दक्ष; Sati / सती / सती; trishula (trident) / त्रिशूल / त्रिशूळ

### Context packet: reel 11, Three Are One
- **story_so_far:**
  - Sati, the goddess born as Daksha's daughter, married Shiva at Daksha's palace.
  - At the wedding Brahma lost control of his gaze; Shiva, bound by a vow, raised his trident to kill him.
  - Vishnu stopped him: 'We three are one.' Shiva closed his eyes to see it himself.
- **previous_reel_end_state** (from reel 10):
  - place: ENV-DAKSHA-PALACE wedding hall, storm clouds above; time: night, lightning
  - CHAR-SHIVA: mid, centre; standing, trishula raised high in right hand, eyes closed; facing front; tiger skin, serpents, wedding garland; wrath held still, turning inward
  - CHAR-VISHNU: mid, screen right; standing close, one hand resting on the trishula shaft; facing toward Shiva; -; calm smile
  - CHAR-BRAHMA: near-left, low; kneeling, face half-covered by his hands; facing down; -; shame
  - CHAR-SATI: far, screen left; standing, hands at her pallu; facing toward Shiva; sindoor, garland; worry
  - CHAR-DAKSHA: far, screen left; hands raised; facing toward Shiva; -; fear
  - last frame: Close-up of Shiva's closed eyes and the raised trident tip, lightning behind
- **open_question_in:** What will Shiva see behind closed eyes?
- **must_not_repeat:** the wedding (reel 9) and the argument lines (reel 10); Parvati's face (only a silhouette)
- **cast_present:** CHAR-SHIVA, CHAR-VISHNU, CHAR-BRAHMA, CHAR-SATI, CHAR-PARVATI, CHAR-DAKSHA
- **locations_used:** ENV-COSMIC-EGG, ENV-COSMIC-VOID, ENV-DAKSHA-PALACE
- **props_in_play:** PROP-TRISHULA, PROP-SUDARSHAN-CHAKRA
- **continuity_flags:** Open on the reel 10 last frame (closed eyes, raised trident), then into the vision; The ENV-COSMIC-VOID palette = reel 1 cold open (it is the same void before creation); Parvati silhouette in amber (her later palette), not crimson
- **end_state_out:**
  - place: ENV-DAKSHA-PALACE wedding hall, storm cleared, lamps steady; time: night, calm
  - CHAR-SHIVA: mid, centre; standing, trishula lowered, butt on the floor; facing toward Sati (screen left); wedding garland; tender, a flicker of sorrow
  - CHAR-BRAHMA: near-left; rising from his knees, four heads bowed; facing toward Shiva; -; relief, gratitude
  - CHAR-SATI: mid, screen left; standing, meeting Shiva's look; facing toward Shiva; sindoor, garland; relief, love
  - CHAR-VISHNU: mid, screen right; standing, hand back at his side; facing toward Shiva; -; smile
  - last frame: Two-shot of Shiva and Sati across the hall, the fire between them
- **mood:** OUTRO-like awe: choir pad, D Dorian, a wide reverb space; MAIN theme on full strings at the egg; the Parvati moment hints the later PARVATI/KALI theme.
- **language_notes (en / hi / mr):** Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Vishnu / विष्णु / विष्णू; Brahma / ब्रह्मा जी / ब्रह्मदेव; Sati / सती / सती; Parvati / पार्वती / पार्वती; Kailash / कैलाश / कैलास

### Context packet: reel 12, Above the Clouds
- **story_so_far:**
  - The goddess Sati married Shiva; at the wedding Shiva nearly killed Brahma for a lapse of gaze.
  - Vishnu showed him that the three gods are one; in that vision Shiva also saw Sati leave and return as a mountain girl.
  - He spared Brahma and left with Sati.
- **previous_reel_end_state** (from reel 11):
  - place: ENV-DAKSHA-PALACE wedding hall, storm cleared, lamps steady; time: night, calm
  - CHAR-SHIVA: mid, centre; standing, trishula lowered, butt on the floor; facing toward Sati (screen left); wedding garland; tender, a flicker of sorrow
  - CHAR-BRAHMA: near-left; rising from his knees, four heads bowed; facing toward Shiva; -; relief, gratitude
  - CHAR-SATI: mid, screen left; standing, meeting Shiva's look; facing toward Shiva; sindoor, garland; relief, love
  - CHAR-VISHNU: mid, screen right; standing, hand back at his side; facing toward Shiva; -; smile
  - last frame: Two-shot of Shiva and Sati across the hall, the fire between them
- **open_question_in:** Shiva has seen her leave. When will it happen?
- **must_not_repeat:** the vision (reel 11); Kamadeva or spring as the main image; the full yajna (reel 13): only a far fire and Daksha's face
- **cast_present:** CHAR-SHIVA, CHAR-SATI, CHAR-NANDI, CHAR-GANAS, CHAR-DAKSHA
- **locations_used:** ENV-PROCESSION-ROAD, ENV-MONSOON-RIDGE, ENV-HIMALAYA-HOME, ENV-YAJNA-GROUND
- **props_in_play:** PROP-WILDFLOWER-GARLAND, PROP-DARPAN, PROP-YAJNA-KUNDA
- **continuity_flags:** Sati keeps sindoor; the wedding garland is replaced by the wildflower garland (PROP-WILDFLOWER-GARLAND), which she keeps wearing in reels 13-14; Nandi: same bull as reel 9; ENV-HIMALAYA-HOME = the peak above the clouds; it is the place of her departure in reel 14
- **end_state_out:**
  - place: ENV-HIMALAYA-HOME (peak above the clouds), then a cut to ENV-YAJNA-GROUND; time: golden late afternoon above; dusk below
  - CHAR-SATI: mid, screen left; standing at the peak's edge, leaning on Shiva's arm; facing out over the cloud sea; crimson sari, sindoor, wildflower garland; peace
  - CHAR-SHIVA: mid, beside her; standing, arm around her shoulder; facing out over the cloud sea; tiger skin, serpents, crescent; content
  - CHAR-DAKSHA: close-up (cut); lighting the yajna fire with a ladle; facing down into the fire; palace look, priest's shawl; pride, hardness
  - off screen: CHAR-NANDI and the ganas dismissed ('come when I remember you')
  - last frame: Close-up of Daksha's face lit from below by the first flame
- **mood:** HOOK kinetic drums for the climb, then unplugged warmth; the monsoon with low brass and rain; above the clouds a clean D Lydian; a dark Phrygian sting on Daksha's fire.
- **language_notes (en / hi / mr):** Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Sati / सती / सती; Nandi / नंदी / नंदी; Himalaya / हिमालय / हिमालय; Kailash / कैलाश / कैलास; Daksha / दक्ष / दक्ष; yajna / यज्ञ / यज्ञ

### Context packet: reel 13, The Yajna Without Him
- **story_so_far:**
  - The goddess, born as Daksha's daughter Sati, married Shiva; she once warned Daksha: disrespect me and I leave this body.
  - Shiva spared Brahma after seeing that the three gods are one.
  - Sati and Shiva made their home on a Himalaya peak above the clouds; far below, Daksha lit a great fire.
- **previous_reel_end_state** (from reel 12):
  - place: ENV-HIMALAYA-HOME (peak above the clouds), then a cut to ENV-YAJNA-GROUND; time: golden late afternoon above; dusk below
  - CHAR-SATI: mid, screen left; standing at the peak's edge, leaning on Shiva's arm; facing out over the cloud sea; crimson sari, sindoor, wildflower garland; peace
  - CHAR-SHIVA: mid, beside her; standing, arm around her shoulder; facing out over the cloud sea; tiger skin, serpents, crescent; content
  - CHAR-DAKSHA: close-up (cut); lighting the yajna fire with a ladle; facing down into the fire; palace look, priest's shawl; pride, hardness
  - off screen: CHAR-NANDI and the ganas dismissed ('come when I remember you')
  - last frame: Close-up of Daksha's face lit from below by the first flame
- **open_question_in:** Why has Daksha lit a great fire, and not invited them?
- **must_not_repeat:** the climb through the clouds (reel 12); Chandika on screen (only her line, re-spoken by Sati)
- **cast_present:** CHAR-DAKSHA, CHAR-RITVIJS, CHAR-VISHNU, CHAR-BRAHMA, CHAR-DEVAS, CHAR-SATI, CHAR-VIJAYA
- **locations_used:** ENV-YAJNA-GROUND, ENV-HIMALAYA-HOME
- **props_in_play:** PROP-YAJNA-KUNDA, PROP-WILDFLOWER-GARLAND, PROP-KAPALA
- **continuity_flags:** The condition line must match reel 5 exactly in all three languages; Daksha's warmth in reel 9 vs his hardness here: same costume, new face; Shiva is away (doing sandhya vandana): not on screen in this reel; Sati keeps sindoor and the wildflower garland
- **end_state_out:**
  - place: ENV-HIMALAYA-HOME, the peak above the clouds; time: dusk, clouds below turning grey
  - CHAR-SATI: near, centre; seated on the bare ground, back straight, eyes closing; facing front; crimson sari, sindoor, wildflower garland; anger turning to a still resolve
  - CHAR-VIJAYA: far, screen left, in the doorway of the hut; standing, half hidden; facing toward Sati; -; worry
  - off screen: CHAR-SHIVA away at his sandhya vandana
  - off screen: CHAR-DAKSHA at ENV-YAJNA-GROUND, the yajna running
  - last frame: ECU of Sati's eyes closing; the garland still on her chest
- **mood:** Grand drone and chant for the yajna (no melody), then near silence on Sati; the condition line under a single sustained low D.
- **language_notes (en / hi / mr):** Sati / सती / सती; Daksha / दक्ष / दक्ष; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Vishnu / विष्णु / विष्णू; Brahma / ब्रह्मा जी / ब्रह्मदेव; yajna / यज्ञ / यज्ञ; Vijaya / विजया / विजया. 'skull-bearer' = hi 'कपालधारी' / mr 'कपाळधारी' (easy-language note: add 'खोपड़ी वाला' only if the owner wants it plainer).

### Context packet: reel 14, The Vow Kept
- **story_so_far:**
  - The goddess was born as Daksha's daughter Sati and married Shiva; she had warned Daksha never to disrespect her.
  - Daksha held a great yajna and invited everyone except Shiva, 'the skull-bearer', and Sati.
  - Sati's anger rose; she held back a curse and remembered her own vow.
- **previous_reel_end_state** (from reel 13):
  - place: ENV-HIMALAYA-HOME, the peak above the clouds; time: dusk, clouds below turning grey
  - CHAR-SATI: near, centre; seated on the bare ground, back straight, eyes closing; facing front; crimson sari, sindoor, wildflower garland; anger turning to a still resolve
  - CHAR-VIJAYA: far, screen left, in the doorway of the hut; standing, half hidden; facing toward Sati; -; worry
  - off screen: CHAR-SHIVA away at his sandhya vandana
  - off screen: CHAR-DAKSHA at ENV-YAJNA-GROUND, the yajna running
  - last frame: ECU of Sati's eyes closing; the garland still on her chest
- **open_question_in:** Will she keep the vow?
- **must_not_repeat:** the yajna tableau (reel 13); Sati's red-eyed anger beat (reel 13): she is now calm; fire around her body (she does not burn; P2)
- **cast_present:** CHAR-SATI, CHAR-VIJAYA, CHAR-HIMAVAN, CHAR-MENA
- **locations_used:** ENV-HIMALAYA-HOME, ENV-HIMAVAN-PALACE (glimpse)
- **props_in_play:** PROP-WILDFLOWER-GARLAND, PROP-VIGIL-DIYA
- **continuity_flags:** Open on the reel 13 last frame: Sati seated on the bare ground, garland on her chest; Crown-light is Rani Pink (Sati's neon accent) and must match the bible; Sati's body at rest: fully draped, eyes closed, sindoor kept, garland kept (Shiva will see the same in reel 15); Himavan and Mena only as a brief glimpse (their full introduction is reel 19)
- **end_state_out:**
  - place: ENV-HIMALAYA-HOME; time: dusk turning to night, a cold blue light
  - CHAR-SATI: near, centre; body resting on the ground, fully draped, eyes closed; facing up; crimson sari, sindoor, wildflower garland; no wound; serene
  - CHAR-VIJAYA: near, kneeling beside her; kneeling, one hand on Sati's face, head thrown back in a cry; facing up toward the sky; simple sari; grief
  - off screen: CHAR-SHIVA on his way back from sandhya vandana, hears the cry
  - last frame: Wide: the two small figures on the peak, a fading pink column in the sky, a far traveller (Shiva) turning on a lower path
- **mood:** Near silence; one held string note and breath; no beat. The KALI theme in its 'unresolved' Dsus2 form under the light; the cry is unscored.
- **language_notes (en / hi / mr):** Sati / सती / सती; Vijaya / विजया / विजया; Himavan / हिमवान / हिमवान; Mena / मेना / मेना; Parvati / पार्वती / पार्वती; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं). Vijaya is Sati's sister's daughter: she calls her 'Mausi' (hi मौसी / mr मावशी); en: 'Aunt Sati'.

### Context packet: reel 15, The Cry on the Mountain
- **story_so_far:**
  - Sati, the goddess born as Daksha's daughter, married Shiva and warned Daksha never to disrespect her.
  - Daksha excluded Shiva, 'the skull-bearer', and Sati from his yajna.
  - Sati kept her vow: she left her body by yoga, choosing to return as the daughter of Himavan and Mena. Vijaya found her and cried out.
- **previous_reel_end_state** (from reel 14):
  - place: ENV-HIMALAYA-HOME; time: dusk turning to night, a cold blue light
  - CHAR-SATI: near, centre; body resting on the ground, fully draped, eyes closed; facing up; crimson sari, sindoor, wildflower garland; no wound; serene
  - CHAR-VIJAYA: near, kneeling beside her; kneeling, one hand on Sati's face, head thrown back in a cry; facing up toward the sky; simple sari; grief
  - off screen: CHAR-SHIVA on his way back from sandhya vandana, hears the cry
  - last frame: Wide: the two small figures on the peak, a fading pink column in the sky, a far traveller (Shiva) turning on a lower path
- **open_question_in:** What will Shiva do when he hears?
- **must_not_repeat:** the crown-light departure (reel 14); the third eye opening (reserved for reel 20)
- **cast_present:** CHAR-SHIVA, CHAR-VIJAYA, CHAR-SATI
- **locations_used:** ENV-HIMALAYA-HOME
- **props_in_play:** PROP-TRISHULA, PROP-WILDFLOWER-GARLAND
- **continuity_flags:** Sati's resting body exactly as the reel 14 last frame (draped, eyes closed, sindoor, garland); Shiva's wrath = two burning eyes, Neel Cyan energy, Moon Silver; third eye closed; Night, cold blue key on the peak
- **end_state_out:**
  - place: ENV-HIMALAYA-HOME, peak at night; time: night, meteor light
  - CHAR-SHIVA: mid, centre; standing tall over Sati, fists closed, trishula in hand; facing screen right, toward the far yajna; tiger skin, serpents, jata lifting; wrath
  - CHAR-SATI: near, foreground; body resting, draped; facing up; sindoor, garland; serene
  - CHAR-VIJAYA: near, screen left; kneeling, shrinking back; facing toward Shiva; -; fear and grief
  - last frame: Low angle on Shiva against a sky of meteors
- **mood:** DROP 176 drum and bass ENTERS at the rise (first full DROP since reel 1); before it, footsteps and wind only.
- **language_notes (en / hi / mr):** Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Vijaya / विजया / विजया; Sati / सती / सती; Daksha / दक्ष / दक्ष. 'Mausi' as in reel 14.

### Context packet: reel 16, Virabhadra
- **story_so_far:**
  - Sati, the goddess born as Daksha's daughter, married Shiva; Daksha later excluded them from his yajna.
  - Sati kept her vow and left her body by yoga, choosing to return as Himavan's daughter.
  - Shiva found her too late, learned why, and rose like the fire at the end of an age.
- **previous_reel_end_state** (from reel 15):
  - place: ENV-HIMALAYA-HOME, peak at night; time: night, meteor light
  - CHAR-SHIVA: mid, centre; standing tall over Sati, fists closed, trishula in hand; facing screen right, toward the far yajna; tiger skin, serpents, jata lifting; wrath
  - CHAR-SATI: near, foreground; body resting, draped; facing up; sindoor, garland; serene
  - CHAR-VIJAYA: near, screen left; kneeling, shrinking back; facing toward Shiva; -; fear and grief
  - last frame: Low angle on Shiva against a sky of meteors
- **open_question_in:** What will his anger do to Daksha's yajna?
- **must_not_repeat:** the finding of Sati (reel 15); any wound, blood or beheading; the third eye
- **cast_present:** CHAR-VIRABHADRA, CHAR-GANAS, CHAR-SHIVA, CHAR-VISHNU, CHAR-BRAHMA, CHAR-DEVAS, CHAR-RITVIJS, CHAR-BHAGA, CHAR-SURYA, CHAR-YAJNA-MRIGA, CHAR-DAKSHA, CHAR-SATI
- **locations_used:** ENV-YAJNA-GROUND, ENV-COSMIC-SKY, ENV-HIMALAYA-HOME
- **props_in_play:** PROP-YAJNA-KUNDA, PROP-TRISHULA
- **continuity_flags:** Yajna ground = reel 13 set, now wrecked (keep the damage for reel 17); Ganas: here wrathful but not monstrous; Sati's body on the peak unchanged since reel 14
- **end_state_out:**
  - place: ENV-HIMALAYA-HOME, beside Sati's body; time: night, last meteors fading
  - CHAR-SHIVA: mid, centre; standing, trishula lowered, looking down; facing down at Sati; tiger skin, serpents; wrath draining into grief
  - CHAR-SATI: near, foreground; body resting, a faint golden glow inside it; facing up; sindoor, garland; serene
  - off screen: CHAR-DAKSHA at the wrecked yajna ground, alive, stunned
  - off screen: Gods scattered; Bhaga and Surya recovering
  - last frame: Shiva's shadow falls over Sati's glowing body
- **mood:** DROP 176 drum and bass all through, gana chants as rhythm; a hard cut to silence when the deer enters Sati.
- **language_notes (en / hi / mr):** Virabhadra / वीरभद्र / वीरभद्र; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Bhaga / भग / भग; Surya / सूर्य / सूर्य; Daksha / दक्ष / दक्ष; Brahma / ब्रह्मा जी / ब्रह्मदेव; Vishnu / विष्णु / विष्णू; yajna / यज्ञ / यज्ञ

### Context packet: reel 17, Grief Across the Sky
- **story_so_far:**
  - Sati, the goddess, left her body by yoga when her father Daksha excluded Shiva from his yajna.
  - Shiva rose in wrath; Virabhadra and the ganas destroyed the yajna, and the fleeing yajna entered Sati's body.
  - Shiva stood over her, his anger turning to grief.
- **previous_reel_end_state** (from reel 16):
  - place: ENV-HIMALAYA-HOME, beside Sati's body; time: night, last meteors fading
  - CHAR-SHIVA: mid, centre; standing, trishula lowered, looking down; facing down at Sati; tiger skin, serpents; wrath draining into grief
  - CHAR-SATI: near, foreground; body resting, a faint golden glow inside it; facing up; sindoor, garland; serene
  - off screen: CHAR-DAKSHA at the wrecked yajna ground, alive, stunned
  - off screen: Gods scattered; Bhaga and Surya recovering
  - last frame: Shiva's shadow falls over Sati's glowing body
- **open_question_in:** With the yajna gone, what is left for Shiva but grief?
- **must_not_repeat:** the yajna destruction (reel 16); the chakra cutting (reel 18 only)
- **cast_present:** CHAR-SHIVA, CHAR-SATI, CHAR-DAKSHA, CHAR-VISHNU, CHAR-BRAHMA, CHAR-DEVAS
- **locations_used:** ENV-HIMALAYA-HOME, ENV-COSMIC-SKY, ENV-YAJNA-GROUND
- **props_in_play:** PROP-SUDARSHAN-CHAKRA, PROP-YAJNA-KUNDA
- **continuity_flags:** The faint golden glow inside Sati's body (reel 16) stays; Yajna ground wrecked as reel 16 left it; Sudarshan chakra: same design as resting on Vishnu's finger in reel 10
- **end_state_out:**
  - place: ENV-COSMIC-SKY (Shiva) and a council place among clouds (Vishnu); time: endless night
  - CHAR-SHIVA: far, crossing the sky; striding, Sati draped across his shoulder; facing screen left; tiger skin, serpents, jata wild; lost in grief
  - CHAR-VISHNU: near, centre (council); standing, right hand raised, chakra spinning on the finger; facing up toward the passing Shiva; -; sorrowful resolve
  - off screen: CHAR-DAKSHA mourning at the wrecked yajna
  - off screen: CHAR-BRAHMA and CHAR-DEVAS at the council
  - last frame: Close-up of the spinning chakra with a tiny Shiva crossing the sky behind it
- **mood:** OUTRO hush: a choir lament on the MAIN theme in D minor, no beat; low brass when the chakra wakes.
- **language_notes (en / hi / mr):** Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Sati / सती / सती; Daksha / दक्ष / दक्ष; Vishnu / विष्णु / विष्णू; Sudarshan chakra / सुदर्शन चक्र / सुदर्शन चक्र

### Context packet: reel 18, Lights upon the Earth
- **story_so_far:**
  - Sati, the goddess, left her body when Daksha excluded Shiva from his yajna; Shiva's ganas destroyed it.
  - Shiva carried her body across all the worlds, and his grief shook creation.
  - The gods met in secret; Vishnu raised his Sudarshan chakra.
- **previous_reel_end_state** (from reel 17):
  - place: ENV-COSMIC-SKY (Shiva) and a council place among clouds (Vishnu); time: endless night
  - CHAR-SHIVA: far, crossing the sky; striding, Sati draped across his shoulder; facing screen left; tiger skin, serpents, jata wild; lost in grief
  - CHAR-VISHNU: near, centre (council); standing, right hand raised, chakra spinning on the finger; facing up toward the passing Shiva; -; sorrowful resolve
  - off screen: CHAR-DAKSHA mourning at the wrecked yajna
  - off screen: CHAR-BRAHMA and CHAR-DEVAS at the council
  - last frame: Close-up of the spinning chakra with a tiny Shiva crossing the sky behind it
- **open_question_in:** What will Vishnu's chakra do?
- **must_not_repeat:** the council (reel 17); any cut or wound; the chakra blade touching the body
- **cast_present:** CHAR-VISHNU, CHAR-SHIVA, CHAR-SATI
- **locations_used:** ENV-COSMIC-SKY, ENV-SHIVA-PEAK
- **props_in_play:** PROP-SUDARSHAN-CHAKRA, PROP-PEETHA-LOTUS-LIGHT
- **continuity_flags:** Shiva's stride and the draped body as reel 17's hook; Peetha lights = PROP-PEETHA-LOTUS-LIGHT, Rani Pink core (Sati's accent) with Tiger Amber edge; Tapasya peak = ENV-SHIVA-PEAK (same summit as reels 3 and 7), now winter-bare
- **end_state_out:**
  - place: ENV-SHIVA-PEAK, bare snow; time: pre-dawn, cold
  - CHAR-SHIVA: mid, centre, rock seat; seated in tapasya, eyes closed, hands empty on his knees; facing front; tiger skin, serpents, crescent; no garland; calm after grief
  - off screen: CHAR-VISHNU withdraws
  - off screen: Sati's divine portion travels on (born in reel 19)
  - last frame: Shiva small on the peak; across the dark land below, scattered lotus-lights
- **mood:** Choir and piano, MAIN theme in a slow major lift as the lights bloom; one hard silence at the empty hands; a held D at the end.
- **language_notes (en / hi / mr):** Vishnu / विष्णु / विष्णू; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Sati / सती / सती; Sudarshan chakra / सुदर्शन चक्र / सुदर्शन चक्र; Shakti Peetha / शक्तिपीठ / शक्तिपीठ

### Context packet: reel 19, Born to the Mountain
- **story_so_far:**
  - The goddess Sati married Shiva and left her body when her father Daksha insulted him, vowing to return as Himavan's daughter.
  - Shiva carried her body across the worlds until Vishnu's chakra freed him; where she fell, the Shakti Peethas rose.
  - Shiva, his arms empty, sat down in hard tapasya.
- **previous_reel_end_state** (from reel 18):
  - place: ENV-SHIVA-PEAK, bare snow; time: pre-dawn, cold
  - CHAR-SHIVA: mid, centre, rock seat; seated in tapasya, eyes closed, hands empty on his knees; facing front; tiger skin, serpents, crescent; no garland; calm after grief
  - off screen: CHAR-VISHNU withdraws
  - off screen: Sati's divine portion travels on (born in reel 19)
  - last frame: Shiva small on the peak; across the dark land below, scattered lotus-lights
- **open_question_in:** Who can wake him now?
- **must_not_repeat:** reel 6's flower rain hook (use the falling star-light); Sati's crimson look: Parvati wears amber (serving look)
- **cast_present:** CHAR-MENA, CHAR-HIMAVAN, CHAR-PARVATI-CHILD, CHAR-PARVATI, CHAR-SHIVA, CHAR-TARAKASURA, CHAR-DEVAS, CHAR-BRAHMA, CHAR-VISHNU
- **locations_used:** ENV-HIMAVAN-PALACE, ENV-SHIVA-PEAK, ENV-TARAKA-FIELD
- **props_in_play:** PROP-PUJA-THALI, PROP-BILVA-PATRA
- **continuity_flags:** Parvati: Sati's face and eyes, now steadier; serving look = fully draped amber sari, crimson border, mountain-flower garland, simple steel ornaments; NO sindoor; Shiva exactly as the reel 18 last frame (seated, eyes closed, empty hands); Tarakasura first appearance: violet armour, stone-grey skin, ember mane, amber eyes (bible)
- **end_state_out:**
  - place: ENV-TARAKA-FIELD (cut from ENV-SHIVA-PEAK); time: smoky red dusk over Taraka's lands; cold day at Shiva's peak
  - CHAR-PARVATI: mid, screen left of Shiva, at a distance; seated apart, flowers in a small basket, eyes lowered; facing toward Shiva; amber serving sari, mountain-flower garland; patient devotion
  - CHAR-SHIVA: mid, centre; seated in tapasya, eyes closed; facing front; no garland; unmoving
  - CHAR-TARAKASURA: huge silhouette; standing over burning land; facing toward camera; violet armour; arrogant
  - CHAR-DEVAS: near, huddled; standing, looking up toward Shiva's peak; facing up, screen left; -; fear, hope
  - last frame: The gods' faces turning up toward the far peak
- **mood:** Wonder (D Lydian) for the birth, a child-song motif that answers reel 6's; Phrygian 'dark' and low brass on Tarakasura.
- **language_notes (en / hi / mr):** Parvati / पार्वती / पार्वती; Mena / मेना / मेना; Himavan / हिमवान / हिमवान; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Tarakasura / तारकासुर / तारकासुर. Source also says 'मेनका'; keep Mena / मेना on screen.

### Context packet: reel 20, The Flower Arrow Burns
- **story_so_far:**
  - Long ago Brahma cursed Kamadeva to burn in Shiva's eye-fire, yet live again when Shiva takes a wife.
  - Sati, the goddess and Shiva's wife, left her body when Daksha insulted Shiva, and was reborn as Parvati, daughter of Himavan and Mena.
  - Parvati serves the meditating Shiva in silence; Tarakasura can be killed only by Shiva's son.
- **previous_reel_end_state** (from reel 19):
  - place: ENV-TARAKA-FIELD (cut from ENV-SHIVA-PEAK); time: smoky red dusk over Taraka's lands; cold day at Shiva's peak
  - CHAR-PARVATI: mid, screen left of Shiva, at a distance; seated apart, flowers in a small basket, eyes lowered; facing toward Shiva; amber serving sari, mountain-flower garland; patient devotion
  - CHAR-SHIVA: mid, centre; seated in tapasya, eyes closed; facing front; no garland; unmoving
  - CHAR-TARAKASURA: huge silhouette; standing over burning land; facing toward camera; violet armour; arrogant
  - CHAR-DEVAS: near, huddled; standing, looking up toward Shiva's peak; facing up, screen left; -; fear, hope
  - last frame: The gods' faces turning up toward the far peak
- **open_question_in:** How can a son be born to a god who will not open his eyes?
- **must_not_repeat:** reel 3's spring arrival composition (now it breaks through frost); reel 1's arrow on Brahma's court; Kamadeva restored
- **cast_present:** CHAR-DEVAS, CHAR-KAMADEVA, CHAR-RATI, CHAR-VASANTA, CHAR-PARVATI, CHAR-SHIVA
- **locations_used:** ENV-TAPAS-GROVE, ENV-SHIVA-PEAK
- **props_in_play:** PROP-KAMA-BOW, PROP-PUSHPA-BANA, PROP-KAMA-ASH, PROP-TRISHULA
- **continuity_flags:** Kamadeva, Rati and Vasanta in the same looks as reels 2-3 (no ageing); FIRST AND ONLY THIRD-EYE OPENING in the series: Trialokya Saffron #FF7A1B; all earlier reels keep it closed; After this reel CHAR-KAMADEVA exists only as PROP-KAMA-ASH (Ananga); Parvati: amber serving look; this is the last reel in it
- **end_state_out:**
  - place: ENV-TAPAS-GROVE below ENV-SHIVA-PEAK; time: grey afternoon, spring withering
  - CHAR-RATI: near, screen right; kneeling over the ash, hands folded; facing up toward Shiva; bronze sari; grief, pleading
  - CHAR-SHIVA: mid, centre; seated, eyes closed again, third eye a closed mark; facing front; -; withdrawn
  - CHAR-PARVATI: mid, screen left; standing, flower basket tilting, flowers falling; facing toward Shiva; amber serving sari; realisation, resolve forming
  - CHAR-VASANTA: far, screen right; backing away, flowers closing; facing toward Rati; -; fear
  - off screen: CHAR-KAMADEVA is ash (PROP-KAMA-ASH)
  - off screen: CHAR-DEVAS fled
  - last frame: Ash drifting in the foreground, Parvati's still figure behind
- **mood:** BUILD 128 hypnotic techno for spring and the arrow (the reel 3 cue's return), a hard DROP 176 hit on the third eye, then silence and a single unplugged MAIN theme line for Parvati.
- **language_notes (en / hi / mr):** Kamadeva (short: Kama) / कामदेव (काम) / कामदेव (काम); Rati / रति / रती; Vasanta (spring) / वसंत / वसंत; Parvati / पार्वती / पार्वती; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Tarakasura / तारकासुर / तारकासुर. Ananga = अनंग / अनंग (bodiless).

### Context packet: reel 21, Her Own Tapasya
- **story_so_far:**
  - Sati, the goddess and Shiva's wife, left her body when Daksha insulted Shiva and was reborn as Parvati.
  - Once, shy Sati could not say her wish when Shiva offered a boon; Kamadeva's arrows spoke for her.
  - Now Kamadeva is ash, burnt by Shiva's third eye; Parvati learned beauty and service cannot win him.
- **previous_reel_end_state** (from reel 20):
  - place: ENV-TAPAS-GROVE below ENV-SHIVA-PEAK; time: grey afternoon, spring withering
  - CHAR-RATI: near, screen right; kneeling over the ash, hands folded; facing up toward Shiva; bronze sari; grief, pleading
  - CHAR-SHIVA: mid, centre; seated, eyes closed again, third eye a closed mark; facing front; -; withdrawn
  - CHAR-PARVATI: mid, screen left; standing, flower basket tilting, flowers falling; facing toward Shiva; amber serving sari; realisation, resolve forming
  - CHAR-VASANTA: far, screen right; backing away, flowers closing; facing toward Rati; -; fear
  - off screen: CHAR-KAMADEVA is ash (PROP-KAMA-ASH)
  - off screen: CHAR-DEVAS fled
  - last frame: Ash drifting in the foreground, Parvati's still figure behind
- **open_question_in:** If not beauty, what will win him?
- **must_not_repeat:** any arrow or Kamadeva; the third eye; Sati's crimson look (Parvati wears bark, then bridal crimson only at the very end)
- **cast_present:** CHAR-PARVATI, CHAR-SHIVA-BRAHMACHARI, CHAR-SHIVA
- **locations_used:** ENV-PARVATI-TAPOVAN
- **props_in_play:** PROP-VIGIL-DIYA, PROP-BILVA-PATRA, PROP-KAMANDALU
- **continuity_flags:** ANCHOR: copy reel 7's hook framing (river, moon, diya, leaf between two fingers) exactly, but frozen and in bark; Shiva's true form = his reel 1-18 look; the brahmachari is CHAR-SHIVA-BRAHMACHARI (bible); Parvati tapasya look (bible): amber bark garment shaded crimson, matted knot, no ornaments
- **end_state_out:**
  - place: ENV-PARVATI-TAPOVAN by the frozen river; time: dawn after the long night
  - CHAR-PARVATI: near, screen left; standing (risen), her hand in Shiva's; facing toward Shiva; bark garment, matted hair knot, diya at her feet; joy, quiet strength
  - CHAR-SHIVA: near, screen right; standing, hand holding hers; facing toward Parvati; tiger skin, serpents, crescent; tender respect
  - last frame: Two-shot at dawn, ice glowing gold, the diya still burning between their feet
- **mood:** Unplugged piano MAIN theme (reel 7's river cue) returns, then the full theme in a resolved major for 'Yes' - the first fully resolved cadence of the series.
- **language_notes (en / hi / mr):** Parvati / पार्वती / पार्वती; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं). brahmachari = ब्रह्मचारी / ब्रह्मचारी.

### Context packet: reel 22, The Son Who Ends the Dark
- **story_so_far:**
  - The goddess was born as Sati, married Shiva, and left her body when her father Daksha insulted him; Shiva's grief was ended by Vishnu's chakra, and the Shakti Peethas rose.
  - She returned as Parvati; Kamadeva burned to ash trying to wake Shiva for her.
  - By her own tapasya Parvati won Shiva, who tested her in disguise and then asked her to be his wife; Tarakasura still burns the worlds.
- **previous_reel_end_state** (from reel 21):
  - place: ENV-PARVATI-TAPOVAN by the frozen river; time: dawn after the long night
  - CHAR-PARVATI: near, screen left; standing (risen), her hand in Shiva's; facing toward Shiva; bark garment, matted hair knot, diya at her feet; joy, quiet strength
  - CHAR-SHIVA: near, screen right; standing, hand holding hers; facing toward Parvati; tiger skin, serpents, crescent; tender respect
  - last frame: Two-shot at dawn, ice glowing gold, the diya still burning between their feet
- **open_question_in:** Shiva has said yes. Can the gods now be saved?
- **must_not_repeat:** reel 9's procession and hand-giving staging (a different palace, snow, Himavan); the brahmachari test (reel 21)
- **cast_present:** CHAR-HIMAVAN, CHAR-MENA, CHAR-PARVATI, CHAR-SHIVA, CHAR-BRAHMA, CHAR-VISHNU, CHAR-LAKSHMI, CHAR-DEVAS, CHAR-GANAS, CHAR-NANDI, CHAR-KARTIKEYA, CHAR-TARAKASURA, CHAR-KALI
- **locations_used:** ENV-HIMAVAN-PALACE, ENV-SHIVA-PEAK (Kailash), ENV-TARAKA-FIELD, ENV-COSMIC-VOID
- **props_in_play:** PROP-SHAKTI-SPEAR, PROP-TRISHULA, PROP-AKSHARA-MALA, PROP-KHADGA
- **continuity_flags:** Parvati bridal look: crimson sari with Rani Pink border (same palette as Sati's wedding: deliberate echo), SINDOOR from the wedding on; Kali bookend: exact reel 1 SHOT-001 framing (three eyes, crescent, syllable sparks); Kartikeya: gold armour, bronze skin, shakti spear (bible)
- **end_state_out:**
  - place: ENV-COSMIC-VOID (bookend), after ENV-SHIVA-PEAK (Kailash); time: timeless
  - CHAR-KALI: ECU, centre; three eyes closing slowly; facing toward the viewer; crescent, syllable garland; compassion, peace
  - CHAR-SHIVA: (previous shot) Kailash, centre; seated with Parvati and the child Kartikeya; facing front; -; peace
  - CHAR-PARVATI: (previous shot) beside Shiva; seated; facing front; crimson bridal sari, sindoor; peace
  - last frame: Kali's eyes closed in the void; one syllable spark drifting; end card
- **mood:** Wedding: club_folk_groove 128 (reel 9's cue in a brighter key); battle: one DROP 176 phrase; finale: MAIN theme resolves, then the sonic logo returns as the end sting (rewatch loop to reel 1).
- **language_notes (en / hi / mr):** Parvati / पार्वती / पार्वती; Shiva / शिव / शिव (आदरार्थी: शिवांनी, शिवांचं); Himavan / हिमवान / हिमवान; Mena / मेना / मेना; Kartikeya / कार्तिकेय / कार्तिकेय; Tarakasura / तारकासुर / तारकासुर; Kailash / कैलाश / कैलास. 'Adya Kali' as in reel 1 (हि 'आद्या काली' / mr 'आद्या काली').


### The continuity ledger

File: `stories/kalika_puran_bhag1/continuity_ledger.json`, schema continuity_ledger/1, written now with the Reel 1 entry.

- One entry is APPENDED per reel when its final cut is approved, never before; old entries are never edited (a correction is a new entry with `corrects`).
- Entry fields: reel, title, status, final_file, length_s (measured), shots, source_span, end_state {place, time_of_day, last_frame, characters[{id, where, pose, facing, costume_props, emotion}], offstage[]}, props_state {PROP id: state}, persistent_changes[] (sindoor, garland, ash, thinness, third eye), facts_established[], lines_used {en, hi, mr}, captions_used {en, hi, mr}, names_spelled {en, hi, mr}, open_question_out, open_threads[], music_end, plan_deviations[], verified_from[], verified_at.
- Every field is filled from the finished files (shots.json, blocking, the last keyframe and the final cut's last frame), not from the plan. Where the cut differs from the plan, the cut wins and plan_deviations says so.
- The writer of reel N+1 gets plan.reels[N+1].context plus the last ledger entry; the ledger's end_state overrides the plan's previous_reel_end_state when they differ.

Long-range continuity the ledger must carry (from the packets): the condition line (reel 5, echoed word for word in reel 13); the riverbank vigil composition (reel 7, reused in reel 21); sindoor from reel 9 to reel 14; the wildflower garland from reel 12 to reel 15; Shiva's third eye closed until reel 20 (only opening in the series); Kamadeva exists only as ash after reel 20; Parvati's looks (amber serving, bark tapasya, crimson bridal); the yajna ground wrecked from reel 16; Kali's eye framing from Reel 1 SHOT-001 returns as the bookend in reel 22.

## D. Order of work to start Reel 2

Based on OPUS_FINAL_REVIEW section F, with the gaps this plan exposes put first. **[OWNER]** = needs the owner's approval; **[GO-x]** = needs an explicit go in the same turn.

| # | Step | Who | Owner |
|---|---|---|---|
| 1 | Approve this plan: 22 reels, titles, lengths, the staging choices in section E | owner | **[OWNER]** |
| 2 | Check the Reel 1 ledger lines against the published v8b captions/SRT; append a correction entry if needed | supervisor (free) | - |
| 3 | Plan-to-writer card (one small code card, Sonnet 5.5 medium coder, Dots + Luna review): today `write_pack.py` runs stage 1 again and ignores any external plan (stage 1 replans, `episodes_from`), `story_shape.py` reads the premise from story.json (story level, not reel level), and `script_pacing.py` warns outside 60-75 s unless `reel_target_s` is set. The card adds `--plan story_plan_v2.json --reel N`: skip stage 1, feed reels[N].context + the last ledger entry into the stage 2 prompt, and pass the reel's premise, arc, hook_type, voice_rest and reel_target_s to the gates. Tests first; no reel 1 file touched | coder | **[OWNER]** approve the card |
| 4 | Land the P0 cards from section F step 0 (B-01, B-02, B-03; B-09, B-12, B-13 before any paid step) | coder | approve the cards |
| 5 | Writer for Reel 2 "The Curse Bends", free super-vl, v2.4 brief, `--web --staged --episodes 2` + the step 3 plan flags; output pack_reel2_v24 | free model | - |
| 6 | Free gates: script_inspect (hook 2.0 s, first word 0.3-1.0 s), story_shape SHAPE-01..10, blocking validate + lint, source_check, writer_gate; max 2 repair rounds | free | - |
| 7 | Script text en/hi/mr + shot list + routes (S default) | owner | **[OWNER]** approval 1 |
| 8 | Voice preflight: Reel 2 needs DAKSHA and RATI voices (not in voices_cast.json); free preview samples | owner | **[OWNER]** approve voices by ear |
| 9 | ElevenLabs pilot (6 clips), then text freeze, then full voice | - | **[GO-ElevenLabs]** twice |
| 10 | Timeline lock, shot routes, cue sheet; music style work starts | free | - |
| 11 | Reference sheets for the new cast of Reel 2 (Daksha palace look, Rati), then keyframes A | Flow agents | **[GO-Flow]** + accept each |
| 12 | Animatic per language | free | **[OWNER]** watch |
| 13 | Compile + lint, reviewers, first S clip only (G4, proof in 3 min, save at once, stop session) | - | **[GO-Colab]** |
| 14 | First-clip checks, then the batch, QA, mix per language, export + SRT, final cut | - | **[GO-Colab]**, **[OWNER]** final cut |
| 15 | Append the Reel 2 entry to continuity_ledger.json from the finished files; then Reel 3 starts at step 5 | supervisor | - |

Reference sheets that do not depend on timing (rule 52(3)) can run ahead for the cast of reels 3-5 (Vasanta, Yoganidra, Chandika, Daksha tapasya look) once the owner gives a Flow go.

## E. Risks and open questions for the owner

1. **Reel count 22 vs 13.** Runtime grows 14 percent and there are 21 reels to produce instead of 12. A compact option is 19 reels (merge 4+5, 15+16, 17+18), but the merged reels run 82-84 s, outside the 75 s warning, with two payoffs each. **Recommendation:** 22.
2. **Centrepiece of 10 s or more in one clip.** SHAPE-07 asks for it in every reel of 25 s or more. I did not find a proven H3 Pika render near 300 frames (Reel 1's longest shot was 8 s, 243 frames). If one clip cannot hold 10 s, the centrepiece has to be two chained S shots with a match cut (chain_from), and SHAPE-07 would need to accept a chained centrepiece. **Recommendation:** check the frame cap in the first S canary and decide then; do not change the lint before that.
3. **The plan does not reach the writer today** (write_pack stage 1 replans; premise and length are story level). **Recommendation:** approve the small card in D step 3 before the Reel 2 writer runs; otherwise the writer will make its own episode split again.
4. **Staging choices not in the text** (all marked VISUAL_STAGING in the JSON): Kamadeva's failed attempt shown on screen (reel 3; the source only has his report); Sati's boon scene at the vigil riverbank (reel 8); the brahmachari's words (reel 21; the source gives none); the Kali-eyes bookend (reel 22). **Recommendation:** approve all four.
5. **Canon conflicts kept as flags.** Part 2's telling is used for Sati's death at home with Vijaya (not the yajna fire), Virabhadra sent by Shiva (not born from his jata), Daksha not beheaded, and Kamadeva burnt after Parvati's birth. The Sudarshan chakra is the speaker's telling (the classical text is said to differ). Kamadeva's restoration is not shown (not in the source). **Recommendation:** keep Part 2 throughout and keep the chakra, shown only as falling lights.
6. **Voices.** voices_cast.json has 6 roles. Reels 2-22 add speaking roles (Rati, Daksha, Vasanta, Yoganidra/Chandika, Sati, Vishnu, Narada, Vijaya, Parvati, Himavan, the brahmachari, Kartikeya, Tarakasura). **Recommendation:** add a voice only when a reel needs it; keep minor roles silent or narrated (Vasanta, Narada, Himavan, Kartikeya, Tarakasura), so the new roles are Rati, Daksha, Yoganidra/Chandika (one voice), Sati/Parvati (one voice, older in Parvati) and Vishnu, Vijaya and the brahmachari (Shiva's voice disguised).
7. **Restraint beats.** Reels 2, 3, 7, 8, 9, 10, 12, 14-18, 20 and 22 carry the restraint flag; the most sensitive are Brahma's lapse at the wedding (shown only as a held gaze and a falling ember of light), Sati's departure (crown-light, no wound) and the chakra (lights fall, the blade never touches the body). **Recommendation:** approve the wording in each reel's restraint_note as the writer's hard limit.
