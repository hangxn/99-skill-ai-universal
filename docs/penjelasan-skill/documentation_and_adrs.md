# Documentation And ADRs (`documentation-and-adrs`)

> Kategori: **Rekayasa Perangkat Lunak** · Folder asli: [`skills/documentation_and_adrs`](../../skills/documentation_and_adrs) · 3 file teks

## Fungsinya apa?

Dokumentasi teknis dan catatan keputusan arsitektur (ADR) yang berguna.

## Contoh cara memanggilnya

```text
Pakai documentation-and-adrs, tulis ADR pilihan database.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/documentation-and-adrs` (Claude Code, Cursor, Gemini CLI),
`$documentation-and-adrs` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Records decisions and documentation, and detects when documentation has drifted from the code it describes. Use when you need to document an architecture decision (ADR) or the reasoning behind a design choice, when changing public APIs, shipping features, when docs may be stale or out of sync with the code they describe, when working out which module docs are still accurate, or when setting up a check so docs cannot silently go out of date again.

## Sumber

<https://github.com/addyosmani/agent-skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
