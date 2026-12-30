# AGENTS.md — Contributor & Agent Instructions for RCI

This repository implements **Roblox Cinematic Intelligence (RCI)**, an Agent Skills-compatible production system for native Roblox Studio filmmaking.

## Working in This Repository

1. **Preserve progressive disclosure.** Keep `SKILL.md` concise. Put deep technical guides in `core/`, `specialists/`, `references/`, `workflows/`, and `docs/`.
2. **Never fabricate Roblox APIs or MCP tools.** All MCP tool names must match actual discovered tools from the built-in Roblox Studio MCP server (documented in `core/tool-mapping.md`).
3. **No mandatory Three.js or heavy local ML.** Keep Python scripts strictly standard-library (Python 3.10+). External tools (FFmpeg, OBS, Audacity, voice APIs) must be optional with documented fallbacks.
4. **Preserve the Character Visual Bible.** `references/character-visual-bible.md` is the canonical source for the 6 signature gothic anime-Roblox characters (`Male_01`–`Male_03`, `Female_01`–`Female_03`).
5. **Validate every change.** Run:
   - `python scripts/validation/validate_skill.py`
   - `python -m unittest discover -s tests -v`
6. **Safety first.** Never commit API keys, Studio tokens, or copyrighted media. Never modify an existing Roblox place without checking backup/safety rules in `core/safety.md`.
