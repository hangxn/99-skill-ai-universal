# Sumber dan Lisensi

Koleksi ini adalah **kurasi**, bukan karya tunggal. Setiap skill berasal dari
repo open-source di bawah ini dan tetap tunduk pada lisensi repo sumbernya.
File `LICENSE`/`LICENSE.txt` di dalam folder skill (bila ada) adalah acuan
resmi; jangan dihapus saat menyalin atau membagikan ulang.

| Sumber | Versi/commit saat diambil | Lisensi | Jumlah skill |
|---|---|---|---|
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | v0.6.20, commit `6d9652e` | MIT | 26 |
| [obra/superpowers](https://github.com/obra/superpowers) | commit `522986d` | MIT | 15 |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) (subset terkurasi) | commit `be2a406` | Apache-2.0 | 19 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | commit `9e49c6c` | MIT | 7 |
| [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) | v0.1.10, commit `9e4dcf8` | MIT | 13 |
| [trailofbits/skills](https://github.com/trailofbits/skills) (subset umum) | commit `c8b8821` | CC BY-SA 4.0 | 8 |
| [anthropics/skills](https://github.com/anthropics/skills) | commit `719bc4d` | Apache-2.0 (lihat `LICENSE.txt` tiap skill) | 3 |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | commit `c5fea1e` | Apache-2.0 | 3 |
| [nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft) | v0.3.1, commit `75d81f7` | MIT | 1 |
| [blader/humanizer](https://github.com/blader/humanizer) | v5.0.2, commit `772ddef` | MIT | 1 |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | commit `9906a34` | MIT | 1 |
| [alonw0/web-asset-generator](https://github.com/alonw0/web-asset-generator) | commit `c6d56dc` | MIT | 1 |
| [chrisvoncsefalvay/claude-d3js-skill](https://github.com/chrisvoncsefalvay/claude-d3js-skill) | commit `e198c87` | lihat repo sumber | 1 |
| **Total** | | | **99** |

Daftar kurasi awal ditemukan lewat
[travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)
(repo daftar, tidak berisi skill).

## Yang ditulis khusus untuk repo ini

Dokumentasi berbahasa Indonesia (README, katalog, panduan, penjelasan per
skill), installer `pasang.py`/`pasang.sh`/`pasang.ps1`, file adapter
(`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, dll), dan banner dirilis dengan
lisensi MIT oleh hangxn. Isi skill itu sendiri **bukan** bagian dari lisensi
MIT tersebut; ikuti lisensi sumbernya masing-masing, termasuk kewajiban
atribusi dan share-alike pada skill Trail of Bits (CC BY-SA 4.0).

## Catatan aset biner

Font di `aset-biner/font-canvas/` adalah font open-source yang dibundel skill
`canvas-design` dan `ui-styling`; lisensi tiap font (OFL) ada sebagai file
`*-OFL.txt` di folder `canvas-fonts` kedua skill itu. Font disimpan sebagai
base64 agar repo tetap bisa diunggah/di-clone sebagai teks murni; installer
mendekodenya kembali dan memeriksa checksum SHA-256 di
`aset-biner/manifest.json`.
