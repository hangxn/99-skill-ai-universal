# Petunjuk untuk Agent AI

Repo ini berisi **99 skill agent** di folder `skills/` (satu folder per skill,
masing-masing dengan `SKILL.md`), katalog berbahasa Indonesia di
[`KATALOG.md`](KATALOG.md) dan [`katalog.json`](katalog.json), serta installer
universal [`pasang.py`](pasang.py).

## Cara memakai skill dari repo ini

1. Baca `katalog.json` atau `KATALOG.md` untuk menemukan skill yang cocok
   dengan tugas pengguna (cocokkan dari `penjelasan` dan `deskripsi_asli`).
2. Baca `skills/<nama-skill>/SKILL.md` secara utuh sebelum mengerjakan tugas,
   lalu ikuti isinya. File pendukung (references, scripts, templates) ada di
   folder yang sama; path di dalam SKILL.md relatif terhadap folder itu.
3. Sebutkan skill yang kamu pakai di awal jawaban, misalnya:
   "Saya pakai skill `code-review-and-quality`."
4. Jangan memuat semua 99 skill sekaligus; muat hanya yang relevan agar
   konteks tetap bersih.

## Memasang skill ke agent lain

Jalankan `python3 pasang.py --help`. Tanpa opsi, installer memasang ke
`~/.agents/skills` (Codex, Cursor, Gemini CLI, OpenCode, Copilot) dan
`~/.claude/skills` (Claude Code), sekaligus mengubah nama folder jadi
kebab-case dan menambahkan frontmatter standar `name`/`description`.

## Aturan penting

- Isi skill dipertahankan dalam bahasa aslinya (umumnya Bahasa Inggris) agar
  pemicu dan istilahnya tetap bekerja; dokumentasi repo ini berbahasa Indonesia.
- Lisensi tiap skill mengikuti repo sumbernya, lihat `SUMBER-DAN-LISENSI.md`.
  Jangan menghapus file `LICENSE`/`LICENSE.txt` di dalam folder skill.
- Skill keamanan (Trail of Bits) hanya untuk audit defensif pada kode yang
  memang berhak kamu periksa.
- Mode `100x` dan keluarganya berjalan lama dan boros token; pakai hanya bila
  pengguna memintanya secara eksplisit.
