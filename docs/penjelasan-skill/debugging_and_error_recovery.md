# Debugging And Error Recovery (`debugging-and-error-recovery`)

> Kategori: **Rekayasa Perangkat Lunak** · Folder asli: [`skills/debugging_and_error_recovery`](../../skills/debugging_and_error_recovery) · 4 file teks

## Fungsinya apa?

Mencari akar masalah bug secara sistematis, bukan menambal gejala.

## Contoh cara memanggilnya

```text
Pakai debugging-and-error-recovery, cari akar bug ini.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/debugging-and-error-recovery` (Claude Code, Cursor, Gemini CLI),
`$debugging-and-error-recovery` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavior doesn't match expectations, or you encounter any unexpected error. Use when you need to figure out what broke and why \u2014 a systematic approach to finding and fixing the root cause rather than guessing. Use when asked what broke, why a test started failing, or why code throws, even when the diff, the function, or the stack trace is pasted inline and the cause looks obvious from reading it, so that the cause is named, the fix is minimal, and the reply says how to confirm it.

## Sumber

<https://github.com/addyosmani/agent-skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
