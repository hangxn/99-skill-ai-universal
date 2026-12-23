# Using Agent Skills (`using-agent-skills`)

> Kategori: **Rekayasa Perangkat Lunak** · Folder asli: [`skills/using_agent_skills`](../../skills/using_agent_skills) · 4 file teks

## Fungsinya apa?

Meta-skill: membantu agent memilih skill yang paling tepat untuk sebuah tugas dari koleksi ini.

## Contoh cara memanggilnya

```text
Pakai using-agent-skills, pilihkan skill yang tepat untuk tugas ini.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/using-agent-skills` (Claude Code, Cursor, Gemini CLI),
`$using-agent-skills` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow applies to the piece of work at hand. This is the meta-skill that governs how all other skills are discovered and invoked.

## Sumber

<https://github.com/addyosmani/agent-skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
