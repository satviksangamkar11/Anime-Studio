# Owner requests 2026-11-19 (ACE / Reel 3 audio session): full list + status + my opinion

## A. Requests
| # | Owner asked | Status | My opinion / question |
|---|---|---|---|
| 1 | Research agent: download ALL ACE docs (ACE-Step 1.5, tutorial, API, inference, Gradio, GitHub, HF, OpenRouter API, ComfyUI guide, useapi, acemusic.ai, ACE Studio) | RUNNING (Haiku high) -> ACE_FULL_RESEARCH_2026-11-19.md | OK |
| 2 | Research 2 routes: (a) direct generation by prompt, (b) generation for Ableton production | in the agent brief (sections B, D) | OK |
| 3 | Scope = Reel 3 audio only | in brief | OK |
| 4 | Then I read + understand + generate Reel 3 music, direct method first | WAITING for report | see Q1-Q3 |
| 5 | Owner's own research doc (10 sections) given as input | read; checked in RESEARCH_GAPS file | API section 10 already answered by our runs |
| 6 | RULE: update ALL logs every step; every agent logs | DONE: blot RULE 70, memory, agent messaged, 2 BACKFILL lines | OK |
| 7 | Haiku HIGH, not medium | DONE: medium agent stopped, high relaunched (reuses 3 cloned repos), memory updated (all agents = Haiku high) | Q4 |
| 8 | Check the research for missing parts, esp. reverse-engineering music production | DONE: RESEARCH_GAPS_REVERSE_ENGINEERING_2026-11-19.md sec 1-6 | OK |
| 9 | Owner will send a song list (reference songs) | WAITING | Q5 |
| 10 | Extract ALL samples (kick, snare, every drum, bass, all instruments) + identify every instrument | PLAN written (gaps file sec 7); nothing run | Q6-Q8 |
| 11 | Compile everything into one list, with opinions, then discuss + fix | THIS FILE | - |

## B. Open questions (one decision each)
- Q1. Direct ACE output as FINAL Reel 3 music, or only raw material? Your 11-18 rule says melodic parts are programmed with real presets and samples are only drums/hits/beds; RULE 68 says the arrangement is built in Live as clips. A direct full mix breaks both if used as final. My view: direct method = fast test + reference; final = ACE stems/loops cut into Live + our programmed melody.
- Q2. 8 takes from this morning (R3_D1A-D4B) are still unheard. My view: listen to D4B, D3B, D1B, D2B first (free, 10 min) so the new prompts learn from your ear.
- Q3. Does ACE replace the Ableton v19 score (verdict still pending), or run beside it?
- Q4. Haiku high for ALL future agents, or only this research job? I set it for all.
- Q5. Reference songs vs your banned list: if a song uses flute, choir, phonk/808, do we still keep those out? My view: yes, we study the structure/groove/mix, never the banned sounds.
- Q6. Disk space: demucs + drum-split + audio-to-MIDI + tagger need about 3-5 GB (PyTorch + models) and C:/D: are nearly full. Options: Drive (your heavy-files rule), or free space on D:. Colab only with your OK.
- Q7. Legal: samples cut from commercial songs = study and sound-matching only, not in published reels (needs licence). Clean option: run the same extraction on OUR ACE outputs (ACE v1.5 free plan says commercial use included), which gives a licence-clean drum/bass library.
- Q8. Library location: Drive `sample_library/<song>/` with one CSV catalogue? (heavy-files rule).

## C. My extra suggestions
- Ask ACE for WAV/FLAC, not MP3 128k, for anything that goes to Ableton.
- Test ACE's edit tasks (repaint, extract, lego, complete) once each on our host before planning around them.
- One-song pilot for the extraction pipeline, listen to 10 random hits, then the full list.
- Log every ACE call (count + response) so we learn the rate limit.

## D. Answers
- Q7 ANSWERED (owner 2026-11-19): the reference songs are the owner's own. No licence issue: samples, stems, cover, repaint and LoRA on them are allowed and can go in published reels.
- SPLIT (owner 2026-11-19): two SEPARATE systems.
  1. Music generation (ACE) for Reel 3: this folder; reel rules + banned sounds apply.
  2. Music reverse-engineering + sample extraction: general Ableton toolkit for the owner as producer, NO bans, not tied to any reel: D:/aai work/music_reverse_engineering/SYSTEM_PLAN.md. Reels may use it later.
  -> Q5 (banned sounds in reference songs) dropped: no bans in system 2. Q6 (disk) and Q8 (library place) moved to system 2. Items 9-10 belong to system 2.
- Research agent DONE: ACE_FULL_RESEARCH_2026-11-19.md (15 pages saved, 16 log lines).
- Q1 ANSWERED (owner 2026-11-19): ACE direct output CAN be final Reel 3 music (overrides programmed-melody rule for ACE direct takes).
