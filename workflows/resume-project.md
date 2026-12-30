# Workflow: Resume Interrupted Project

1. **Inspect existing state (never assume empty):**
   ```bash
   python scripts/utilities/project_state.py status <project-dir>
   python scripts/validation/validate_project.py <project-dir>
   ```
2. **Read context files:** `.project/project.json`, `.project/production-state.json`, `.project/decisions.md`, `.project/progress.md`.
3. **Check live Studio assets (if MCP connected):** Verify paths listed in `.project/asset-manifest.json` still exist via `search_game_tree` / `inspect_instance`. Flag any deleted/missing assets as stale.
4. **Preserve verified work:** Do **not** regenerate characters, environments, audio, or exports already marked `completed` with valid evidence.
5. **Resume from the first `failed`, `in_progress`, or `pending` stage** and update checkpoints as each completes.
