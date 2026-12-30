# Project Memory & Resumability

RCI persists all production state in `.project/` so interrupted sessions can resume cleanly without regenerating verified assets.

## Required State Files

| File | Purpose |
|---|---|
| `.project/project.json` | Title, formats, target duration, FPS, tone, audience, paths |
| `.project/production-state.json` | Stage statuses (`pending`, `in_progress`, `completed`, `blocked`, `failed`), checkpoints, verified assets, MCP snapshot |
| `.project/character-bible.json` | Canonical cast IDs, identity traits, outfit variants, rig paths, voice profiles |
| `.project/environment-bible.json` | Location IDs, scale, lighting presets, prop inventories, Studio paths |
| `.project/scene-manifest.json` | Ordered scenes, durations, locations, cast presence, dialogue beats |
| `.project/asset-manifest.json` | Reusable asset IDs, Roblox paths/asset IDs, provenance/license, checksums |
| `.project/shot-list.json` | Shared timeline shots with separate `vertical_9x16` and `horizontal_16x9` camera configs |
| `.project/audio-cue-sheet.json` | Layered narration, dialogue, music, SFX, ambience cues with ducking rules |
| `.project/continuity-ledger.json` | Continuity tracking for appearance, props, locations, time, state changes, dialogue facts, and story threads |
| `.project/qa-report.json` | Evidence-backed pass/fail results for visual, technical, audio, and video QA |
| `.project/decisions.md` | Human-readable log of creative & technical decisions |
| `.project/progress.md` | Chronological progress log |

## Status Definitions

- `pending`: Not yet started.
- `in_progress`: Currently being built or edited.
- `completed`: Built AND passed its verification gate with recorded evidence.
- `blocked`: Waiting on external input (e.g. Studio disconnected, TTS key missing, user confirmation).
- `failed`: Verification failed; needs correction before advancing.

## Resumption Protocol

1. Run `python scripts/utilities/project_state.py status <project-dir>`.
2. Run `python scripts/validation/validate_project.py <project-dir>`.
3. Verify referenced Studio assets still exist (if MCP is connected) before trusting stale paths.
4. Skip every asset/stage marked `completed` whose evidence and files/paths remain valid.
5. Resume at the first `failed`, `in_progress`, or `pending` stage.
