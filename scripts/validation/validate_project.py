#!/usr/bin/env python3
"""Validate RCI .project/ JSON manifests for schema types, ranges, and cross-file references."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED_FILES = [
    "project.json",
    "production-state.json",
    "character-bible.json",
    "environment-bible.json",
    "scene-manifest.json",
    "asset-manifest.json",
    "shot-list.json",
    "audio-cue-sheet.json",
    "continuity-ledger.json",
]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _is_positive_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0


def validate_project(project_dir: Path) -> list[str]:
    errors: list[str] = []
    meta = project_dir / ".project"
    if not meta.is_dir():
        return [f"Missing .project/ directory inside {project_dir}"]

    data: dict[str, dict] = {}
    for fname in REQUIRED_FILES:
        fpath = meta / fname
        if not fpath.exists():
            errors.append(f"Missing manifest: .project/{fname}")
            continue
        try:
            loaded = load_json(fpath)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid JSON in .project/{fname}: {exc}")
            continue
        if not isinstance(loaded, dict):
            errors.append(f".project/{fname} root must be a JSON object.")
            continue
        data[fname] = loaded

    if errors:
        return errors

    # project.json checks
    proj = data["project.json"]
    if not isinstance(proj.get("title"), str) or not proj["title"].strip():
        errors.append("project.json must include a non-empty string 'title'.")
    if not _is_positive_number(proj.get("target_duration_seconds")):
        errors.append("project.json 'target_duration_seconds' must be a positive number.")
    fps = proj.get("fps")
    if not isinstance(fps, int) or isinstance(fps, bool) or fps <= 0 or fps > 240:
        errors.append(f"project.json 'fps' must be an integer between 1 and 240 (got {fps!r}).")
    formats = proj.get("formats")
    if not isinstance(formats, list) or not formats or not all(isinstance(f, str) for f in formats):
        errors.append("project.json 'formats' must be a non-empty list of strings.")

    # Character ID & voice uniqueness checks
    char_ids: set[str] = set()
    voice_ids: dict[str, str] = {}
    chars = data["character-bible.json"].get("characters")
    if not isinstance(chars, list):
        errors.append("character-bible.json 'characters' must be a list.")
        chars = []
    for ch in chars:
        if not isinstance(ch, dict):
            errors.append("character-bible.json contains a non-object character entry.")
            continue
        cid = ch.get("character_id")
        if not isinstance(cid, str) or not cid.strip():
            errors.append("Character entry missing non-empty string character_id.")
            continue
        if cid in char_ids:
            errors.append(f"Duplicate character_id: '{cid}'")
        char_ids.add(cid)

        vid = ch.get("voice_profile_id")
        if vid is not None:
            if not isinstance(vid, str) or not vid.strip():
                errors.append(f"Character '{cid}' has invalid voice_profile_id.")
            elif vid in voice_ids:
                errors.append(f"Duplicate voice_profile_id '{vid}' shared by '{voice_ids[vid]}' and '{cid}'.")
            else:
                voice_ids[vid] = cid

    # Environment IDs
    env_ids: set[str] = set()
    envs = data["environment-bible.json"].get("environments")
    if not isinstance(envs, list):
        errors.append("environment-bible.json 'environments' must be a list.")
        envs = []
    for env in envs:
        if not isinstance(env, dict):
            errors.append("environment-bible.json contains a non-object entry.")
            continue
        eid = env.get("environment_id") or env.get("location_id")
        if not isinstance(eid, str) or not eid.strip():
            errors.append("Environment entry missing environment_id/location_id.")
            continue
        if eid in env_ids:
            errors.append(f"Duplicate environment_id: '{eid}'")
        env_ids.add(eid)

    # Scene manifest references
    scene_ids: set[str] = set()
    scenes = data["scene-manifest.json"].get("scenes")
    if not isinstance(scenes, list):
        errors.append("scene-manifest.json 'scenes' must be a list.")
        scenes = []
    for sc in scenes:
        if not isinstance(sc, dict):
            errors.append("scene-manifest.json contains a non-object entry.")
            continue
        sid = sc.get("scene_id")
        if not isinstance(sid, str) or not sid.strip():
            errors.append("Scene entry missing scene_id.")
            continue
        if sid in scene_ids:
            errors.append(f"Duplicate scene_id: '{sid}'")
        scene_ids.add(sid)

        loc = sc.get("location_id")
        if env_ids and loc and loc not in env_ids:
            errors.append(f"Scene '{sid}' references unknown location_id '{loc}'.")
        for cid in sc.get("cast", []):
            if char_ids and cid not in char_ids:
                errors.append(f"Scene '{sid}' references unknown character_id '{cid}'.")
        if "duration" in sc and not _is_positive_number(sc.get("duration")):
            errors.append(f"Scene '{sid}' has invalid duration: {sc.get('duration')!r}")

    # Shot list references
    shots = data["shot-list.json"].get("shots")
    if not isinstance(shots, list):
        errors.append("shot-list.json 'shots' must be a list.")
        shots = []
    shot_ids: set[str] = set()
    for sh in shots:
        if not isinstance(sh, dict):
            errors.append("shot-list.json contains a non-object entry.")
            continue
        sh_id = sh.get("shot_id")
        if not isinstance(sh_id, str) or not sh_id.strip():
            errors.append("Shot entry missing shot_id.")
            continue
        if sh_id in shot_ids:
            errors.append(f"Duplicate shot_id: '{sh_id}'")
        shot_ids.add(sh_id)

        sid = sh.get("scene_id")
        if scene_ids and sid not in scene_ids:
            errors.append(f"Shot '{sh_id}' references unknown scene_id '{sid}'.")
        if not _is_positive_number(sh.get("duration")):
            errors.append(f"Shot '{sh_id}' has invalid duration: {sh.get('duration')!r}")

    # Continuity ledger checks
    ledger = data["continuity-ledger.json"]
    entries = ledger.get("entries")
    if not isinstance(entries, list):
        errors.append("continuity-ledger.json 'entries' must be a list.")
    else:
        for entry in entries:
            if not isinstance(entry, dict):
                errors.append("continuity-ledger.json contains a non-object entry.")
                continue
            eid = entry.get("id", "<unnamed>")
            cat = entry.get("category")
            valid_cats = {
                "appearance",
                "prop",
                "location",
                "time",
                "state_change",
                "dialogue_fact",
                "story_thread",
            }
            if cat not in valid_cats:
                errors.append(f"Continuity entry '{eid}' has invalid category '{cat}'.")
            sid = entry.get("introduced_in_scene")
            if scene_ids and sid and sid not in scene_ids:
                errors.append(f"Continuity entry '{eid}' references unknown scene '{sid}'.")
            resolved_sid = entry.get("resolved_in_scene")
            if scene_ids and resolved_sid and resolved_sid not in scene_ids:
                errors.append(f"Continuity entry '{eid}' references unknown resolved_in_scene '{resolved_sid}'.")
            for cid in entry.get("characters", []):
                if char_ids and cid not in char_ids:
                    errors.append(f"Continuity entry '{eid}' references unknown character '{cid}'.")

    # Audio cue sheet checks
    cue_sheet_mod_path = Path(__file__).resolve().parents[1] / "audio"
    if str(cue_sheet_mod_path) not in sys.path:
        sys.path.insert(0, str(cue_sheet_mod_path))
    import cue_sheet as cs  # noqa: E402

    for err in cs.validate_cue_sheet(data["audio-cue-sheet.json"]):
        errors.append(f"audio-cue-sheet.json: {err}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an RCI .project/ directory.")
    parser.add_argument("project_dir")
    args = parser.parse_args()
    errors = validate_project(Path(args.project_dir))
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK: Project manifests are valid and internally consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
