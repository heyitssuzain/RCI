# Project Context Manager

RCI minimizes token waste and prevents cross-scene drift by maintaining a compact active context slice at every stage.

## Context Loading Rules

1. **Always load first:** `.project/project.json` and `.project/production-state.json`.
2. **Load only stage-relevant manifests:**
   - Story stage: `character-bible.json` (summary IDs/personalities only).
   - Character stage: `references/character-visual-bible.md` + `character-bible.json`.
   - Scene stage: active scene entry from `scene-manifest.json` + `environment-bible.json` + cast IDs in that scene.
   - Camera stage: active scene's entries in `shot-list.json` + format profile (`9:16` or `16:9`).
   - Audio stage: active scene's dialogue + `audio-cue-sheet.json`.
3. **Never dump full Studio trees:** Use targeted `search_game_tree` queries (e.g., inside `Workspace.RCI_Scenes.Scene_01` or `ReplicatedStorage.RCI_Assets`) instead of dumping the entire DataModel.
4. **Cache inspection snapshots:** Store verified Studio asset paths in `.project/asset-manifest.json` so subsequent scenes reuse them instead of regenerating or re-searching.

## Scene Context Packet

Before executing any scene in Studio, assemble this minimal packet in memory:

- `scene_id`, `location_id`, `time_of_day`, `lighting_preset`
- `cast`: list of `{ character_id, outfit_id, rig_path, voice_profile_id }`
- `shots`: list of `SHOT_ID`s for the requested format(s)
- `audio_cues`: dialogue, music, SFX, ambience windows
- `vfx_beats`: effect IDs and trigger timestamps
- `acceptance_checks`: exact visual/technical checks required to pass the scene
