# ACE Studio: External Agent Access
Source: https://docs.acestudio.ai/ai-agent/external-agent-access
Retrieved: 2026-11-19 via WebFetch.

- Status: EXPERIMENTAL. Possible breaking changes. Report to support@acestudio.ai.
- Connects Claude, ChatGPT, OpenClaw, Hermes Agent via MCP and CLI.
- Capabilities: tracks, clips, notes, lyrics, chords, playhead; voice models, choir layers, vocal params, third-party plug-ins; BPM, time sig, loop markers, transport; Add a Layer, Vocal to MIDI, Stem Splitter, Music Enhancer, FX chains; create/save projects, import audio/MIDI, export mixdowns/stems/video.
- Path A: agent on same computer; ACE Studio agent icon (lower right) > ChatGPT/Claude/Other > connection prompt. Agent tries CLI `acestudio-cli` first (Windows: C:\Program Files\ACE Studio\acestudio-cli.exe); else MCP "ace-studio" user scope; installs skills from github BeatMagic/acestudio_agent_plugin.
- Path B: local STDIO MCP. Claude: claude mcp add --scope user ace-studio -- "<ACE Studio>/Helpers/ace-mcp-server" (Windows: C:\Program Files\ACE Studio\ace-mcp-server.exe). Codex: codex mcp add ace-studio -- ...
- Verify prompt: "Please check the current ACE Studio project information."
- Limitations: same machine only (STDIO). Browser-only assistants cannot connect.
- NOT on page: MCP tool names/groups, get_docs, cost. Index referenced: https://docs.acestudio.ai/llms.txt
