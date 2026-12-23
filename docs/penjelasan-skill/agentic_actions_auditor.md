# agentic-actions-auditor (`agentic-actions-auditor`)

> Kategori: **Keamanan Siber (Trail of Bits)** · Folder asli: [`skills/agentic_actions_auditor`](../../skills/agentic_actions_auditor) · 17 file teks

## Fungsinya apa?

Audit workflow agent dan CI dari risiko injeksi dan kebocoran rahasia.

## Contoh cara memanggilnya

```text
Pakai agentic-actions-auditor, audit workflow GitHub Actions saya.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/agentic-actions-auditor` (Claude Code, Cursor, Gemini CLI),
`$agentic-actions-auditor` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Audits GitHub Actions workflows for security vulnerabilities in AI agent integrations including Claude Code Action, Gemini CLI, OpenAI Codex, and GitHub AI Inference. Detects attack vectors where attacker-controlled input reaches AI agents running in CI/CD pipelines, including env var intermediary patterns, direct expression injection, dangerous sandbox configurations, and wildcard user allowlists. Use when reviewing workflow files that invoke AI coding agents, auditing CI/CD pipeline security for prompt injection risks, or evaluating agentic action configurations.

## Sumber

<https://github.com/trailofbits/skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
