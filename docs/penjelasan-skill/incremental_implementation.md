# Incremental Implementation (`incremental-implementation`)

> Kategori: **Rekayasa Perangkat Lunak** · Folder asli: [`skills/incremental_implementation`](../../skills/incremental_implementation) · 4 file teks

## Fungsinya apa?

Implementasi bertahap: satu potong kecil, verifikasi, lanjut potong berikutnya.

## Contoh cara memanggilnya

```text
Pakai incremental-implementation untuk fitur keranjang belanja.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/incremental-implementation` (Claude Code, Cursor, Gemini CLI),
`$incremental-implementation` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more than one file, or when picking up the next task from a plan. Use when rolling a change out behind a feature flag, when you're about to write a large amount of code at once, or when a task feels too big to land in one step.

## Sumber

<https://github.com/addyosmani/agent-skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
