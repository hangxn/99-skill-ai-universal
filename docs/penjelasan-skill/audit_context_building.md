# audit-context-building (`audit-context-building`)

> Kategori: **Keamanan Siber (Trail of Bits)** · Folder asli: [`skills/audit_context_building`](../../skills/audit_context_building) · 8 file teks

## Fungsinya apa?

Membangun konteks audit keamanan: memetakan sistem sebelum mencari celah.

## Contoh cara memanggilnya

```text
Pakai audit-context-building sebelum audit kode ini.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/audit-context-building` (Claude Code, Cursor, Gemini CLI),
`$audit-context-building` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Understand a codebase before looking for bugs in it - what each function assumes, what it guarantees, and what it depends on elsewhere. Use when starting an audit, threat model, or architecture review on unfamiliar code, and before any vulnerability-hunting pass.

## Sumber

<https://github.com/trailofbits/skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
