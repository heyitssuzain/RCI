#!/usr/bin/env python3
"""Initialize, inspect, checkpoint, and resume RCI .project/production-state.json."""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_STAGES = [
    "brief",
    "story",
    "characters",
    "environments",
    "animation",
    "camera",
    "vfx",
    "audio",
    "capture",
    "post_production",
    "qa",
    "delivery",
]

PRODUCTION_SUBDIRS = [
    "raw",
    "audio",
    "voice",
    "vfx",
    "scenes",
    "intermediate",
    "subtitles",
    "exports",
    "reports",
]


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def write_json_atomic(path: Path, payload: dict) -> None:
    """Write JSON atomically so an interrupted run cannot corrupt project state."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)
            fh.write("\n")
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def init_project(
    project_dir: Path,
    title: str,
    formats: list[str],
    duration: float,
    fps: int,
) -> Path:
    if not title.strip():
        raise ValueError("Project title must be non-empty.")
    if duration <= 0:
        raise ValueError("Project duration must be greater than 0.")
    if fps <= 0 or fps > 240:
        raise ValueError("Project fps must be between 1 and 240.")
    if not formats:
        raise ValueError("At least one format (e.g. 9:16 or 16:9) is required.")

    meta_dir = project_dir / ".project"
    meta_dir.mkdir(parents=True, exist_ok=True)
    for sub in PRODUCTION_SUBDIRS:
        (project_dir / "Production" / sub).mkdir(parents=True, exist_ok=True)

    project_json = {
        "schema_version": "1.0.0",
        "title": title.strip(),
        "formats": formats,
        "target_duration_seconds": duration,
        "fps": fps,
        "audience": "US Gen-Z",
        "created_at": utc_now(),
    }
    state_json = {
        "schema_version": "1.0.0",
        "project_title": title.strip(),
        "updated_at": utc_now(),
        "mcp_snapshot": {"connected": False, "studio_id": None, "tools": []},
        "stages": {
            stage: {
                "status": "pending",
                "updated_at": None,
                "evidence": None,
                "notes": None,
            }
            for stage in DEFAULT_STAGES
        },
        "verified_assets": [],
    }

    stubs = {
        "project.json": project_json,
        "production-state.json": state_json,
        "character-bible.json": {"characters": []},
        "environment-bible.json": {"environments": []},
        "scene-manifest.json": {"scenes": []},
        "asset-manifest.json": {"assets": []},
        "shot-list.json": {"shots": []},
        "audio-cue-sheet.json": {"scene": title.strip(), "duration": duration, "cues": []},
        "continuity-ledger.json": {"entries": []},
        "qa-report.json": {"status": "pending", "checks": []},
    }

    for filename, payload in stubs.items():
        path = meta_dir / filename
        if not path.exists():
            write_json_atomic(path, payload)

    for md_name, header in [
        ("decisions.md", f"# Decisions Log — {title.strip()}\n\n"),
        ("progress.md", f"# Progress Log — {title.strip()}\n\n- `{utc_now()}`: Initialized RCI project.\n"),
    ]:
        md_path = meta_dir / md_name
        if not md_path.exists():
            md_path.write_text(header, encoding="utf-8")

    return meta_dir / "production-state.json"


def load_state(project_dir: Path) -> tuple[Path, dict]:
    state_path = project_dir / ".project" / "production-state.json"
    if not state_path.exists():
        raise FileNotFoundError(f"State file not found: {state_path}")
    data = json.loads(state_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("stages"), dict):
        raise ValueError(f"Malformed production-state.json at {state_path}")
    return state_path, data


def save_state(state_path: Path, state: dict) -> None:
    state["updated_at"] = utc_now()
    write_json_atomic(state_path, state)


def next_resume_stage(state: dict) -> str | None:
    stages = state.get("stages", {})
    for target_status in ("failed", "in_progress", "pending", "blocked"):
        for name in DEFAULT_STAGES:
            entry = stages.get(name, {})
            if entry.get("status") == target_status:
                return name
    return None


def cmd_init(args: argparse.Namespace) -> int:
    formats = [f.strip() for f in args.formats.split(",") if f.strip()]
    path = init_project(Path(args.project_dir), args.title, formats, args.duration, args.fps)
    print(f"Initialized RCI project state: {path}")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    _, state = load_state(Path(args.project_dir))
    print(f"Project: {state.get('project_title')}")
    print(f"Updated: {state.get('updated_at')}")
    for name in DEFAULT_STAGES:
        entry = state.get("stages", {}).get(name, {})
        status = entry.get("status", "unknown")
        ev = f" — {entry['evidence']}" if entry.get("evidence") else ""
        print(f"  {name:<16} [{status}]{ev}")
    nxt = next_resume_stage(state)
    print(f"Next resume stage: {nxt or 'ALL_COMPLETED'}")
    return 0


def cmd_mark(args: argparse.Namespace) -> int:
    project_dir = Path(args.project_dir)
    state_path, state = load_state(project_dir)
    if args.stage not in DEFAULT_STAGES:
        print(f"Unknown stage '{args.stage}'. Valid: {', '.join(DEFAULT_STAGES)}", file=sys.stderr)
        return 2
    state["stages"][args.stage] = {
        "status": args.status,
        "updated_at": utc_now(),
        "evidence": args.evidence,
        "notes": args.notes,
    }
    save_state(state_path, state)

    progress_path = project_dir / ".project" / "progress.md"
    if progress_path.exists():
        with progress_path.open("a", encoding="utf-8") as fh:
            fh.write(f"- `{utc_now()}`: Stage `{args.stage}` -> `{args.status}`")
            if args.evidence:
                fh.write(f" ({args.evidence})")
            fh.write("\n")

    print(f"Marked '{args.stage}' as '{args.status}'.")
    return 0


def cmd_resume(args: argparse.Namespace) -> int:
    _, state = load_state(Path(args.project_dir))
    completed = [n for n in DEFAULT_STAGES if state.get("stages", {}).get(n, {}).get("status") == "completed"]
    nxt = next_resume_stage(state)
    result = {
        "completed_stages": completed,
        "next_stage": nxt,
        "verified_assets_count": len(state.get("verified_assets", [])),
    }
    print(json.dumps(result, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Manage RCI project state and checkpoints.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize a new RCI .project/ scaffold.")
    p_init.add_argument("project_dir")
    p_init.add_argument("--title", required=True)
    p_init.add_argument("--formats", default="9:16,16:9")
    p_init.add_argument("--duration", type=float, default=60.0)
    p_init.add_argument("--fps", type=int, default=60)
    p_init.set_defaults(func=cmd_init)

    p_status = sub.add_parser("status", help="Show stage statuses and next resume point.")
    p_status.add_argument("project_dir")
    p_status.set_defaults(func=cmd_status)

    p_mark = sub.add_parser("mark-stage", help="Update a stage status with evidence.")
    p_mark.add_argument("project_dir")
    p_mark.add_argument("stage")
    p_mark.add_argument("--status", choices=["pending", "in_progress", "completed", "blocked", "failed"], required=True)
    p_mark.add_argument("--evidence", default=None)
    p_mark.add_argument("--notes", default=None)
    p_mark.set_defaults(func=cmd_mark)

    p_resume = sub.add_parser("resume-info", help="Print JSON resume summary.")
    p_resume.add_argument("project_dir")
    p_resume.set_defaults(func=cmd_resume)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except (FileNotFoundError, ValueError, json.JSONDecodeError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
