# Quran Tech Directory catalog (beta.quran.tech) — deduplicated

Source: https://beta.quran.tech (Itqan). Live API: `https://quran-tech-beta-api.itqan.dev/api/resources?limit=100&page=1&depth=1&where[status][equals]=published`
Snapshot: 256 published entries, 5 removed as exact copies (see duplicates.md) → 251 listed here.
Entries from different publishers that cover the same thing (e.g. two Urdu translations, two Ibn Kathir editions) are ALL kept: pick by licence, access and fit.

Fields: publisher · licence · auth · access links. `verified_on` = date Itqan checked the entry.

## Mushaf text, pages & display (المصحف) — 7

- **Mukhtasar Al-Fawa'id** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Benefits derived from the ayahs, arranged by mushaf page.
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/page/fawaed-page/1
  - Docs: https://dev.surahapp.com/api/docs/
- **KFGQPC Publications Embed Service** — King Fahd Glorious Quran Printing Complex (KFGQPC)
  - Embed the Complex's mushafs, translations of meanings and tafsir books in any website via an iframe page viewer (flipbook).
  - riwayah: Hafs from Asim, Warsh from Nafi, Qalun from Nafi, Shu'bah from Asim, Al-Duri from Abu Amr, Al-Susi from Abu Amr · licence: Not explicitly stated (all rights reserved to the Complex) · auth: No registration required
  - API: https://qurancomplex.gov.sa/isdarat-hafs/
  - Sample: https://qurancomplex.gov.sa/isdarat-hafs/#flipbook-df_11311/1/
  - Docs: https://qurancomplex.gov.sa/embed-isdarat/
- **Madinah Mushaf Digital (vector print files)** — King Fahd Glorious Quran Printing Complex (KFGQPC)
  - Madinah Mushaf pages as high-resolution vector graphics for printing and design work, in five riwayat.
  - riwayah: Hafs from Asim, Warsh from Nafi, Qalun from Nafi, Shu'bah from Asim, Al-Duri from Abu Amr · licence: Not explicitly stated (all rights reserved to the Complex) · auth: No registration required (direct download)
  - Site: https://dm.qurancomplex.gov.sa
- **quran-ios (QuranEngine)** — Quran Foundation – Quran.com
  - An open iOS library containing about 99% of the Quran.com iOS app's code, a foundation for building Quranic apps: bookmarks, recitations, offline use.
  - licence: Apache-2.0 · attribution: Per the Apache-2.0 license
  - Docs: https://github.com/quran/quran-ios
- **quran_android** — Quran Foundation – Quran.com
  - A mushaf app with a recitation player for Android phones and tablets.
  - riwayah: Hafs from Asim, Qalun from Nafi (mushaf images) · licence: GPL-3.0 (code); data under its authors' licenses, typically CC BY-NC-ND · attribution: Code modifications must be published openly under GPL-3; non-profit use is requested
  - Docs: https://github.com/quran/quran_android
- **Tanzil** — RATQ
  - Tanzil is a Quranic project launched in 2007 to produce a highly verified Unicode Quran text for use in Quranic websites and applications. Provides standard Unicode Quran text in multiple scripts (Uthmani, Simple Clean) along with translations, searchability, complete pause marks, and options for di
  - Docs: https://tanzil.net/
- **Mushaf layouts** — Tarteel AI – Quranic Universal Library (QUL)
  - Review and correct mushaf page layout data (15 and 16 lines, Madinah editions V1 and V2, IndoPak…) to render pages like the printed mushaf.
  - riwayah: Hafs from Asim · licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/mushaf_layouts
  - Download: https://qul.tarteel.ai/resources/mushaf-layout

## Fonts (الخطوط) — 4

- **KFGQPC Arabic Fonts Library** — King Fahd Glorious Quran Printing Complex (KFGQPC)
  - 22 Arabic computer fonts produced by the Complex: Naskh (Uthman Taha), Kufi, Kingdom font, screen font, decorative, Jalil and others.
  - licence: Not explicitly stated (all rights reserved to the Complex) · auth: No registration required (direct download)
  - Site: https://fonts.qurancomplex.gov.sa
- **KFGQPC Qira'at Fonts** — King Fahd Glorious Quran Printing Complex (KFGQPC)
  - Madinah Mushaf fonts for several riwayat plus the Hafs Nastaliq font, within the Complex's font library.
  - riwayah: Hafs from Asim, Warsh from Nafi, Qalun from Nafi, Al-Duri from Abu Amr, Al-Susi from Abu Amr, Shu'bah from Asim, Al-Bazzi from Ibn Kathir, Hafs from Asim (Nastaliq) · licence: Not explicitly stated (all rights reserved to the Complex) · auth: No registration required (direct download)
  - Site: https://fonts.qurancomplex.gov.sa/ten-readings
- **Compare fonts** — Tarteel AI – Quranic Universal Library (QUL)
  - Compare two builds of a font to see what changed before publishing an update.
  - licence: Code: MIT; data: varies by resource and author · auth: No registration required (as shown on the page) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/compare-font
  - Download: https://qul.tarteel.ai/resources/font
- **Text and Font Compatibility Checker** — Tarteel AI – Quranic Universal Library (QUL)
  - Analyze the Unicode values of Quranic text and preview it in all available fonts.
  - licence: Code: MIT; data: varies by resource and author · auth: No registration required (as shown on the page) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/community/chars_info
  - Download: https://qul.tarteel.ai/resources/font

## Recitation audio & timings (التلاوات) — 5

- **audio.quran.com** — Quran Foundation – Quran.com
  - A platform for streaming Quran recitations (quranicaudio.com) with companion mobile apps.
  - Docs: https://github.com/quran/audio.quran.com
- **Ayah audio cutter** — Tarteel AI – Quranic Universal Library (QUL)
  - Extract ayah audio from a full-surah file for selected reciters, by generating ready-made FFmpeg commands.
  - licence: Code: MIT; data: varies by resource and author · auth: No registration required (as shown on the page) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/gapless-ayah-extractor
  - Download: https://qul.tarteel.ai/resources/recitation
- **Ayah audio segments** — Tarteel AI – Quranic Universal Library (QUL)
  - Create word-by-word timestamps for ayah-by-ayah recitation audio files.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/ayah_audio_files
  - Download: https://qul.tarteel.ai/resources/recitation
- **Compare audio** — Tarteel AI – Quranic Universal Library (QUL)
  - Compare audio recitations.
  - licence: Code: MIT; data: varies by resource and author · auth: No registration required (as shown on the page) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/compare-audio
  - Download: https://qul.tarteel.ai/resources/recitation
- **Surah audio segments** — Tarteel AI – Quranic Universal Library (QUL)
  - Create word-by-word timestamps for full-surah recitation audio files.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/surah_audio_files
  - Download: https://qul.tarteel.ai/resources/recitation

## Audio lists (الصوتيات) — 1

- **Quranic Word-Level Audio Resources** — RATQ
  - A curated list of solutions providing Quran recitation segmented at the individual word level, enabling precise synchronization between text and audio. Covers standalone word-level audio datasets, APIs providing word-level timestamps, and alignment/AI-based tools. Useful for Quran learning apps, wor

## Tafsir (التفسير) — 27

- **Morphology (Tasreef) of Quran words** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Morphological derivation (tasrif) of every word in the Quran (singular, plural, pattern…).
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/word/word-tasreef/1/1/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Sahih Asbab Al-Nuzul – Hadith study** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Sahih Asbab al-Nuzul by Ibrahim Muhammad al-Ali, foreword by Salah al-Khalidi, Dar al-Qalam, 1st ed. 1424 AH, with numbering matching the print edition.
  - riwayah: Hafs from Asim (ayah text in the response, Uthmani script) · auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/aya/ayat-nozool/2/115
  - Docs: https://dev.surahapp.com/api/docs/
- **Tafsir Ibn Kathir (Dar Ibn al-Jawzi ed.)** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Tafsir al-Quran al-Azim by Ibn Kathir, edited (tahqiq) by Abu Ishaq al-Huwayni and abridged by Prof. Hikmat Bashir Yasin, Dar Ibn al-Jawzi edition.
  - riwayah: Hafs from Asim (ayah text in the response, Uthmani script) · auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/aya/tafsir-katheer/1/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Dorar Tafseer Encyclopedia API** — Dorar Al-Saniyyah Foundation
  - Text search in the Dorar Al-Saniyyah Tafsir Encyclopedia, filterable by surah and content type: ayah tafsir, gharib words, mushkil al-i'rab, rhetoric, benefits and more.
  - licence: Exclusive property of Dorar Al-Saniyyah; use subject to the terms of service (https://dorar.net/api-services/terms) · auth: Bearer Token; granted after a manually reviewed request (entity, contact, purpose, and allowing review of the work before publishing) · attribution: Clearly attribute the text to "Dorar Al-Saniyyah" and show the url field link as clickable to the end user
  - API: https://dorar.net/api/v1
  - Sample: GET https://dorar.net/api/v1/tafseer/search?q=النية&limit=1 (with header Authorization: Bearer <token>)
  - Docs: https://dorar.net/api-services/tafseer
  - Get key: https://dorar.net/api-services/request
- **Indonesian Translation - Tafsir Al-Saadi** — Encyclopedia of the Noble Quran (QuranEnc.com)
  - Translation of Al-Saadi's Tafsir into Indonesian.
  - licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not publis · auth: Not required (open; we tested without a key) · attribution: Download files include a source information header with an explicit request not to remove it
  - API: https://quranenc.com/api/v1
  - Sample: https://quranenc.com/api/v1/tafsir/aya/indonesian_saadi/2/10
  - Docs: https://quranenc.com/en/home/api
  - Site: https://quranenc.com/en/browse/indonesian_saadi
- **Persian Translation - As-Saadi's Tafsir** — Encyclopedia of the Noble Quran (QuranEnc.com)
  - Translation of Al-Saadi's Tafsir into Persian.
  - licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not publis · auth: Not required (open; we tested without a key) · attribution: Download files include a source information header with an explicit request not to remove it
  - API: https://quranenc.com/api/v1
  - Sample: https://quranenc.com/api/v1/tafsir/aya/persian_saadi/2/10
  - Docs: https://quranenc.com/en/home/api
  - Site: https://quranenc.com/en/browse/persian_saadi
- **Russian Translation - Tafsir Al-Saadi** — Encyclopedia of the Noble Quran (QuranEnc.com)
  - Translation of Al-Saadi's Tafsir into Russian.
  - licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not publis · auth: Not required (open; we tested without a key) · attribution: Download files include a source information header with an explicit request not to remove it
  - API: https://quranenc.com/api/v1
  - Sample: https://quranenc.com/api/v1/tafsir/aya/russian_saadi/2/10
  - Docs: https://quranenc.com/en/home/api
  - Site: https://quranenc.com/en/browse/russian_saadi
- **Swahili Translation - Tafsir Al-Saadi** — Encyclopedia of the Noble Quran (QuranEnc.com)
  - Translation of Al-Saadi's Tafsir into Swahili.
  - licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not publis · auth: Not required (open; we tested without a key) · attribution: Download files include a source information header with an explicit request not to remove it
  - API: https://quranenc.com/api/v1
  - Sample: https://quranenc.com/api/v1/tafsir/aya/swahili_saadi/2/10
  - Docs: https://quranenc.com/en/home/api
  - Site: https://quranenc.com/en/browse/swahili_saadi
- **Tafsir Al-Saadi - Abdul Rahman ibn Nasir Al-Saadi** — Encyclopedia of the Noble Quran (QuranEnc.com)
  - Taysir al-Karim al-Rahman fi Tafsir Kalam al-Mannan.
  - licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not publis · auth: Not required (open; we tested without a key) · attribution: Download files include a source information header with an explicit request not to remove it
  - API: https://quranenc.com/api/v1
  - Sample: https://quranenc.com/api/v1/tafsir/aya/arabic_saadi/2/10
  - Docs: https://quranenc.com/en/home/api
  - Site: https://quranenc.com/en/browse/arabic_saadi
- **Turkish Translation - Tafsir Al-Saadi** — Encyclopedia of the Noble Quran (QuranEnc.com)
  - Translation of Al-Saadi's Tafsir into Turkish.
  - licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not publis · auth: Not required (open; we tested without a key) · attribution: Download files include a source information header with an explicit request not to remove it
  - API: https://quranenc.com/api/v1
  - Sample: https://quranenc.com/api/v1/tafsir/aya/turkish_saadi/2/10
  - Docs: https://quranenc.com/en/home/api
  - Site: https://quranenc.com/en/browse/turkish_saadi
- **Urdu Translation - Tafsir Al-Saadi** — Encyclopedia of the Noble Quran (QuranEnc.com)
  - Translation of Al-Saadi's Tafsir into Urdu.
  - licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not publis · auth: Not required (open; we tested without a key) · attribution: Download files include a source information header with an explicit request not to remove it
  - API: https://quranenc.com/api/v1
  - Sample: https://quranenc.com/api/v1/tafsir/aya/urdu_saadi/2/10
  - Docs: https://quranenc.com/en/home/api
  - Site: https://quranenc.com/en/browse/urdu_saadi
- **Al-Qurtubi (Arabic)** — Quran Foundation – Quran.com
  - Al-Qurtubi in Arabic (Qurtubi), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/90/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/ar-tafseer-al-qurtubi
  - Get key: https://dev-console.quran.foundation/projects/new
- **Al-Tafsir al-Wasit (Tantawi) (Arabic)** — Quran Foundation – Quran.com
  - Al-Tafsir al-Wasit (Tantawi) in Arabic (Waseet), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/93/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/ar-tafsir-al-wasit
  - Get key: https://dev-console.quran.foundation/projects/new
- **Bayan ul Quran (Urdu)** — Quran Foundation – Quran.com
  - Bayan ul Quran in Urdu (Dr. Israr Ahmad), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/159/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/tafsir-bayan-ul-quran
  - Get key: https://dev-console.quran.foundation/projects/new
- **Fi Zilal al-Quran (Urdu)** — Quran Foundation – Quran.com
  - Fi Zilal al-Quran in Urdu (Sayyid Ibrahim Qutb), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/157/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/tafsir-fe-zalul-quran-syed-qatab
  - Get key: https://dev-console.quran.foundation/projects/new
- **Ibn Kathir (Abridged) (English)** — Quran Foundation – Quran.com
  - Ibn Kathir (Abridged) in English (Hafiz Ibn Kathir), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/169/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/en-tafisr-ibn-kathir
  - Get key: https://dev-console.quran.foundation/projects/new
- **Ma'arif al-Qur'an (English)** — Quran Foundation – Quran.com
  - Ma'arif al-Qur'an in English (Mufti Muhammad Shafi), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/168/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/en-tafsir-maarif-ul-quran
  - Get key: https://dev-console.quran.foundation/projects/new
- **Rebar Kurdish Tafsir (Kurdish)** — Quran Foundation – Quran.com
  - Rebar Kurdish Tafsir in Kurdish (Rebar Kurdish Tafsir), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/804/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/kurd-tafsir-rebar
  - Get key: https://dev-console.quran.foundation/projects/new
- **Tafseer Al-Baghawi (Arabic)** — Quran Foundation – Quran.com
  - Tafseer Al-Baghawi in Arabic (Baghawy), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/94/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/ar-tafsir-al-baghawi
  - Get key: https://dev-console.quran.foundation/projects/new
- **Tafseer ibn Kathir (Bengali)** — Quran Foundation – Quran.com
  - Tafseer ibn Kathir in Bengali (Tawheed Publication), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/164/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/bn-tafseer-ibn-e-kaseer
  - Get key: https://dev-console.quran.foundation/projects/new
- **Tafsir Abu Bakr Zakaria (Bengali)** — Quran Foundation – Quran.com
  - Tafsir Abu Bakr Zakaria in Bengali (King Fahd Quran Printing Complex), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/166/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/bn-tafsir-abu-bakr-zakaria
  - Get key: https://dev-console.quran.foundation/projects/new
- **Tafsir Ahsanul Bayaan (Bengali)** — Quran Foundation – Quran.com
  - Tafsir Ahsanul Bayaan in Bengali (Bayaan Foundation), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/165/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/bn-tafsir-ahsanul-bayaan
  - Get key: https://dev-console.quran.foundation/projects/new
- **Tafsir Fathul Majid (Bengali)** — Quran Foundation – Quran.com
  - Tafsir Fathul Majid in Bengali (AbdulRahman Bin Hasan Al-Alshaikh), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/381/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/tafisr-fathul-majid-bn
  - Get key: https://dev-console.quran.foundation/projects/new
- **Tafsir Ibn Kathir (Urdu)** — Quran Foundation – Quran.com
  - Tafsir Ibn Kathir in Urdu (Hafiz Ibn Kathir), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/160/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/tafseer-ibn-e-kaseer-urdu
  - Get key: https://dev-console.quran.foundation/projects/new
- **Tazkir ul Quran (Urdu)** — Quran Foundation – Quran.com
  - Tazkir ul Quran in Urdu (Maulana Wahid Uddin Khan), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/818/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/tazkiru-quran-ur
  - Get key: https://dev-console.quran.foundation/projects/new
- **Tazkirul Quran (English)** — Quran Foundation – Quran.com
  - Tazkirul Quran in English (Maulana Wahid Uddin Khan), available through the Quran.com Content API.
  - riwayah: Hafs from Asim · licence: Not stated; text rights belong to its author or publisher · auth: OAuth2 client_credentials with the content scope; headers x-auth-token and x-client-id
  - API: https://apis.quran.foundation/content/api/v4
  - Sample: GET https://apis.quran.foundation/content/api/v4/tafsirs/817/by_ayah/1:1
  - Docs: https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/content-apis/
  - Site: https://quran.com/al-fatihah/1/tafsirs/tazkirul-quran-en
  - Get key: https://dev-console.quran.foundation/projects/new
- **Ayah tafsir proofreading** — Tarteel AI – Quranic Universal Library (QUL)
  - Proofread ayah tafsirs in multiple languages and suggest corrections.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/tafsir_proofreadings
  - Download: https://qul.tarteel.ai/resources/tafsir

## Translations of meanings (ترجمات المعاني) — 160

### (tools) — 2 options
- **Word by Word translation** — Tarteel AI – Quranic Universal Library (QUL) · licence: Code: MIT; data: varies by resource and author · Docs: https://qul.tarteel.ai/docs · Site: https://qul.tarteel.ai/word_translations/select_resource
- **Ayah translation proofreading** — Tarteel AI – Quranic Universal Library (QUL) · licence: Code: MIT; data: varies by resource and author · Docs: https://qul.tarteel.ai/docs · Site: https://qul.tarteel.ai/translation_proofreadings

### Afar
- **Afar Translation - Mahmoud Abdulqader Hamza** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/afar_hamza/1/1

### Akan (Asante)
- **Akan Translation (Asante) - Harun Ismail** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/asante_harun/1/1

### Albanian — 4 options
- **Albanian translation – Albanian Translation (Sherif Ahmeti)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=89
- **Albanian translation – Albanian** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=47
- **Albanian Translation - Hassan Nahi** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/albanian_nahi/1/1
- **Albanian Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/albanian_rwwad/1/1

### Amazigh (Berber)
- **Amazigh (Berber) translation – Ramdane At Mansour** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=236

### Amharic — 2 options
- **Amharic Translation - Muhammad Sadiq** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/amharic_sadiq/1/1
- **Amharic Translation - Africa Academy** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/amharic_zain/1/1

### Assamese
- **Assamese Translation - Rafiqul Islam Habibur-Rahman** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/assamese_rafeeq/1/1

### Azerbaijani — 2 options
- **Azerbaijani translation – Azerbaijani** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=23
- **Azerbaijani Translation - Ali Khan Musayev** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/azeri_musayev/1/1

### Bambara
- **Bambara translation – Suliman Kanti** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=795

### Bengali — 4 options
- **Bengali translation – Dr. Abu Bakr Muhammad Zakaria** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=213
- **Bengali translation – Rawai Al-bayan** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=162
- **Bengali translation – Sheikh Mujibur Rahman** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=163
- **Bengali translation – Taisirul Quran** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=161

### Bosnian — 4 options
- **Bosnian translation – Besim Korkut** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=126
- **Bosnian translation – Dar Al-Salam Center** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=214
- **Bosnian Translation - Muhammad Mahanovic** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/bosnian_mihanovich/1/1
- **Bosnian Translation - Rowwad Translation Centre** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/bosnian_rwwad/1/1

### Bulgarian
- **Bulgarian translation – Tzvetan Theophanov** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=237

### Chechen
- **Chechen translation – Magomed Magomedov** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=106

### Chinese — 2 options
- **Chinese Translation - Muhammad Makeen** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/chinese_makin/1/1
- **Chinese Translation - Muhammad Suleiman** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/chinese_suliman/1/1

### Croatian
- **Croatian Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/croatian_rwwad/1/1

### Czech
- **Czech translation – Czech** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=26

### Dari
- **Dari translation – Mawlawi Muhammad Anwar Badkhashani** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=785

### Divehi (Maldivian) — 2 options
- **Divehi (Maldivian) translation – Abu Bakr Ibrahim Ali (Bakurube)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=840
- **Divehi (Maldivian) translation – Office of the president of Maldives** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=86

### Dutch — 3 options
- **Dutch translation – Sofian S. Siregar** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=144
- **Dutch translation – Malak Faris Abdalsalaam** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=235
- **Dutch Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/dutch_center/1/1

### English — 10 options
- **English translation – Transliteration** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=57
- **English translation – A. Yusuf Ali** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=22
- **English translation – M. Pickthall** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=19
- **English translation – A. Maududi (Tafhim commentary)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=95
- **English translation – T. Usmani** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=84
- **English translation – Fadel Soliman, Bridges’ translation** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=149
- **English translation – M.A.S. Abdel Haleem** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=85
- **English Translation - Hilali and Khan** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/english_hilali_khan/1/1
- **English Translation - Noor International Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/english_saheeh/1/1
- **English Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/english_rwwad/1/1

### Filipino (Bisayan)
- **Filipino Translation (Bisayan) - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/bisayan_rwwad/1/1

### Filipino (Maguindanaon)
- **Filipino Translation (Maguindanaon) - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/maguindanao_rwwad/1/1

### Finnish
- **Finnish translation – Finnish** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=30

### French — 3 options
- **French translation – Muhammad Hamidullah** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=31
- **French translation - Noor International Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/french_montada/1/1
- **French Translation - Rachid Maach** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/french_rashid/1/1

### Fulani
- **Fulani Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/fulani_rwwad/1/1

### Ganda (Luganda)
- **Ganda (Luganda) translation – African Development Foundation** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=232

### German — 3 options
- **German translation – Abu Reda Muhammad ibn Ahmad** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=208
- **German Translation - Frank Bubenheim** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/german_bubenheim/1/1
- **German Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/german_rwwad/1/1

### Gujarati
- **Gujarati Translation - Rabella Al-Omari** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/gujarati_omari/1/1

### Hausa
- **Hausa Translation - Abu Bakr Jumi** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/hausa_gummi/1/1

### Hebrew
- **Hebrew translation – Dar Al-Salam Center** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=233

### Hindi
- **Hindi Translation - Azizul Haq Al-Omari** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/hindi_omari/1/1

### Indonesian — 3 options
- **Indonesian Translation - The Complex** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/indonesian_complex/1/1
- **Indonesian Translation - Ministry of Religious Affairs** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/indonesian_affairs/1/1
- **Indonesian Translation - Sabiq Company** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/indonesian_sabiq/1/1

### Italian — 2 options
- **Italian translation – Othman al-Sharif** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=209
- **Italian translation – Hamza Roberto Piccardo** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=153

### Japanese — 2 options
- **Japanese translation – Ryoichi Mita** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=35
- **Japanese Translation - Saeed Sato** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/japanese_saeedsato/1/1

### Kannada — 2 options
- **Kannada translation – Kannada Translation** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=771
- **Kannada Translation - Hamza Butur** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/kannada_hamza/1/1

### Kazakh — 2 options
- **Kazakh translation – Khalifah Altai** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=113
- **Kazakh translation – Khalifa Altay** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=222

### Khmer — 2 options
- **Khmer Translation - Islamic Community Development Association** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/khmer_cambodia/1/1
- **Khmer Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/khmer_rwwad/1/1

### Kinyarwanda
- **Kinyarwanda Translation - Rwanda Muslim Association** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/kinyarwanda_assoc/1/1

### Kirundi
- **Kirundi Translation - Yusuf Gahiti** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/ikirundi_gehiti/1/1

### Korean — 2 options
- **Korean translation – Hamed Choi** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=219
- **Korean translation – Korean** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=36

### Kurdish — 2 options
- **Kurdish translation – Burhan Muhammad-Amin** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=81
- **Kurdish Translation - Muhammad Salih Bamoki** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/kurdish_bamoki/1/1

### Kyrgyz
- **Kyrgyz Translation - Shamsuddin Hakimov** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/kyrgyz_hakimov/1/1

### Lingala
- **Lingala Translation - Mohammed Balangogo** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/lingala_zakaria/1/1

### Lithuanian
- **Lithuanian Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/lithuanian_rwwad/1/1

### Macedonian
- **Macedonian Translation - a group of Macedonian scholars** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/macedonian_group/1/1

### Malay
- **Malay translation – Abdullah Muhammad Basmeih** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=39

### Malayalam — 2 options
- **Malayalam translation – Muhammad Karakunnu and Vanidas Elayavoor** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=80
- **Malayalam Translation - Abdul Hamid Haidar and Kunhi Muhammad** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/malayalam_kunhi/1/1

### Maranao
- **Maranao translation – Maranao** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=38

### Marathi
- **Marathi translation – Muhammad Shafi’i Ansari** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=226

### Moore
- **Moore Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/moore_rwwad/1/1

### N'ko
- **N'ko Translation - Baba Mamadi** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/ankobambara_dayyan/1/1

### Nepali
- **Nepali translation – Ahl Al-Hadith Central Society of Nepal** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=108

### Norwegian
- **Norwegian translation – Norwegian** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=41

### Oromo — 2 options
- **Oromo Translation - Gali Ababor** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/oromo_ababor/1/1
- **Oromo Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/oromo_rwwad/1/1

### Pashto — 2 options
- **Pashto translation – Zakaria Abulsalam** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=118
- **Pashto Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/pashto_rwwad/1/1

### Persian — 2 options
- **Persian translation – Hussein Taji Kal Dari** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=29
- **Persian Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/persian_ih/1/1

### Polish
- **Polish translation – Józef Bielawski** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=42

### Portuguese — 2 options
- **Portuguese translation – Portuguese Translation (Samir El-Hayek)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=43
- **Portuguese Translation - Helmi Nasr** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/portuguese_nasr/1/1

### Punjabi
- **Punjabi Translation - Arif Haleem** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/punjabi_arif/1/1

### Romanian — 3 options
- **Romanian translation – Islamic and Cultural League** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=782
- **Romanian translation – Grigore** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=44
- **Romanian Translation - Islam4ro.com** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/romanian_project/1/1

### Russian — 3 options
- **Russian translation – Russian Translation (Elmir Kuliev)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=45
- **Russian translation – Abu Adel** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=79
- **Russian translation – Ministry of Awqaf, Egypt** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=78

### Serbian
- **Serbian Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/serbian_rwwad/1/1

### Sindhi
- **Sindhi translation – Taj Mehmood Amroti** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=238

### Sinhalese
- **Sinhalese Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/sinhalese_mahir/1/1

### Somali — 2 options
- **Somali translation – Mahmud Muhammad Abduh** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=46
- **Somali Translation - Abdullah Hasan Yaqoub** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/somali_yacob/1/1

### Spanish — 2 options
- **Spanish Translation - Noor International Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/spanish_montada_eu/1/1
- **Spanish Translation - Isa Garcia** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/spanish_garcia/1/1

### Spanish (Latin American)
- **Spanish Translation (Latin American) - issued by Noor International** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/spanish_montada_latin/1/1

### Swahili — 3 options
- **Swahili translation – Dr. Abdullah Muhammad Abu Bakr and Sheikh Nasir Khamis** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=231
- **Swahili Translation - Ali Mohsin Al-Barwani** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/swahili_barawani/1/1
- **Swahili Translation - Rowad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/swahili_rwwad/1/1

### Swedish — 2 options
- **Swedish translation – Knut Bernström** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=48
- **Swedish Translation - Rowad Translation** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/swedish_rwwad/1/1

### Tagalog — 2 options
- **Tagalog translation – Dar Al-Salam Center** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=211
- **Filipino Translation (Tagalog) - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/tagalog_rwwad/1/1

### Tajik — 3 options
- **Tajik translation – Tajik (AbdolMohammad Ayati)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=74
- **Tajik translation – Khawaja Mirof & Khawaja Mir** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=139
- **Tajiki Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/tajik_arifi/1/1

### Tamil — 4 options
- **Tamil translation – Jan Trust Foundation** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=50
- **Tamil Translation - Abdulhamid Baqawi** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/tamil_baqavi/1/1
- **Tamil Translation - Omar Sharif** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/tamil_omar/1/1
- **Tamil Translation - Omar Sharif - Abridged Version** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/tamil_omar_brief/1/1

### Tatar
- **Tatar translation – Tatar** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=53

### Telugu
- **Telugu Translation - Abdurrahim ibn Muhammad** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/telugu_muhammad/1/1

### Thai — 3 options
- **Thai translation – Thai Translation (King Fahad Quran Complex)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=51
- **Thai translation – Society of Institutes and Universities** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=230
- **Thai Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/thai_rwwad/1/1

### Turkish — 7 options
- **Turkish translation – Muslim Shahin** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=124
- **Turkish translation – Elmalili Hamdi Yazir** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=52
- **Turkish translation – Turkish Translation (Diyanet)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=77
- **Turkish translation – Dar Al-Salam Center** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=210
- **Turkish Translation - Dr. Ali Ozek and others** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/turkish_shahin/1/1
- **Turkish Translation - Shaaban British** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/turkish_shaban/1/1
- **Turkish Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/turkish_rwwad/1/1

### Ukrainian
- **Ukrainian translation – Dr. Mikhailo Yaqubovic** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=217

### Urdu — 8 options
- **Urdu translation – Maulana Wahiduddin Khan** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=819
- **Urdu translation – Abul Ala Maududi (Roman Urdu)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=831
- **Urdu translation – Tafheem e Qur'an** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=97
- **Urdu translation – Bayan-ul-Quran** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=158
- **Urdu translation – Shaykh al-Hind Mahmud al-Hasan (with Tafsir E Usmani)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=151
- **Urdu translation – Fe Zilal al-Qur'an** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=156
- **Urdu translation – Fatah Muhammad Jalandhari** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=234
- **Urdu Translation - Muhammad Junagarhi** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/urdu_junagarhi/1/1

### Uyghur
- **Uyghur Translation - Muhammad Saleh** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/uyghur_saleh/1/1

### Uzbek — 4 options
- **Uzbek translation – Muhammad Sodik Muhammad Yusuf** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=127
- **Uzbek translation – Muhammad Sodiq Muhammad Yusuf (Latin)** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=55
- **Uzbek Translation - Alaauddin Mansour** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/uzbek_mansour/1/1
- **Uzbek Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/uzbek_rwwad/1/1

### Vietnamese — 2 options
- **Vietnamese translation – Hasan Abdul-Karim** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=221
- **Vietnamese Translation - Rowwad Translation Center** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/vietnamese_rwwad/1/1

### Yao
- **Yao translation – Abdul Hamid Silika** — Quran Foundation – Quran.com · licence: Not stated; text rights belong to its author or publisher · API: https://apis.quran.foundation/content/api/v4 · Sample: GET https://apis.quran.foundation/content/api/v4/verses/by_key/1:1?translations=798

### Yoruba
- **Yoruba Translation - Abu Rahimah Mikael** — Encyclopedia of the Noble Quran (QuranEnc.com) · licence: Free; the site allows copying and republishing by any entity or individual, and downloading implies acceptance of the site's terms (the terms text is not published on a separate page) · API: https://quranenc.com/api/v1 · Sample: https://quranenc.com/api/v1/translation/aya/yoruba_mikail/1/1

## Tajweed (التجويد) — 2

- **Tajweed rules in Quran words – Ahmad Al-Tawil** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Explanation of the tajweed rules found in each ayah.
  - riwayah: Hafs from Asim (ayah text in the response, Uthmani script) · auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/aya/tajweed-aya/1/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Tajweed Rules Annotation Tool** — Tarteel AI – Quranic Universal Library (QUL)
  - Review and correct the tajweed rules embedded in the Quranic text.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/tajweed_words
  - Download: https://qul.tarteel.ai/resources/quran-script

## Linguistics: i'rab, morphology, transliteration (اللغويات) — 9

- **Al-Nahj Al-Qawim fi I'rab Al-Quran (ayah level)** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - I'rab of the Quran by Rawʿah Muhammad Naji, Dar al-Kutub al-Ilmiyyah, 1st ed. 1434 AH, 10 volumes, with numbering matching the print edition.
  - riwayah: Hafs from Asim (ayah text in the response, Uthmani script) · auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/aya/eerab-aya/1/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Qira'at explanation (word level)** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Explanation of the qira'at (reading variants) for every word of the Quran.
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/word/word-qeraat/1/1/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Quran I'rab (ayah level)** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - I'rab of the whole ayah compiled from the word-level i'rab, prepared by the scholarly team of the Tafsir Center for Quranic Studies.
  - riwayah: Hafs from Asim (ayah text in the response, Uthmani script) · auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/aya/eerab-word-aya/1/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Quran I'rab (word level)** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - I'rab of every word in the Quran, prepared by the scholarly team of the Tafsir Center for Quranic Studies.
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/word/eerab-word/1/1/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Arabic/Urdu syllable of Quran words** — Tarteel AI – Quranic Universal Library (QUL)
  - Transliteration of every Quranic word in Arabic and Urdu script (syllable breakdown).
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/arabic_transliterations
- **Ayah Dependency Graphs** — Tarteel AI – Quranic Universal Library (QUL)
  - Visualize the internal grammatical structure of an ayah as a graph, to help prepare data for missing ayahs.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/morphology/dependency-graphs
  - Download: https://qul.tarteel.ai/resources/morphology
- **Ayah transliteration proofreading** — Tarteel AI – Quranic Universal Library (QUL)
  - Proofread ayah transliterations (Latin script) and suggest corrections.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/transliteration_proofreadings
  - Download: https://qul.tarteel.ai/resources/transliteration
- **Concordance labeling of each word** — Tarteel AI – Quranic Universal Library (QUL)
  - Correct grammar, part-of-speech and morphology data for every word of the Quran.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/word_concordance_labels
  - Download: https://qul.tarteel.ai/resources/morphology
- **Word by Word transliteration** — Tarteel AI – Quranic Universal Library (QUL)
  - Proofread the transliteration of every word of the Quran.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/word_transliteration_proofreadings
  - Download: https://qul.tarteel.ai/resources/transliteration

## APIs & Quran sciences data (واجهات وبيانات علوم القرآن) — 9

- **Al-Bayan fi 'Add Ay Al-Quran – Al-Dani** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Al-Bayan fi 'Add Ay al-Quran by Abu Amr al-Dani (d. 444 AH), edited by Dr. Ghanim Qadduri al-Hamad, Dar al-Ghawthani, 2nd ed. 1439 AH, with numbering matching the print edition.
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/sura/adad_ayat-sowar/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Hadiths on the Virtues of Quran Surahs** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Hadiths on the Virtues of the Quran's Surahs, by Ibrahim Ali al-Sayyid Ali Isa, Dar al-Salam, 5th ed. 1431 AH.
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/sura/fadael-sowar/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Husn Al-Madad fi Ma'rifat Fann Al-'Adad – Al-Ja'bari** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Husn al-Madad fi Ma'rifat Fann al-'Adad by Burhan al-Din al-Ja'bari (d. 732 AH), edited by Bashir al-Himyari, 1st ed. 1431 AH.
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/sura/adad_ayat-sowar_fn/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Images in the Quran** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Explaining the meanings of selected Quranic words through images.
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: GET https://dev.surahapp.com/api/v1/word/word-pic/{sura}/{aya}/{word}
  - Docs: https://dev.surahapp.com/api/docs/
- **Makki & Madani of Surahs and Ayahs (full Quran, two complementary books)** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Makki and Madani classification for all surahs of the Quran from two complementary books: Al-Fatihah to Al-Isra from "Al-Makki wal-Madani fil-Quran al-Karim" by Abdul Razzaq Hussein Ahmad (Dar Ibn Affan, 1st ed. 1420 AH), and Al-Kahf to An-Nas from "Al-Makki wal-Madani min al-Suwar wal-Ayat" by Muha
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/sura/nozool-sowar/1 (surahs 1–17) ; https://dev.surahapp.com/api/v1/sura/makiyu_madaniu_Falih/18 (surahs 18–114)
  - Docs: https://dev.surahapp.com/api/docs/
- **Names of Quran Surahs and their Virtues** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Transcription of the book "Names of Quran Surahs and their Virtues": the prescribed (tawqifi) and scholarly (ijtihadi) names of each surah.
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/sura/asmaa-sowar/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Places in the Quran** — Al Borhan Charity for Sunnah & Quran Services – Surah App
  - Places mentioned in the Quran, at the word level.
  - auth: Not required (open; we tested without a key)
  - API: https://dev.surahapp.com/api/v1
  - Sample: https://dev.surahapp.com/api/v1/word/amaaken-words/1/1/1
  - Docs: https://dev.surahapp.com/api/docs/
- **Quran Foundation User APIs & OAuth2** — Quran Foundation – Quran.com
  - Let users connect their Quran.com account to your app: bookmarks, collections, notes, reading progress, goals and preferences.
  - auth: OAuth2 Authorization Code + PKCE; scopes: openid offline_access user collection. Authorization: https://oauth2.quran.foundation/oauth2/auth
  - API: https://apis.quran.foundation
  - Sample: GET https://apis.quran.foundation/auth/v1/bookmarks (with a user token)
  - Docs: https://api-docs.quran.foundation/docs/user_related_apis_versioned/scopes/
  - Site: https://api-docs.quran.foundation/docs/tutorials/oidc/getting-started-with-oauth2
  - Get key: https://dev-console.quran.foundation/projects/new
- **quran.com-api** — RATQ
  - A RESTful API provided by Quran.Foundation designed to let developers build on the same backend that powers Quran.com and QuranReflect. Offers programmatic access to chapters, verses, recitations, and translations, distinct from user-specific data (notes, bookmarks) handled by separate user-related 
  - Docs: https://api-docs.quran.foundation/docs/category/content-apis/
  - GitHub: https://github.com/quran/quran.com-api

## Search engines (البحث) — 7

- **Alfanous** — RATQ
  - Alfanous is a free, open-source Quranic search engine API for Arabic text, supporting both simple and advanced full-text search over the Quran via an efficient index. Built on the Whoosh pure-Python search library, with Arabic-specific processing (stemming, root analysis). Supports advanced query sy
  - GitHub: https://github.com/Alfanous-team/alfanous.git
- **Kalimat** — RATQ
  - Kalimat is an advanced neural semantic search engine designed for Islamic content, specifically the Quran and the six authentic books of Sunnah. Offers voice or text-based search in over 130 languages via an API, built to be scalable and easy to integrate into applications. Requires an API key, obta
  - Docs: https://www.kalimat.dev/
- **Othman Quran Browser** — RATQ
  - Othman is an electronic Quran browser that displays Quranic text in Othmani script style, with fast search capabilities, auto-scrolling, and clipboard copy. Built around an inverted-index search architecture enabling fast partial-word matching across all 6,236 verses, with a GTK3 UI and SQLite-backe
  - GitHub: https://github.com/ojuba-org/othman.git
- **Quran Analysis** — RATQ
  - Quran Analysis (QA) is a semantic search and intelligence system for the Quran, providing semantic search, morphological analysis (word roots and derivatives), a question-answering system, ontology-based concept search, multi-script support (Arabic Simple/Uthmani and English), and interactive visual
  - Docs: https://qurananalysis.com/
  - GitHub: https://github.com/karimouda/qurananalysis/
- **Quranic** — RATQ
  - A semantic search engine for Quran and Hadith translations using sentence embeddings, supporting multiple embedding models (SGPT variants, CocoSearch, Instructor Embedding). Covers the Clear Quran translation and Hadith collections (Bukhari and Muslim), with pre-computed embeddings for faster search
  - GitHub: https://github.com/kyb3r/quranic
- **Quranic Search v2** — RATQ
  - A web application providing both lexical (keyword-based) and semantic (meaning-based) search over the Quran, using Word2Vec embeddings for semantic search in Arabic text. Architecture: a React frontend, a Django API for lexical search, and a Flask API for semantic search using AraVec Word2Vec models
  - GitHub: https://github.com/ahr9n/quranic-search-v2
- **Mutashabihat ul Quran** — Tarteel AI – Quranic Universal Library (QUL)
  - Contribute to preparing data on similar ayahs and phrases in the Quran.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/morphology_phrases
  - Download: https://qul.tarteel.ai/resources/mutashabihat

## Datasets (مجموعات بيانات) — 5

- **Madinah Mushaf – Al-Bazzi** — King Fahd Glorious Quran Printing Complex (KFGQPC)
  - Text of the Madinah Mushaf in the riwayah of Al-Bazzi from Ibn Kathir in Uthmani script, with a Unicode-compatible computer font and an ayah database in several formats.
  - riwayah: Al-Bazzi from Ibn Kathir · licence: Not explicitly stated (all rights reserved to the Complex) · auth: No registration required (direct download)
  - Docs: https://qurancomplex.gov.sa/quran-dev/
  - Download: https://download.qurancomplex.gov.sa/resources_dev/kfgqpc_bazzi_v30.zip
- **AQQAC** — RATQ
  - AQQAC is a collection of approximately 2224 questions and answers about the Quran, with 1224 annotated question-answers available for download and public use (the rest withheld due to copyright concerns). Each entry is annotated with question ID, question word (particle), chapter number, verse numbe
  - Docs: https://archive.researchdata.leeds.ac.uk/464/
- **QQAC** — RATQ
  - QQAC is a HuggingFace dataset containing 1224 annotated question-answers in both Arabic and English. It provides an English translation of the original AQQAC dataset and adds the relevant Surah ayahs to the context column. Usable directly via HuggingFace datasets or the Python `datasets` library.
  - Docs: https://huggingface.co/datasets/nazimali/quran-question-answer-context
- **Quranic Questions Resources** — RATQ
  - A curated list of external providers of Quranic question banks usable in apps - some free, some subscription-based. Includes organizations and document-sharing platforms hosting quiz/question collections. Answer validity is not independently verified by the curator; developers should validate conten
- **quran-svg** — abdullah
  - مشروع يوفّر صفحات المصحف الشريف بصيغة SVG عالية الجودة مع إمكانية التفاعل مع كل آية على حدة، ويدعم خمس قراءات قرآنية.
  - Docs: https://github.com/quran-ws/quran-svg/blob/main/README.md
  - GitHub: https://github.com/quran-ws/quran-svg

## JSON packages — 1

- **quran-json** — RATQ
  - A JavaScript package providing Quran text and translations in JSON format, at multiple granularities (entire Quran, individual chapters, individual verses). Accessible via CDN links for direct web usage, or via npm for local builds and offline customization. Includes transliteration alongside the Ar
  - GitHub: https://github.com/risan/quran-json

## Libraries (مكتبات برمجية) — 2

- **MushafImad** — RATQ
  - A family of native packages delivering a fully-featured Mushaf (Quran) reading experience: a Swift package for iOS 17+/macOS 14+, a Kotlin package for Android, and a Flutter package. Ships page images, verse metadata, timing information, audio helpers, polished UI components, audio playback, toast f
  - GitHub: https://github.com/ibo2001/MushafImad
- **tajweed engning** — abdullah
  - ajweed-engine is an open-source system that identifies Tajweed rules in Quranic text.  It provides:  182 scholar-defined Tajweed rules for Hafs ʿan ʿĀsim. An engine that finds where each rule applies. A precomputed dataset of 149,223 Tajweed annotations across all 6,236 ayahs.  Instead of producing 
  - Docs: https://github.com/quran-ws/quran-tajweed/

## Apps, programs & tools (برامج وتطبيقات) — 12

- **Madinah Mushaf Computer Publishing** — King Fahd Glorious Quran Printing Complex (KFGQPC)
  - Software for inserting Quranic text in Uthmani script into Word, PowerPoint, Photoshop and InDesign, with search and citation (takhrij).
  - riwayah: Hafs from Asim, Warsh from Nafi · licence: Not explicitly stated (all rights reserved to the Complex) · auth: No registration required
  - Site: https://nashr.qurancomplex.gov.sa/
  - Download: https://nashr.qurancomplex.gov.sa/download/Mushaf_Publisher_Win_Setup_V3.16.zip
- **Madinah Mushaf Desktop Publishing** — King Fahd Glorious Quran Printing Complex (KFGQPC)
  - A single executable file that displays mushaf pages with search and copying or dragging ayahs into other programs, for students and researchers.
  - licence: Not explicitly stated (all rights reserved to the Complex) · auth: No registration required
  - Site: https://nashrmaktabi.qurancomplex.gov.sa
- **Quran Apps Store** — Quran Foundation – Quran.com
  - A showcase of third-party apps built on the Quran.com platform.
  - Site: https://quran.com/ar/apps
- **Quran.com Labs** — Quran Foundation – Quran.com
  - Experimental features and upcoming ideas you can try and give feedback on.
  - Site: https://labs.quran.com
- **quran.com-frontend-next** — Quran Foundation – Quran.com
  - The official source code of the Quran.com website for reading, searching and listening, built with Next.js and TypeScript.
  - licence: MIT · attribution: Per the MIT license
  - Docs: https://github.com/quran/quran.com-frontend-next
- **Noor-Ul-Huda** — RATQ
  - Noor-Ul-Huda is an offline Quran app with Prayer Time notifications, Adhan, Qibla direction, and Duas (supplications). Supports Imla’ei/Uthmani scripts, multiple Arabic fonts, adjustable contrast/size/theme, page or continuous reading modes, translations in multiple languages, note-taking via tags, 
  - GitHub: https://github.com/mirfatif/NoorUlHuda
- **Quran Revision Companion** — RATQ
  - An app for people memorizing or who have memorized the Quran (huffaz). Offers four Mushaf layouts (16-line IndoPak, 15-line Uthmani, 15-line IndoPak, 13-line IndoPak), memorization quizzes in multiple modes (next ayah, ayah end, mix), ayah highlighting, per-ayah translation lookup with a link to qur
  - GitHub: https://github.com/Waqar144/quran_memorization_helper
- **eQuran** — RATQ
  - A mobile application for browsing the Quran by surah, juz, or favorites, with aya-by-aya layout and translation, recitation playback (Sheikh Mashari), jump-to-verse navigation, customizable haptics/display/theme/font/playback-rate settings, and 8 available translations. Open source, written in Flutt
  - GitHub: https://github.com/ya27hw/equran_app
- **Compare ayah** — Tarteel AI – Quranic Universal Library (QUL)
  - Compare ayahs.
  - licence: Code: MIT; data: varies by resource and author · auth: No registration required (as shown on the page) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/compare_ayah
  - Download: https://qul.tarteel.ai/resources/similar-ayah
- **Quran Scripts Comparison** — Tarteel AI – Quranic Universal Library (QUL)
  - Compare the Madani and IndoPak scripts to find inconsistencies and missing characters.
  - licence: Code: MIT; data: varies by resource and author · auth: No registration required (as shown on the page) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/quran_scripts_comparison
  - Download: https://qul.tarteel.ai/resources/quran-script
- **Quranic script and fonts proofreading** — Tarteel AI – Quranic Universal Library (QUL)
  - Proofread diacritization (tashkeel) errors in the Quranic text across different fonts.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/word_text_proofreadings
  - Download: https://qul.tarteel.ai/resources/quran-script
- **Surah Info proofreading** — Tarteel AI – Quranic Universal Library (QUL)
  - Proofread surah information (context of revelation, themes…) in multiple languages.
  - licence: Code: MIT; data: varies by resource and author · auth: Viewing without registration; editing requires login and an access request (Send Access Request) · attribution: Varies by resource (see FAQ)
  - Docs: https://qul.tarteel.ai/docs
  - Site: https://qul.tarteel.ai/surah_infos
  - Download: https://qul.tarteel.ai/resources/surah-info
