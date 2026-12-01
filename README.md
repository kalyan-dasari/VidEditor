# VidEditor — Automated Short-Form Reel Studio

Turn raw video clips or voiceover topics into **1080×1920 vertical Reels** using **HyperFrames**, **FFmpeg**, **OpenAI Whisper**, and **Edge TTS**, styled automatically from your reference reels.

---

## 1. Folder Map — What to Keep vs. What to Remove

### KEEP Forever (Core Engine, Style & Presets)
Do **not** delete these between video edits:

| File / Folder | What It Does |
| --- | --- |
| `Style Reference/` | Your reference `.mp4` reels, `Master Style Sheet.md`, and `Tharun-Speaks Style Sheet.md`. |
| `presets/` | All 6 selectable editing styles (`tenglish-split-reel`, `02-stickman`, `03-face-fimoji`, `04-cartoon-story`, `05-tharun-speaks`, `06-brand-avatar-chithra`). |
| `tools/` & `.venv/` | Local Python 3.13 environment on `K:\` with `rea-video`, `mediapipe`, `opencv`, `edge-tts` (keep on `K:\`). |
| `AGENTS.md` & `CLAUDE.md` | Project rules & style selector telling AI agents how to apply each preset. |
| `hyperframes.json`, `package.json`, `meta.json` | HyperFrames project config and npm scripts (`dev`, `check`, `render`). |
| `README.md` | This guide. |
| `Export/` | Where all finished `.mp4` videos are saved. Archive or move old exports whenever you want, just keep the folder. |

### REMOVE / REPLACE Between Videos (Per-Project Files)
Clear or replace these before starting a **new** video so old clips and layers don't mix in:

| File / Folder | Action for Next Video |
| --- | --- |
| `Raw Footage/` | Delete the finished raw clip(s) and drop your **new** raw footage (`.mp4`, `.mov`, `.wav`, etc.) inside. |
| `assets/` | Delete temporary cut clips (`seg*.mp4`) and mixed audio (`master-mix.wav`) from the previous edit. Keep the empty folder. |
| `compositions/` | Delete scene HTML files from the previous edit. Keep the empty folder (copy fresh templates from `presets/tenglish-split-reel/compositions/` when needed). |
| `index.html` | Replace/reset with a clean starter composition (or copy `presets/tenglish-split-reel/reel-template.html`). |
| `.hyperframes/` | Safe to clear anytime using `npx hyperframes clean --snapshots` to free disk cache. |

---

## 2. How to Edit a New Video (No Experience Needed)

### Option A — One-Prompt AI Workflow (Easiest)
1. **Clean up the last project** (keep `Export/`, `Style Reference/`, `presets/`, `tools/`, `.venv/`; clear `Raw Footage/`, `assets/`, `compositions/`).
2. **Drop your new raw video** into `Raw Footage/` (or skip if making a Stickman / Cartoon / Voiceover Reel).
3. **Pick your style (`1`–`6`) and prompt your AI agent:**
   - **Style 1 (Default Split Reel):** *"Edit `Raw Footage/` in Style 1 (Tenglish Split Reel) as a 30s Reel."*
   - **Style 2 (Stickman):** *"Use Style 2 (`B1 Minimal Line Art` or `B5 Avatar Explainer`) to make a 45s 9:16 video on [topic]."*
   - **Style 3 (Face Fimoji):** *"Replace the face in `Raw Footage/` with Fimoji (Style 3) and add captions."*
   - **Style 4 (Cartoon Educational):** *"Make a 45s Cartoon Educational kids video (Style 4) explaining [topic]."*
   - **Style 5 (Tharun Speaks):** *"Edit `Raw Footage/` in Style 5 (Tharun Speaks) with spotlight cards and flowcharts."*
   - **Style 6 (Chithra Avatar):** Planned blueprint in `presets/06-brand-avatar-chithra/PLAN.md` (ready once Chithra's assets are added).
4. Review the storyboard, request any caption/timing tweaks, and let it render into `Export/`.

---

### Option B — Manual Step-by-Step Commands

#### Step 1: Inspect & Cut Dead Air (`FFmpeg`)
Check video duration/resolution and trim dead air or unwanted sections:
```powershell
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=noprint_wrappers=1 "Raw Footage\your-video.mp4"
```

#### Step 2: Transcribe Speech (`Whisper`)
Generate word-level timestamps for kinetic captions:
```powershell
whisper "Raw Footage\your-video.mp4" --model base --output_format json --word_timestamps True --output_dir "assets"
```
*(Optional)* Need a voiceover from text instead of camera audio? Use **Edge TTS**:
```powershell
edge-tts --text "Your script here" --voice en-IN-PrabhatNeural --write-media "assets\voice.mp3" --write-subtitles "assets\voice.srt"
```

#### Step 3: Build & Preview (`HyperFrames`)
1. Copy `presets/tenglish-split-reel/reel-template.html` to `index.html` and needed components from `presets/tenglish-split-reel/compositions/` into `compositions/`.
2. Preview live in your browser:
   ```powershell
   npm run dev
   ```
3. Run quality, contrast, motion, and safe-zone checks:
   ```powershell
   npm run check
   ```

#### Step 4: Render Final MP4 to `Export/`
```powershell
npx hyperframes render -o "Export\my-reel.mp4" -q delivery -f 30
```

---

## 3. Quick Reset Command (Between Videos)

Run this in PowerShell inside `K:\Big Things\VidEditor` when starting a fresh video (after moving/keeping anything you still want from `Raw Footage/` and `Export/`):

```powershell
Remove-Item -Force "assets\*", "compositions\*" -ErrorAction SilentlyContinue
npx hyperframes clean --snapshots
```

---

## 4. Video Length & Machine Tips

- **Best length (`15s – 90s` Reels):** Fast to transcribe (`~1–5 min` on CPU Whisper) and fast to render (`~1–7 min`).
- **Longer videos (`2 – 4 min`):** Pre-cut raw footage into short clips in `assets/`, close heavy apps to keep RAM free, and make sure `C:\` has `> 5 GB` free for temp frame cache.
- **Audio standard:** Keep final exports normalized around **`-14.0 LUFS`** (`LRA <= 3.5 LU`) using `presets/tenglish-split-reel/audio-sfx-builder.py` or `ffmpeg loudnorm`.
