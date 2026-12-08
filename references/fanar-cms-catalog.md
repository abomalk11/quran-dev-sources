# Fanar / Itqan CMS catalog (cms.itqan.dev) — deduplicated

Itqan's publisher platform: content uploaded by (or for) the owning publisher, each asset with an explicit licence.
- Browse & request: https://cms.itqan.dev/gallery (sign in; some assets need an approved access request)
- Developer API ("Fanar"): base `https://api.cms.itqan.dev` · docs https://docs.cms.itqan.dev · open content needs no key; publisher-gated content needs `X-API-Key` + approved request
- Catalog listing used here: `GET https://api.cms.itqan.dev/cms-api/assets/?is_open_access=true&page=N&lang=en`
- Useful endpoints: `/reciters/`, `/recitations/`, `/recitations/{id}/` tracks with ayah timings, `/recitations/{id}/ayah/2:255/` (single-ayah clip), `/recitations/{id}/{surah}/range/?from=1&to=5` (one clip + `ayahs_timings` offsets), `/riwayahs/`, ayah text for tafsirs/translations, `Accept-Language: ar` for Arabic values. Page size max 1000.
- Licence on almost everything: **CC BY-NC-ND** (attribute, non-commercial, no derivatives). Tafsir Center & IslamHouse items: **CC BY-ND** (commercial OK, no derivatives). Read each asset before shipping.

Snapshot: 111 open-access assets, 13 removed as copies of KFGQPC originals (see duplicates.md) → 98 listed.

## Recitations (تلاوات) — 77

### Quran Qiraat — 23
- **The Murattal Quran in the Riwayah of Hafs from 'Asim (Tawassut)** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `153` (Hafs an Aasim)
- **The Murattal Quran in the Riwayah of Qalun from Nafi' via Abu Nasheet Al-Marwazi from Ibn Buyan** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `154` (Qalun an Nafiʽ)
- **The Murattal Quran in the Riwayah of As-Susi from Abi 'Amr** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `155` (Al-Soussi an Abu Amr)
- **The Murattal Quran in the Riwayah of Shu'bah from 'Asim via Ash-Shatibiyyah (Tawassut)** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `156` (Shu'bah an Aasim)
- **The Murattal Quran in the Riwayah of Khalaf from Hamzah** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `157` (خلف عن حمزة)
- **The Murattal Quran in the Riwayah of Khallad from Hamzah** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `158` (خلاد عن حمزة)
- **The Murattal Quran in the Riwayah of Warsh from Nafi' via Al-Asbahani** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `159` (Warsh an Nafiʽ)
- **The Murattal Quran in the Riwayah of Warsh from Nafi' via Al-Azraq** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `160` (Warsh an Nafiʽ)
- **The Murattal Quran in the Riwayah of Qunbul from Ibn Kathir** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `161` (Qunbul an Ibn Kathir)
- **The Murattal Quran in the Riwayah of Hisham from Ibn 'Amir via Al-Azraq from Al-Hulwani, with Ghunnah in Lam and Ra** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `162` (هشام عن ابن عامر الشامي)
- **The Murattal Quran in the Riwayah of Ibn Wardan from Abi Ja'far** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `163` (ابن وردان عن أبي جعفر)
- **The Murattal Quran in the Riwayah of Ibn Jammaz from Abi Ja'far** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `164` (ابن جمّاز عن أبي جعفر)
- **The Murattal Quran in the Riwayah of Al-Bazzi from Ibn Kathir** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `166` (Al-Bazzi an Ibn Kathir)
- **The Murattal Quran in the Riwayah of Al-Duri from Abi 'Amr via At-Tayyibah, with Al-Idgham Al-Kabir** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `167` (Al-Douri an Abu Amr)
- **The Murattal Quran in the Riwayah of Qalun from Nafi' via At-Tayyibah, with Idgham in Lam and Ra** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `169` (Qalun an Nafiʽ)
- **The Murattal Quran in the Riwayah of Ruways from Ya'qub Al-Hadrami** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `170` (رويس عن يعقوب)
- **The Murattal Quran in the Riwayah of Ruh from Ya'qub Al-Hadrami** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `171` (روح عن يعقوب)
- **The Murattal Quran in the Riwayah of Ishaq from Khalaf Al-'Ashir** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `172` (إسحاق عن خلف العاشر)
- **The Murattal Quran in the Riwayah of Idris from Khalaf Al-'Ashir** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `173` (إدريس عن خلف العاشر)
- **The Murattal Quran in the Riwayah of Al-Duri from Al-Kisa'i** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `174` (الدوري عن الكسائي)
- **The Murattal Quran in the Riwayah of Abu Al-Harith from Al-Kisa'i** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `175` (أبو الحارث عن الكسائي)
- **The Murattal Quran in the Riwayah of Ibn Dhakwan from Ibn 'Amir** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `176` (ابن ذكوان عن ابن عامر الشامي)
- **Al-Duri from Abu Amr al-Basri Tayyibah Abu al-Za'ra** — reciter: Moftah ElSaltani · timings: none listed · CC-BY-NC-ND · recitation id `198` (Al-Douri an Abu Amr)

### Saudi Center for Quranic Recitations and Prophetic Hadiths — 21
- **Badr Al-Turki Recitation** — reciter: Badr Al-Turki · timings: ayah · CC-BY-NC-ND · recitation id `11` (Hafs an Aasim)
- **Majid Al-Zamil Recitation** — reciter: Majid Al-Zamil · timings: ayah · CC-BY-NC-ND · recitation id `12` (Hafs an Aasim)
- **Hassan Al-Daghreeri Recitation** — reciter: Hassan Al-Daghreeri · timings: ayah · CC-BY-NC-ND · recitation id `13` (Hafs an Aasim)
- **Zafar Al-Qalib Recitation** — reciter: Zafar Al-Qalib · timings: ayah · CC-BY-NC-ND · recitation id `14` (Hafs an Aasim)
- **Nasser Al-Asfour Recitation** — reciter: Nasser Al-Asfour · timings: ayah · CC-BY-NC-ND · recitation id `15` (Hafs an Aasim)
- **Mohammed Al-Zubaidi Recitation** — reciter: Mohammed Al-Zubaidi · timings: ayah · CC-BY-NC-ND · recitation id `16` (Hafs an Aasim)
- **Ibrahim Al-Dosari Recitation** — reciter: Ibrahim Al-Dosari · timings: ayah · CC-BY-NC-ND · recitation id `35` (Hafs an Aasim)
- **Buraik Al-Qarni Recitation** — reciter: Buraik Al-Qarni · timings: ayah · CC-BY-NC-ND · recitation id `36` (Hafs an Aasim)
- **Omar Al-Nabrawi Recitation** — reciter: Omar Al-Nabrawi · timings: ayah · CC-BY-NC-ND · recitation id `37` (Hafs an Aasim)
- **Nasser Bahaj Recitation** — reciter: Nasser Bahaj · timings: ayah · CC-BY-NC-ND · recitation id `38` (Hafs an Aasim)
- **Yousef Al-Dosari Recitation** — reciter: Yousef Al-Dosari · timings: ayah · CC-BY-NC-ND · recitation id `39` (Hafs an Aasim)
- **Ahmed Al-Obaidi Recitation** — reciter: Ahmed Al-Obaidi · timings: ayah · CC-BY-NC-ND · recitation id `40` (Hafs an Aasim)
- **Sami Al-Sulami Recitation** — reciter: Sami Al-Sulami · timings: ayah · CC-BY-NC-ND · recitation id `41` (Hafs an Aasim)
- **Abdurrahman Al-Olayan Recitation** — reciter: Abdurrahman Al-Olayan · timings: ayah · CC-BY-NC-ND · recitation id `42` (Hafs an Aasim)
- **Abdulaziz Al-Turki Recitation** — reciter: Abdulaziz Al-Turki · timings: ayah · CC-BY-NC-ND · recitation id `43` (Hafs an Aasim)
- **Abdullah Al-Khalaf Recitation** — reciter: Abdullah Al-Khalaf · timings: ayah · CC-BY-NC-ND · recitation id `44` (Hafs an Aasim)
- **Abdulmalik Al-Masoud Recitation** — reciter: Abdulmalik Al-Masoud · timings: ayah · CC-BY-NC-ND · recitation id `45` (Hafs an Aasim)
- **Abdullah Assehaibani Recitation** — reciter: Abdullah Assehaibani · timings: ayah · CC-BY-NC-ND · recitation id `129` (Hafs an Aasim)
- **Abdurrahman Assuaid Recitation** — reciter: Abdurrahman Assuaid · timings: ayah · CC-BY-NC-ND · recitation id `130` (Hafs an Aasim)
- **The Joint Mushaf of Riyadh Reciters** — reciter: Riyadh Reciters · timings: ayah · CC-BY-NC-ND · recitation id `181` (Hafs an Aasim)
- **Anas Al-Maiman Recitation** — reciter: Anas Al-Maiman · timings: ayah · CC-BY-NC-ND · recitation id `182` (Hafs an Aasim)

### Tahbeer for the Ten Qira’at — 17
- **The Murattal Quran in the Riwayah of Warsh from Nafi' (Tawassut)** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `17` (Warsh an Nafiʽ)
- **The Murattal Quran Combining the Riwayah of Warsh from Nafi'** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `18` (Warsh an Nafiʽ)
- **The Murattal Quran in the Riwayah of Qalun from Nafi' (Tawassut, with Silat Meem Al-Jam')** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `19` (Qalun an Nafiʽ)
- **The Murattal Quran Combining the Riwayah of Qalun from Nafi'** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `20` (Qalun an Nafiʽ)
- **The Murattal Quran in the Riwayah of Qalun from Nafi' with Qasr Al-Munfasil and Sukun Meem Al-Jam'** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `21` (Qalun an Nafiʽ)
- **The Murattal Quran in the Riwayah of Qalun from Nafi' with Qasr Al-Munfasil and Silat Meem Al-Jam'** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `22` (Qalun an Nafiʽ)
- **The Murattal Quran in the Riwayah of Al-Bazzi from Ibn Kathir** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `166` (Al-Bazzi an Ibn Kathir)
- **The Murattal Quran in the Riwayah of Qunbul from Ibn Kathir** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `161` (Qunbul an Ibn Kathir)
- **The Murattal Quran Combining the Qira'ah of Ibn Kathir** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `26` ()
- **The Murattal Quran in the Riwayah of Al-Duri from Abi 'Amr (Tawassut)** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `27` (Al-Douri an Abu Amr)
- **The Murattal Quran in the Riwayah of Al-Duri from Abi 'Amr with Qasr Al-Munfasil** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `28` (Al-Douri an Abu Amr)
- **The Murattal Quran Combining the Riwayah of Al-Duri from Abi 'Amr** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `29` (Al-Douri an Abu Amr)
- **The Murattal Quran in the Riwayah of As-Susi from Abi 'Amr** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `155` (Al-Soussi an Abu Amr)
- **The Murattal Quran in the Riwayah of Hafs from 'Asim (Tawassut)** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `153` (Hafs an Aasim)
- **The Murattal Quran in the Riwayah of Hafs from 'Asim with Qasr Al-Munfasil** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `32` (Hafs an Aasim)
- **The Murattal Quran in the Riwayah of Shu'bah from 'Asim** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `33` (Shu'bah an Aasim)
- **The Murattal Quran Combining the Qira'ah of 'Asim** — reciter: Saber Abdulhakam · timings: none listed · CC-BY-NC-ND · recitation id `34` ()

### Mknoon — 7
- **Ahmed Abdulnasser Al-Jadouri Recitation** — reciter: Ahmed Abdulnasser Al-Jadouri · timings: ayah · CC-BY-NC-ND · recitation id `123` (Hafs an Aasim)
- **Omar Annaiem Recitation** — reciter: Omar Annaiem · timings: ayah · CC-BY-NC-ND · recitation id `124` (Hafs an Aasim)
- **Saleh Assahood Recitation** — reciter: Saleh Assahood · timings: ayah · CC-BY-NC-ND · recitation id `125` (Hafs an Aasim)
- **Mansour Essalmi Recitation** — reciter: Mansour Essalmi · timings: ayah · CC-BY-NC-ND · recitation id `126` (Hafs an Aasim)
- **Atef Muftah Recitation** — reciter: Atef Muftah · timings: none listed · CC-BY-NC-ND · recitation id `127` (Hafs an Aasim)
- **Abdullah Ghilan Recitation** — reciter: Abdullah Ghilan · timings: ayah · CC-BY-NC-ND · recitation id `128` (Hafs an Aasim)
- **Abdullah Basfar Recitation** — reciter: Abdullah bin Ali Basfar · timings: ayah · CC-BY-NC-ND · recitation id `136` (Hafs an Aasim)

### The Supreme Council for Islamic Affairs - Egypt — 5
- **The Second Murattal Quran by the reciter Sheikh Muhammad Siddiq Al-Minshawi** — reciter: Mohammed Seddiq Al Minshawi · timings: none listed · CC-BY-NC-ND · recitation id `131` (Hafs an Aasim)
- **The Murattal Quran by the reciter Sheikh Mahmoud Khalil Al-Husary (Radio Version)** — reciter: Mahmoud Khalil Alhusari · timings: ayah · CC-BY-NC-ND · recitation id `132` (Hafs an Aasim)
- **The Murattal Quran by the reciter Sheikh Mustafa Ismail** — reciter: Mostafa Ismail · timings: ayah · CC-BY-NC-ND · recitation id `133` (Hafs an Aasim)
- **Sheikh Mahmoud Ali Al-Banna's Murattal Quran** — reciter: Mahmoud Ali Al-Banna · timings: ayah · CC-BY-NC-ND · recitation id `134` (Hafs an Aasim)
- **Sheikh Abdulbasit Abdussamad's Murattal Quran (Egyptian Radio)** — reciter: Abdul Basit Abdus-Samad · timings: none listed · CC-BY-NC-ND · recitation id `135` (Hafs an Aasim)

### Waqf Ta'zim al-Wahyayn — 2
- **Osama Abu Zaid Recitation** — reciter: أسامة أبو زيد · timings: none listed · CC-BY-NC-ND · recitation id `193` (Hafs an Aasim)
- **Sheikh Abdullah Al-Qarafi Recitation** — reciter: Abdullah Al-Qarafi · timings: none listed · CC-BY-NC-ND · recitation id `197` (Hafs an Aasim)

### استوديو رمز الأخيار — 1
- **Recitation by Muhammad Al Wadei** — reciter: Muhammad Al Wadei · timings: ayah · CC-BY-NC-ND · recitation id `190` (Hafs an Aasim)

### Quranic Recitation Centers Association in Al-Madinah Al-Munawwarah — 1
- **Abdullah Al-Beaijan Recitation** — reciter: Abdullah Al-Beaijan · timings: ayah · CC-BY-NC-ND · recitation id `192` (Hafs an Aasim)

## Text: tafsir, translation, study (نصوص) — 19

- **Tafsir Altabari** — Tafsir Center · CC-BY-ND · asset id `4`
  - Jami' al-Bayan 'an Ta'wil Ayat al-Qur'an by Muhammad ibn Jarir al-Tabari - Tafsir of Imam al-Tabari
- **Tafsir Ibn Katheer** — Tafsir Center · CC-BY-ND · asset id `5`
  - Tafsir al-Qur'an al-'Azim by al-Hafiz Ibn Kathir - published by Dar Ibn al-Jawzi in Saudi Arabia
- **Tafsir Alsa'adi** — Tafsir Center · CC-BY-ND · asset id `6`
  - Taysir al-Karim al-Rahman fi Tafsir Kalam al-Mannan by Sheikh Abdul Rahman al-Saadi - (Tafsir al-Saadi) published by Dar Ibn al-Jawzi in Saudi Arabia
- **Tafsir Al-Baghawi** — Tafsir Center · CC-BY-ND · asset id `7`
  - Ma'alim al-Tanzil
- **English Translation** — IslamHouse · CC-BY-ND · asset id `9`
  - Noor International Center - Translation of the Meanings of the Verses of the Holy Quran
- **French Translation** — IslamHouse · CC-BY-ND · asset id `10`
  - Rashid Maash - Translation of the Meanings of the Verses of the Holy Quran
- **Tafseer Muyassar** — King Fahd Glorious Qur'an Printing Complex · CC-BY-NC-ND · asset id `144`
  - Creation Date: 2020-12-15
Last Modified Date: 2023-08-01
Information about the new update in the file: read.me Update: 3.0
- **Muyassar of Ghareeb Al-Quran** — King Fahd Glorious Qur'an Printing Complex · CC-BY-NC-ND · asset id `145`
  - **This project is generated from the book *Al-Muyassar fi Gharib al-Qur'an* (The Facilitated Guide to Unfamiliar Words of the Quran), published by the King Fahd Glorious Quran Printing Complex and released as a Word docu
- **Al Mokhtasar - Seventh Edition** — Dar Almukhtasar · CC-BY-NC-ND · asset id `183`
  - Facilitating the understanding of the Holy Quran through the Mukhtasar (Concise) exegesis, utilizing reliable scholarly content and a distinguished methodology within an institutional environment driven by continuous dev
- **Objectives of the Surahs from Al-Mukhtasar** — Dar Almukhtasar · CC-BY-NC-ND · asset id `184`
  - A concise overview of the topics of each Surah in the Holy Qur'an
- **Page-by-page benefits from Al-Mukhtasar** — Dar Almukhtasar · CC-BY-NC-ND · asset id `185`
  - Page-by-page benefits from Al-Mukhtasar
- **Al-Jami' Al-Wajeez fi Tafsir Ay Al-Kitab Al-Aziz** — miqra · CC-BY-NC-ND · asset id `186`
  - Al-Jāmiʿ al-Wajīz fī Tafsīr Āyi al-Kitāb al-ʿAzīz by Dr. Ayman Fateh al-Amer is a concise commentary on the whole Quran, from al-Fatiha to an-Nas (114 surahs, 6,236 verses). It distills eight authoritative works into a s
- **Sciences of the Surahs from Al-Jami' Al-Wajeez** — miqra · CC-BY-NC-ND · asset id `187`
  - ʿUlūm al-Suwar (Surah Studies): 114 records, one per surah, from Al-Jāmiʿ al-Wajīz by Dr. Ayman Fateh al-Amer. Each gives the surah's type, verse count, name, virtues, and occasions of revelation.
- **Word-by-Word Meanings of the Holy Quran's Vocabulary** — Dar Alnafais · CC-BY-NC-ND · asset id `188`
  - A Word-by-Word Explanation of the Holy Quran's Vocabulary from Reliable Linguistic and Exegetical Sources. Prepared by Engineer and Researcher Bashir Ahmad Sulaiman Yunus.
- **Tajweed Rulings on the Words of the Qur’an** — Dar Al-Qiblatayn for Publishing and Distribution · CC-BY-NC-ND · asset id `189`
  - This book follows the words of the Qur’an page by page in the margins of the Madinah Mushaf, noting next to each word its most prominent tajweed ruling. The rulings include ghunnah, idgham, ikhfa’ and iqlab, lengthening
- **Benefits of the verses From Al Mukhtasar** — Dar Almukhtasar · CC-BY-NC-ND · asset id `191`
  - Highlighting some of the lessons from the verses on each page of the Holy Quran, based on the book Al-Mukhtasar fi Tafsir al-Quran al-Karim (The Concise Presentation of the Exegesis of the Noble Quran).
- **Occasions of Revelation from Al-Jami' Al-Wajeez** — miqra · CC-BY-NC-ND · asset id `194`
  - Asbab al-Nuzul (Occasions of Revelation): 308 verses across 57 
surahs, from Al-Jami' al-Wajiz by Dr. Ayman Fateh al-Amer.
.Each record gives the verse text and the reports on why it was revealed
- **Al Mokhtasar - Sixth Edition** — Dar Almukhtasar · CC-BY-NC-ND · asset id `195`
  - Facilitating the understanding of the Holy Quran through the Mukhtasar (Concise) exegesis, utilizing reliable scholarly content and a distinguished methodology within an institutional environment driven by continuous dev
- **Benefits of the verses From Al Mukhtasar - Sixth Edition** — Dar Almukhtasar · CC-BY-NC-ND · asset id `196`
  - Highlighting some of the lessons from the verses on each page of the Holy Quran, based on the book Al-Mukhtasar fi Tafsir al-Quran al-Karim, attached to their ayahs so they can be shown with any Mushaf. This asset holds

## Mushaf (مصاحف) — 1

- **The Azhari Mushaf (Conforming to the Shamerly Mushaf)** — King Fahd Glorious Qur'an Printing Complex · CC-BY-NC-ND · asset id `177`
  - A copy of the Mushaf issued by the King Fahd Complex, according to the old Azhari layout and conforming to the famous Shamerly Mushaf edition in Egypt

## Tajweed (تجويد) — 1

- **Tajweed Muyassar** — King Fahd Glorious Qur'an Printing Complex · CC-BY-NC-ND · asset id `146`
  - Al-Muyassar Tajweed (Simplified Rules of Tajweed) Creation Date: 2023-01-12
Last Modified Date: 2023-01-12
Information about the new update: Update: No updates available
