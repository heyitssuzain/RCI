# Orchestration & Specialist Role Switching

RCI does **not** require multiple separate AI models. A single coding agent switches cleanly between 8 logical specialist roles, loading only the reference docs relevant to the current stage.

## Stage-to-Role Matrix

| Stage | Logical Role | Required Inputs | Primary Outputs | Verification Gate |
|---|---|---|---|---|
| 1. Brief | Producer / Orchestrator | User prompt | `.project/project.json` | Confirm format(s), duration, tone, cast |
| 2. Story | Story Director | Brief, cast profiles | Story bible, script, scene breakdown | Hook <= 3s, natural Gen-Z US dialogue, clear arc |
| 3. Characters | Character Director | Visual bible, cast IDs | `.project/character-bible.json`, Studio rigs | Identity, hair, outfit, accessories, rig check |
| 4. Environments | Environment Artist | Scene breakdown | `.project/environment-bible.json`, Studio sets | Scale, props, lighting mood, screenshots |
| 5. Animation | Animation Director | Script, characters, sets | Animation plan, Studio clips / timeline | Smooth transitions, dialogue-to-acting sync |
| 6. Camera | Cinematography Director | Shot list, formats (9:16, 16:9) | `.project/shot-list.json`, `RCICameraDirector` | Framing checked in **both** aspect ratios |
| 7. VFX | VFX Director | Scene beats, lighting | `RCIVFXLibrary` emitters/beams/trails | Synced to beats, particle budget respected |
| 8. Audio | Audio Director | Dialogue, scene beats | `.project/audio-cue-sheet.json`, mixes | Distinct voices, ducking, no clipping |
| 9. Capture | Camera Operator | Running playtest / OBS | `Production/raw/*.mp4` | Resolution, FPS, no frozen/black frames |
| 10. Post-Prod | Editor Director | Raw clips, audio, subtitles | `Production/exports/*.mp4` | `ffprobe` metadata + playback check |
| 11. QA | QA Engineer | All outputs | `.project/qa-report.json` | Pass all critical gates or loop to fix |

## Self-Correction Loop

Every stage follows:

```text
PLAN -> BUILD -> EXECUTE -> INSPECT -> COMPARE -> IDENTIFY ISSUES -> FIX -> RETEST -> VERIFY -> CHECKPOINT
```

### Retry & Escalation Limits
- **Recoverable Luau / MCP errors:** Fix root cause, retry up to **3** times.
- **Asset generation timeout:** Check `wait_job_finished` with backoff before regenerating.
- **Destructive operation or ambiguous overwrite:** Stop immediately and ask the user.
- **External capability missing (e.g. TTS key, OBS):** Record status as `BLOCKED_EXTERNAL`, document fallback, and continue independent stages.

## Checkpointing Rule

Never proceed past a major stage without updating `.project/production-state.json` via:

```bash
python scripts/utilities/project_state.py mark-stage <project-dir> <stage-name> --status completed --evidence "<evidence>"
```
