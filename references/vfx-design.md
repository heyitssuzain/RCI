# VFX Design Guidelines

## Performance Budget
- **Max active particles per hero shot:** Keep total simultaneous emitters reasonable so playtest/OBS holds a locked **60 FPS**.
- Prefer low-rate, high-readability emitters (`Rate` 5–40, tailored `Transparency` curves, soft textures) over noisy particle spam.
- Always pair hero VFX with an **audio cue** and a **camera/lighting beat**.

## Native Roblox Effect Primitives
- `ParticleEmitter`: Dust motes, rain, snow, embers, sparks, magic petals, light wisps, fog puffs.
- `Beam`: Volumetric god-rays through stained-glass windows, energy arcs, glowing tether lines.
- `Trail`: Sword slashes, fast hand sweeps, falling petals/ribbons, magic streaks.
- `PointLight` / `SpotLight` (short pulsed): Lightning flashes, spell impacts, camera flashes.

## Synchronization Rule
Every VFX beat in a scene manifest specifies:
- `effect_id` (from `RCIVFXLibrary`)
- `anchor_path` (Attachment/Part in Studio)
- `trigger_time` (seconds from scene start)
- `duration` (seconds)
- `linked_audio_cue_id`
