# Master Style Sheet — Short-Form Reels

> **Creative Rule — Take Inspiration, Don't Copy:**
> Use the pacing cadence, typographic contrast, transition grammar, motion physics, and audio engineering documented here as the default creative standard for every Reel generated in this workspace. Adapt palettes, layouts, icons, and copy to fit each Reel's own subject and audience rather than cloning specific creator handles, scripts, or exact templates.

---

## 1. Reference Corpus Overview

Derived from analyzing three vertical 9:16 (`30 fps`, H.264/AAC) reference reels in `Style Reference/`:

| Reference | Duration | Format / Aspect | Cuts / Shots | Avg Shot Length | Integrated Loudness / LRA | Dominant Archetype |
| --- | --- | --- | --- | --- | --- | --- |
| `Video-46860.mp4` | `93.89s` | 9:16 (`720×1280`, 30 fps) | 26 cuts / 27 shots | `3.48s` | `-14.1 LUFS` / `3.5 LU` | Deep Tech Tutorial (Dark 3D UI + Studio A-roll + Pattern-Interrupt Outro) |
| `Video-72213.mp4` | `44.42s` | 9:16 (`720×1280`, 30 fps) | 12 cuts / 13 shots | `3.42s` | `-14.2 LUFS` / `3.7 LU` | Business Case Study (Diagonal Wipes + 50/50 Split-Screen Steps + Data Card) |
| `Video-90143.mp4` | `29.67s` | 9:16 (`720×1280`, 30 fps) | 13 cuts / 14 shots | `2.12s` | `-14.1 LUFS` / `3.4 LU` | Fast Micro-Explainer (1-Frame Hard Cuts + Minimalist Light/Navy Motion Cards) |

---

## 2. Pacing & Narrative Rhythm

- **Canvas & Frame Rate:** Always build 9:16 portrait (`1080×1920` for delivery; `30 fps` or `60 fps` deterministic GSAP timeline).
- **Zero Dead Air:** Never leave silent gaps (`>= 0.25s`). Reference speech maintains `~150–160 WPM` with short breath pauses (`~0.44s` average between phrases, max `~1.16s` only at dramatic pivots). Tighten Edge TTS / voiceover pauses with FFmpeg silence-trimming or tight sentence breaks.
- **Visual Refresh Rate (1.5s–3.5s Rule):**
  - **High-tempo explainers (`25–45s`):** Target `2.0s–3.4s` average shot length; never hold an unmodified talking-head frame longer than `3.5s` without either a b-roll/motion card cut, split-screen card reveal, notification/pill pop-in, or punch-in zoom.
  - **Tutorial / walkthrough reels (`45–95s`):** Target `~3.4s` average shot length, alternating **A-roll presenter** and **animated UI/diagram scenes**, with sub-beats (`1.0s–2.5s`) inside longer UI explanations (new item lighting up, row appearing, or card sliding in).
- **4-Act Structural Arc:**
  1. **Hook (`0.0s–3.5s` / up to `8.0s` for deep tutorials):** Immediate visual thesis + bold numeric/outcome anchor (`"₹0"`, `"1.75 CRORE"`, bold keyword pop) — no slow logo intros.
  2. **Problem / Stakes (`~3.5s–18s`):** Contrast or data visual (live splitting bar, search mockup, or quick problem-vs-reality flip).
  3. **Numbered Solution / Proof (`~18s–80%`):** Structured steps (`Step 1 / 2 / 3` or `01 / 02 / 03`), preferably in sequential grid reveals or 50/50 split-screen (`top 42–48% animated UI card` + `bottom 52–58% presenter`).
  4. **Pattern-Interrupt + Interactive CTA (`final 6–10s`):** Optional lighting/background flip (`"Wait, before you go"`), interactive comment-box typing mockup (`Comment "KEYWORD"`), checklist proof, or `+ Follow` pill.
- **Cut-to-Audio Lock:** Align `80–100%` of scene cuts within `±150 ms` (`±4 frames` at 30 fps) of a vocal emphasis, music beat, or SFX onset (`Video-46860`: `26/26`, `Video-72213`: `12/12`, `Video-90143`: `10/13`).

---

## 3. Transitions

Choose transitions intentionally by energy level — mix fast hard cuts for momentum with short (`6–8 frame`, `200–267 ms`) signature transitions for act shifts:

1. **Precision Hard Cut (`1 frame` / `0 ms`):**
   - Primary workhorse between talking-head and clean motion cards (`Video-90143` uses `100%` hard cuts).
   - Pair with a crisp caption reset (previous caption fades out `2–3 frames` before cut or snaps cleanly on the new shot) and a subtle pop/click SFX.
2. **Multi-Band Diagonal Wipe (`6–8 frames` / `200–267 ms`):**
   - Three angled color bands (`~18–25°` tilt) using the Reel's **primary accent, secondary accent, and light neutral** sweep across the frame (`Video-72213`).
   - Best used to enter and exit full-screen **data cards** or **major topic shifts**, paired with a smooth whoosh SFX.
3. **Motion-Blurred Zoom / Crossfade (`5–7 frames` / `167–233 ms`):**
   - Outgoing shot scales slightly (`1.0 → 1.06`) with brief directional/Gaussian blur (`blur(0px) → blur(10px)`) while the incoming UI mockup or presenter fades up (`Video-46860`).
   - Best used when diving *into* a screen/UI workspace or returning from UI to A-roll.
4. **Digital Glitch / RGB-Tear Cut (`6–8 frames` / `200–267 ms`):**
   - Use **sparingly** (1–2 times max per Reel, e.g., closing the Hook into Act 2 like `Video-46860` at `t=8.0s`). Combine horizontal slice offsets + brief luminance/contrast flash + digital static/zap hit.
5. **Contrast Card Flash (`1 frame` snap between inverted palettes):**
   - Rapid `0.8s–1.2s` rhythmic back-and-forth between opposing concepts (`✓ DISCOVERY` vs `✕ DEPENDENCY`), enhanced by an animated strike-through or check-mark draw right before exiting.

> **HyperFrames Compatibility Note:** Never rely on unseekable CSS transitions (`transition: ...`). Animate every wipe, blur-dissolve, slice, and scale inside a paused GSAP timeline registered on `window.__timelines` so frame-by-frame rendering is 100% deterministic.

---

## 4. Caption Style

Captions across all three references act as **kinetic typography**, not passive subtitles:

- **Word Grouping & Density:**
  - `1–4 words` per beat (`2–5 words` max on 2 lines). Never show long paragraph blocks.
  - Sync word/phrase reveals tightly to Whisper word-level timestamps (`transcript.json`).
- **Dual-Font Editorial Pairing (Signature Look):**
  - **Base Text:** Clean geometric sans-serif (`Inter`, `Plus Jakarta Sans`, `DM Sans`), medium/semibold (`500–600`), tight tracking (`-0.02em`), high-contrast `#FFFFFF` on dark / `#0F172A` on light.
  - **Emphasis Words (1–2 key words per phrase):** Swap to one of two treatments:
    1. **Editorial Italic Serif** (`Instrument Serif`, `Playfair Display`, or `Cormorant Garamond` italic) for verbs/concepts (`style`, `automatically`, `drag`, `biryanis`).
    2. **Heavy Condensed Uppercase / Gradient Display** (`Anton`, `Oswald`, `Bebas Neue`, or `Inter 800–900`) inside a **solid rounded pill badge** or **vibrant accent glow** (`1.75 CRORE`, `APP NI,`, `OWN`, `DIGITAL`, `FOLLOW`).
- **Word-by-Word Reveal & Active State:**
  - **Method A (Blur-to-Sharp Pop):** Each word enters over `2–3 frames` (`67–100 ms`) from `opacity: 0; filter: blur(6px); y: 6px` to sharp (`Video-46860`, `Video-90143`).
  - **Method B (Dim-to-Lit Karaoke):** Full short phrase is visible at `~45–55%` opacity (muted gray/white) and illuminates to `100%` `#FFFFFF` or accent color as each word is spoken (`Video-72213`).
- **Placement & Safe Zones (`1080×1920`):**
  - **Talking-Head Full Frame:** Lower-center safe zone (`64%–74%` from top, well above Instagram/Shorts bottom UI chrome).
  - **Full-Screen Motion / UI Card:** Place the caption **either** above the hero graphic (`15%–24%` from top) or below it (`72%–80%` from top) so text never collides with the visual mockup.
  - **50/50 Split-Screen:** Anchor caption near the divider band (`~40%–47%` from top) inside the dark card region (`Video-72213`).
- **Readability Protection:** On raw video A-roll, always apply a subtle bottom-half radial/linear dark scrim (`rgba(0,0,0,0.35–0.55)`) or clean soft drop shadow (`0 2px 12px rgba(0,0,0,0.65)`) so white captions always pass WCAG AA contrast.

---

## 5. Motion, Color & Visual Grammar

### Color & Surface Polarity
Pick **one** cohesive palette per Reel inspired by the topic's mood (don't reuse one video's exact branding):
- **Mode A — Dark Tech Studio (inspired by `Video-46860`):** Deep obsidian `#070709` with faint perspective grid (`rgba(255,255,255,0.05)`), dark frosted UI cards (`#111318`, `1px solid rgba(255,255,255,0.10)`), crisp white ink `#FFFFFF`, and **one** sharp crimson/coral highlight pill (`#E12D39`) for urgency/cost/CTA.
- **Mode B — High-Contrast Navy & Electric Accent (inspired by `Video-72213`):** Deep midnight navy `#0B1221` paired with **Cobalt Blue** (`#1D5EFF`) and **Warm Amber/Gold** (`#FFA500`) for binary contrasts (`good vs bad`, `before vs after`, `discovery vs dependency`).
- **Mode C — Clean Light Studio Cards (inspired by `Video-90143`):** Soft radial studio off-white `#F4F7FB → #E6ECF5` alternating with Deep Navy `#04153B` stat cards and Electric Blue `#1E6BFF` pills/gradients.

### Motion Physics & Micro-Animations
- **Snappy Deceleration Curves:** Use `power3.out` or `power4.out` (`0.18s–0.35s`) for UI cards, notifications, and text pops; avoid sluggish linear tweens on entrances. Reserve subtle `back.out(1.4)` (`overshoot`) only for small badges, checkmarks, or icons.
- **Micro-Detail Motion (Every Card Lives):** Never show a static screenshot or flat icon for `> 1.5s`. Always animate one clear focal action synced to narration:
  - **Sequential Grid Reveal:** Stagger feature tiles (`01 → 02 → 03 → 04`) at `0.15s–0.35s` or directly on spoken cue timestamps.
  - **Live Number Counters & Split Bars:** Animate counters (`0% → 46% → 49%`) and stacked percentage bars (`₹500 / ₹0 → ₹350 / ₹150`) smoothly as numbers are spoken.
  - **Simulated UI Interactions:** Typewriter search bars (`"best food"`), push-notification slide-downs from top safe margin, comment-pill typing (`"GUIDE"` / `"AUDIT"`), and cursor/button clicks (`+ Follow`, `Join →`).
  - **3D Perspective Mockups:** Gentle `rotateX` / `rotateY` (`±4° to ±10°`) CSS 3D laptop/phone frames with subtle slow dolly zoom (`scale: 1.0 → 1.05` over shot duration) so camera energy never stalls.
  - **Subtle A-Roll Punch-Ins:** On talking-head segments, alternate between `scale(1.0)` and `scale(1.08–1.14)` across cuts or slow micro-push (`1.0 → 1.04`) during emphasis lines.

---

## 6. Sound Design & Audio Engineering

All three reference reels exhibit **broadcast-tight, zero-gap audio mastering**:

- **Loudness & Headroom Targets (Normalize with FFmpeg):**
  - **Integrated Loudness:** `-14.0 LUFS` (`±0.5 LU`, matching the `-14.1` to `-14.2 LUFS` reference standard).
  - **Loudness Range (LRA):** Tight `3.0–4.0 LU` so voiceover stays consistently forward on phone speakers.
  - **True Peak Ceiling:** `-0.5 dBTP` to `-1.0 dBTP` (`0` clipping).
- **3-Layer Mix Architecture:**
  1. **Voiceover / Dialogue (Lead Layer, `-14 LUFS` nominal):** Crisp, compressed, zero-room-reverb lead. Trim pauses between sentences so pace stays urgent (`145–165 WPM`).
  2. **Background Music Bed (`-26 to -30 LUFS` under voice, subtle ducking):**
     - Steady rhythmic pulse (`~90–105 BPM`, e.g., `96 BPM` lo-fi/synth pulse in `Video-46860`) for tech/tutorial reels, or subtle cinematic tension bed for business breakdowns.
     - Always duck `-6 dB` to `-10 dB` whenever voice is active (`sidechaincompress` or timed volume envelopes) and swell slightly during `0.3s–0.6s` visual transitions.
  3. **Punctuation SFX (Synced to Visual Events, `-18 to -22 LUFS`):**
     - **Soft Whoosh / Swoosh:** On diagonal wipes, card slides, and 3D camera pans (`200–270 ms`).
     - **UI Pop / Click / Tick:** On sequential grid tiles (`01–04`), checklist ticks, pill buttons, and typing keystrokes.
     - **Notification Ding / Chime:** When top push notifications or comment prompts appear.
     - **Subtle Riser / Impact / Digital Zap:** Sparingly on major hook pivots or glitch cuts (`1–2` max per Reel).

---

## 7. HyperFrames Execution Checklist (For Every Reel)

When generating any Reel in `K:\Big Things\VidEditor`:
1. **Scaffold & Dimensions:** Root composition `1080×1920`, `data-fps="30"` (or `60`), paused root timeline registered on `window.__timelines["main"]`.
2. **Audio & Transcript First:** Generate or ingest voiceover (`edge-tts` or `Raw Footage/`), transcribe word-level timestamps with `whisper --word_timestamps True`, and place `<audio>` elements cleanly.
3. **Cut-to-Onset Alignment:** Snap scene `data-start` timestamps and GSAP entrance cues directly to word timestamps and beat/onset markers.
4. **Caption Layer:** Render kinetic dual-font captions (sans + italic serif or bold accent pill) inside the safe zones above bottom social UI (`bottom >= 260px` on `1080×1920` unless split-screen).
5. **Mix & Loudness Pass:** Mix VO + ducked BGM + frame-accurate SFX and verify final render hits `~ -14 LUFS` with `LRA <= 4 LU` and `0` clipping via `ffmpeg ebur128`.
6. **Pre-Export Verification:** Run `npm run check` (`hyperframes check`), inspect key frames via `hyperframes snapshot --at ...`, and render final MP4 into `Export/`.
