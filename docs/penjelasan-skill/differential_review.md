# differential-review (`differential-review`)

> Kategori: **Keamanan Siber (Trail of Bits)** · Folder asli: [`skills/differential_review`](../../skills/differential_review) · 9 file teks

## Fungsinya apa?

Review perubahan kode dengan fokus regresi keamanan antar-versi.

## Contoh cara memanggilnya

```text
Pakai differential-review, periksa diff ini dari sisi keamanan.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/differential-review` (Claude Code, Cursor, Gemini CLI),
`$differential-review` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Performs security-focused differential review of code changes. Adapts analysis depth to codebase size, uses git blame for context, calculates blast radius by counting callers, checks test coverage of modified code, and generates a markdown report. Use when reviewing a PR, commit, or diff for security vulnerabilities, checking whether a change re-introduces a previously fixed bug, asking what else a change could break, or finding which modified code has no test covering it.

## Sumber

<https://github.com/trailofbits/skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
