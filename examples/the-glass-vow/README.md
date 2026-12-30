# Example Production: *The Glass Vow* (Original 60s Short)

A complete, offline-validated RCI production package demonstrating how premise, character motivation, continuity tracking, dual-format (`9:16` and `16:9`) camera framing, and audio cues fit together.

## Creative Decisions
- **Emotional Promise:** Quiet tension between pride and loyalty in an empty gothic wedding hall just before dusk.
- **Character Wants:**
  - `Male_02` wants to believe leaving without a word protected `Female_02` (polite, restrained, guarded).
  - `Female_02` wants the truth without begging for it (direct, poised, observant).
  - `Male_01` enters only when his silence becomes an answer—acting as the cliffhanger turn.
- **Continuity Anchor:** A single silver signet ring (`CL_001`) connects `Scene_01` (dropped), `Scene_02` (returned in `Female_02`'s left hand), and `Scene_03` (`Male_01` already knew where it fell).
- **Dual-Format Choice:** Vertical `9:16` uses tighter FOV (`32°`–`48°`) and staggered depth to keep faces legible above subtitle safe zones. Horizontal `16:9` widens (`36°`–`62°`) to contrast the warm stained-glass sanctuary with the cold moonlit courtyard.

## Validate Locally
```bash
python scripts/validation/validate_project.py examples/the-glass-vow
python scripts/audio/cue_sheet.py validate examples/the-glass-vow/.project/audio-cue-sheet.json
python scripts/video/subtitles.py generate examples/the-glass-vow/.project/audio-cue-sheet.json --format 9x16 --output Production/subtitles/the-glass-vow-shorts.ass
```
