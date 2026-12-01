# Style 6 — Brand Avatar "Chithra" (Planned Blueprint)

> **Status:** Planned slot ready for implementation once Chithra's reference media is added to `avatar-assets/`.

---

## 1. Required Assets (Drop Here Later)
Place these inside `presets/06-brand-avatar-chithra/avatar-assets/`:
1. **Visual Reference (Pick One):**
   - `chithra-base.mp4` *(Recommended)* — `15–30s` front-facing natural clip (relaxed posture, natural blinking, neutral mouth at rest, clean lighting & chest-up framing). Animating a real base loop produces much more natural human posture and micro-motion than a single still photo.
   - *OR* `chithra-portrait.png` — sharp front-facing studio portrait if no base video is available.
2. **Voice Reference (Pick One):**
   - `chithra-voice.wav` (clean voice sample if using voice cloning), **or**
   - Pick an **Edge TTS** neural voice (e.g., `en-IN-NeerjaExpressiveNeural` / `en-IN-NeerjaNeural` / `te-IN-ShrutiNeural`).

---

## 2. Two Execution Engines (Decide When Ready)

| Path | How It Works | Pros / Tradeoffs |
| --- | --- | --- |
| **Path A · Local Open Source (RTX 3050)** | Install **LivePortrait / MuseTalk** (or `Wav2Lip` + face restore) into `K:\Big Things\VidEditor\.venv` with model caches stored on `K:\`. Drives `chithra-base.mp4` from generated audio. | 100% free & offline. Slower per-minute rendering and requires `fp16` / memory tuning for laptop VRAM. |
| **Path B · Cloud Avatar API (HeyGen / Hosted)** | Send Chithra's avatar ID + script/audio via HeyGen API (already integrated into HyperFrames workflows) to return lip-synced presenter footage. | Highest human realism, natural expressions, zero local VRAM bottleneck. Requires API credits. |

---

## 3. End-to-End Prompt Editing Pipeline (Once Assets Are Ready)
1. **Prompt:** *"Make a 45s Reel with Chithra about [topic] in [Style 1 or Style 5] visuals."*
2. **Script + Voice:** AI drafts hook/body/CTA → Edge TTS (or cloned voice) generates audio → Whisper extracts word timestamps.
3. **Avatar Pass:** Lip-sync engine generates `assets/chithra-presenter.mp4` matching the exact audio duration.
4. **HyperFrames Edit:** Mount `chithra-presenter.mp4` into the chosen visual preset (`01-tenglish-split-reel` or `05-tharun-speaks` flowcharts/b-roll/kinetic captions) + `-14 LUFS` SFX mix → render to `Export/`.
