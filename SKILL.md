---
name: quran-dev-sources
description: Use when building a Quran app or site. Official, vetted data sources.
---

# Quran app & website sources (مصادر التطبيقات والمواقع القرآنية)

Trusted, official sources for anyone building a Quran app or website: text, mushaf display, recitations, timings, tafsir, translations, tajweed, fonts, search. Built from three sources the Quran-tech community treats as authoritative:

1. **Quran Tech Directory** (دليل التقنيات القرآنية) — https://beta.quran.tech — Itqan's vetted catalog of APIs, datasets, fonts, apps.
2. **Itqan Fanar CMS** (منصة إتقان) — https://cms.itqan.dev + API https://api.cms.itqan.dev — content published by the owning publishers with explicit licences.
3. **QUD** — https://qud.dev — open foundations: Universal Data, Aligner, Universal Audio, Phonemizer.

Plus the **Itqan Community MCP** (https://community.itqan.dev/api/mcp) for real builders' experience on any decision.

Snapshot: 2026-12-07. 349 trusted, official sources. Same-purpose items from different providers are all kept so the builder can choose.

## How to use this skill

1. **Grill the user before choosing anything** (`references/grill.md`). Rounds of numbered questions, each with your recommended answer and a one-line why, starting from `references/decision-guide.md` §0 (platform, riwayah, display, audio, extras, commercial or free, online/offline). Keep going until nothing is assumed, then send the agreed plan and wait for a yes. Don't guess the riwayah or the licence situation.
2. Pick sources from `references/decision-guide.md` by need. Offer the alternatives where there are several; say why one fits better (licence, access, platform).
3. Get exact links, endpoints, licences from:
   - `references/directory-catalog.md` — 251 directory entries by type; translations grouped by language.
   - `references/fanar-cms-catalog.md` — 98 publisher assets (recitations with API ids, tafsirs, mushafs) + Fanar API usage.
   - `references/qud.md` — QUD projects and APIs.
   - `data/catalog-2026-12-07.json` — the same, machine-readable.
4. Before a technical choice, search the Itqan MCP (`references/itqan-community-mcp.md`) for people who already did it, and cite thread + author + date + permalink.
5. Catalogs change weekly. For anything you ship, re-check the live entry: `python3 scripts/refresh_catalog.py /tmp/qsrc` (stdlib only), or open the source page.

## Non-negotiable rules

- **Never generate, retype or "fix" Quran text with a model.** Load it from a listed source, record source + version, verify (hash) before release. Same for ayah numbering: use the riwayah's own counting (e.g. Warsh differs from Hafs); map with a source, not by hand.
- **Licence first.** Most recitations and KFGQPC files are CC BY-NC-ND (credit, non-commercial, no edits). Tafsir Center / IslamHouse are CC BY-ND. Some entries say "not stated": treat as all rights reserved and ask the owner. See decision-guide §10.
- **Credit every source in the product** (publisher, licence, version) on an "About sources" screen.
- **Prefer the original publisher** over a re-host. If the original site is down, use the official Fanar mirror and say so.
- **Match data versions:** page fonts need the word codes of the same layout version; word timings need the same recording and the same word segmentation as the display.
- Don't promise features of beta projects (QUD Universal Data library/API, quran.tech beta) as available without checking their page.

## Quick start answers

- Play one ayah with no surah download: Fanar `GET https://api.cms.itqan.dev/recitations/{id}/ayah/2:255/` → `audio_url`, `duration_ms`. Range with offsets: `/recitations/{id}/2/range/?from=1&to=5`. Recitation ids are in fanar-cms-catalog.md. Open content needs no key.
- Word-by-word highlighting: QUD Universal Audio timings, or QUL segments; your own audio → QUD Aligner API (no key).
- Exact Madinah pages: KFGQPC vectors / quran-svg / QUL layouts + page fonts.
- Translations: QuranEnc API (open, no key) or Quran Foundation Content API v4 (OAuth2 client credentials).
