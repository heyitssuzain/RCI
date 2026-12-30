#!/usr/bin/env python3
"""Validate Agent Skills compliance, SKILL.md frontmatter, and markdown links across the repo."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")
WINDOWS_USER_PATH_RE = re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+|/Users/[^/\s]+|/home/[^/\s]+")
IGNORE_DIRS = {".git", "__pycache__", ".pytest_cache", "node_modules", ".venv"}


def parse_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.startswith((" ", "\t", "#")):
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def iter_repo_files(repo_root: Path):
    for path in sorted(repo_root.rglob("*")):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if path.is_file():
            yield path


def strip_fenced_code_blocks(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def validate_repo(repo_root: Path) -> list[str]:
    errors: list[str] = []
    skill_path = repo_root / "SKILL.md"
    if not skill_path.exists():
        return [f"Missing SKILL.md at {skill_path}"]

    skill_text = skill_path.read_text(encoding="utf-8")
    fm = parse_frontmatter(skill_text)
    if not fm:
        errors.append("SKILL.md is missing valid YAML frontmatter.")
    else:
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name or len(name) > 64 or not NAME_RE.match(name):
            errors.append(f"Invalid SKILL.md frontmatter name: '{name}'")
        if not desc or len(desc) > 1024:
            errors.append(f"Invalid SKILL.md frontmatter description length: {len(desc)}")

    required_dirs = ("core", "specialists", "references", "workflows", "templates", "docs", "scripts", "tests")
    for folder in required_dirs:
        if not (repo_root / folder).is_dir():
            errors.append(f"Missing required directory: {folder}/")

    for fpath in iter_repo_files(repo_root):
        rel = fpath.relative_to(repo_root)
        if fpath.stat().st_size == 0 and fpath.name != "__init__.py":
            errors.append(f"Empty file detected: {rel}")

        if fpath.suffix.lower() == ".md":
            content = fpath.read_text(encoding="utf-8")
            prose = strip_fenced_code_blocks(content)

            for target in LINK_RE.findall(prose):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = (fpath.parent / target).resolve()
                if not resolved.exists():
                    errors.append(f"Broken relative link in {rel}: '{target}'")

            # Prevent accidental leaked local home paths in tracked docs
            if fpath.name not in ("installation.md", "mcp-setup.md", "README.md"):
                match = WINDOWS_USER_PATH_RE.search(content)
                if match:
                    errors.append(f"Hardcoded local user path in {rel}: '{match.group(0)}'")

    # Check canonical character visual bible coverage
    bible_path = repo_root / "references" / "character-visual-bible.md"
    if bible_path.exists():
        bible_text = bible_path.read_text(encoding="utf-8")
        for cid in ("Male_01", "Male_02", "Male_03", "Female_01", "Female_02", "Female_03"):
            if cid not in bible_text:
                errors.append(f"Character Visual Bible missing '{cid}'.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the RCI skill repository.")
    parser.add_argument(
        "repo_root",
        nargs="?",
        default=str(Path(__file__).resolve().parents[2]),
        help="Path to roblox-cinematic-intelligence root.",
    )
    args = parser.parse_args()
    errors = validate_repo(Path(args.repo_root))
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK: RCI skill repository passed all structural, frontmatter, and link checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
