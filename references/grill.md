# Grill the user before building (الاستجواب قبل البناء)

Adapted from Matt Pocock's `grilling` skill (MIT): https://github.com/mattpocock/skills

A Quran project goes wrong when choices are assumed: the wrong riwayah, a recitation the licence doesn't allow, page fonts that don't match the text. So settle every decision with the user before picking sources or writing code.

## How
1. Treat the project as a **decision tree**: each answer opens the questions that depend on it (riwayah → fonts, ayah numbering, audio; commercial → which recitations and tafsirs are allowed).
2. Ask in **rounds**. Each round asks only the questions you can ask now without guessing earlier answers. Round 1 = decision-guide.md §0. Max ~5 questions per round.
3. Number questions across rounds (Q1, Q2 … Q6) and give your **recommended answer + a one-line why** for each, worded so "yes" accepts it:

   ❓ **Q2 - Riwayah**: Hafs only, or also Warsh/Qalun?
   ➡️ Hafs only for v1: every source supports it; Warsh changes text, fonts, ayah numbering and audio.

4. **Facts are your job, decisions are the user's.** Look up licences, API limits, whether a reciter has timings, yourself (catalogs, live APIs, Itqan MCP). Open each round with the facts you found.
5. Turn hard constraints into questions with options, never silent assumptions: licences (CC BY-NC-ND = no commercial use, no edits), paid or keyed APIs, beta projects. If a new fact changes an earlier answer, say so ("⚠️ this changes Q4").
6. End each round with a 📌 line listing skipped or parked questions.
7. Done when nothing is left assumed. Send the **whole agreed plan** in one message (sources per feature with licence, credits screen, open items), ask "shared understanding? yes → I start", and don't build before that yes.

## Branches to cover
- Platform & stack, offline vs online, app size limits.
- Riwayah(s) and ayah-numbering system.
- Mushaf display: live text vs exact pages; font/layout version.
- Audio: reciters, whole surah vs ayah vs range, timings level (ayah/word/letter), echo-safe playback.
- Tafsir & translations: which, from which publisher, licence fits the product.
- Tajweed colouring, search, i'rab/morphology.
- Commercial, free or waqf; who signs off on licences; credits screen.
- Text verification: source + version + hash check before release.
