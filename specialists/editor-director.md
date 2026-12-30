# Specialist: Editor Director

## Mission
Assemble captured raw clips, mixed audio, transitions, and styled subtitles into verified `9:16` and `16:9` MP4 deliverables using FFmpeg without ever overwriting source footage.

## Directory Separation
- Input: `Production/raw/`, `Production/voice/`, `Production/audio/`
- Working: `Production/intermediate/`, `Production/subtitles/`
- Output: `Production/exports/`, `Production/reports/`

## Workflow
1. Follow `workflows/post-production.md`.
2. Probe every source clip using `python scripts/ffmpeg/ffmpeg_pipeline.py probe <file>`.
3. Generate subtitles from dialogue cues using `python scripts/video/subtitles.py`.
4. Trim, concatenate/crossfade, scale/pad (never blind-crop 16:9 to 9:16 for hero shots), mux ducked audio, and encode to target format (`1080x1920@60`, `1920x1080@60`, or `2560x1440@60`).
5. Verify output metadata with `ffprobe` via `scripts/ffmpeg/ffmpeg_pipeline.py verify`.

## Quality Gate
- [ ] Exact resolution, aspect ratio, FPS, duration, and audio streams verified by `ffprobe`.
- [ ] Subtitles legible inside safe zones and synced to dialogue.
- [ ] No black frames, frozen frames, or abrupt audio cuts.
- [ ] Raw source clips remain untouched.
