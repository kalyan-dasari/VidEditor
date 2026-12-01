# VidEditor — Daily Reel & Video Editing Studio

Automated video studio powered by **HyperFrames**, **FFmpeg**, **OpenAI Whisper**, **Edge TTS**, **`rea-video`**, and **6 selectable editing styles**.

---

## 1. Daily Workflow — Beginning to End Export

Follow these 5 steps every time you make a new video:

### Step 1: Reset From Previous Project (10 Seconds)
Before starting a new video, clear old temporary working files (keep `Export/`, `Style Reference/`, `presets/`, `.venv/`, and `tools/`):
```powershell
Remove-Item -Force "assets\*", "compositions\*" -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force ".tmp\*" -ErrorAction SilentlyContinue
npx hyperframes clean --snapshots
```
*(Also delete old finished raw clips from `Raw Footage/` before dropping your new clip.)*

### Step 2: Add Your Input
- **Camera / Screen Recording:** Drop your new `.mp4` / `.mov` into `Raw Footage/`.
- **Faceless / Voiceover Video (Stickman, Cartoon, Fimoji):** Leave `Raw Footage/` empty — you only need a topic or script.
- **CapCut Overlays Only (Lowest Token Cost):** See [CAPCUT-OVERLAYS.md](file:///k:/Big%20Things/VidEditor/CAPCUT-OVERLAYS.md) to generate transparent `.mov` / `.webm` hooks, stat cards, and motion graphics for manual editing in CapCut.

### Step 3: Pick a Style (`1`–`6`) & Generate
Open your AI agent in `K:\Big Things\VidEditor` and use one of these prompts:

| # | Style | Copy-Paste Prompt |
| --- | --- | --- |
| **1** | **Tenglish Split Reel** *(default)* | *"Make a [15s/30s/60s] 1080×1920 Reel from `Raw Footage/` in **Style 1**. Trim dead air, transcribe with Whisper, add Tenglish captions + HyperFrames cards, show storyboard first, then export to `Export/`."* |
| **2** | **Stickman Video** (`B1–B8`) | *"Use **Style 2** (`B1 Minimal Line Art` or `B5 Avatar Explainer`) to make a 45s 9:16 video on **[topic]** with Edge TTS, captions, and SFX. Show script & 20s preview first, then export to `Export/`."* |
| **3** | **Face Replace / Fimoji** | *"Use **Style 3** to replace the face in `Raw Footage/` with Fimoji (or make a Fimoji narrator video on **[topic]**), add captions, and export to `Export/`."* |
| **4** | **Cartoon Educational** | *"Make a 45s 1080×1920 **Style 4** cartoon educational video on **[topic]** with Edge TTS storytelling, animated scenes, fun-fact callouts, and SFX. Show storyboard first, then export to `Export/`."* |
| **5** | **Tharun Speaks Style** | *"Edit `Raw Footage/` (or script on **[topic]**) in **Style 5 (Tharun Speaks)** with spotlight step cards, node flowcharts, and centered bold captions. Show storyboard first, then export to `Export/`."* |
| **6** | **Brand Avatar — Chithra** *(planned)* | Drop Chithra's base video/photo into `presets/06-brand-avatar-chithra/avatar-assets/` and follow `presets/06-brand-avatar-chithra/PLAN.md`. |

### Step 4: Review Storyboard, Preview & Check
1. Review the **storyboard** the agent shows you and ask for any cut, caption, or timing tweaks.
2. Preview the timeline live in your browser anytime:
   ```powershell
   npm run dev
   ```
3. Run the automated quality, contrast, audio, and safe-zone check:
   ```powershell
   npm run check
   ```

### Step 5: Export Final MP4
Finished videos are saved to **`Export/`** (for example `Export\my-video.mp4`).
To render manually:
```powershell
npx hyperframes render -o "Export\my-video.mp4" -q delivery -f 30
```

---

## 2. Folder Map — What to Keep vs. Remove

### KEEP Always (Never Delete)
| File / Folder | Purpose |
| --- | --- |
| `Style Reference/` | Reference `.mp4` reels, `Master Style Sheet.md`, and `Tharun-Speaks Style Sheet.md` |
| `presets/` | All 6 style presets (`tenglish-split-reel`, `02-stickman`, `03-face-fimoji`, `04-cartoon-story`, `05-tharun-speaks`, `06-brand-avatar-chithra`) |
| `tools/` & `.venv/` | `rea-video`, `mediapipe`, `opencv`, `edge-tts` installed on `K:\` |
| `.cache/rea-video/` | Cached audio-separation ONNX models (`~216 MB`, keeps you from re-downloading) |
| `Export/` | Your finished `.mp4` exports |
| `AGENTS.md`, `CLAUDE.md`, `README.md`, `hyperframes.json`, `package.json`, `meta.json` | Studio config, rules, and this guide |

### REMOVE / REPLACE Between Videos
| File / Folder | What to Do Next Time |
| --- | --- |
| `Raw Footage/` | Remove old raw clips after export; drop your new clip in |
| `assets/` | Empty `assets/*` (holds temporary cut clips & mixed audio) |
| `compositions/` | Empty `compositions/*` (holds per-video scene HTML files) |
| `index.html` | Reset to a clean starter composition before starting fresh |
| `.tmp/` & `.hyperframes/` | Safe to clear anytime (`Remove-Item -Recurse -Force ".tmp\*"` and `npx hyperframes clean --snapshots`) |

---

## 3. Manual CLI Quick Reference

```powershell
# 1. Inspect raw clip duration & resolution
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=noprint_wrappers=1 "Raw Footage\clip.mp4"

# 2. Transcribe with Whisper (word-level JSON)
whisper "Raw Footage\clip.mp4" --model base --output_format json --word_timestamps True --output_dir "assets"

# 3. Generate voiceover with Edge TTS
edge-tts --text "Your script" --voice en-IN-PrabhatNeural --write-media "assets\voice.mp3"

# 4. Forensic breakdown of any new reference video
K:\Big Things\VidEditor\.venv\Scripts\rea-video.exe --lang en decompose "Style Reference\new-ref.mp4" -o ".cache\ref-rea"
```

---

## 4. Machine & Storage Tips
- **Ideal Video Length:** **`15s – 90s`** renders in `~1–7 min`. For `2–4 min` videos, pre-trim clips first and close heavy background apps.
- **Keep Caches on `K:\`:** `K:\` has `~93 GB` free while `C:\` is tight (`~1.6 GB` free). Keep `.venv/`, `.cache/`, `.tmp/`, and `tools/` on `K:\`.
