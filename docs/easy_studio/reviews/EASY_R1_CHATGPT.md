ChatGPT said:
Round 1 — Pre-mortem

Verdict: NO-GO as written. The plan confuses an AI-assisted production pipeline with a dependable consumer application. Your mother will encounter failures that the system cannot recover from without you. The biggest risk is not the interface; it is the automation underneath it.

A) Top 10 problems (ranked)

1. BLOCKER — The browser-agent architecture will break unattended operation.

What fails: Every task depends on a headless Claude Code run, which supposedly controls Gemini, ChatGPT and Flow. But Claude's Chrome integration uses a visible browser, requires a direct Anthropic plan, and pauses for manual login/CAPTCHA handling. It is not a dependable unattended worker. 
Claude Code Docs
+1

Exact change: Separate production workers from coding agents. Use supported provider APIs for generation, deterministic Python scripts for processing, and Claude Code for development/maintenance. Browser automation should be a supervised fallback, not a production dependency.

2. BLOCKER — Colab availability is treated as guaranteed.

What fails: A100/G4 availability, runtime lifetime and resource limits are not guaranteed. Paid Colab also has dynamic availability. Runtime termination can destroy execution state. 
Google Research
+1

Exact change: Implement persistent job checkpoints, resumable uploads, idempotent retries and recovery after PC restart. Do not make two competing GPU runs mandatory. Have one tested fallback rendering route.

3. BLOCKER — AI approval is not quality control.

What fails: Code can verify prompt length and frame counts. It cannot establish that Krishna's face is consistent, the story is correct, a character has not disappeared, or the final reel actually looks good.

Exact change: Add explicit human quality gates: story accuracy, character/reference consistency, draft visual quality and final-reel review. The owner must approve canonical/story-critical decisions.

4. MAJOR — No dependency invalidation system.

What fails: If she changes a character picture after approving previs, prompt and render, older approvals become invalid. reel.json does not define this.

Exact change: Make every artifact immutable and versioned, with parent hashes. Changing an upstream artifact automatically marks all dependent outputs stale and identifies what must be regenerated.

5. MAJOR — The money system is not a real financial safeguard.

What fails: Estimated units are not necessarily actual charges. Failed retries, parallel races and incomplete jobs can consume resources. A daily cap does not prevent a single expensive mistake.

Exact change: Display estimated INR, maximum authorised spend, expected output count and actual accumulated spend. Hard-stop at the approved ceiling. Require owner PIN for changing limits.

6. MAJOR — The Change loop is dangerously underspecified.

What fails: "चेहरा अलग है" might require changing an image, regenerating one clip or rebuilding the entire reel. AI may choose an expensive solution unnecessarily.

Exact change: First show a proposed fix in simple language: what changes, which clips are affected, and estimated cost. Require explicit owner approval before any paid redo.

7. MAJOR — Same seed and prompt do not guarantee a faithful 2K upgrade.

What fails: A higher-resolution generation can alter faces, movement or composition. The draft approval cannot automatically approve the upgraded result.

Exact change: Label it "उच्च गुणवत्ता वाला वीडियो". Compare upgraded output against the approved draft and require a fresh approval.

8. MAJOR — The interface still exposes machine concepts.

What fails: Stage dots, money units, disk status, A/B/C identifiers, computer busy/free and two different render buttons create unnecessary decisions.

Exact change: Show one task at a time: "वीडियो तैयार हो रहा है", "आपका वीडियो देखिए", "बदलना है?" Hide infrastructure details under owner-only settings.

9. MAJOR — No recovery or interruption design.

What fails: Electricity failure, internet loss, sleeping PC, expired Google login, crashed browser or full storage can leave jobs stranded. There is no pause/resume or recovery experience.

Exact change: Add automatic startup recovery, persistent queue, safe cancellation, restart/resume, backup and storage management. Replace "no delete" with owner-controlled archiving and retention limits.

10. MAJOR — Security boundaries are too weak.

What fails: Claude Code can access project files and execute terminal commands. A browser agent can interact with authenticated accounts. Saying "never reads secrets/" is not a security architecture. 
Claude Code Docs

Exact change: Restrict tools and directories, deny secret-file access, whitelist executable scripts, isolate browser sessions and validate all worker outputs against strict schemas. Never execute generated shell commands directly.

B) Answers to the five questions

1. Is her role realistic?

No. She can realistically choose stories, review pictures and approve finished clips. She cannot resolve inconsistent characters, broken reference images, incorrect story details or failed generations.

Keep expert approval for story rules, master character/world designs, first production render and final exceptions.

2. Best worker architecture?

Use provider APIs wherever supported. Gemini has documented image-generation API support; use that instead of UI automation for compatible image jobs. 
Google AI
+1

Keep Claude Code for development and controlled maintenance. Google Flow's documented creation workflow is browser-based; do not assume an undocumented automation interface is production-ready. 
Google Flow Help

3. Is Change safe?

No. Every paid regeneration needs the owner's explicit approval, even when initiated by her mother. Give her a free preview of the proposed change first.

4. What will confuse her most?

The difference between draft, upgrade and final reel; whether "Good" means the entire reel or one clip; and whether Change costs money. Show the clip and one plain-language decision instead of technical stages.

5. What's missing for independence?

Voice dictation (currently promised but not implemented), automatic saving, interruption recovery, clear failure explanations, easy final sharing, and a reliable support path that does not require copying logs.

C) Simplest possible v1

Cut aggressively.

One fixed reel template and one established visual style.

Reuse approved characters, locations and reference images.

One Hindi-first interface, with Marathi translation for essential screens.

Story input, script approval, one or two generated clips, draft review and local final assembly.

One rendering backend; no A100/G4 race.

One quality setting; remove the separate 2K upgrade.

No autonomous browser agents, complex subagents, free-form technical fixes or automatic regeneration.

Build the complete recovery and approval experience before adding more AI capabilities.

D) Critical omissions: money, Colab and quality

Money: Track actual costs per task, including failed attempts. No automatic paid retries. No unattended regeneration. Daily cap plus per-reel hard limit. The owner must be able to see spending independently of the AI worker.

Colab: Test forced disconnects, partial uploads, expired sessions, missing GPUs and duplicate submissions. Confirm that stopping a job really releases the remote runtime. Never assume a successful local status means remote computation stopped.

Quality: Establish a frozen visual reference pack and automated comparison checks. Validate clip duration, aspect ratio, brightness, missing characters, continuity, audio clipping and final export. Require a fresh visual approval after every paid regeneration.

One additional concern: "Gemini Neon" needs an exact product/model/version definition. It is not a sufficient technical dependency specification.

Final judgement: Do not build S1–S7 in the proposed order. First prove that a non-technical user can recover from a failed render, reject a bad result without accidentally spending money, and resume work the following day without your intervention. Until those three tests pass, the application is not independent.

