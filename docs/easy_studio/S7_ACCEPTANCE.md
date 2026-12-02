# Easy Studio S7: acceptance tests with Mummy

Plan section 10 (S7). Run these only after S1-S6 are merged and all tests pass. Test 1 costs money: Satvik must say yes first.

## Before
- [ ] Satvik sets the real numbers in `easy_studio/config.json`: G4 rate, rupees per unit, daily and per-reel caps, `owner_pin_sha256`.
- [ ] Desktop shortcut to `easy_studio/start_easy_studio.pyw` (pythonw) on her PC.
- [ ] Claude Code, Colab, Gemini and ChatGPT are logged in (login watch card shows nothing).
- [ ] `colab sessions` shows no session. Note the `colab usage` balance: ______ units.

## Test 1: an interrupted draft that she resumes (PAID: one small draft, Satvik approves the cost)
- [ ] She opens the app, picks the test reel, presses "छोटा नमूना बनाओ" and reads the money box aloud.
- [ ] After the render starts, Satvik closes the app window AND stops the server (Task Manager), to simulate a crash.
- [ ] She double-clicks the shortcut again. Pass when: the app starts, the old session was stopped (or reattached) and `colab sessions` proves it, the ledger shows the run charged once, and she can start the remaining clips with one button ("बाकी X क्लिप फिर से बनाएं").
- [ ] After it ends: `colab sessions` empty. Balance used: ______ units (matches the ledger: ______).

## Test 2: she rejects a bad clip, and nothing extra is spent
- [ ] On a draft, she presses "बदलना है", picks a chip, reads the proposal sentence and cost, and says नहीं.
- [ ] Pass when: no job was queued, `state/ledger.json` has no new entry, and the clip still shows as not approved.

## Test 3: a full Windows shutdown, then she resumes alone the next day
- [ ] Mid-reel (for example drafts approved, 2K not started), shut Windows down.
- [ ] Next day she starts the PC and the shortcut herself, without help.
- [ ] Pass when: she lands on the right step, sees "आज बचे: ₹N" with the new day's amount, and finishes the next step alone.

## Record
For each test write pass/fail, the time she needed, every word she was confused by, and every place she asked for help. Fixes go into S7 notes, then the same loop: Claude writes, Gemini and ChatGPT check, Claude verifies, and the fix is made.
