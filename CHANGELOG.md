# Changelog

All notable changes to **Roblox Cinematic Intelligence (RCI)** are documented here.

## [1.1.0] - 2026-12-30

### Added
- Continuity tracking specification (`references/continuity-tracking.md`) and `.project/continuity-ledger.json` validation.
- Story & cut revision workflow (`workflows/story-revision.md`).
- Complete offline-validated example production package (`examples/the-glass-vow/`).
- Real `cue_sheet.py build-mix` command (with `--dry-run`, `adelay`, music ducking, and limiter) matching docs.
- Real `blackdetect` support in `ffmpeg_pipeline.py verify --check-black`.
- Open-source hygiene files: `.gitignore`, `.env.example`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md`, `.github/workflows/ci.yml`, and `.github/PULL_REQUEST_TEMPLATE.md`.

### Changed
- `validate_skill.py` now checks relative links across **all** markdown files, ignores `__pycache__`, and guards against hardcoded local home paths.
- `project_state.py` now writes JSON atomically, validates init arguments, and creates `continuity-ledger.json`.
- `validate_project.py` now validates field types, ranges, `environment-bible.json`, `continuity-ledger.json`, `shot-list.json`, and `audio-cue-sheet.json` cross-references.
- `subtitles.py` now escapes ASS override braces (`{` / `}`) and validates timestamps strictly.
- `SKILL.md` now separates Discover -> Plan -> Execute -> Validate -> Handoff explicitly.
- `references/storytelling.md` reframes structural templates as adaptable craft tools rather than rigid formulas.

## [1.0.0] - 2026-12-30

### Added
- Agent Skills-compliant `SKILL.md` with progressive disclosure routing table.
- Core architecture, orchestration, dynamic MCP discovery, verified 50-tool capability map, context manager, project memory, and safety policy (`core/`).
- Complete 8-role specialist library (`specialists/`): Story, Character, Environment, Animation, Cinematography, VFX, Audio, and Editor Directors.
- Reference library (`references/`) including the permanent Character Visual Bible (Male_01–Male_03, Female_01–Female_03), cinematic language, animation principles, lighting, VFX, sound design, storytelling, and dual-format camera composition.
- 11 end-to-end production workflows (`workflows/`).
- Reusable production templates (`templates/`).
- Standard-library Python automation and validation toolkit (`scripts/`): project state manager, manifest/skill validators, audio cue-sheet engine, SRT/ASS subtitle generator, and FFmpeg pipeline wrapper.
- Reusable Roblox Studio Luau modules (`integrations/roblox-mcp/luau/`): camera director, scene timeline, lighting rig, VFX library, and technical validator.
- Integration guides for Roblox Studio built-in MCP, OpenCode, OBS Studio, Audacity, and modular voice-provider adapters (`integrations/`).
- Example production manifests (`examples/`): gothic character trio, medieval romance, cinematic action, and emotional storytelling.
- Unit, integration, and validation test suite (`tests/`), including real FFmpeg dual-format (9:16 and 16:9) export verification.
- Complete documentation (`docs/`) covering installation, configuration, MCP setup, usage, troubleshooting, and capability matrix/limitations.
