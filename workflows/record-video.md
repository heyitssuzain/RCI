# Workflow: Record Video from Roblox Studio

## Option A — Roblox Studio `video_capture` (Built-in MCP)
- **Best for:** Motion verification, animation timing checks, quick preview captures.
- **Steps:**
  1. Ensure playtest is active (`start_stop_play` -> `Client` DataModel available).
  2. Call `video_capture(datamodel_type="Client", is_start=true, studio_id=...)`.
  3. Trigger the `RCISceneTimeline` playback.
  4. Wait for scene completion (plus `0.5s` tail pad).
  5. Call `video_capture(datamodel_type="Client", is_start=false, studio_id=...)`.
  6. Copy returned artifact path into `Production/raw/` without modifying the original.
  7. Check returned `status` (`"completed"` vs `"partial"`) and any `warnings`.

## Option B — OBS Studio (Preferred for 60fps Masters)
- **Best for:** High-bitrate `1080x1920` or `1920x1080` / `2560x1440` 60fps final masters.
- Follow `integrations/obs/README.md` for canvas, bitrate, audio track separation, and clean viewport capture (hide Studio UI/Explorer/Output).

## Option C — Offline / Headless Fallback
- If neither Studio capture nor OBS is available, record capture requirements in `Production/reports/capture-checklist.md` and proceed with placeholder/mock pipeline verification.
