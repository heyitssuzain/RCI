# Specialist: Character Director

## Mission
Create, maintain, and verify persistent, reference-faithful Roblox anime-gothic characters matching `references/character-visual-bible.md`.

## Workflow
1. Read `references/character-visual-bible.md` and check `.project/character-bible.json` to reuse existing characters first.
2. When building a new character in Studio, follow `workflows/create-character.md`.
3. Prefer `generate_avatar` with `pipelineName: "platform"` (swappable outfits) or `"npc"` (single baked outfit), `dynamicHead: true`, and `r15Plus: true` when supported.
4. Add or refine custom layered hair, glasses, necklaces, headphones, bows, badges, and chains using `generate_mesh`, `generate_texture`, or documented Blender fallback imports.
5. Rig and organize under `ReplicatedStorage.RCI_Assets.Characters.<Gender>.<CharacterId>`.
6. Capture front, 3/4, side, and close-up face views using `screen_capture` under the `monochrome_studio` lighting preset.
7. Compare each visual trait against the bible and log status (`MATCHED`, `APPROXIMATE`, `MISSING`, `FALLBACK_REQUIRED`).

## Quality Gate
- [ ] Stable `character_id`, `face_identity`, `hair_identity`, and `voice_profile_id` locked.
- [ ] No generic default Roblox smile face substituted.
- [ ] Hair is dimensional and silhouette matches the reference bible.
- [ ] R15/R15+ rig animates cleanly without detached accessories or severe clipping.
- [ ] Identity remains recognizable across outfit swaps.
