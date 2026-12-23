# fp-check (`fp-check`)

> Kategori: **Keamanan Siber (Trail of Bits)** · Folder asli: [`skills/fp_check`](../../skills/fp_check) · 11 file teks

## Fungsinya apa?

Memverifikasi temuan keamanan: asli atau false positive.

## Contoh cara memanggilnya

```text
Pakai fp-check, temuan ini asli atau bukan?
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/fp-check` (Claude Code, Cursor, Gemini CLI),
`$fp-check` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Systematically verifies suspected security bugs to eliminate false positives, producing a TRUE POSITIVE or FALSE POSITIVE verdict with documented evidence for each. Use when asked whether a specific finding is real, exploitable, or a false positive, or to verify or validate a suspected vulnerability \u2014 not for hunting or discovering new bugs.

## Sumber

<https://github.com/trailofbits/skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
