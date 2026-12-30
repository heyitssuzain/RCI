# Security Policy

## Reporting a Vulnerability

If you discover a security issue in Roblox Cinematic Intelligence (such as unintended script execution, path traversal, accidental secret logging, or unsafe overwrite behavior), please report it privately to the repository maintainers instead of opening a public issue containing exploit details.

Include:
- Affected file(s) and command/workflow
- Minimal reproduction steps
- Potential impact and any suggested mitigation

## Security Expectations for Users & Contributors

- Never commit API keys, Open Cloud tokens, Roblox cookies, or private `.rbxl`/`.rbxlx` files.
- Keep optional provider keys exclusively in environment variables (see `.env.example`).
- Always inspect Creator Store assets for unexpected scripts before entering playtest.
- Do not bypass permission prompts (`get_permissions` / `request_permission_change`) in Roblox Studio MCP.
