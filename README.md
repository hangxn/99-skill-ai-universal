<p align="center">
  <img src="aset/banner.svg" alt="99 Skill AI Universal" width="100%">
</p>

<p align="center">
  <b>99 skill agent AI dalam satu repo.</b> Sekali pasang, langsung bisa dipakai di
  Claude Code, Codex, Gemini, OpenCode, Cursor, Copilot, ChatGPT, dan agent AI lainnya.
  Semua penjelasan berbahasa Indonesia.
</p>

<p align="center">
  <img alt="99 skill" src="https://img.shields.io/badge/skill-99-2563eb">
  <img alt="Bahasa Indonesia" src="https://img.shields.io/badge/dokumentasi-Bahasa%20Indonesia-0ea5e9">
  <img alt="Universal" src="https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-1d4ed8">
  <img alt="Installer" src="https://img.shields.io/badge/installer-satu%20perintah-0284c7">
</p>

---

## Kenapa repo ini ada?

Skill membuat agent AI bekerja seperti spesialis: ada skill untuk review kode,
desain UI, audit keamanan, menulis, presentasi, dan banyak lagi. Masalahnya,
skill tersebar di puluhan repo dan tiap agent punya folder pasangnya sendiri,
jadi memasangnya satu per satu itu melelahkan.

Repo ini mengumpulkan **99 skill terkurasi** dari repo open-source terbaik,
memberi penjelasan Bahasa Indonesia untuk tiap skill, dan menyediakan
**installer satu perintah** yang memasangnya ke agent apa pun yang kamu pakai,
sekaligus menyesuaikan formatnya agar dikenali semua agent.

## Pasang dalam 30 detik

```bash
git clone https://github.com/hangxn/99-skill-ai-universal.git
cd 99-skill-ai-universal
python3 pasang.py
```

Di Windows (PowerShell): `.\pasang.ps1`. Di Linux/macOS juga bisa `./pasang.sh`.

Perintah itu memasang semua skill ke `~/.agents/skills` (dibaca Codex, Cursor,
Gemini CLI, OpenCode, Copilot) dan `~/.claude/skills` (Claude Code).
Buka ulang agent kamu, selesai. Tidak perlu pasang satu per satu lagi.

Pilihan lain:

```bash
python3 pasang.py --agent opencode        # hanya OpenCode
python3 pasang.py --agent claude,codex    # Claude Code + Codex
python3 pasang.py --semua                 # semua folder native tiap agent
python3 pasang.py --proyek .              # pasang ke proyek saat ini (ikut ter-commit)
python3 pasang.py --skill scroll-craft,humanizer   # sebagian skill saja
python3 pasang.py --daftar                # lihat daftar 99 skill
python3 pasang.py --timpa                 # perbarui instalasi lama
python3 pasang.py --paket-chat            # paket prompt untuk ChatGPT/Gemini web/dll
```

## Dipakai di agent apa saja?

| Agent | Cara | Keterangan |
|---|---|---|
| **Claude Code** | `python3 pasang.py --agent claude` | Panggil dengan `/nama-skill` atau otomatis |
| **OpenAI Codex** | `python3 pasang.py --agent codex` | Panggil dengan `$nama-skill` atau `/skills` |
| **Gemini CLI** | `python3 pasang.py --agent gemini` | Cek dengan `/skills list` |
| **OpenCode** | `python3 pasang.py --agent opencode` | Otomatis lewat tool `skill` |
| **Cursor** | `python3 pasang.py --agent cursor` | Panggil dengan `/nama-skill` |
| **GitHub Copilot** | `python3 pasang.py --agent copilot` | Otomatis dari deskripsi skill |
| **Google Antigravity** | `python3 pasang.py --agent antigravity` | Panggil dengan `/nama-skill` |
| **ChatGPT** | `python3 pasang.py --paket-chat` | Unggah paket ke Custom GPT/Project, atau tempel di chat |
| **Gemini web / Claude.ai / Grok / DeepSeek / chat AI lain** | `python3 pasang.py --paket-chat` | Tempel paket sebagai instruksi Gem/Project/chat |
| **Agent lain pendukung SKILL.md** | `python3 pasang.py` | Folder bersama `~/.agents/skills` adalah standar de facto |

Penjelasan lengkap per agent, termasuk cara manual tanpa installer, ada di
**[docs/PANDUAN-SEMUA-AGENT.md](docs/PANDUAN-SEMUA-AGENT.md)** dan folder
[`adapters/`](adapters/).

## Isi koleksinya apa saja?

| Kategori | Jumlah | Contoh skill |
|---|---:|---|
| 🛠️ Rekayasa Perangkat Lunak | 26 | `spec-driven-development`, `code-review-and-quality`, `debugging-and-error-recovery`, `security-and-hardening`, `performance-optimization` |
| 🦸 Superpowers — Cara Kerja Agent | 15 | `superpowers-brainstorming`, `superpowers-writing-plans`, `superpowers-systematic-debugging`, `superpowers-verification-before-completion` |
| 🛡️ Keamanan Siber (Trail of Bits) | 8 | `semgrep`, `sharp-edges`, `fp-check`, `supply-chain-risk-auditor` |
| 🎨 UI/UX & Desain | 15 | `ui-ux-pro-max`, `frontend-design`, `scroll-craft`, `canvas-design`, `frontend-slides`, `algorithmic-art` |
| 🚀 Mode 100x — Bangun Besar & Terverifikasi | 13 | `100x`, `100x-mockup`, `100x-overnight`, `100x-judge`, `100x-bakeoff` |
| 💼 Konten, Bisnis & Produktivitas | 15 | `content-research-writer`, `changelog-generator`, `tailored-resume-generator`, `youtube-downloader` |
| 🗣️ Gaya Bahasa | 4 | `humanizer`, `caveman`, `ultracave`, `megacave` |
| 🧩 Membuat Skill & MCP, Pengujian Web | 3 | `skill-creator`, `mcp-builder`, `webapp-testing` |
| **Total** | **99** | |

Penjelasan Bahasa Indonesia + contoh prompt untuk **setiap** skill ada di
**[KATALOG.md](KATALOG.md)**, dan versi per skill di
[`docs/penjelasan-skill/`](docs/penjelasan-skill/). Contoh prompt siap salin
ada di [docs/CONTOH-PROMPT.md](docs/CONTOH-PROMPT.md).

## Contoh pemakaian

```text
Pakai code-review-and-quality, review perubahan terakhir dan urutkan temuan dari paling kritis.
Pakai ui-ux-pro-max, buatkan design system untuk aplikasi keuangan.
Pakai scroll-craft, buat landing page portofolio yang sinematik.
Pakai humanizer, buat teks ini terdengar alami.
Pakai semgrep, pindai repo ini dan jelaskan temuannya dalam Bahasa Indonesia.
```

Kamu juga tidak harus menyebut nama skill: jelaskan saja tugasnya, agent
memilih skill yang cocok dari deskripsinya.

## Struktur repo

```text
99-skill-ai-universal/
├── README.md                  <- kamu di sini
├── KATALOG.md                 <- katalog 99 skill (Bahasa Indonesia)
├── katalog.json               <- katalog yang sama, format mesin
├── pasang.py                  <- installer universal (Python 3, tanpa dependensi)
├── pasang.sh / pasang.ps1     <- pembungkus Linux/macOS dan Windows
├── skills/                    <- 99 folder skill (SKILL.md + pendukungnya)
├── docs/
│   ├── PANDUAN-SEMUA-AGENT.md <- cara pasang di tiap agent
│   ├── CONTOH-PROMPT.md       <- contoh prompt siap salin
│   ├── FAQ.md                 <- tanya jawab
│   └── penjelasan-skill/      <- penjelasan Bahasa Indonesia per skill
├── adapters/                  <- panduan khusus ChatGPT, Gemini web, OpenCode/Codex
├── aset/banner.svg            <- banner repo
├── aset-biner/                <- font & PDF (base64, didekode installer)
├── AGENTS.md / CLAUDE.md / GEMINI.md   <- petunjuk untuk agent yang membuka repo ini
└── SUMBER-DAN-LISENSI.md      <- asal-usul dan lisensi tiap skill
```

## Hal yang perlu kamu tahu

- **Bahasa**: semua dokumentasi, katalog, penjelasan, dan installer berbahasa
  Indonesia. Isi `SKILL.md` dipertahankan dalam bahasa aslinya (umumnya
  Bahasa Inggris) karena pemicu otomatis dan skripnya dirancang untuk teks
  itu; kamu tetap bisa memberi perintah dalam Bahasa Indonesia.
- **Nama skill**: folder asli memakai snake_case (mis. `scroll_craft`);
  installer memasangnya sebagai kebab-case (`scroll-craft`) plus frontmatter
  standar, sesuai syarat agent modern.
- **Font & PDF**: aset biner (font canvas, PDF contoh tema) disimpan sebagai
  base64 di `aset-biner/` dan didekode installer dengan pemeriksaan checksum,
  supaya repo ini utuh sebagai teks dan mudah di-clone di mana pun.
- **Mode 100x** berjalan lama dan boros token; pakai hanya saat memang perlu.
  CLI pendampingnya ada di repo sumber
  [100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill).
- **Keamanan**: skill bisa berisi skrip yang dijalankan agent di komputermu.
  Baca isi skill sebelum memakainya untuk tugas sensitif. Skill keamanan
  hanya untuk audit defensif pada kode yang berhak kamu periksa.
- **Lisensi**: tiap skill mengikuti lisensi repo sumbernya (MIT, Apache-2.0,
  CC BY-SA 4.0, dll). Rinciannya di
  [SUMBER-DAN-LISENSI.md](SUMBER-DAN-LISENSI.md); jangan hapus file `LICENSE`
  di dalam folder skill.

## Memperbarui & menghapus

```bash
git pull
python3 pasang.py --timpa
```

Menghapus: hapus folder skill dari folder agent kamu, misalnya
`~/.agents/skills/scroll-craft`.

---

Dikurasi oleh [hangxn](https://github.com/hangxn) · Portofolio:
[hangxn.github.io](https://hangxn.github.io/) · Terima kasih kepada semua
pembuat skill di [SUMBER-DAN-LISENSI.md](SUMBER-DAN-LISENSI.md).
