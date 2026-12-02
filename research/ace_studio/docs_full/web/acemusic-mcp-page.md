# ACE Music MCP server page
Source: https://acemusic.ai/mcp/
Retrieved: 2026-11-19 via WebFetch.

- Endpoint: https://acemusic.ai/mcp
- Transport: Streamable HTTP (remote).
- Auth: OAuth on ACE Music's own page. Not an API key or bearer token.
- Tools: page does not list tool names. Only name given: get_skill (agent reads before making a song).
- Capabilities described: make songs from description or own lyrics (sung or instrumental); start from audio (demo/recording/hum: melody + lyric transcription for covers, mashups); write melody on (continue a melody); find songs/uploads; download MP3, WAV, MIDI (paid plan); check credits and models.
- Song parameters (style, lyrics, instrumental, duration, bpm, key, model): NOT named on page. Agent writes style and structure.
- Models offered via MCP: not listed. Credit cost per call: not stated; agent can say.
- Setup: Claude Code `claude mcp add --transport http --scope user ace-music https://acemusic.ai/mcp`; Codex `codex mcp add ace-music --url https://acemusic.ai/mcp`; Cursor mcp.json entry; others via Streamable HTTP.
