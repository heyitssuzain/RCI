# Roblox Studio MCP Tool Mapping

Verified against the built-in **Roblox Studio MCP Server** toolset (50 tools). Map capabilities dynamically at runtime—if a host client exposes only a subset, use the documented fallback.

## A. Project & Hierarchy Inspection

| Tool | Purpose | Key Notes |
|---|---|---|
| `list_roblox_studios` | Enumerate connected Studio instances (`studio_id`) | Always run first |
| `get_studio_state` | Check active mode & available DataModels (`Edit`/`Client`/`Server`) | Required before targeting DataModel |
| `list_place` | List open/available places | Verify target place |
| `get_permissions` | Inspect granted MCP permissions | Check before Open Cloud / HTTP |
| `search_game_tree` | Search instances in DataModel hierarchy | Use before editing paths |
| `inspect_instance` | Inspect properties/attributes of an instance | Prefer over blind Luau dumps |
| `script_search` | Fuzzy search scripts by name | Returns matching script paths |
| `script_read` | Read script source by dot-path / line range | Inspect before modifying |
| `script_grep` | Search string patterns across all scripts | Great for finding broken refs |
| `get_console_output` | Read Output/error logs | Critical for QA |

## B. Script & Place Operations

| Tool | Purpose | Key Notes |
|---|---|---|
| `execute_luau` | Execute Luau in `Edit`, `Client`, or `Server` | Chunk heavy work with `task.wait()` |
| `multi_edit` | Edit or create scripts cleanly in `Edit` DataModel | Atomic multi-hunk edits |
| `open_place` / `close_place` | Open or close a place | Confirm with user first |
| `save_place` | Save current place | Only after safe edits |
| `open_cloud_invoke` | Call Roblox Open Cloud APIs (asset uploads, etc.) | Requires permission; no hardcoded keys |
| `http_get` | Fetch official docs pages in full | Useful for API lookups |

## C. Asset, Character & Scene Generation

| Tool | Purpose | Key Notes |
|---|---|---|
| `search_asset` | Search Creator Store / Toolbox assets | Verify licensing & fit |
| `insert_asset` | Insert asset by ID into place | Inspect scale & scripts after insert |
| `generate_avatar` | Generate rigged R15/R15+ avatar from prompt/image | Supports `pipelineName`: `npc`, `platform`, `modesty`, plus `dynamicHead` and `r15Plus` |
| `auto_setup_avatar` | Rig an existing Model in Studio | Use for custom/Blender-imported meshes |
| `generate_mesh` | Generate textured 3D MeshPart/Model | Supports `segmentation`: `auto`, `none`, `explicit` (max 8 `partNames`) |
| `segment_mesh` | Segment an existing single-piece mesh | Use instead of regenerating |
| `generate_procedural_model` | Generate tunable/blocky/structural models | Good for modular architecture |
| `generate_scene` | Generate multi-object scene in bounding box | Supports `textPrompt`, `images`, `useMeshGen` |
| `generate_material` | Generate custom Roblox material | Surface consistency |
| `generate_texture` | Generate custom texture | Props, badges, outfits |
| `store_image` / `upload_image` | Stage or upload reference/texture images | Returns `IMAGEID_<id>` for generation |
| `generate_animation` | Generate R15+ animation from prompt or upscale R6 | `duration`: 1–30s; `Edit` DataModel |
| `generate_animation_from_video` | Extract character animation from reference video | Optional motion reference |
| `wait_job_finished` | Poll async generation job IDs | Use with `async: true` |

## D. Testing, Capture & Visual Verification

| Tool | Purpose | Key Notes |
|---|---|---|
| `start_stop_play` | Start/stop Playtest mode | Enables `Client`/`Server` DataModels |
| `screen_capture` | Capture Studio viewport (`Edit` or `Client`) | Supports temporary `camera_position` + `look_at_position` |
| `video_capture` | Record playtest motion (`is_start: true/false`, `Client`) | Returns JSON with `recording_id`, `status`, artifact paths, warnings |
| `character_navigation` | Move character during playtest | Walk/path tests |
| `user_keyboard_input` / `user_mouse_input` | Simulate user input during playtest | Trigger cinematic/UI controls |

## E. Built-in Studio Skills & Utilities

| Tool | Purpose |
|---|---|
| `list_roblox_skills` / `get_roblox_skill` / `create_skill` / `edit_skill` | Built-in Roblox Studio skill knowledge |
| `get_best_practices` | Current Roblox API recommendations & deprecations |
| `list_plugin_actions` / `list_plugin_guis` / `open_plugin` / `capture_plugin_gui` | Plugin inspection & control |
| `request_permission_change` / `subagent` / `submit_feedback` | Permissions & Studio utilities |

## Error Classification & Retry Policy

| Error Class | Example | Action |
|---|---|---|
| `TRANSIENT_TIMEOUT` | Async job still running / temporary IPC hiccup | Poll `wait_job_finished` or retry once with backoff |
| `WRONG_DATAMODEL` | Calling `video_capture` in `Edit` mode | Call `get_studio_state`, switch via `start_stop_play` if safe |
| `LUAU_RUNTIME_ERROR` | Nil index / bad property name | Read error + `get_console_output`, patch script, retest |
| `PERMISSION_DENIED` | Open Cloud or HTTP blocked | Do not bypass; report or call `request_permission_change` |
| `MISSING_TOOL` | Client lacks `generate_avatar` / `video_capture` | Switch to documented fallback (Blender/OBS/manual import) |
| `DESTRUCTIVE_GUARD` | Overwriting existing place or deleting cast | Stop and ask user for explicit confirmation |
