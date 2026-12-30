---
name: roblox-cinematic-intelligence
description: Roblox-native autonomous cinematic production engine powered by the built-in Roblox Studio MCP server. Plan stories, build persistent anime-gothic Roblox characters, construct cinematic environments, direct R15/R6 animations, choreograph dual-format (9:16 & 16:9) cameras, implement VFX, coordinate voiceovers/music/SFX, record footage, assemble videos with FFmpeg, run visual/technical/audio QA, and resume interrupted productions. Use when creating, directing, animating, recording, editing, or reviewing Roblox cinematic storytelling videos, Shorts, or landscape films in Roblox Studio.
license: MIT
compatibility: Primary target Windows 11 with Roblox Studio built-in MCP server. Optional FFmpeg 6+, OBS Studio, Audacity, Python 3.10+ (standard library only), and configurable TTS voice providers. No Three.js required.
metadata:
  codename: RCI
  version: "1.0.0"
  category: cinematic-production
  primary-platform: roblox-studio
  formats: "9:16 (1080x1920@60fps), 16:9 (1920x1080@60fps), 16:9-qhd (2560x1440@60fps)"
---

# ROBLOX CINEMATIC INTELLIGENCE (RCI)

**Codename:** `RCI — Cinematic Production Superpower`  
**Primary Runtime:** Native Roblox Studio + Built-in Roblox Studio MCP Server  
**Target Formats:** Vertical Shorts (`1080x1920` @ 60fps) and Horizontal Landscape (`1920x1080` or `2560x1440` @ 60fps)

RCI turns a compatible AI coding agent into a coordinated virtual film-production team operating directly inside Roblox Studio. Use progressive disclosure: **only load the specific files needed for the active task.**

---

## Core Operating Rules

1. **Discover MCP tools first.** Never assume a tool exists or fabricate a Roblox API. Run the discovery protocol in [core/mcp-discovery.md](core/mcp-discovery.md) and map available capabilities with [core/tool-mapping.md](core/tool-mapping.md).
2. **Respect Roblox Studio as source of truth.** Verify actual instances, scripts, lighting, animations, and screenshots in Studio before claiming completion.
3. **Never destroy or overwrite existing places without permission.** Follow [core/safety.md](core/safety.md). Back up before major edits and never publish without explicit approval.
4. **Follow the Character Visual Bible.** For the signature monochrome gothic anime-Roblox cast, read [references/character-visual-bible.md](references/character-visual-bible.md). Never substitute default catalog avatars.
5. **Dual-format by design.** Never blindly crop 16:9 into 9:16. Compose separate camera framing for each aspect ratio on a shared scene timeline.
6. **Verify with evidence.** Every stage ends with a check from [workflows/quality-assurance.md](workflows/quality-assurance.md). If a check fails, fix and retest.
7. **State-first resumability.** Check `.project/production-state.json` before starting or resuming any production. Follow [core/project-memory.md](core/project-memory.md).

---

## Progressive Disclosure Routing Table

| Task / User Intent | Read Next |
|---|---|
| First time in a session / checking Studio MCP | [core/mcp-discovery.md](core/mcp-discovery.md), [core/tool-mapping.md](core/tool-mapping.md) |
| Understanding RCI architecture & pipeline | [core/architecture.md](core/architecture.md), [core/orchestration.md](core/orchestration.md) |
| Starting a brand-new cinematic video | [workflows/new-project.md](workflows/new-project.md) |
| Resuming an interrupted project | [workflows/resume-project.md](workflows/resume-project.md), [core/project-memory.md](core/project-memory.md) |
| Creating or revising story, hook, dialogue | [specialists/story-director.md](specialists/story-director.md), [references/storytelling.md](references/storytelling.md), [workflows/story-revision.md](workflows/story-revision.md) |
| Tracking continuity across scenes & episodes | [references/continuity-tracking.md](references/continuity-tracking.md), [core/project-memory.md](core/project-memory.md) |
| Creating/reusing gothic anime-Roblox characters | [specialists/character-director.md](specialists/character-director.md), [references/character-visual-bible.md](references/character-visual-bible.md), [workflows/create-character.md](workflows/create-character.md) |
| Building castles, cathedrals, wedding halls, cities | [specialists/environment-artist.md](specialists/environment-artist.md), [references/lighting-design.md](references/lighting-design.md), [workflows/create-environment.md](workflows/create-environment.md) |
| Animating acting, dialogue beats, interactions | [specialists/animation-director.md](specialists/animation-director.md), [references/animation-principles.md](references/animation-principles.md), [workflows/create-animation.md](workflows/create-animation.md) |
| Framing shots, camera moves, 9:16 vs 16:9 | [specialists/cinematography-director.md](specialists/cinematography-director.md), [references/camera-composition.md](references/camera-composition.md), [references/cinematic-language.md](references/cinematic-language.md) |
| Adding particles, beams, trails, atmosphere | [specialists/vfx-director.md](specialists/vfx-director.md), [references/vfx-design.md](references/vfx-design.md) |
| Voiceovers, music, SFX, audio cue sheets, ducking | [specialists/audio-director.md](specialists/audio-director.md), [references/sound-design.md](references/sound-design.md) |
| Recording from Studio / OBS | [workflows/record-video.md](workflows/record-video.md), [integrations/obs/README.md](integrations/obs/README.md) |
| Editing, subtitles, mixing, exporting with FFmpeg | [specialists/editor-director.md](specialists/editor-director.md), [workflows/post-production.md](workflows/post-production.md) |
| Producing vertical Shorts (9:16) | [workflows/produce-shorts.md](workflows/produce-shorts.md) |
| Producing horizontal landscape (16:9) | [workflows/produce-landscape.md](workflows/produce-landscape.md) |
| Running QA / fixing defects / final delivery | [workflows/quality-assurance.md](workflows/quality-assurance.md) |

---

## Standard Agent Operating Loop

1. **Discover** — Inspect `.project/` state, existing files, and available MCP tool schemas ([core/mcp-discovery.md](core/mcp-discovery.md)). Never assume a tool or parameter exists.
2. **Plan** — Outline scope, deliverables, continuity constraints, and risks. Ask confirmation before any destructive edit, overwrite, or external publish action.
3. **Execute** — Apply modular, non-destructive edits in small verified chunks. Preserve completed work and raw source footage.
4. **Validate** — Run the relevant automated checks (`validate_skill.py`, `validate_project.py`, `cue_sheet.py validate`, `ffmpeg_pipeline.py verify`) and live Studio inspections when connected.
5. **Handoff** — Report exact commands/results, clearly separating **verified**, **mocked/offline**, and **unverified (live Studio / external provider)** items.

## Quick End-to-End Pipeline

```text
1. BRIEF         -> Parse story, format(s), duration, cast, tone, locations
2. PRE-PROD      -> Story bible, character bible, scene manifest, shot list, audio cue sheet
3. ASSETS        -> Characters (persistent IDs), outfits, props, environments, lighting
4. SCENE BUILD   -> Place cast, props, lighting, camera rigs, animation timeline, VFX in Studio
5. CAPTURE       -> Studio video_capture (preview/motion check) or OBS (60fps master)
6. POST-PROD     -> FFmpeg trim, concat, transitions, ducked audio mix, subtitles, export
7. QA & RETRY    -> Visual, technical, audio, video metadata verification -> fix loop
8. DELIVERY      -> Final MP4(s), manifests, cue sheets, QA report, known limitations
```

---

## Utility Scripts (Standard Library Python + Luau)

- `scripts/validation/validate_project.py` — Validates `.project/` JSON manifests, schema rules, character ID consistency, and timeline sync.
- `scripts/validation/validate_skill.py` — Validates `SKILL.md` frontmatter, internal links, and repository integrity.
- `scripts/utilities/project_state.py` — Initializes, inspects, checkpoints, and resumes `.project/production-state.json`.
- `scripts/audio/cue_sheet.py` — Validates audio cue sheets, detects overlaps/silence gaps, and builds FFmpeg ducking/mix filtergraphs.
- `scripts/ffmpeg/ffmpeg_pipeline.py` — Probes media, trims, concatenates, crossfades, burns subtitles, converts FPS/resolution, and verifies exports.
- `scripts/video/subtitles.py` — Converts dialogue cue sheets into styled SRT/ASS subtitles with vertical safe-zone presets.
- `integrations/roblox-mcp/luau/` — Reusable Studio Luau modules (`RCICameraDirector.lua`, `RCISceneTimeline.lua`, `RCILightingRig.lua`, `RCIVFXLibrary.lua`, `RCIValidation.lua`).
