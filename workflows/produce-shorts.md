# Workflow: Produce Vertical Shorts (9:16)

- **Target:** `1080x1920`, `9:16`, `60fps`, H.264 MP4, AAC 48kHz stereo.
- **Structure:** Strong hook in `0–3s`, tight pacing (`1.8–3.2s` avg shot length), payoff/cliffhanger at `52–60s`.
- **Composition:** Use the `vertical_9x16` camera overrides in `.project/shot-list.json` — **never** blindly center-crop horizontal footage.
- **Subtitles:** Generate ASS subtitles with `scripts/video/subtitles.py --format 9x16` so text stays above the bottom `22%` platform UI zone and clear of the right `14%` rail.
- **Audio:** Loudness target `-14` to `-16 LUFS` integrated, dialogue dominant, music ducked `-10 dB` under speech.
- **Verification:** Run `python scripts/ffmpeg/ffmpeg_pipeline.py verify <output.mp4> --width 1080 --height 1920 --fps 60`.
