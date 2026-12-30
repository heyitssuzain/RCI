# OpenCode Integration Guide

## 1. Install the Skill
OpenCode discovers skills from:
- **Project-level:** `.opencode/skills/roblox-cinematic-intelligence/SKILL.md`
- **Global:** `~/.config/opencode/skills/roblox-cinematic-intelligence/SKILL.md`
- **Compatibility paths:** `.agents/skills/` and `~/.agents/skills/`

Clone or copy this repository into one of those locations:

```bash
git clone <your-repo-url> .opencode/skills/roblox-cinematic-intelligence
```

## 2. Configure Roblox Studio MCP in `opencode.json`
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "Roblox_Studio": {
        "type": "local",
        "command": ["cmd.exe", "/c", "%LOCALAPPDATA%\\Roblox\\mcp.bat"],
        "disabled": false
      }
    }
  }
}
```
On macOS, replace `command` with `["/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP"]`.

Verify connection with:
```bash
opencode mcp list
```
