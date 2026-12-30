# RCI System Architecture

## 1. Design Philosophy

**Roblox Cinematic Intelligence (RCI)** is a modular, Roblox-native cinematic production system modeled after a film studio pipeline. Rather than running heavyweight multi-agent frameworks or browser-based 3D renderers (Three.js), RCI operates inside **Roblox Studio** through the **built-in Roblox Studio MCP server**, orchestrated by a single capable coding agent adopting specialist roles on demand via progressive disclosure.

Key architectural inspirations extracted from `heyitssuzain/BlockFrame` (adapted to Roblox-native MCP without Three.js):
- Separation of story/beat planning from world construction, character rigging, and camera direction.
- Reusable asset packaging with stable IDs.
- Structured manifest-driven handoffs between production stages.
- Post-production assembly isolated from 3D scene capture.

## 2. Layered Pipeline

```text
USER CREATIVE BRIEF
        |
        v
[1] INTELLIGENCE / ORCHESTRATION   (core/orchestration.md)
        |
        v
[2] PROJECT CONTEXT MANAGER        (core/context-manager.md, core/project-memory.md)
        |
        v
[3] PRODUCTION PLANNER             (workflows/new-project.md | resume-project.md)
        |
        +-------------------------------+
        |                               |
        v                               v
STORY DIRECTOR                  CHARACTER DIRECTOR
(specialists/story-director.md) (specialists/character-director.md)
        |                               |
        v                               v
SCENE PLANNER                   CHARACTER BUILDER
        |                               |
        +---------------+---------------+
                        |
                        v
                WORLD BUILDER          (specialists/environment-artist.md)
                        |
                        v
                ANIMATION ENGINE       (specialists/animation-director.md)
                        |
                        v
                CAMERA DIRECTOR        (specialists/cinematography-director.md)
                        |
                        v
                VFX ENGINE             (specialists/vfx-director.md)
                        |
                        v
                AUDIO DIRECTOR         (specialists/audio-director.md)
                        |
                        v
            ROBLOX STUDIO MCP LAYER    (core/mcp-discovery.md, core/tool-mapping.md)
                        |
                        v
            PLAYTEST / CAPTURE LAYER   (video_capture, screen_capture, OBS Studio)
                        |
                        v
            POST-PRODUCTION LAYER      (scripts/ffmpeg/, scripts/audio/, scripts/video/)
                        |
                        v
                QUALITY GATES          (workflows/quality-assurance.md)
                        |
              +---------+---------+
              |                   |
            PASS                FAIL
              |                   |
              v                   v
          DELIVERY         CORRECTION LOOP
```

## 3. Source-of-Truth Boundaries

| Domain | Source of Truth | Artifact / Location |
|---|---|---|
| 3D Geometry, Lighting, Rigs, Scripts | Active Roblox Studio place | `Workspace`, `ReplicatedStorage`, `ServerScriptService`, `Lighting` |
| Persistent Cast Identities | Character Bible + `.project/character-bible.json` | `references/character-visual-bible.md` + `Assets/Characters/` |
| Production Plan & Resumability | Local `.project/` directory | JSON manifests (`project.json`, `production-state.json`, etc.) |
| Raw & Edited Media | Local `Production/` directory | `raw/`, `audio/`, `voice/`, `intermediate/`, `subtitles/`, `exports/`, `reports/` |
| Verified QA Evidence | Studio screenshots/console + FFmpeg probe JSON | `.project/qa-report.json` |

## 4. Directory Layout of a Managed Production

```text
<user-production-root>/
├── .project/
│   ├── project.json
│   ├── character-bible.json
│   ├── environment-bible.json
│   ├── scene-manifest.json
│   ├── asset-manifest.json
│   ├── production-state.json
│   ├── shot-list.json
│   ├── audio-cue-sheet.json
│   ├── qa-report.json
│   ├── decisions.md
│   └── progress.md
└── Production/
    ├── raw/
    ├── audio/
    ├── voice/
    ├── vfx/
    ├── scenes/
    ├── intermediate/
    ├── subtitles/
    ├── exports/
    └── reports/
```

## 5. Graceful Degradation

- **No OBS Studio:** Fall back to Roblox Studio `video_capture` (for motion review / preview clips) or `screen_capture` keyframes + documented manual capture checklist.
- **No external TTS API:** Generate timed narration/dialogue placeholder cue sheets and SRT subtitles; mark voiceover stage as `WAITING_FOR_AUDIO` without blocking scene building.
- **No FFmpeg:** Still produce complete Roblox Studio scenes, Luau timelines, shot lists, audio cue sheets, and subtitle files; document exact FFmpeg commands to run once installed.
- **No live Studio MCP connection:** Execute all offline planning, manifest validation, Luau module preparation, audio cue validation, subtitle generation, and FFmpeg tests; clearly list stages awaiting live Studio execution.
