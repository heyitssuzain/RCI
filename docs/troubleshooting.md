# Troubleshooting

| Symptom | Likely Cause | Fix |
|---|---|---|
| `list_roblox_studios` returns empty | Studio closed or MCP server disabled | Open Studio, enable **Assistant -> Manage MCP Servers -> Enable Studio as MCP server** |
| `video_capture` fails in `Edit` mode | Wrong DataModel | Start playtest via `start_stop_play`, call `video_capture` with `datamodel_type: "Client"` |
| `execute_luau` freezes/disconnects | Large unchunked instance loop | Batch into chunks of ~500–1000 items, build detached, parent chunk, call `task.wait()` |
| White hair looks blown out | Excessive `BloomEffect.Intensity` | Apply `RCILightingRig.applyPreset(...)` (clamps Bloom `<= 0.30`) |
| `ffmpeg` not found | Not installed or missing from `PATH` | Install FFmpeg 6+ and restart shell |
| Duplicate voice error in validator | Two characters share a `voice_profile_id` | Assign unique IDs in `.project/character-bible.json` and `audio-cue-sheet.json` |
