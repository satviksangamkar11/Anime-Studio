# Narasimha v1 pack report (director worktree, no renders, no paid runs)

## Files
- shots_finish.json: 10 finish shots, route ic8, mode ref2va, aspect 9:16, render_frames 124, refs in README slot order (paths relative to unpacked/shots, e.g. S1/Picture1_....jpg), prompt_override = whole SN_prompt.txt (verbatim, no edits).
- readme_facts.json: frames/fps/size/slots/audio read from each README.
- drafts/draft_batch.json: 20 draft entries (2 seeds per shot, plan_d2 drafts default), route ic8draft.
- drafts/picks.json: owner fills (shot -> seed or "fallback").

## Decisions applied
- Per main: resolution NOT set. ic8 uses default 1440x2560 (h3_director.py resolution_of, default = big for ic8). ic8draft draws at phase-1 size 704x1280 (checked: resolution_of(draft) = 704x1280).
- README "768x1344" is therefore NOT used. Reason: the D2 finish target is 1440x2560 (BUILD_BRIEF_D2.md:5; the V8 brief also gives 1440x2560 as the finish target).
- Frames 124 (107+17, legal, >= IC8_MIN_FRAMES 124) from each README.

## Shot ids
S1->SHOT-01, S2->SHOT-02, ... S6->SHOT-06, S7A->SHOT-07A, S7B->SHOT-07B, S8A->SHOT-08A, S8B->SHOT-08B (id format SHOT-NN[A], h3_director.py:101). This mapping is mine.

## Preflight (h3_preflight.check_batch, base_dir = unpacked/shots)
- Finish batch: 10/10 PASS (per shot and batch).
- Draft batch: 20/20 PASS.
- No F3 start/end frame checks applied: no start/end fields are set (see mismatches).

## Estimate (plan_d2.py, A100 6.73 units/h, frames scaled from 158)
- Drafts (ic8draft, 20 entries): 235.6 s each, setup 515 s once per session. Total 5227.6 s = 9.773 units. Exceeds the 2700 s cap as one command. Max per command: (2700-515)/235.6 = 9 drafts.
- Finals (ic8, 10 shots): 1326.5 s each, setup 515 s once. Total 13780.2 s = 25.761 units. Exceeds the cap. One shot per command fits: 515 + 1326.5 = 1841.5 s. Two do not (3168 s).
- Setup repeats per command, so splitting costs extra setup time; the estimate does not include this.
- Cap source: feedback_check_command_cap_before_render memory (2700 s). Conflict: build_h3_batch.py:85 says the limit was raised to 5400 on 2026-11-18. Owner to confirm which cap applies.

## Mismatches (listed, not fixed)
1. README "768x1344" vs ic8 default 1440x2560: replaced by main decision (above).
2. README "audio ON (Foley only)": the director sets audio_prompt_type "" unless audio_mode is given (h3_director.py settings_for). Not set; audio off in the built settings.
3. README first-frame notes (S3, S7A, S8B): these say Picture 1 is the first frame. The shot has no start field, so this is not represented; it is only refs.
4. README "Keep window (NLE)" lines: no field in the director format; not represented.
5. Estimate caveat: plan_d2 DRAFT_DECODE_S is a guess (plan_d2.py:34).

## Questions
- Confirm the command cap (2700 vs 5400).
- Confirm the first-frame intent for S3, S7A, S8B (needs a start field, which triggers F3/F4).
- Confirm audio off (director default) vs README audio ON.

## Main decisions on the open questions (2026-11-27)
- (a) Cap: build_h3_batch.py:85 harden() default is 5400 s per command (raised 11-18), and in batch mode the queue command gets cmd_limit x shot count. The 2700 s memory note is stale for batch mode. The detached runner saves clips as they land.
- (b) First frame S3/S7A/S8B: no start field. Memory rule: Ref2VA has no start frame. Plate stays slot 1 as reference (README says this works). Check the first frame of each render.
- (c) Audio: director audio_mode "none" = H3 generates its own sound (H3_AUDIO_MODES_OFFICIAL_2026-11-15.md:9) = README "audio ON, Foley only". No mismatch.
- (d) Id mapping S7A->SHOT-07A etc. accepted.
- NLE keep windows: edit step only, kept in readme_facts.json.
