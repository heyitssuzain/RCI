# Workflow: Create & Sync Character Animation

1. **Read** `references/animation-principles.md`.
2. **Author acting beat sheet** (`templates/animation-sheet.md`) tied to dialogue timestamps (anticipation -> look/turn -> speak -> hold -> reaction).
3. **Source animation clips:**
   - Prefer `generate_animation` (R15+ text prompt or R6 upscale) in `Edit` DataModel.
   - Reuse existing clips from `ReplicatedStorage.RCI_Assets.Animations`.
4. **Bind to shared timeline:** Configure `RCISceneTimeline.lua` tracks with smooth `fadeTime` (`0.2–0.4s`) and appropriate `Enum.AnimationPriority`.
5. **Inspect motion:** Enter playtest (`start_stop_play`), capture keyframe `screen_capture` images or a short `video_capture`, inspect for foot sliding, clipping, or snaps, and tune timing.
6. **Checkpoint** verified animation IDs in `.project/asset-manifest.json`.
