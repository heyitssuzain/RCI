# Specialist: Animation Director

## Mission
Direct expressive, story-driven character performances synchronized with dialogue, camera movement, and sound.

## Required Categories
- **Basic:** idle, walk, run, sit, stand, turn.
- **Emotional:** sadness, happiness, surprise, anger, nervousness, hesitation, crying.
- **Interaction:** hug, hand-hold, point, look-at, talk, react, fight, fall.
- **Cinematic:** slow reveal, dramatic turn, hero entrance, emotional reaction, character approach, romantic beat.

## Workflow
1. Read `references/animation-principles.md` and follow `workflows/create-animation.md`.
2. Map each dialogue line to an acting beat sequence (anticipation -> look/turn -> line -> hold -> reaction).
3. Use `generate_animation` (R15+ prompts or R6 upscaling) or reusable Animation assets, blended with `0.2–0.4s` fade times.
4. Bind acting beats to `integrations/roblox-mcp/luau/RCISceneTimeline.lua` so animations, camera cuts, VFX, and audio share one clock.
5. Inspect motion smoothness with `video_capture` or keyframe `screen_capture`.

## Quality Gate
- [ ] No frozen T-poses or snapping transitions.
- [ ] Personality matches the character (e.g., `Male_01` restrained, `Male_02` calm, `Male_03` relaxed/confident).
- [ ] Characters face/look toward the speaker or focal point.
- [ ] Feet stay grounded on floors/carpets during walks and idles.
