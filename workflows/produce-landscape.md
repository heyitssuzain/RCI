# Workflow: Produce Horizontal Landscape Film (16:9)

- **Target:** `1920x1080` (HD) or `2560x1440` (QHD), `16:9`, `60fps`, H.264 MP4, AAC 48kHz stereo.
- **Composition:** Use the `horizontal_16x9` camera overrides in `.project/shot-list.json` to showcase architectural scale, stained glass, foreground/background depth, and multi-character blocking.
- **Pacing:** Allow establishing and emotional shots to breathe (`3.0–6.0s` avg shot length).
- **Subtitles:** Optional burned-in or sidecar SRT via `scripts/video/subtitles.py --format 16x9`.
- **Verification:** Run `python scripts/ffmpeg/ffmpeg_pipeline.py verify <output.mp4> --width 1920 --height 1080 --fps 60` (or `2560x1440`).
