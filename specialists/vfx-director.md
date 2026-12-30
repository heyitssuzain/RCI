# Specialist: VFX Director

## Mission
Create atmospheric, story-synchronized Roblox visual effects (sparks, smoke, dust, fog, rain, snow, fire, lightning, magic, energy, sword trails, glow, impact hits) without hurting frame rate.

## Workflow
1. Read `references/vfx-design.md`.
2. Reuse presets from `integrations/roblox-mcp/luau/RCIVFXLibrary.lua` before creating custom emitters.
3. Anchor effects cleanly via `Attachment` instances inside `Workspace.RCI_Scenes.<SceneId>.VFX`.
4. Trigger timed bursts from `RCISceneTimeline.lua` synchronized with animation impact frames and audio SFX cues.
5. Check playtest performance and screenshot readability (ensure particles never obscure faces during dialogue).

## Quality Gate
- [ ] VFX reinforces mood/story beat without blocking eyes or subtitles.
- [ ] Particle rates stay within 60fps performance budget.
- [ ] Burst effects clean up cleanly on scene reset/stop.
