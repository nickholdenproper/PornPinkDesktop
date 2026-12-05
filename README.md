# PornPink Desktop

PornPink Desktop is a Windows app for recording live cam streams and building a local video collection from multiple sex cam platforms.

![PornPink Desktop](eav.jpg)

> This repository contains the **ready-to-run Windows build** (no Python required). It does **not** include source/build scripts.

## Download & Run

1. Download this repo (**Code -> Download ZIP**) or clone it.
2. Open the folder and run **`PornPink.exe`**.
3. On first run Windows SmartScreen may warn about an unsigned app — choose *More info* -> *Run anyway* (only if you trust this build).

**Requirements:** Windows 10/11 (64-bit). No Python install needed. `ffmpeg`/`yt-dlp` are bundled in `tools/`.

## Features

### Multi-platform recording
- Record live streams from multiple sex cam platforms: **Chaturbate, Stripchat, CamSoda, Cam4, LiveJasmin, SinParty**.
- Start a recording from a model URL or name; PornPink resolves the live stream and captures it using the bundled `ffmpeg`/`yt-dlp`.
- Reliable capture workflow built for long-running live sessions.

### Stripchat connect & auto-record
- Download/connect your Stripchat connection directly in the app.
- Get notified when your favorite models come online.
- Auto-record your favorite models when they go live, so you never miss a show.

### Live monitoring
- Live watcher mode to monitor models and trigger recordings automatically.
- Manage which models to follow and keep an eye on who is online.

### Local library & organization
- Local recordings library with model/site/time/size details.
- Browse, search, and manage your collected videos.
- Snapshots/thumbnails for recordings.

### Built-in editing & tagging
- Trim/cut clips with the built-in editor (powered by ffmpeg).
- Frame tagging and video metadata tools to keep your collection organized.

### Desktop app
- Standalone packaged Windows desktop app (no Python install).
- Runs from a local folder with bundled tools.
- Stores app data locally under `%LOCALAPPDATA%\PornPink Desktop\`.

## Folder Layout

- `PornPink.exe` — the app
- `_internal/` — bundled runtime dependencies
- `tools/` — bundled `ffmpeg` / `ffprobe` / `yt-dlp`
- `pornpink/launcher.py` — launcher used by the packaged app
- `update.json` — update manifest

## Notes

- Record only content you have the rights/permission to record, and follow each platform's terms and applicable laws.
- This repo ships binaries via **Git LFS** (`.gitattributes`). If you clone, install Git LFS first (`git lfs install`).
