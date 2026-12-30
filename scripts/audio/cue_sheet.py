#!/usr/bin/env python3
"""Validate RCI audio cue sheets and build FFmpeg ducking/mixing commands."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

VALID_LAYERS = {"narration", "dialogue", "music", "sfx", "ambience"}


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def validate_cue_sheet(sheet: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(sheet, dict):
        return ["Audio cue sheet root must be a JSON object."]

    cues = sheet.get("cues", [])
    if not isinstance(cues, list):
        return ["'cues' must be a list."]

    seen_ids: set[str] = set()
    voice_by_char: dict[str, str] = {}
    char_by_voice: dict[str, str] = {}
    dialogue_intervals: list[tuple[float, float, str]] = []
    duration = sheet.get("duration")

    if duration is not None and (not _is_number(duration) or float(duration) <= 0):
        errors.append(f"Invalid sheet duration: {duration!r}")

    for cue in cues:
        if not isinstance(cue, dict):
            errors.append("Cue entry must be an object.")
            continue
        cid = cue.get("id")
        if not isinstance(cid, str) or not cid.strip():
            errors.append("Cue entry is missing a non-empty string 'id'.")
            continue
        if cid in seen_ids:
            errors.append(f"Duplicate cue id: '{cid}'")
        seen_ids.add(cid)

        layer = cue.get("layer")
        if layer not in VALID_LAYERS:
            errors.append(f"Cue '{cid}' has invalid layer '{layer}'. Valid: {sorted(VALID_LAYERS)}")

        start = cue.get("start")
        end = cue.get("end")
        if not _is_number(start) or not _is_number(end) or float(start) < 0 or float(end) <= float(start):
            errors.append(f"Cue '{cid}' has invalid timing window: start={start!r}, end={end!r}")
            continue

        start_f, end_f = float(start), float(end)
        if _is_number(duration) and end_f > float(duration) + 0.05:
            errors.append(f"Cue '{cid}' ends at {end_f}s, exceeding scene duration {duration}s.")

        if layer == "dialogue":
            character = cue.get("character_id")
            voice = cue.get("voice_profile_id")
            if character and voice:
                if character in voice_by_char and voice_by_char[character] != voice:
                    errors.append(
                        f"Character '{character}' switched voice profile from '{voice_by_char[character]}' to '{voice}'."
                    )
                if voice in char_by_voice and char_by_voice[voice] != character:
                    errors.append(
                        f"Voice profile '{voice}' is shared by '{char_by_voice[voice]}' and '{character}'."
                    )
                voice_by_char[character] = voice
                char_by_voice[voice] = character
            dialogue_intervals.append((start_f, end_f, cid))

    dialogue_intervals.sort()
    for i in range(1, len(dialogue_intervals)):
        prev_s, prev_e, prev_id = dialogue_intervals[i - 1]
        cur_s, _, cur_id = dialogue_intervals[i]
        if cur_s < prev_e - 0.05:
            errors.append(
                f"Overlapping dialogue cues: '{prev_id}' ({prev_s}-{prev_e}s) and '{cur_id}' starts at {cur_s}s."
            )

    return errors


def build_ducking_filtergraph(sheet: dict, duck_db: float = -10.0) -> str:
    """Return an FFmpeg volume expression that ducks music under dialogue/narration cues."""
    speech_windows = sorted(
        (float(c["start"]), float(c["end"]))
        for c in sheet.get("cues", [])
        if isinstance(c, dict)
        and c.get("layer") in ("dialogue", "narration")
        and _is_number(c.get("start"))
        and _is_number(c.get("end"))
    )
    if not speech_windows:
        return "volume=1.0"
    linear = round(10 ** (duck_db / 20.0), 4)
    conditions = "+".join(f"between(t,{s:.2f},{e:.2f})" for s, e in speech_windows)
    return f"volume='if(gt({conditions},0),{linear},1.0)':eval=frame"


def build_mix_command(
    sheet: dict,
    base_dir: Path,
    output_path: Path,
    duck_db: float = -10.0,
) -> list[str]:
    """Build a deterministic FFmpeg command mixing cues that declare a 'file' path."""
    errors = validate_cue_sheet(sheet)
    if errors:
        raise ValueError("Cue sheet validation failed: " + "; ".join(errors))

    media_cues = [
        c for c in sorted(sheet.get("cues", []), key=lambda x: (float(x["start"]), x["id"]))
        if c.get("file")
    ]
    if not media_cues:
        raise ValueError("No cues specify a 'file' audio path to mix.")

    resolved_inputs: list[Path] = []
    for cue in media_cues:
        p = Path(cue["file"])
        if not p.is_absolute():
            p = (base_dir / p).resolve()
        if not p.exists():
            raise FileNotFoundError(f"Audio file for cue '{cue['id']}' not found: {p}")
        if p == output_path.resolve():
            raise ValueError(f"Refusing to overwrite input audio file: {p}")
        resolved_inputs.append(p)

    cmd = ["ffmpeg", "-y"]
    for p in resolved_inputs:
        cmd += ["-i", str(p)]

    duck_expr = build_ducking_filtergraph(sheet, duck_db=duck_db)
    filter_parts: list[str] = []
    mix_labels: list[str] = []

    for idx, cue in enumerate(media_cues):
        delay_ms = int(round(float(cue["start"]) * 1000))
        label = f"a{idx}"
        chain = f"[{idx}:a]adelay={delay_ms}|{delay_ms}"
        if cue.get("layer") == "music":
            chain += f",{duck_expr}"
        gain_db = cue.get("gain_db")
        if _is_number(gain_db) and float(gain_db) != 0.0:
            chain += f",volume={float(gain_db):.2f}dB"
        chain += f"[{label}]"
        filter_parts.append(chain)
        mix_labels.append(f"[{label}]")

    total = len(mix_labels)
    filter_parts.append(f"{''.join(mix_labels)}amix=inputs={total}:duration=longest:normalize=0,alimiter=limit=0.89[out]")

    cmd += [
        "-filter_complex",
        ";".join(filter_parts),
        "-map",
        "[out]",
        "-ar",
        "48000",
        "-ac",
        "2",
        str(output_path),
    ]
    return cmd


def _load_sheet(path_str: str) -> dict:
    return json.loads(Path(path_str).read_text(encoding="utf-8"))


def cmd_validate(args: argparse.Namespace) -> int:
    sheet = _load_sheet(args.cue_sheet)
    errors = validate_cue_sheet(sheet)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: Audio cue sheet validated ({len(sheet.get('cues', []))} cues).")
    return 0


def cmd_duck_expr(args: argparse.Namespace) -> int:
    sheet = _load_sheet(args.cue_sheet)
    print(build_ducking_filtergraph(sheet, duck_db=args.duck_db))
    return 0


def cmd_build_mix(args: argparse.Namespace) -> int:
    sheet_path = Path(args.cue_sheet).resolve()
    sheet = _load_sheet(str(sheet_path))
    output_path = Path(args.output)
    base_dir = Path(args.base_dir).resolve() if args.base_dir else sheet_path.parent
    cmd = build_mix_command(sheet, base_dir=base_dir, output_path=output_path, duck_db=args.duck_db)

    if args.dry_run:
        print(json.dumps({"command": cmd}, indent=2))
        return 0

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("Required binary 'ffmpeg' not found on PATH.")
    cmd[0] = ffmpeg
    output_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(cmd, check=True, capture_output=True, text=True)
    print(f"Wrote mixed audio: {output_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate RCI audio cue sheets and build FFmpeg mixes.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Validate timing, voices, and overlaps.")
    p_val.add_argument("cue_sheet")
    p_val.set_defaults(func=cmd_validate)

    p_duck = sub.add_parser("duck-expr", help="Print FFmpeg music-ducking volume expression.")
    p_duck.add_argument("cue_sheet")
    p_duck.add_argument("--duck-db", type=float, default=-10.0)
    p_duck.set_defaults(func=cmd_duck_expr)

    p_mix = sub.add_parser("build-mix", help="Mix cue 'file' entries with dialogue ducking via FFmpeg.")
    p_mix.add_argument("cue_sheet")
    p_mix.add_argument("--output", required=True)
    p_mix.add_argument("--base-dir", default=None)
    p_mix.add_argument("--duck-db", type=float, default=-10.0)
    p_mix.add_argument("--dry-run", action="store_true")
    p_mix.set_defaults(func=cmd_build_mix)

    args = parser.parse_args()
    try:
        return args.func(args)
    except (FileNotFoundError, ValueError, RuntimeError, json.JSONDecodeError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
