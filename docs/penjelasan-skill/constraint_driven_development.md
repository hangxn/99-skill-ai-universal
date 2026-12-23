# Constraint Driven Development (`constraint-driven-development`)

> Kategori: **Rekayasa Perangkat Lunak** · Folder asli: [`skills/constraint_driven_development`](../../skills/constraint_driven_development) · 5 file teks

## Fungsinya apa?

Membangun dengan batasan yang dinyatakan di awal (ukuran, teknologi, anggaran, tenggat).

## Contoh cara memanggilnya

```text
Pakai constraint-driven-development: situs harus di bawah 100 KB.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/constraint-driven-development` (Claude Code, Cursor, Gemini CLI),
`$constraint-driven-development` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matter, supplies sane default thresholds when they have no number in mind, records everything in CONSTRAINTS.md, and watches the diff for a weakened bar \u2014 new @ts-ignore or eslint-disable suppressions, skipped or deleted tests, assertions stripped out, unimplemented stubs, thresholds edited down. Use when no quality bar is written down, when the user says \"set up constraints\" or \"define our standards\", when the user wants dimensions they care about \u2014 accessibility, web performance, coverage \u2014 set up as enforced constraints, when an agent keeps silencing checks or skipping tests to get to green, when you need a coverage or performance threshold and don't know what number to pick, or when an agent writes more code than anyone will read.

## Sumber

<https://github.com/addyosmani/agent-skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
