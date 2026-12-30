# Contributing to Roblox Cinematic Intelligence (RCI)

Thank you for contributing to RCI.

## Principles
- **Roblox-native first:** Do not add Three.js or browser 3D rendering as a required dependency.
- **Evidence-based docs:** Every MCP tool name and schema claim must match the actual built-in Roblox Studio MCP server.
- **Zero bloat:** Keep Python scripts strictly standard-library unless an optional adapter explicitly isolates external dependencies.
- **Modular skills:** Place new specialist guidance in its own markdown file and link it from `SKILL.md`.

## Before Opening a Pull Request
1. Run the skill and link validator:
   ```bash
   python scripts/validation/validate_skill.py
   ```
2. Run the full test suite:
   ```bash
   python -m unittest discover -s tests -v
   ```
3. Document any feature requiring a live Roblox Studio instance or external API key in `docs/limitations.md`.
4. Never commit API keys, copyrighted audio/music, or user place files (`.rbxl` / `.rbxlx`) containing private assets.
