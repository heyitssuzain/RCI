# Installation Guide

## Requirements
- **Required for live Studio control:** Roblox Studio (latest) with built-in MCP server enabled.
- **Optional (Recommended):**
  - Python 3.10+ (standard library only; zero `pip install` needed).
  - FFmpeg 6+ on `PATH` for automated video assembly and `ffprobe` verification.
  - OBS Studio for high-bitrate 60fps master recordings.
  - Audacity for optional manual voice/ambience polish.

## Install in OpenCode
Copy or clone into `.opencode/skills/roblox-cinematic-intelligence` (project) or `~/.config/opencode/skills/roblox-cinematic-intelligence` (global). See `integrations/opencode/README.md`.

## Install in Other Agent Skills-Compatible Clients
Place the `roblox-cinematic-intelligence/` folder inside your host agent's skills discovery directory (e.g., `.agents/skills/` or `~/.agents/skills/`).

## Verify Installation
```bash
python scripts/validation/validate_skill.py
python -m unittest discover -s tests -v
```
