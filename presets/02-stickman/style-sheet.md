# Style 02 — Stickman Video Director (`kaomei/stickman-video-director`)

- **Local Skill & Runtime:** [SKILL.md](file:///k:/Big%20Things/VidEditor/presets/02-stickman/director/skills/directing-stickman-videos/SKILL.md)
- **Doctor Status:** Verified locally (`node`, `ffmpeg`, `ffprobe`, `@napi-rs/canvas`, `sharp`, `fonts` all passing).

## Modes
1. **Code Engine (`B1–B8`, Default — Zero Model Credits):**
   - `B1` Minimal Line Art
   - `B2` Colorful Hand-Drawn
   - `B3` Retro TV
   - `B4` Survival Thriller
   - `B5` Avatar Explainer
   - `B6` Meme Story Animation
   - `B7` Pixel Theater
   - `B8` Greek Mythology
2. **Model Engine (`A1–A9`):** Storyboard & per-scene generation prompts for external video models (e.g., Google Flow).

## Workflow in VidEditor
1. Give a topic, article, or script + choose a `B1–B8` style and aspect ratio (`9:16` or `16:9`).
2. Read `presets/02-stickman/director/skills/directing-stickman-videos/SKILL.md` and follow the Code Engine workflow.
3. Generate voiceover via **Edge TTS** (`K:\Big Things\VidEditor\.venv\Scripts\edge-tts.exe`), align captions via Whisper, render stickman scenes locally on `K:\`, and export final MP4 to `Export/`.
