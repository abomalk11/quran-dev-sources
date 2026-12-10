# quran-dev-sources

<div dir="rtl">

## مصادر رسمية وموثوقة لبناء تطبيقات ومواقع القرآن

هذي **مهارة (Skill)** لوكلاء البرمجة بالذكاء الاصطناعي مثل Claude Code وCodex وGemini وغيرها. لما تبي تسوي تطبيق أو موقع قرآني، تعطي الوكيل هذي المهارة، وهو يختار لك مصادر رسمية وموثوقة بدل ما يخترع أو ينسخ من مصادر مجهولة.

### وش فيها؟
- **٣٤٩ مصدر موثوق ورسمي**.
- كل مصدر معه رابطه، وواجهته البرمجية (API)، وترخيصه، وطريقة استخدامه.
- إذا فيه أكثر من جهة تقدم نفس الشي، مثل ترجمتين لنفس اللغة أو تفسير من ناشرين، تلقاها كلها وتختار اللي يناسبك.
- يستجوبك قبل ما يبدأ (Grill me): أسئلة على جولات، مع كل سؤال اقتراحه وسببه، لين ما يبقى شي مفترض.
- دليل اختيار يسألك أول: وش المنصة؟ وش الرواية؟ تبي تلاوات؟ تجاري ولا وقفي؟ وبعدها يرشح لك المصادر.
- قواعد ملزمة: لا يكتب الذكاء الاصطناعي نص القرآن من عنده أبد، ويتأكد من الترخيص، ويذكر المصادر داخل التطبيق.

### المصادر
1. **دليل التقنيات القرآنية**: [beta.quran.tech](https://beta.quran.tech)، من مجتمع إتقان.
2. **منصة فنار من إتقان**: [cms.itqan.dev](https://cms.itqan.dev)، فيها محتوى الناشرين بتراخيص واضحة.
3. **QUD**: [qud.dev](https://qud.dev)، فيها بيانات وتوقيتات ومحاذاة وتجويد مفتوحة.
4. **مجتمع إتقان عبر MCP**: [community.itqan.dev](https://community.itqan.dev/d/998)، تجارب المطورين ونقاشاتهم.

### طريقة الاستخدام
انسخ المجلد إلى مجلد المهارات عند الوكيل اللي تستخدمه (الأوامر تحت). بعدها قل له مثلًا: «أبي تطبيق مصحف برواية حفص فيه تلاوات وتفسير».

</div>

---

## Official, vetted sources for building Quran apps and websites

An **agent skill** for AI coding agents (Claude Code, Codex, Gemini CLI, Hermes, Cursor and others). Give it to your agent when building a Quran app or website. The agent then picks official, trusted sources and doesn't invent Quran text or pull it from unknown places.

### What's inside
- **349 trusted, official sources.**
- **Details for every source:** link, API, licence and how to access it.
- **Alternatives kept.** When several providers offer the same thing (two Urdu translations, Ibn Kathir from two publishers), all are listed so you can choose.
- **Grill first.** Before choosing anything, the agent asks rounds of numbered questions, each with its recommendation and why, until nothing is assumed. Then it sends the agreed plan and waits for your yes.
- **Decision guide.** The agent asks first about platform, riwayah, display, audio, extras and commercial or free use, then recommends sources.
- **Hard rules:**
  - Never let an AI write or "fix" Quran text.
  - Check the licence first.
  - Prefer the original publisher.
  - Credit every source in the app.

### Sources
1. **Quran Tech Directory:** [beta.quran.tech](https://beta.quran.tech), Itqan's vetted catalog.
2. **Itqan Fanar CMS:** [cms.itqan.dev](https://cms.itqan.dev), publisher content with explicit licences and an open API.
3. **QUD:** [qud.dev](https://qud.dev). Universal Data, Aligner, Universal Audio and Phonemizer.
4. **Itqan Community MCP:** [announcement](https://community.itqan.dev/d/998). Real builders' experience, searchable by your agent.

### Install

```bash
git clone https://github.com/abomalk11/quran-dev-sources.git

# Claude Code
cp -r quran-dev-sources ~/.claude/skills/

# Codex
cp -r quran-dev-sources ~/.codex/skills/

# Hermes Agent
cp -r quran-dev-sources ~/.hermes/skills/

# Other agents: copy into their skills folder, or point them at SKILL.md
```

Optionally, connect the Itqan community MCP. This works in Claude Code:

```bash
claude mcp add --transport http itqan https://community.itqan.dev/api/mcp
```

### Files

| File | What it is |
|---|---|
| `SKILL.md` | Entry point: workflow and hard rules |
| `references/grill.md` | Grill the user with questions before choosing sources |
| `references/decision-guide.md` | What to ask, what to pick, licence checklist |
| `references/directory-catalog.md` | 251 Quran Tech Directory entries by type |
| `references/fanar-cms-catalog.md` | 98 Fanar assets (recitations with API ids, tafsir, mushaf) |
| `references/qud.md` | QUD projects and APIs |
| `references/itqan-community-mcp.md` | Connecting and using the community MCP |
| `data/catalog-2026-12-07.json` | Everything above, machine-readable |
| `scripts/refresh_catalog.py` | Pull the live catalogs again (Python stdlib only) |

### Keep it fresh
The catalogs change often. This repo is a snapshot from **2026-12-07**. Before you ship, check the live entry, or run:

```bash
python3 scripts/refresh_catalog.py ./live
```

### Licence
The files written for this repo are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Quran content and data from each listed source keep **their own licences**. Many are CC BY-NC-ND, so read each one before you use it.

All credit for the sources goes to their publishers: Itqan, King Fahd Glorious Quran Printing Complex, QUD, Quran Foundation, QuranEnc, Tafsir Center and the others listed in the catalogs.
