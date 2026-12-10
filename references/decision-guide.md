# Decision guide — pick sources by what you are building

Every option below is from the three trusted sources (Quran Tech Directory, Itqan Fanar CMS, QUD) unless marked. Where several providers do the same job, all are listed so the builder chooses. Details and links: directory-catalog.md, fanar-cms-catalog.md, qud.md.

## 0. First questions to ask the user (round 1 of the grill — see grill.md)
1. Platform: web, iOS, Android, Flutter, React Native, backend/research?
2. Riwayah: Hafs only, or Warsh/Qalun/others? (Changes text, fonts, ayah numbering, audio.)
3. Display: live text, exact printed Madinah pages, or page images?
4. Audio: which reciters; whole surah, single ayah, or word highlighting?
5. Extras: tafsir, translations (which languages), tajweed colouring, search, i'rab/morphology?
6. Commercial or free/waqf? Most recitations and KFGQPC assets are **non-commercial, no-derivatives**.
7. Online API or offline bundle?

## 1. Quran text (المتن)
- **King Fahd Complex (KFGQPC)** — the original source of Madinah Mushaf text + Unicode font per riwayah (Hafs, Warsh, Qalun, Shu'bah, al-Duri, al-Susi, al-Bazzi). Directory: "KFGQPC Qira'at Fonts", "Madinah Mushaf – Al-Bazzi". Mirror with API & clear licence: Fanar CMS (same files).
- **QUD Universal Data (beta)** — all 8 riwayat in one hash-verified model with cross-riwayah word mapping.
- **Tanzil** (tanzil.net) — long-standing verified Unicode text, several scripts.
- **Quran Foundation Content API v4** (Quran.com) — text + everything else via one API (OAuth2 client credentials, key at dev-console.quran.foundation).
- Rule: never type or generate Quran text with an AI model. Load it from a source above, keep the source/version, and verify it (hash).

## 2. Showing the mushaf (عرض المصحف)
- Exact printed pages as vectors: **KFGQPC Madinah Mushaf Digital** (dm.qurancomplex.gov.sa, 5 riwayat; also on Fanar), **quran-svg** (directory, now github.com/quran-ws/quran-svg, ayah positions mapped).
- Layout data + page fonts: **QUL Mushaf layouts** (qul.tarteel.ai/mushaf_layouts). Page fonts need their matching word codes from the same version; keep readable text separately for search and screen readers.
- Ready components: **quran-ios (QuranEngine)** Apache-2.0, **quran_android** GPL-3.0, **MushafImad** (Swift/Kotlin/Flutter packages), **quran.com-frontend-next** (MIT, Next.js).
- Embedding KFGQPC publications in a page: "KFGQPC Publications Embed Service" (iframe).

## 3. Recitation audio (التلاوات)
- **Fanar CMS API** — 77 licensed recitations (Saudi Center for Recitations, Tahbeer ten qira'at, Quran Qiraat 23 riwayat, Mknoon, Egyptian Supreme Council radio mushafs). Single-ayah clip and ayah-range clip endpoints with timings. Licence CC BY-NC-ND.
- **QUD Universal Audio** — largest unified catalog with reviewed ayah/word/letter timings.
- **Quran Foundation** — audio via Content API; audio.quran.com repo.
- Play a single ayah: Fanar `/recitations/{id}/ayah/{s}:{a}/` or a range clip, or seek inside the surah file with timings. For reciters with echo, play one range clip, not separate ayah files.

## 4. Timings & highlighting (التوقيتات)
- Ayah timings: Fanar recitation tracks (`ayahs_timings`).
- Word/letter timings: **QUD Universal Audio** (reviewed), **QUL** segments (qul.tarteel.ai/docs/with-segments).
- Your own recording: **QUD Aligner** API (no key).
- Match timings to the exact same recording and the same word segmentation as your display; same reciter name is not enough.

## 5. Tafsir (التفسير)
- Arabic, from the owners: Fanar — Tafsir Center (al-Tabari, Ibn Kathir, al-Sa'di, al-Baghawi; CC BY-ND), Dar Al-Mukhtasar (Al-Mukhtasar 6th & 7th ed., surah objectives, benefits), Miqra (Al-Jami' Al-Wajeez + surah sciences, asbab al-nuzul), KFGQPC (Tafseer Muyassar, Ghareeb Muyassar).
- Via APIs: Quran Foundation (al-Qurtubi, al-Wasit, al-Baghawi + Urdu/Bengali/English/Kurdish tafsirs), QuranEnc (al-Sa'di + its translations into 6 languages, open API), Surah App API (Ibn Kathir abridged, asbab al-nuzul study, Makki/Madani, ayah counting books), Dorar (tafsir encyclopedia, approved token, strict attribution).

## 6. Translations (ترجمات المعاني)
- 82 languages in the directory; 38 have 2+ options. Main providers: **QuranEnc** (open API, translators supervised, keep the source header), **Quran Foundation** (Content API). Fanar: IslamHouse English/French (CC BY-ND).
- Licences differ per translation; Quran Foundation entries often say "not stated, rights with author/publisher".

## 7. Tajweed (التجويد)
- Rules as data: **QUD Phonemizer** (Hafs + Warsh, rule tied to letters and sound), **quran-tajweed** (quran-ws, specialist-reviewed), **tajweed-engine** (182 rules, now quran-ws).
- Explanations: KFGQPC Tajweed Muyassar (Fanar), Dar Al-Qiblatayn per-word rulings (Fanar), Ahmad Al-Tawil per-ayah (Surah App API). QUL tajweed annotation tool.

## 8. Fonts (الخطوط)
- KFGQPC Qira'at fonts and Arabic fonts library (fonts.qurancomplex.gov.sa). Check with QUL "Text and Font Compatibility Checker" and "Compare fonts" that your text and font versions match.

## 9. Search, linguistics, datasets
- Search engines: Alfanous, Othman, Quranic Search v2, Kalimat (free personal API), Quran Analysis, semantic "Quranic".
- Linguistics: Surah App i'rab (ayah/word), morphology, qira'at explanation; QUL dependency graphs, concordance, transliteration.
- Datasets: AQQAC/QQAC Q&A, Quranic questions resources, quran-json.

## 10. Licensing checklist (before shipping)
- CC BY-NC-ND (most Fanar recitations, KFGQPC): credit the publisher, no commercial use, no edits (no cutting/remixing unless the publisher's own clips).
- CC BY-ND (Tafsir Center, IslamHouse): commercial OK, credit, no edits.
- QuranEnc: free to republish, keep the source header in files.
- Dorar: token by approval, attribute "Dorar Al-Saniyyah" + clickable link, 60 req/min.
- Quran Foundation: OAuth2 app; content rights per author.
- "Not stated / all rights reserved" (KFGQPC site, many tafsirs): ask the owner for commercial use.
- Show credits in the app (an "About sources" screen listing publisher, licence, version).
