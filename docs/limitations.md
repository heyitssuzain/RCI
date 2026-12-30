# Capability Matrix & Known Limitations

RCI distinguishes clearly between verified offline capabilities, live Studio capabilities, and optional external integrations.

| Capability | Status | Notes |
|---|---|---|
| Agent Skills-compliant `SKILL.md` + progressive disclosure | **Implemented & Tested (Offline)** | Verified by `scripts/validation/validate_skill.py` |
| Project memory, checkpointing, and resume engine | **Implemented & Tested (Offline)** | Verified by `tests/test_rci_pipeline.py` |
| Character Visual Bible (6 canonical gothic characters) | **Implemented** | Exact textual specs locked in `references/character-visual-bible.md` |
| Audio cue-sheet validation & ducking filtergraph builder | **Implemented & Tested (Offline)** | Enforces unique voices, no overlapping dialogue, timing bounds |
| SRT / safe-zone-aware ASS subtitle generator | **Implemented & Tested (Offline)** | Separate `9:16` and `16:9` margins |
| FFmpeg probe, render, and export metadata verifier | **Implemented & Tested (Offline)** | Verified with live FFmpeg 9.0.2 rendering both `9:16` and `16:9` test MP4s |
| Reusable Studio Luau modules (Camera, Timeline, Lighting, VFX, Validation) | **Implemented (Requires Live Studio)** | Syntax/runtime verification requires an active Roblox Studio playtest |
| Built-in Roblox Studio MCP orchestration (50 mapped tools) | **Documented (Requires Live Studio)** | Tool names/schemas verified against local `Roblox_Studio` MCP definitions |
| `generate_avatar` / `generate_mesh` / `generate_animation` | **Requires Live Studio** | Fine hair clumps, sharp glasses, or badge emblems may need Blender mesh fallback |
| OBS Studio 60fps master capture | **Optional External App** | Manual setup documented in `integrations/obs/README.md` |
| TTS voice synthesis (`openai_tts`, `elevenlabs`, `gemini_tts`) | **Requires External Provider** | Adapter contract documented; no hardcoded API keys |
