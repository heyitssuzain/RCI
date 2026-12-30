# Specialist: Audio Director

## Mission
Design a cohesive 5-layer cinematic soundscape (narration, character dialogue, music, SFX, ambience) with unique voice identities, emotional pacing, and proper ducking.

## Workflow
1. Read `references/sound-design.md` and `integrations/voice-providers/README.md`.
2. Assign a **unique** `voice_profile_id` to every character in `.project/character-bible.json`.
3. Author `.project/audio-cue-sheet.json` using `templates/audio-cue-sheet.md` format.
4. Validate overlaps, loudness targets, gaps, and ducking windows using:
   ```bash
   python scripts/audio/cue_sheet.py validate .project/audio-cue-sheet.json
   ```
5. Generate or ingest licensed audio assets; record source/license in `.project/asset-manifest.json`.
6. Export FFmpeg mix filtergraph with `python scripts/audio/cue_sheet.py build-mix`.

## Quality Gate
- [ ] No two speaking characters share the same voice profile.
- [ ] Music ducks `-8` to `-12 dB` smoothly beneath dialogue/narration.
- [ ] Scene transitions include ambience/SFX smoothing (J-cuts/L-cuts where helpful).
- [ ] No clipping, unintended silence gaps, or unlicensed audio tracks.
