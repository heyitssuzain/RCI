# Sound Design & Mixing Standards

## Five Audio Layers
1. **Narration** (first-person storyteller, intimate, clear mid-range)
2. **Character Dialogue** (unique voice profile per character, natural American English)
3. **Background Music** (romantic piano, orchestral swell, dark ambient, suspense pulse)
4. **Sound Effects (SFX)** (footsteps, cloth rustle, doors, rain, wind, chimes, impacts)
5. **Environmental Ambience** (cathedral reverb bed, night crickets, city hum)

## Target Levels (Post-Mix LUFS / dBFS Guidelines)
- **Dialogue / Narration:** Primary focus, integrated loudness around `-14` to `-16 LUFS` for web/Shorts; peaks `<= -1.0 dBTP`.
- **Music (no dialogue):** `-18` to `-22 dBFS`.
- **Music (under dialogue — ducked):** `-28` to `-32 dBFS` (`-8` to `-12 dB` duck with fast attack `80–150ms`, smooth release `350–600ms`).
- **Ambience:** `-32` to `-38 dBFS` continuous bed with smooth crossfades at scene cuts.
- **SFX:** Event-driven peaks `-14` to `-22 dBFS`, never masking speech consonants.

## Timing & Polish
- Leave natural `0.25–0.7s` breaths between lines during emotional beats.
- Use **J-cuts** (next scene's ambience/footsteps enter `0.4–0.8s` early) and **L-cuts** (emotional music tail carries `0.5–1.0s` into next shot).
- Check for clipping, unintentional silence (`> 1.5s` dead air unless dramatic), and voice consistency across scenes.
- **Licensing:** Only use original, licensed, or CC0/CC-BY audio with clear provenance logged in `.project/asset-manifest.json`.
