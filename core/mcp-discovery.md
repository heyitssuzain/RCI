# Dynamic Roblox Studio MCP Discovery

> **Important (2026+):** The legacy open-source `Roblox/studio-rust-mcp-server` repository has been **archived**. Roblox now maintains a **native built-in MCP server** directly inside Roblox Studio with feature parity to Roblox Assistant.

## 1. Never Assume Tools Exist

Always discover available MCP tools dynamically at the start of any Studio session:

1. **Check connected Studio instances:**
   Call `list_roblox_studios`. If empty or tool unavailable, report `MCP_DISCONNECTED` and switch to offline mode (planning, Luau prep, manifest validation, FFmpeg post-production).
2. **Inspect active Studio state and available DataModels:**
   Call `get_studio_state` to determine whether `Edit`, `Client`, and/or `Server` DataModels are active.
3. **Check permissions before destructive/network/cloud operations:**
   Call `get_permissions` before relying on `open_cloud_invoke`, `http_get`, or `save_place`.
4. **Check built-in Roblox skills & best practices:**
   Per the official Roblox Studio MCP server instructions:
   - Call `list_roblox_skills` and load relevant skills with `get_roblox_skill`.
   - Call `get_best_practices` before writing non-trivial Luau systems so you use current APIs instead of deprecated patterns.
5. **Record discovered capabilities** in `.project/production-state.json` under `mcp_snapshot`.

## 2. Health Check Decision Tree

```text
list_roblox_studios
   ├── Tool missing in host client  --> Guide user to docs/mcp-setup.md; run offline stages.
   ├── Empty array []               --> Ask user to open Roblox Studio & enable MCP server.
   └── Returns >= 1 studio_id       --> Select target studio_id -> call get_studio_state
                                           ├── Place open (Edit ready) -> Proceed safely.
                                           └── Wrong place open        -> Confirm before switching/editing.
```

## 3. DataModel Awareness

| DataModel | When Available | Persistence | Typical RCI Use |
|---|---|---|---|
| `Edit` | Always (including during playtest) | **Persistent** (saved with place) | Build characters, sets, lighting, scripts, `generate_animation`, `screen_capture` |
| `Client` | During playtest (`start_stop_play`) | Temporary (lost on stop) | `video_capture`, player-view `screen_capture`, camera playback checks |
| `Server` | During playtest (`start_stop_play`) | Temporary (lost on stop) | Runtime state debugging, server console checks |

## 4. Safe `execute_luau` Rules

- **Never block Studio's main thread:** Chunk bulk instance creation/edits into batches of ~500–1000 items with `task.wait()` between chunks.
- **Bound `.Parent` cost:** Build each chunk in a detached folder/model outside the DataModel, parent one chunk at a time, then `task.wait()`.
- **Yield in wait loops:** Every `while not ready do` loop must call `task.wait()`.
- **Use timeouts wisely:** Default `execute_luau` timeout is 300s (max 900s). Prefer short, deterministic calls.
