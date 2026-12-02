# ACE Music API notes (checked 2026-11-18)

Status: BLOCKED. No public generate endpoint is documented. No request was sent to any ACE Music API.

## Facts with sources
- The ACE Music API is listed under Resources on https://acemusic.ai (the /playground/api-key page returned HTTP 404). Source: https://acemusic.ai (Resources list points to /music-api/ and /mcp/).
- https://acemusic.ai/music-api/ is an early-access application page only. It has an access form (project description, expected daily and monthly generation requests, revenue range, email) and says you are contacted by email when early access is ready. It contains no base URL, endpoint, auth header, request fields, polling or download method, rate limits or price. Source: https://acemusic.ai/music-api/
- The base URL https://api.acemusic.ai is the one given in the task; it does NOT appear in any page fetched. Not verified.
- Web app pricing (not API): "Each generation makes two songs and costs 4 credits (2 per song)"; Free plan "20 credits/day (up to 10 songs)"; Creator 1,000 credits/month; Artist 2,500 credits/month. Source: https://acemusic.ai (FAQ), https://acemusic.ai/pricing/. Whether API calls use these credits: not stated.
- Free plan: ACE-Step v1.5 has "unlimited generations and MP3 downloads, commercial use included" (footnote). Source: https://acemusic.ai/pricing/.
- The official ACE Music MCP is listed at /mcp/ (not fetched).
- ACE Studio skill (acestudio external agent access, docs.acestudio.ai) is a different product, see ACE_SETUP_NOTES.md. Not used here.

## Not found
- Generate endpoint path and method, request fields (prompt/tags, lyrics, instrumental, duration, bpm, key), poll or download method, rate limits, credit cost per API call.

## Next step needed from owner
- Apply for ACE Music API early access, or give the endpoint docs. Do not pay or start a plan without deciding first.

## Official ACE-Step skill (read from clone, 2026-11-18)
Source repo: https://github.com/ace-step/ace-step-skills (cloned to C:/Users/Satvik/.claude/skills/ace-step-skills_src, depth 1). Skill path in repo: skills/acestep/ (SKILL.md, scripts/acestep.sh, scripts/config.example.json, api-reference.md).
- Copy of skills/acestep into C:/Users/Satvik/.claude/skills/acestep was DENIED by the auto-mode permission classifier. Not installed. Not modified. Read from the clone only.
- Skill targets a local server by default: api_url http://127.0.0.1:8001 (SKILL.md, "Default Config File"). Cloud use requires api_url https://api.acemusic.ai and api_key set (SKILL.md "Service Configuration").
- Key handling: the script reads ONLY config.json key "api_key" via get_config (scripts/acestep.sh lines ~120-180, load_api_key). There is NO environment variable path (grep for ACE_ / env found none). Sent as "Authorization: Bearer <key>" header (acestep.sh ~line 189).
- Owner order said to pass the key via env ACE_MUSIC_API_KEY. That does not work with this script. Using it would require writing the key into scripts/config.json or editing the script, both forbidden by the owner. NOT done.
- Modes (SKILL.md "API Mode"): completion (default) = POST /v1/chat/completions, sync, base64 audio; native = POST /release_task + /query_result polling. Model auto-detected from /v1/models.
- Generate flags (acestep.sh cmd_generate lines ~789-830): -c caption, -l lyrics, --duration, --bpm, --key-scale, --time-sig, --batch, --no-thinking, --language. Instrumental = no lyrics (SKILL.md "Instrumental only": generate "Jazz with saxophone").
- Output: saved to project_root/acestep_output/<job_id>.* (SKILL.md "Output Files").
- Cost: the skill states no price or credit cost for API calls (SKILL.md, not stated).
- Health command: ./scripts/acestep.sh health (checks api_url/health). Not run: it would only test the local default URL unless api_url is changed.

## Status
- No API call made. No credits spent. No audio generated.
- Blocked on: (1) owner choice on how the key may reach the skill (config.json is the only path the skill supports), (2) owner approval for copying the skill into .claude/skills (classifier denied), (3) whether API calls cost credits.
