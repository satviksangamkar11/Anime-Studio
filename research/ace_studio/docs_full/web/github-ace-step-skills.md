# ace-step-skills (official ACE-Step skill repo)
Source: https://github.com/ace-step/ace-step-skills
Retrieved: 2026-11-19 via WebFetch.

- Purpose: skills for Claude Code and Codex to generate music via the ACE-Step API.
- Skills: acestep (skills/acestep/): text-to-music, lyrics generation, continuation, repainting, random. acestep-docs (skills/acestep-docs/): docs and troubleshooting.
- License: not stated on page. Releases: none. 21 commits on main. Latest commit date not shown.
- Install: needs running ACE-Step V1.5 API. Claude Code: copy skill folders to .claude/skills/ (project) or ~/.claude/skills/ (global). Codex: .agents/skills/.
- README lists scripts/config.json under skills/acestep/. Page does not confirm tracking. (Values NOT read; no key handling checked here.)
- acestep skill default api_url: http://127.0.0.1:8001. api_key default empty string, optional. Storage/handling not explained on page.
- Our local copy at C:/Users/Satvik/.claude/skills/acestep matches: api_url default 127.0.0.1:8001; cloud needs api_url https://api.acemusic.ai.
