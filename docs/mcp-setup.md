# Roblox Studio MCP Setup

Roblox now ships a **native built-in MCP server** directly inside Roblox Studio. The legacy `Roblox/studio-rust-mcp-server` repo is archived.

1. Open Roblox Studio -> **Assistant** -> **`⋯`** -> **Manage MCP Servers**.
2. Toggle **Enable Studio as MCP server** ON.
3. Connect your client via Quick Connect or manual JSON (`integrations/roblox-mcp/README.md`).
4. In any session, run the discovery workflow (`core/mcp-discovery.md`) starting with `list_roblox_studios` and `get_studio_state`.
