# Safety, Non-Destructive Operations & Security Policy

## 1. Non-Destructive Defaults

1. **Never overwrite an existing Roblox place or delete existing instances without explicit user confirmation.**
2. **Namespace all RCI-created content:**
   - `Workspace.RCI_Scenes.<SceneId>`
   - `ReplicatedStorage.RCI_Assets.Characters`
   - `ReplicatedStorage.RCI_Assets.Environments`
   - `ReplicatedStorage.RCI_Assets.VFX`
   - `ReplicatedStorage.RCI_Modules`
   - `ServerStorage.RCI_Backups`
3. **Backup before major mutations:** Recommend saving a timestamped `.rbxl` backup copy or cloning modified subtrees into `ServerStorage.RCI_Backups` before destructive edits.
4. **Never overwrite raw footage:** Keep original captures in `Production/raw/`; write processed clips to `Production/intermediate/` and final deliverables to `Production/exports/`.

## 2. Explicit Confirmation Required

Stop and ask the user before:
- Deleting existing assets, scripts, or scenes not created by the current RCI run.
- Replacing or closing an unsaved place file.
- Publishing a Roblox experience, uploading paid assets, or posting a video externally.
- Calling `open_cloud_invoke` with write/delete permissions on live production data stores or experiences.

## 3. Secrets & Credentials

- Never hardcode API keys, Open Cloud tokens, or cookies in scripts, manifests, or logs.
- Load optional provider keys strictly from environment variables (e.g., `OPENAI_API_KEY`, `ELEVENLABS_API_KEY`, `GEMINI_API_KEY`).
- Mask or omit secrets in error messages and `qa-report.json`.

## 4. Asset & Audio Provenance

- Track every external asset, mesh, texture, music track, and SFX file in `.project/asset-manifest.json` with `source`, `license`, and `attribution_required`.
- Do not scrape or embed copyrighted commercial music or recordings.
- Inspect inserted Creator Store models for unexpected scripts before enabling playtest.
