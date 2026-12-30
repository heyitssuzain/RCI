#!/usr/bin/env python3
"""Generate SRT or safe-zone-aware ASS subtitles from an RCI audio-cue-sheet.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def fmt_srt_time(seconds: float) -> str:
    ms_total = int(round(max(seconds, 0.0) * 1000))
    hrs, rem = divmod(ms_total, 3600_000)
    mins, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{ms:03d}"


def fmt_ass_time(seconds: float) -> str:
    cs_total = int(round(max(seconds, 0.0) * 100))
    hrs, rem = divmod(cs_total, 3600_00)
    mins, rem = divmod(rem, 60_00)
    secs, cs = divmod(rem, 100)
    return f"{hrs:d}:{mins:02d}:{secs:02d}.{cs:02d}"


def escape_ass_text(text: str) -> str:
    """Neutralize ASS override-tag braces so literal dialogue renders safely."""
    return text.replace("{", "(").replace("}", ")").replace("\r\n", "\n").replace("\n", "\\N")


def extract_lines(sheet: dict) -> list[dict]:
    cues = sheet.get("cues", [])
    if not isinstance(cues, list):
        raise ValueError("Audio cue sheet 'cues' must be a list.")
    valid: list[dict] = []
    for cue in cues:
        if not isinstance(cue, dict):
            continue
        if cue.get("layer") not in ("dialogue", "narration"):
            continue
        text = cue.get("text")
        if not isinstance(text, str) or not text.strip():
            continue
        start, end = cue.get("start"), cue.get("end")
        if not _is_number(start) or not _is_number(end) or float(end) <= float(start):
            raise ValueError(f"Cue '{cue.get('id', '<unnamed>')}' has invalid subtitle timestamps.")
        valid.append(cue)
    return sorted(valid, key=lambda x: (float(x["start"]), str(x.get("id", ""))))


def render_srt(sheet: dict) -> str:
    blocks = []
    for idx, cue in enumerate(extract_lines(sheet), start=1):
        start = fmt_srt_time(float(cue["start"]))
        end = fmt_srt_time(float(cue["end"]))
        blocks.append(f"{idx}\n{start} --> {end}\n{cue['text'].strip()}\n")
    return "\n".join(blocks)


def render_ass(sheet: dict, fmt: str = "9x16") -> str:
    if fmt == "9x16":
        res_x, res_y, margin_v, font_size = 1080, 1920, 440, 62
    elif fmt == "16x9":
        res_x, res_y, margin_v, font_size = 1920, 1080, 88, 52
    else:
        raise ValueError(f"Unsupported subtitle format: {fmt}")

    header = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {res_x}\n"
        f"PlayResY: {res_y}\n"
        "WrapStyle: 0\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Default,Arial,{font_size},&H00FFFFFF,&H000000FF,&H00000000,&H80000000,"
        f"-1,0,0,0,100,100,0,0,1,4,2,2,90,90,{margin_v},1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    rows = []
    for cue in extract_lines(sheet):
        speaker = str(cue.get("character_id") or cue.get("layer", "")).replace(",", " ")
        text = escape_ass_text(cue["text"].strip())
        rows.append(
            f"Dialogue: 0,{fmt_ass_time(float(cue['start']))},{fmt_ass_time(float(cue['end']))},"
            f"Default,{speaker},0,0,0,,{text}"
        )
    return header + "\n".join(rows) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate SRT/ASS subtitles from audio-cue-sheet.json.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_gen = sub.add_parser("generate")
    p_gen.add_argument("cue_sheet")
    p_gen.add_argument("--format", choices=["9x16", "16x9"], default="9x16")
    p_gen.add_argument("--output", required=True)

    args = parser.parse_args()
    try:
        sheet = json.loads(Path(args.cue_sheet).read_text(encoding="utf-8"))
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        content = render_ass(sheet, args.format) if out_path.suffix.lower() == ".ass" else render_srt(sheet)
        out_path.write_text(content, encoding="utf-8")
        print(f"Wrote subtitles: {out_path}")
        return 0
    except (FileNotFoundError, ValueError, json.JSONDecodeError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
