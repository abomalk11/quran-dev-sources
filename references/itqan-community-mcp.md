# Itqan Community MCP (مجتمع إتقان)

Official MCP server of the Itqan community forum (920+ discussions, 9,500+ posts on mushaf apps, recitation data, ASR, standards, licensing). Announcement: https://community.itqan.dev/d/998

- URL: `https://community.itqan.dev/api/mcp` (Streamable HTTP). No key, no account.
- Tools: `list_tags`, `search_discussions` (query, tag, author, sort), `get_discussion` (id, post_offset, post_limit ≤50), `search_posts` (query, discussion_id, author), `get_user_contributions`.
- Resources: `itqan://overview`, `itqan://tags`. Prompt: `research_quranic_tech_topic`.
- Search with 1–4 keywords, Arabic or English (`tajweed`, `ASR`, `مصحف`, `توقيتات`), not full sentences.
- Useful tag slugs: `tools-resources`, `developers-space`, `tech-knowledge`, `community-support`, `recitation-audio-data`, `mushaf-viewer-tools`, `quran-search-engines`, `standards`, `quranic-data`, `asr`, `ai`, `imad`.
- Rate-limited: it returns HTTP 429 if you fire many calls quickly. Space calls a few seconds apart.
- **Citing rule (from the community):** every claim taken from the forum gets the thread title, author, date and permalink `https://community.itqan.dev/d/{discussion_id}/{post_number}`.

## Connect
Claude Code: `claude mcp add --transport http itqan https://community.itqan.dev/api/mcp`
Hermes: `hermes mcp add itqan --url https://community.itqan.dev/api/mcp`
Generic `mcp.json`: `{"mcpServers":{"itqan":{"type":"http","url":"https://community.itqan.dev/api/mcp"}}}`
No MCP client? Plain JSON-RPC works: POST `initialize`, then `tools/call` with headers `Content-Type: application/json` and `Accept: application/json, text/event-stream`.

## When to use it
Before a technical decision (which mushaf rendering approach, which timing data, licence of a recitation), search here for people who already did it. Known useful threads (Dec 2026):
- Ayah-level audio from the Fanar API (no more downloading Al-Baqarah to play Ayat al-Kursi): https://community.itqan.dev/d/1068
- Madinah page fonts, Tahbeer licence, word timings (answers point to quran.ws engine, QUL layout V2, QUD Universal Audio): https://community.itqan.dev/d/968
- Best libraries for a full Quran app (Mushaf Imad, QUL layouts/metadata, react-quran, quran_android): https://community.itqan.dev/d/153
- Building a mushaf viewer: vector vs image approaches (Wahy app developer): https://community.itqan.dev/d/154
- Itqan CMS / Fanar project: https://community.itqan.dev/d/261
- Quran.ws open building blocks: https://community.itqan.dev/d/783
- mp3quran API v4 beta: https://community.itqan.dev/d/830
- Quran.Foundation developer ecosystem: https://community.itqan.dev/d/787
