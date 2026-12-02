# ACE Studio external agent access: setup notes (checked 2026-11-18)

Sources (official, docs.acestudio.ai):
- External Agent Access: https://docs.acestudio.ai/ai-agent/external-agent-access.md
- Claude Desktop & Cowork: https://docs.acestudio.ai/ai-agent/external-agent-access/claude-desktop-and-cowork.md
- Installation: https://docs.acestudio.ai/getting-started/installation.md
- Download page: https://acestudio.ai/download/

## What it is
- Experimental. ACE Studio runs a local STDIO MCP server (`ace-mcp-server.exe`) and a CLI (`acestudio-cli.exe`). An agent can read and edit the open project: tracks, clips, notes, lyrics, chords, BPM, loops, transport, vocal/instrument parameters, Add a Layer, Vocal to MIDI, Stem Splitter, Music Enhancer, FX, export.
- ACE Studio must be open and running while the agent connects.
- Browser chat (ChatGPT/Claude in a browser) cannot use the local STDIO server. Use the Claude desktop app or a terminal client.
- Report issues: support@acestudio.ai

## Requirements (as stated by the docs)
- Windows 10/11, version 22H2 or later. Internet connection required.
- Docs do NOT state: app version beyond that, plan, account, API key or token, usage limits, or costs.
- Path A (self-configuring agent) needs an agent on the same PC with permission to run commands and edit config.

## Current state on this PC (2026-11-18)
- ACE Studio is NOT installed (no folder under C:/Program Files or AppData).
- Official installer downloaded to scratchpad, NOT executed:
  `C:\Users\Satvik\AppData\Local\Temp\claude\39978c972c94f626\d90f8626-820d-4b50-9aeb-b02babff31f3\scratchpad\ace_installer\ACE_Studio_Online_Installer_2.1.1_74_x64.exe`
  - Source: https://as-api-ws-cdn-1.tdacestudio.com/installer/ACE_Studio_Online_Installer_2.1.1_74_x64.exe (listed on acestudio.ai/download as ACE Studio 2.0 / 2.1.1 build 74)
  - Size 11,865,152 bytes; SHA256 fc90ee6d124b94cc14f0f0b9a56ca3dbcf63bc59dbe85e9d14b47c8590c6f091
  - Authenticode signer: CN="TimeDomain, Inc.", San Jose, CA
  - The docs say the installer "installs ACE Studio and launches it". Running it needs the owner (UAC prompt, GUI, possible sign-in/licence). Not run by the agent.

## Owner steps (exact)
1. Run the installer: double-click `ACE_Studio_Online_Installer_2.1.1_74_x64.exe` in the scratchpad folder above, or download again from https://acestudio.ai/download/ (click "For Win"). Accept UAC if asked.
2. Open ACE Studio. Sign in / check the licence yourself if it asks. Do NOT pay or start a plan without deciding first (the docs do not say whether a paid plan is needed).
3. In ACE Studio: Preferences -> General -> External Agent Access. Note the "MCP Server (stdio)" command and the acestudio-cli path.
4. Claude Code (terminal) option, Windows, from the official docs:
   ```
   claude mcp add --scope user ace-studio -- "C:\Program Files\ACE Studio\ace-mcp-server.exe"
   ```
   Verify the path exists first. Use the path shown in Preferences if different.
5. OR Claude Desktop (manual, from the official Claude Desktop page): Settings -> Developer -> Edit Config, then add to `claude_desktop_config.json`:
   ```json
   {
     "mcpServers": {
       "acestudio": {
         "command": "C:/Program Files/ACE Studio/ace-mcp-server.exe"
       }
     }
   }
   ```
   Save, fully restart Claude Desktop, check Settings -> Developer shows acestudio as running, then toggle the acestudio connector on in Chat/Cowork.
6. Test: with ACE Studio open, ask the agent "Please check the current ACE Studio project information". A reply with tempo, key and tracks means it works.

## Config file paths
- Claude Desktop: `claude_desktop_config.json` (opened via Settings -> Developer -> Edit Config). Exact Windows folder not stated in the docs.
- Claude Code: written by `claude mcp add --scope user` (user config). Path not stated in the docs.
- Cursor: `~/.cursor/mcp.json` or `.cursor/mcp.json`. VS Code: `.vscode/mcp.json`.

## Limits and costs
- Docs state no usage limits, prices, credits or plan needs for agent access.
- Not verified on this PC: whether the MCP server or the agent needs a paid plan.

## Connection status
- Setup: BLOCKED at step 1 (install), because the installer needs the owner to run it, and the account/licence step is the owner's.
- No connection test was possible.
