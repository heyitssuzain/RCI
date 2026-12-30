# Roblox Studio Built-in MCP Integration

> The legacy open-source `Roblox/studio-rust-mcp-server` repository is **archived**. Always use the **native built-in Roblox Studio MCP server**.

## Enabling in Roblox Studio
1. Update Roblox Studio to the latest release.
2. Open **Assistant** inside Studio.
3. Click **`⋯` -> Manage MCP Servers**.
4. Toggle **Enable Studio as MCP server** to **ON**.
5. Use Quick Connect for supported clients, or configure manually:

### Windows Manual Config
```json
{
  "mcpServers": {
    "Roblox_Studio": {
      "command": "cmd.exe",
      "args": ["/c", "%LOCALAPPDATA%\\Roblox\\mcp.bat"]
    }
  }
}
```

### macOS Manual Config
```json
{
  "mcpServers": {
    "Roblox_Studio": {
      "command": "/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP"
    }
  }
}
```

## Installing RCI Luau Modules
Copy the modules in `integrations/roblox-mcp/luau/` into `ReplicatedStorage.RCI_Modules` (via `multi_edit` in `Edit` DataModel after confirming with the user).
