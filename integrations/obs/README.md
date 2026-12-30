# OBS Studio Capture Guide (60fps Masters)

Use OBS Studio when capturing final high-bitrate `1080x1920` (9:16) or `1920x1080` / `2560x1440` (16:9) masters from Roblox Studio.

## Recommended Settings
- **Container:** MKV during capture (crash-safe), remux to MP4 afterwards (FFmpeg handles both).
- **Video Encoder:** Hardware NVENC H.264 / HEVC (or x264 `veryfast`), `CQP 16–18` or `CBR 25,000–40,000 kbps`.
- **FPS:** `60` exact.
- **Audio:** `48 kHz` stereo; separate Roblox game audio and mic/voiceover tracks when applicable.
- **Clean Viewport:** Hide Studio Explorer, Properties, Output, and toolbar widgets before recording. Maximize playtest viewport.
- **Destination:** Save raw recordings to `Production/raw/` and never overwrite originals.
