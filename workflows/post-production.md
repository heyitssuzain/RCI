# Workflow: Post-Production Assembly (FFmpeg)

> **Never overwrite raw footage.** Originals live in `Production/raw/`; intermediate renders in `Production/intermediate/`; final deliverables in `Production/exports/`.

## Steps
1. **Probe raw captures:**
   ```bash
   python scripts/ffmpeg/ffmpeg_pipeline.py probe Production/raw/<clip>.mp4
   ```
2. **Validate audio cue sheet & build ducked mix** (each mixed cue must include a `file` path; add `--dry-run` to inspect the FFmpeg command first):
   ```bash
   python scripts/audio/cue_sheet.py validate .project/audio-cue-sheet.json
   python scripts/audio/cue_sheet.py build-mix .project/audio-cue-sheet.json --output Production/intermediate/mix.wav
   ```
3. **Generate subtitles:**
   ```bash
   python scripts/video/subtitles.py generate .project/audio-cue-sheet.json --format 9x16 --output Production/subtitles/shorts.ass
   python scripts/video/subtitles.py generate .project/audio-cue-sheet.json --format 16x9 --output Production/subtitles/landscape.srt
   ```
4. **Assemble video (trim, concat/crossfade, scale, burn subtitles, mux audio):**
   ```bash
   python scripts/ffmpeg/ffmpeg_pipeline.py render --input Production/raw/<clip>.mp4 --output Production/exports/<name>_9x16.mp4 --width 1080 --height 1920 --fps 60 --audio Production/intermediate/mix.wav --subtitles Production/subtitles/shorts.ass
   ```
5. **Verify final export (includes optional black-frame detection):**
   ```bash
   python scripts/ffmpeg/ffmpeg_pipeline.py verify Production/exports/<name>_9x16.mp4 --width 1080 --height 1920 --fps 60 --check-black
   ```
6. **Optional audio polish:** See `integrations/audacity/README.md` if noise reduction or manual EQ is needed.
