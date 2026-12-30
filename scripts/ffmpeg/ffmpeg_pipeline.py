#!/usr/bin/env python3
"""Safe FFmpeg / FFprobe wrapper for RCI post-production and export verification."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

BLACK_START_RE = re.compile(r"black_start:([0-9.]+)\s+black_end:([0-9.]+)\s+black_duration:([0-9.]+)")


def require_binary(name: str) -> str:
    path = shutil.which(name)
    if not path:
        raise RuntimeError(f"Required binary '{name}' not found on PATH.")
    return path


def probe_media(media_path: Path) -> dict:
    if not media_path.exists():
        raise FileNotFoundError(f"Media file not found: {media_path}")
    ffprobe = require_binary("ffprobe")
    cmd = [
        ffprobe,
        "-v",
        "quiet",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(media_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(proc.stdout)


def detect_black_frames(media_path: Path, min_duration: float = 0.5, pix_th: float = 0.10) -> list[dict]:
    """Run FFmpeg blackdetect and return detected black intervals."""
    ffmpeg = require_binary("ffmpeg")
    cmd = [
        ffmpeg,
        "-hide_banner",
        "-i",
        str(media_path),
        "-vf",
        f"blackdetect=d={min_duration}:pix_th={pix_th}",
        "-an",
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    hits: list[dict] = []
    for match in BLACK_START_RE.finditer(proc.stderr):
        hits.append(
            {
                "start": float(match.group(1)),
                "end": float(match.group(2)),
                "duration": float(match.group(3)),
            }
        )
    return hits


def parse_fps(raw: str) -> float:
    if "/" in raw:
        num, den = raw.split("/", 1)
        den_f = float(den)
        return float(num) / den_f if den_f else 0.0
    return float(raw) if raw else 0.0


def verify_export(
    media_path: Path,
    expected_width: int | None = None,
    expected_height: int | None = None,
    expected_fps: float | None = None,
    require_audio: bool = True,
    check_black_frames: bool = False,
) -> dict:
    info = probe_media(media_path)
    streams = info.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    issues: list[str] = []

    if not v_stream:
        issues.append("No video stream found.")
        return {"ok": False, "issues": issues}

    width = int(v_stream.get("width", 0))
    height = int(v_stream.get("height", 0))
    fps = round(parse_fps(v_stream.get("r_frame_rate", "0/1")), 2)
    duration = float(info.get("format", {}).get("duration", 0.0))

    if expected_width and width != expected_width:
        issues.append(f"Expected width {expected_width}, got {width}.")
    if expected_height and height != expected_height:
        issues.append(f"Expected height {expected_height}, got {height}.")
    if expected_fps and abs(fps - expected_fps) > 0.5:
        issues.append(f"Expected FPS ~{expected_fps}, got {fps}.")
    if require_audio and not a_stream:
        issues.append("Expected an audio stream, but none was found.")
    if duration <= 0:
        issues.append("Invalid duration <= 0.")

    black_intervals: list[dict] = []
    if check_black_frames:
        black_intervals = detect_black_frames(media_path)
        if black_intervals:
            issues.append(f"Detected {len(black_intervals)} black-frame interval(s).")

    return {
        "ok": len(issues) == 0,
        "path": str(media_path),
        "width": width,
        "height": height,
        "fps": fps,
        "duration": round(duration, 3),
        "video_codec": v_stream.get("codec_name"),
        "audio_codec": a_stream.get("codec_name") if a_stream else None,
        "black_intervals": black_intervals,
        "issues": issues,
    }


def render_video(
    input_path: Path,
    output_path: Path,
    width: int,
    height: int,
    fps: int,
    audio_path: Path | None = None,
    subtitles_path: Path | None = None,
    start: float | None = None,
    duration: float | None = None,
) -> Path:
    if not input_path.exists():
        raise FileNotFoundError(f"Input video not found: {input_path}")
    if input_path.resolve() == output_path.resolve():
        raise ValueError("Refusing to overwrite input source footage.")
    if audio_path is not None:
        if not audio_path.exists():
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        if audio_path.resolve() == output_path.resolve():
            raise ValueError("Refusing to overwrite input audio file.")
    if subtitles_path is not None and not subtitles_path.exists():
        raise FileNotFoundError(f"Subtitle file not found: {subtitles_path}")
    if width <= 0 or height <= 0 or fps <= 0:
        raise ValueError("width, height, and fps must be positive integers.")

    ffmpeg = require_binary("ffmpeg")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    cmd = [ffmpeg, "-y"]
    if start is not None:
        cmd += ["-ss", str(start)]
    cmd += ["-i", str(input_path)]
    if audio_path is not None:
        cmd += ["-i", str(audio_path)]
    if duration is not None:
        cmd += ["-t", str(duration)]

    filters = [
        f"scale={width}:{height}:force_original_aspect_ratio=decrease",
        f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=black",
        f"fps={fps}",
        "format=yuv420p",
    ]
    if subtitles_path is not None:
        escaped = str(subtitles_path.resolve()).replace("\\", "/").replace(":", "\\:")
        filters.append(f"subtitles='{escaped}'")

    cmd += ["-vf", ",".join(filters)]
    if audio_path is not None:
        cmd += ["-map", "0:v:0", "-map", "1:a:0", "-shortest"]
    cmd += [
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "20",
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "48000",
        "-movflags", "+faststart",
        str(output_path),
    ]

    subprocess.run(cmd, check=True, capture_output=True, text=True)
    return output_path


def cmd_probe(args: argparse.Namespace) -> int:
    print(json.dumps(probe_media(Path(args.media)), indent=2))
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    result = verify_export(
        Path(args.media),
        expected_width=args.width,
        expected_height=args.height,
        expected_fps=args.fps,
        require_audio=not args.no_audio,
        check_black_frames=args.check_black,
    )
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


def cmd_render(args: argparse.Namespace) -> int:
    out = render_video(
        input_path=Path(args.input),
        output_path=Path(args.output),
        width=args.width,
        height=args.height,
        fps=args.fps,
        audio_path=Path(args.audio) if args.audio else None,
        subtitles_path=Path(args.subtitles) if args.subtitles else None,
        start=args.start,
        duration=args.duration,
    )
    print(f"Rendered: {out}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="RCI FFmpeg post-production helper.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_probe = sub.add_parser("probe")
    p_probe.add_argument("media")
    p_probe.set_defaults(func=cmd_probe)

    p_verify = sub.add_parser("verify")
    p_verify.add_argument("media")
    p_verify.add_argument("--width", type=int)
    p_verify.add_argument("--height", type=int)
    p_verify.add_argument("--fps", type=float)
    p_verify.add_argument("--no-audio", action="store_true")
    p_verify.add_argument("--check-black", action="store_true", help="Run FFmpeg blackdetect scan.")
    p_verify.set_defaults(func=cmd_verify)

    p_render = sub.add_parser("render")
    p_render.add_argument("--input", required=True)
    p_render.add_argument("--output", required=True)
    p_render.add_argument("--width", type=int, required=True)
    p_render.add_argument("--height", type=int, required=True)
    p_render.add_argument("--fps", type=int, default=60)
    p_render.add_argument("--audio")
    p_render.add_argument("--subtitles")
    p_render.add_argument("--start", type=float)
    p_render.add_argument("--duration", type=float)
    p_render.set_defaults(func=cmd_render)

    args = parser.parse_args()
    try:
        return args.func(args)
    except (FileNotFoundError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
