# QUD — Quranic Universal Data Development Technologies (qud.dev)

Open ecosystem ("build once, for everyone") for shared Quran-tech foundations; site footer links Wider Labs (widerlabs.ai) and its Itqan community account (https://community.itqan.dev/u/2342). GitHub: https://github.com/QUD-Technologies · Hugging Face: https://huggingface.co/qud-technologies · Discord: https://discord.gg/cZ3V2FynXz

## 1. Quranic Universal Data (Beta) — https://qud.dev/en/projects/universal-data/
One connected data model of the Quran text: 8 riwayat (Hafs, Shu'bah, Qalun, Warsh, al-Duri, al-Susi, al-Bazzi, Qunbul) stored as one text that branches only where readings differ (~4 MB for all eight, 76% deduplicated). Every source edition rebuilt byte-for-byte and hash-verified; word/verse mapping across riwayat; layers (tafsir, translation, morphology, timings) anchor to the text. Native mushaf (<10 MB) and a library + API are on the roadmap; check the page for release status before depending on it.

## 2. Quranic Universal Aligner — https://aligner.qud.dev · API docs https://aligner.qud.dev/api/v1/docs
Turn any recitation (up to 12 h) into timed text: segments at the reciter's real stops, word and letter timings, confidence per segment, matched against the mushaf text (no invented words). Hafs, Warsh, Qalun, Shu'bah. Open API, no key, free daily GPU allowance.
Endpoints: `GET /recitations`, `GET /recitations/{r}/chapters/{c}/segments`, `GET /recitations/{r}/chapters/{c}/audio`, `POST /align/url`, `POST /align/audio` (+ `/stream` variants), `POST /timestamps`, `POST /sessions/{id}/realign|split|timestamps`. Benchmark: https://align-bench.qud.dev · repo https://github.com/QUD-Technologies/quran-alignment-benchmark (CC BY 4.0).

## 3. Quranic Universal Audio — https://audio.qud.dev · repo https://github.com/QUD-Technologies/quranic-universal-audio
One catalog over MP3Quran, Way2Quran, TVQuran, QUL, SurahQuran, QuranicAudio and archives: 48,450+ hours catalogued, 5,600+ hours timed and reviewed (release v5.0.0, 2026-11-13), 19 riwayat. Ayah, word (gap-free) and letter (10 ms) timings, real pause points, isti'adha/basmala/repeats separated, human-reviewed. Request timing for a new recitation (usually 1–2 days). Dataset: https://huggingface.co/datasets/QUD-Technologies/quranic-universal-ayahs
Use it for: word-by-word highlighting, ayah clips from the surah file, memorisation repeat, ML training data. It is an aggregator: the audio rights stay with each original source, so check the source's licence.

## 4. Quranic Phonemizer — https://phonemizer.qud.dev · `pip install quranic-phonemizer` · repo https://github.com/QUD-Technologies/quranic-phonemizer (MIT)
Quran text → exact recited phonemes for Hafs and Warsh, per riwayah, with performance choices (sakt/idraj, tashil/tahqiq, raa faces) and stop plans. Every tajweed rule is named and tied to its letters. Use it for tajweed colouring from data, pronunciation checking, TTS/ASR training, corpus queries ("every qalqala that only exists on stop").

## Journal (how and why) — https://qud.dev/en/journal/
Short videos: every riwayah without copying the mushaf; why every Quran app starts from zero; one model for all text layers; letter-level sync.
