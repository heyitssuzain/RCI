# ROBLOX CINEMATIC INTELLIGENCE (RCI)

**Codename:** `RCI — Cinematic Production Superpower`  
**Repository:** `roblox-cinematic-intelligence`

An Agent Skills-compatible, **Roblox-native** cinematic production engine powered by the **built-in Roblox Studio MCP server**. RCI turns a compatible coding agent (OpenCode and others) into a coordinated virtual film-production team capable of planning stories, creating persistent anime-gothic Roblox characters, building cinematic environments, directing R15/R6 animations, choreographing dual-format (`9:16` & `16:9`) cameras, layering VFX and audio, recording footage, assembling videos with FFmpeg, running QA, and resuming interrupted projects.

- **No mandatory Three.js** — Roblox Studio is the 3D source of truth.
- **No heavyweight local ML or pip bloat** — Python automation uses standard library only.
- **Dynamic MCP discovery** — Verified against the native built-in Roblox Studio MCP toolset (legacy `studio-rust-mcp-server` is archived).
- **Dual-format by design** — Independent camera framing & safe-zone subtitles for **Vertical Shorts (`1080x1920@60`)** and **Horizontal Landscape (`1920x1080@60` / `2560x1440@60`)**.

---

## Quick Start

1. Read [docs/installation.md](docs/installation.md) and [docs/mcp-setup.md](docs/mcp-setup.md).
2. Place this repository in your agent's skills directory (e.g., `.opencode/skills/roblox-cinematic-intelligence`).
3. Verify the skill, example production, and test suite locally:
   ```bash
   python scripts/validation/validate_skill.py
   python scripts/validation/validate_project.py examples/the-glass-vow
   python -m unittest discover -s tests -v
   ```
4. Initialize a new production:
   ```bash
   python scripts/utilities/project_state.py init ./my-film --title "My Story" --formats 9:16,16:9 --duration 60
   ```

Explore the complete offline-validated sample production in [examples/the-glass-vow/README.md](examples/the-glass-vow/README.md).

---

## Repository Layout

```text
roblox-cinematic-intelligence/
├── SKILL.md                  # Agent Skills entry point (progressive disclosure)
├── agents/openai.yaml        # Agent metadata & optional dependency manifest
├── core/                     # Architecture, orchestration, MCP discovery, tool map, memory, safety
├── specialists/              # 8 virtual studio role guides
├── references/               # Character Visual Bible (6 chars), cinematography, animation, lighting, VFX, audio
├── workflows/                # 11 end-to-end production workflows
├── templates/                # 8 reusable production templates
├── scripts/                  # Stdlib Python CLI tools (state, validation, audio cue sheet, subtitles, FFmpeg)
├── integrations/             # Roblox Studio MCP + 5 Luau modules, OpenCode, OBS, Audacity, voice adapters
├── examples/                 # Gothic trio, medieval romance, cinematic action, emotional storytelling
├── tests/                    # Automated unit + FFmpeg integration tests
└── docs/                     # Setup, config, MCP guide, usage, troubleshooting, capability matrix
```

---

## Status & Community

- See [docs/limitations.md](docs/limitations.md) for the exact breakdown of **implemented & tested (offline)** vs. **unverified (requires live Roblox Studio)** vs. **optional external providers**.
- Security reporting: [SECURITY.md](SECURITY.md) | Support: [SUPPORT.md](SUPPORT.md) | Conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Contributing: [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
