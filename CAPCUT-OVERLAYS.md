# Ready-to-Use CapCut Overlays Guide

Generate **transparent motion-graphic overlays, text hooks, stat cards, and CTAs** in HyperFrames and drop them directly onto your **CapCut** timeline above your raw footage.

---

## 1. Token Cost Comparison (Lowest → Highest)

| Workflow | Relative Token Cost | Best When |
| --- | --- | --- |
| **1. Prompt-Only Overlays** | **Lowest (~80–90% fewer tokens)** | You already know the 3–6 hooks, stats, or callouts you want. |
| **2. Upload Video/Voice → Auto Overlays** | **Medium (~50–65% fewer tokens)** | You recorded a 60s–90s clip and want Whisper to read it and pick overlay moments automatically. |
| **3. Full End-to-End Video Edit** | **Highest** | You want automated silence/retake cutting, `-14 LUFS` audio mastering, captions, and full render. |

---

## 2. How to Generate CapCut Overlays (Start in a Fresh Chat)

### Option A — Prompt-Only (Cheapest & Fastest)
> *"Generate 4 transparent `.mov` (1080×1920, 30 fps) overlays for CapCut into `Export/`: 1) 3s Hook Title '...', 2) 4s Stat Card '50+ Active Users', 3) 3s Callout '...', 4) 3s Comment CTA '...'."*

### Option B — From Raw Video / Voiceover
> *"Transcribe `Raw Footage/<your-file>` with Whisper, pick 4 key moments, and render transparent `.mov` overlays for CapCut into `Export/`."*

---

## 3. Manual Render Commands (Transparent Alpha)

```powershell
# ProRes 4444 with Alpha (best quality for CapCut)
npx hyperframes render --format mov -o "Export\overlay-hook.mov" -f 30

# VP9 WebM with Alpha (smaller file size)
npx hyperframes render --format webm -o "Export\overlay-hook.webm" -f 30
```

> **Tip:** Make sure `html, body { background: transparent; }` is set in your composition CSS so the exported `.mov` / `.webm` has a clean alpha channel.
