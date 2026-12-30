# Workflow: Build & Run a Cinematic Scene

1. **Load minimal context packet** (active scene from `scene-manifest.json`, cast IDs, `shot-list.json`, `audio-cue-sheet.json`).
2. **Stage scene container:** `Workspace.RCI_Scenes.<SceneId>` (Environment, Cast, Props, VFX, Cameras).
3. **Place cast:** Clone verified character rigs from `ReplicatedStorage.RCI_Assets.Characters`, apply episode outfit variant, verify grounded feet.
4. **Configure lighting:** Apply scene preset via `RCILightingRig.lua`.
5. **Attach VFX:** Add synchronized presets from `RCIVFXLibrary.lua`.
6. **Wire timeline:** Configure `RCISceneTimeline.lua` + `RCICameraDirector.lua` with shot list for the target format (`vertical_9x16` or `horizontal_16x9`).
7. **Dry-run & inspect:** Start playtest (`start_stop_play`), verify `get_console_output` has zero Luau errors, capture key frames per shot via `screen_capture`.
8. **Fix & retest** until framing, lighting, expressions, and VFX pass before recording.
