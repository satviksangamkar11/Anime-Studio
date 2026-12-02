# H_open_questions.md — Open Engineering & Creative Decisions with Recommendations

Per `01_MASTER_PROMPT_FOR_GEMINI.md` and `04_OUTPUT_SPEC.md`, nothing below was silently guessed. Each open item discovered across the pack files has a concrete recommendation and the technical reason behind it:

## 1. `015AB` Single-Clip (`158f`) vs. Two-Clip (`015A` `107f` + `015B` `107f`) Execution & Listener `015B` Audio Flag
- **What the Pack Shows**:
  - `inputs/timeline/Reel3_COMBINED_TIMELINE_narrator_v4.csv` lists a single combined row `015AB` (`6.5 s`, `kept_frames = 156`, `render_frames = 158`).
  - `inputs/blender/units_v2/` splits `015AB` into two separate Blender JSONs: `015A.json` (`kept = 84`, `render = 107`, Brahma bowing close-up) and `015B.json` (`kept = 72`, `render = 107`, Yoganidra listening close-up). Both have `speaking: true`, and `015B.json` has a negative audio start time (`en: [[-0.6495, 2.2727]]`, `hi: [[-0.4248, 1.9472]]`).
- **Recommendation**:
  - **Render `015A` (`107f`, `audio_mode: "S"` or `"K"`) and `015B` (`107f`, `audio_mode: "none"`) as two separate H3 shots**, and lay the continuous one-breath `015AB.wav` voice recording across the `84f + 72f = 156f` edit cut in post.
- **Reason**:
  - `015A` and `015B` are two different camera setups and subjects (`015A` is a high-angle close-up on Brahma in `E6_STAGE_SIDE`; `015B` is a low-angle close-up on listening Yoganidra in `E6_STAGE_CLOSE`). A single `158f` H3 clip cannot hard-cut cleanly between two different characters and backgrounds at frame 84 without morphing. Furthermore, in `015B`, Yoganidra is the **silent listener** while Brahma finishes speaking off-screen—setting `audio_mode: "none"` on `015B` prevents H3 from animating Yoganidra's mouth to Brahma's male voice. (We have provided `015A.txt`, `015A_audio.txt`, `015B.txt`, `015B_audio.txt`, `015AB.txt`, and `015AB_audio.txt` so the runner works under either choice.)

## 2. `UNIT 013` Two-Beat Audio Conditioning (`013N` Narrator + `013B` Brahma)
- **What the Pack Shows**:
  - `013.json` lists two audio windows inside the single `5.602 s` (`135` kept frames) unit: `[[0.1999, 2.7085], [3.0085, 5.1448]]` (EN) and `[[0.1995, 2.6795], [2.9795, 5.3015]]` (HI).
  - Window 1 (`~0.20–2.71 s`) is the **off-screen Narrator (`013N`)**, during which Brahma's and Yoganidra's mouths must stay closed. Window 2 (`~3.01–5.14 s` EN / `2.98–5.30 s` HI, `013B`) is **Brahma visibly speaking**.
- **Recommendation**:
  - When muxing `013.wav` into `clips_v2/013.mp4` (or passing it to H3 in Mode `S`/`K`), **mute/zero-out the first `2.85 seconds` (`013N`) in the H3 conditioning audio file** so H3 only hears vocal energy during `[2.85s, 5.35s]` (`013B`), then lay the full unmuted `013.wav` (`013N + 013B`) in the post-production mix.
- **Reason**:
  - H3's audio conditioner drives lip movement whenever it detects vocal energy in the reference audio stream; muting `013N` in the conditioning copy guarantees closed mouths during the narrator beat.

## 3. Lens & Framing Overrides on Four Units (`012A L35`, `013 L50`, `016A L50`, `016B L100`)
- **What the Pack Shows**:
  - `NEXT_STEPS_REEL3_COMPLETION_PLAN_v1_FROZEN_2026-11-15.md` Step 1 notes sending the owner contact sheets comparing the default pack lenses against `012A L35` (`35mm` instead of `24mm`), `013 L50` (`50mm` instead of `35mm`), and `016B L100` (`100mm` instead of `135mm`), while `BLENDER_SHOT_SPEC` Section 3b flags `013` (`76.4 px` head) and `016A` (`103.2 px` head) as below the `150 px` speaking-face floor.
- **Recommendation**:
  - Approve **`012A` at `35mm` (`L35`)**, **`013` at `50mm` (`L50`)**, and **`016B` at `100mm` (`L100`)** before generating the final Flow look plates; keep `016A` at `35mm` for Pilot P1 (`016A`) to test whether H3 resolves her face at `103.2 px` while keeping all 4 arms and the lion in frame.
- **Reason**:
  - At `24mm`, `012A`'s head is only `58.8 px` (high four-arm/face melt risk over 154 frames); at `35mm`, `013`'s speaking Brahma head is only `76.4 px`; and at `135mm`, `016B` (`350.1 px` head) clips Shiva's topknot crescent moon.

## 4. `GODDESS_LION` Negative `base_z` (`-0.175 m`) in `012A`, `012B`, `014`, and `015B`
- **What the Pack Shows**:
  - In `012A.json`, `012B.json`, `014.json`, and `015B.json`, Yoganidra's stand-in has `height: 2.35` and `base_z: -0.175`, sinking the bottom `17.5 cm` of the lion box below the `z = 0.0` floor, whereas `016A.json` uses `height: 2.6, base_z: 0.2` and `013.json` uses `height: 1.95, base_z: 0.025`.
- **Recommendation**:
  - In `gen_units.py` / `ref_kit.py`, clamp `base_z = max(0.0, base_z)` on `012A` and `012B` so the lion box sits cleanly on the `z = 0` floor rather than sinking through the grid.
- **Reason**:
  - In wide/medium shots (`012A`, `012B`) where the floor is visible, a box intersecting the floor grid creates a hard seam where H3 can hallucinate a pedestal step or clip the lion's paws.

## 5. Single Shared Video vs. Per-Language Lip-Sync Renders for the 5 Speaking Units (`EN` vs. `HI`)
- **What the Pack Shows**:
  - `00_README_START_HERE.md` states: *"Reel 3 = 21 units, one picture for English and Hindi... Combined voice-first timeline = about 103.7 s"*, while `NEXT_STEPS` Step 5c lists as an owner decision: *"which language the lips follow: recommended ONE picture for all languages, others dubbed (alternative: re-render the 5 speaking units per language)"*.
- **Recommendation**:
  - If Pilot P2/P3 (`014` Mode `S`/`K`) shows crisp lip sync, **use the English or Hindi audio track as the single master video render for the 5 speaking units (`011, 013, 014, 015A, 016A`) and dub the second language over it** (since anime mouth flaps at `100–275 px` tolerate cross-language dubbing within the same window); if Pilot P2/P3 shows that audio conditioning degrades SFX or skin tone (`SINGULARITY_V2_RESEARCH` Section 1 notes audio refs can shift character colour tone), **use the `prompt_closed` pure-Foley renders for all 21 units** and lay both EN and HI ElevenLabs VO stems cleanly in Gate D.
- **Reason**:
  - Saves 5–10 extra Colab G4 renders while preserving 100% visual and colour consistency between the English and Hindi masters.
