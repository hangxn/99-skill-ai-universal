# Panduan Memasang di Semua Agent AI

Skill di repo ini memakai format terbuka **Agent Skills**: satu folder per
skill, berisi `SKILL.md` plus file pendukung (referensi, skrip, template).
Agent modern membaca format ini secara native; yang membedakan hanya folder
tempat skill diletakkan. Installer [`pasang.py`](../pasang.py) mengurus
semuanya, termasuk mengubah nama folder jadi kebab-case dan menambahkan
frontmatter standar `name`/`description` yang disyaratkan agent lain.

## Cara tercepat (semua agent sekaligus)

```bash
git clone https://github.com/hangxn/99-skill-ai-universal.git
cd 99-skill-ai-universal
python3 pasang.py            # Linux/macOS; Windows: .\pasang.ps1
```

Tanpa opsi, installer memasang ke dua folder yang menjangkau hampir semua
agent:

- `~/.agents/skills` — dibaca Codex, Cursor, Gemini CLI, OpenCode, dan Copilot.
- `~/.claude/skills` — dibaca Claude Code (dan juga Cursor/OpenCode).

Buka ulang agent kamu, lalu panggil skill dengan namanya atau cukup jelaskan
tugasnya; agent memilih skill yang cocok dari deskripsinya.

## Tabel folder tiap agent

| Agent | Global (semua proyek) | Di dalam proyek | Cara memanggil |
|---|---|---|---|
| Claude Code | `~/.claude/skills` | `.claude/skills` | `/nama-skill` atau otomatis |
| OpenAI Codex | `~/.agents/skills` | `.agents/skills` | `$nama-skill`, `/skills`, atau otomatis |
| Gemini CLI | `~/.gemini/skills` (atau `~/.agents/skills`) | `.gemini/skills` (atau `.agents/skills`) | `/skills list`, lalu otomatis setelah izin |
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` | otomatis lewat tool `skill` |
| Cursor | `~/.cursor/skills` | `.cursor/skills` | `/nama-skill` atau otomatis |
| GitHub Copilot | `~/.copilot/skills` | `.github/skills` | otomatis |
| Google Antigravity | `~/.gemini/config/skills` | `.agents/skills` | `/nama-skill` atau otomatis |
| Agent lain pendukung SKILL.md | `~/.agents/skills` | `.agents/skills` | mengikuti agent masing-masing |

Pasang hanya ke agent tertentu:

```bash
python3 pasang.py --agent opencode
python3 pasang.py --agent claude,codex,gemini
python3 pasang.py --semua          # semua folder native di tabel di atas
```

Pasang ke satu proyek saja (ikut ter-commit, tim kamu ikut dapat):

```bash
cd proyek-kamu
python3 /path/ke/99-skill-ai-universal/pasang.py --proyek .
```

Pasang sebagian skill saja, atau perbarui yang sudah ada:

```bash
python3 pasang.py --skill scroll-craft,humanizer,code-review-and-quality
python3 pasang.py --timpa          # update: timpa versi lama
python3 pasang.py --daftar         # lihat daftar 99 skill
```

## Agent chat tanpa folder skill (ChatGPT, Gemini web, Claude.ai, dll)

ChatGPT, Gemini versi web, Claude.ai, Grok, DeepSeek, dan chat AI lain tidak
punya folder skill. Untuk mereka, repo ini menyediakan **paket prompt**: satu
file Markdown per skill yang isinya instruksi skill itu, siap ditempel atau
diunggah.

```bash
python3 pasang.py --paket-chat                          # semua 99 skill
python3 pasang.py --paket-chat --skill humanizer        # satu skill saja
```

Hasilnya ada di folder `paket-chat/`. Cara memakainya:

- **ChatGPT**: buat Custom GPT atau Project, unggah file paket sebagai
  knowledge/instruksi; atau tempel isinya di awal chat.
- **Claude.ai**: buat Project, tambahkan file paket ke project knowledge.
- **Gemini**: buat Gem, tempel isi paket sebagai instruksi Gem.
- **Chat AI apa pun**: tempel isi paket di pesan pertama, lalu sampaikan
  tugasmu di pesan berikutnya.

Catatan jujur: di agent chat, skill yang butuh menjalankan skrip (misalnya
`ui-ux-pro-max`, `webapp-testing`, `semgrep`) hanya bisa diikuti sebagai
panduan cara kerja, karena tidak ada akses file/terminal. Di agent coding
(Claude Code, Codex, OpenCode, dll) skill yang sama berjalan penuh.

## Tanpa installer (manual)

1. Salin folder skill dari `skills/` ke folder agent kamu (lihat tabel).
2. Ubah nama folder dari snake_case jadi kebab-case
   (mis. `scroll_craft` → `scroll-craft`).
3. Tambahkan frontmatter di baris paling atas `SKILL.md`:

   ```markdown
   ---
   name: scroll-craft
   description: "Deskripsi singkat kapan skill ini dipakai."
   ---
   ```

   Deskripsi asli tiap skill ada di `katalog.json` (kolom `deskripsi_asli`).

## Masalah umum

- **Skill tidak muncul**: buka ulang agent; pastikan strukturnya
  `<folder-skill>/<nama-skill>/SKILL.md`, bukan bersarang dua tingkat.
- **Gemini CLI tidak memuat skill proyek**: folder workspace harus dipercaya
  dulu (`/trust`), lalu `/skills reload`.
- **Nama bentrok**: skill proyek menimpa skill global dengan nama sama.
  Itu normal; hapus salah satu bila tidak diinginkan.
- **Font canvas hilang**: skill `canvas-design` dan `ui-styling` butuh font
  dari `aset-biner/`; installer mendekodenya otomatis. Bila memasang manual,
  jalankan installer sekali atau dekode file `.b64` di `aset-biner/font-canvas/`.
