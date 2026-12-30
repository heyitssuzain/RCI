# Workflow: New Cinematic Project

1. **Interpret the creative brief** (ask only if an essential decision—like format or story premise—cannot reasonably be inferred):
   - Story concept & emotional tone
   - Formats (`9:16`, `16:9`, or both)
   - Target duration & FPS (`60` default)
   - Cast IDs (defaulting to `references/character-visual-bible.md` when requested)
   - Locations & audio direction
2. **Initialize project state:**
   ```bash
   python scripts/utilities/project_state.py init <project-dir> --title "<Title>" --formats 9:16,16:9 --duration 60
   ```
3. **Discover Roblox MCP:** Follow `core/mcp-discovery.md`. Record `mcp_snapshot` or mark Studio stages `blocked` if running offline.
4. **Pre-production:** Act as Story Director (`specialists/story-director.md`) -> create Story Bible, dialogue script, `.project/scene-manifest.json`, `.project/shot-list.json`, `.project/audio-cue-sheet.json`.
5. **Asset production:** Build/reuse cast (`workflows/create-character.md`) and sets (`workflows/create-environment.md`).
6. **Scene production:** Follow `workflows/cinematic-scene.md` for each scene.
7. **Capture:** Follow `workflows/record-video.md`.
8. **Post-production:** Follow `workflows/post-production.md` for each requested format (`produce-shorts.md` / `produce-landscape.md`).
9. **QA & Delivery:** Run `workflows/quality-assurance.md`, fix failures, verify exports, and deliver production report.
