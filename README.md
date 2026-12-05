# PornPink Desktop

PornPink Desktop is a Windows app for recording live cam streams, organizing your local collection, editing clips, and publishing recordings/profiles to **EroticFlix**.

> This repository contains the **ready-to-run Windows build** (no Python required). It does **not** include the app source/build scripts.

## Download & Run

1. Download this repo (Code -> Download ZIP) or clone it.
2. Open the folder and run **`PornPink.exe`**.
3. On first run Windows SmartScreen may warn about an unsigned app — choose *More info* -> *Run anyway* (only if you trust this build).

**Requirements:** Windows 10/11 (64-bit). No Python install needed. `ffmpeg`/`yt-dlp` are bundled in `tools/`.

## Features

### Recording
- Record live streams from supported cam sites: **Chaturbate, Stripchat, CamSoda, Cam4, LiveJasmin, SinParty**.
- One-click record from a model URL/name; resolves the live stream and captures via bundled `ffmpeg`/`yt-dlp`.
- Live watcher/worker mode for monitoring and auto-recording.
- Session handling for sites that require it.

### Library & Collection
- Local recordings library with metadata (model, site, duration, size, date).
- Browse, search, and manage your collection.
- Snapshots/frames and thumbnails for recordings.
- Duplicate/size-aware management and safe-delete options.

### Editor & Tagging
- Built-in clip editor (trim/cut) powered by ffmpeg.
- Frame tagging and video metadata tools.
- Auto/assisted tagging helpers for organizing content.

### Publishing (EroticFlix)
- Publish finished recordings to the EroticFlix catalog (metadata + video hosting links).
- Create/update model profiles, avatars, thumbnails, and gallery snapshots.
- Upload pipeline supports configured hosts (e.g. Doodstream/Mixdrop) and posts to the EroticFlix recorder API.
- Telegram gallery/post helpers (when configured).

### Desktop Agent / Automation
- Built-in node agent that can register with an EroticFlix control plane, heartbeat/telemetry, and run remote jobs (record/sync/post, etc.).
- Configurable node identity/token via the app or environment (`PORNPINK_NODE_*`).
- Local data stored under `%LOCALAPPDATA%\PornPink Desktop\`.

### Updates & UX
- Standalone packaged desktop app (PyInstaller) with Windows tray/desktop shell.
- In-app/self-update support via the EroticFlix update manifest (`update.json`).

## Folder Layout

- `PornPink.exe` — the app
- `_internal/` — bundled runtime dependencies
- `tools/` — bundled `ffmpeg` / `ffprobe` / `yt-dlp`
- `pornpink/launcher.py` — launcher used by the packaged app
- `update.json` — update manifest (version + download URL)

## Configuration / Data

PornPink stores its config and data locally (not in this folder):

- `%LOCALAPPDATA%\PornPink Desktop\node.json` — node/agent settings
- `%LOCALAPPDATA%\PornPink Desktop\publish.json` — publish/site credentials (protected)

Keep your tokens/keys private. Do not commit personal config or recordings.

## Notes

- Use only for content you have the rights/permission to record and publish, and comply with each site's terms and applicable laws.
- This repo ships binaries via **Git LFS** (`.gitattributes`). If you clone, make sure Git LFS is installed (`git lfs install`).
