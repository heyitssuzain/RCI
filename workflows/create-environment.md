# Workflow: Create Modular Environment

1. **Check reuse:** Inspect `.project/environment-bible.json` and `ReplicatedStorage.RCI_Assets.Environments`.
2. **Plan spatial layout:** Define bounding box, floor elevation, focal axis (e.g., red carpet leading to altar/stained glass), foreground/midground/background layers, and camera sightlines for both `9:16` and `16:9`.
3. **Construct geometry:**
   - Use `generate_scene` for rapid layout seeding where helpful.
   - Use `generate_procedural_model` for clean architectural modules (arches, pillars, pews, walls, windows).
   - Use `generate_mesh` (with `segmentation: "explicit"` for moving props like doors/gates) for hero props (florals, chandeliers, altars).
   - Organize cleanly under `Workspace.RCI_Scenes.<SceneId>.Environment`.
4. **Apply lighting & atmosphere:** Load `integrations/roblox-mcp/luau/RCILightingRig.lua` and select a preset from `references/lighting-design.md`.
5. **Inspect & verify:** Capture wide establishing, reverse angle, and avatar-scale shots using `screen_capture`. Check scale, floating props, shadows, and hair-vs-background separation.
6. **Record in `.project/environment-bible.json` and checkpoint state.**
