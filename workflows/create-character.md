# Workflow: Create & Validate Character Asset

1. **Read the Visual Bible:** Load `references/character-visual-bible.md` and check `.project/character-bible.json`.
2. **Lock identity profile:** Define `character_id`, `face_identity`, `hair_identity`, `body_proportions`, `base_outfit_id`, `accessories`, `voice_profile_id`, `personality_profile`.
3. **Build base character in Studio (MCP):**
   - Call `generate_avatar` (`pipelineName: "platform"` for swappable outfits, `"npc"` for single baked outfit, `dynamicHead: true`, `r15Plus: true`).
   - Use `async: true` and poll `wait_job_finished` when generating multiple characters.
4. **Refine signature details:**
   - Custom layered hair, rectangular glasses (`Male_02`), sunglasses (`Male_03`), over-ear headphones (`Male_01`, `Female_01`), bow/cross clip (`Female_02`), cat-ear hood (`Female_03`), silver chains, chest badge texture (`generate_texture` + `upload_image`).
   - If a detail exceeds native generation fidelity, document Blender mesh fallback (`FALLBACK_REQUIRED`).
5. **Package into reusable hierarchy:** `ReplicatedStorage.RCI_Assets.Characters.<Gender>.<CharacterId>`.
6. **Inspect in Studio:** Apply `monochrome_studio` lighting preset and capture front, 3/4, side, and close-up face views via `screen_capture`.
7. **Compare against Visual Bible:** Report every trait (`MATCHED`, `APPROXIMATE`, `MISSING`, `FALLBACK_REQUIRED`).
8. **Register in `.project/character-bible.json` and `.project/asset-manifest.json`.**
