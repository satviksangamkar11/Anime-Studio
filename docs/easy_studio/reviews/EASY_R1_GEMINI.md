A) Top 10 Problems

[BLOCKER] Browser automation for ChatGPT/Gemini/Flow will break constantly.

Fails: Headless Claude Code driving a browser subagent will hit CAPTCHAs, expired sessions, 2FA, and UI changes. Your mother will hit "needs owner" on almost every reel.

Change: Replace browser automation in Stages 2–3 with direct APIs (Gemini/Imagen/Flux API for images; Claude/Gemini API for scripts).

[BLOCKER] "Always stops Colab" fails if the PC sleeps, crashes, or drops Wi-Fi.

Fails: If Windows sleeps or disconnects mid-render, render_reel.py dies and Colab keeps burning units until Google's idle timeout.

Change: Add a self-destruct watchdog inside the Colab notebook (runtime.unassign() on max-runtime/idle), block Windows sleep during runs (SetThreadExecutionState), and save the active session ID in reel.json so restarts can kill orphaned runtimes.

[BLOCKER] Missing Hindi/Marathi speech-to-text (STT) in the engine.

Fails: Sections 2 and 4 promise voice input, but Section 6 has no STT engine, mic handling, or Devanagari verification.

Change: Add E7: local Whisper/IndicWhisper (or Gemini Audio API) with a hold-to-speak button that displays transcribed Hindi/Marathi text for her confirmation before running.

[BLOCKER] Blind Stage 4 + grey Blender previs = silent garbage-in-garbage-out.

Fails: A non-technical user cannot judge a grey 3D previs for camera framing or scale, and Stage 4 is hidden. Bad staging or wrong character-to-image mapping will burn Colab units before she sees it.

Change: Render previs as a 3-frame storyboard (start/mid/end) with colored character labels + Hindi/Marathi action captions, and gate Stage 5 behind an automated VLM check comparing previs frames to the script.

[MAJOR] Unbounded "Change" loop burns money without fixing root causes.

Fails: "चेहरा अलग है" (face is different) often requires redoing Stage 2 (character sheet), not tweaking the Stage 4 prompt. Repeated draft renders will exhaust the daily cap.

Change: Map each Change chip to its root stage (e.g., face mismatch -> inspect Stage 2 first) and cap draft redos at 2 per clip before escalating to "Ask Satvik."

[MAJOR] Localhost 127.0.0.1 shortcut is fragile on Windows.

Fails: Clicking the desktop shortcut throws ERR_CONNECTION_REFUSED if the local server isn't running or if she closes the terminal window.

Change: Ship a single hidden-console launcher (pythonw.exe/PyInstaller) that starts the server, waits for /health, and opens the browser in --app mode.

[MAJOR] Top bar leaks technical concepts.

Fails: "Units", "disk ok", and 7 stage dots mean nothing to her and cause anxiety.

Change: Show "आज के बचे मौके: X रील" (or ₹ estimate), hide disk status unless critically low, and collapse progress to 4 plain steps (कहानी -> तस्वीरें -> छोटा वीडियो -> बड़ा वीडियो).

[MAJOR] Stage 7 mixes music, but she has no way to pick music.

Fails: ACE Studio is deferred to v2, leaving Stage 7 silent or mismatched in mood/length.

Change: Include 5–10 pre-cleared local tracks labeled in Hindi/Marathi ("भक्ति", "शांत", "उत्साह") selectable in Stage 1 or 7.

[MINOR] "Good, small fix later" (Stage 5) is a dead-end state.

Fails: Nothing in Stages 6–7 resolves this state before 2K upgrade.

Change: Remove it. Keep binary "अच्छा है" / "बदलना है".

[MINOR] 1.5 GB disk floor is too low for 2K video + full version history.

Fails: Keeping all old versions + 1440x2560 intermediates will fill the disk mid-ffmpeg and corrupt outputs.

Change: Raise preflight floor to 10 GB and auto-archive drafts older than 30 days.

B) Answers to Section 10

Is "approve + two buttons" realistic? Not end-to-end in v1. Stage 3 (AI-generated Blender previs) and Stage 2 (multi-shot character consistency) fail too often. Keep previs owner-prepared or template-based in v1.

Best AI worker setup? Headless Claude Code CLI is fine for orchestration and prompts, never browser automation. Use direct APIs for images and scripts.

Is the Change loop safe? Safe for free stages (1–4) and max 1–2 cheap draft redos per clip. Any 2K redo or 3rd+ draft redo must require owner PIN approval.

What will confuse a beginner most? (a) Grey 3D previs looking "broken," (b) "units" instead of ₹/reels left, (c) 10+ minute Colab waits with no reassuring progress, (d) navigating Windows Downloads/ to find the finished file.

What's missing to finish without calling you? One-click server launcher, reliable Hindi/Marathi voice input, pre-loaded music picker, Colab crash recovery, and a direct "WhatsApp के लिए सेव/खोलें" export button.

C) Simplest Possible v1 (What to Cut)

Cut AI-generated Blender previs (Stage 3), browser automation, in-app 2K redos, and multi-version browsing.v1 flow: She picks from 3–5 pre-built camera/previs templates (or a reel you seeded) -> speaks/types story -> API generates images -> she approves -> Draft button -> max 1 AI prompt fix -> 2K button -> auto-join with pre-loaded music -> big Save/Share button.

D) Missed: Cost Safety, Colab Runs & AI QC

Token cost safety: Claude Code CLI + subagents can burn significant API dollars in retry loops. Enforce a hard per-job token/cost cap (--max-budget-usd or max turns) alongside the Colab unit cap.

Colab dual-race leak: Running A100+G4 in parallel risks leaving the losing runtime alive. Explicitly verify loser termination in render_reel.py and handle Colab quota/CAPTCHA rejections cleanly.

Semantic AI QC: Code checks (aspect, brightness, frame count) miss morphed faces, extra limbs, and frozen motion. Run a cheap VLM check on 3 sampled frames per draft clip before showing it to her or unlocking 2K.