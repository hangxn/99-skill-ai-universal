# Security And Hardening (`security-and-hardening`)

> Kategori: **Rekayasa Perangkat Lunak** · Folder asli: [`skills/security_and_hardening`](../../skills/security_and_hardening) · 5 file teks

## Fungsinya apa?

Audit dan pengerasan keamanan aplikasi: input, autentikasi, rahasia, dependensi.

## Contoh cara memanggilnya

```text
Pakai security-and-hardening, audit keamanan situs saya.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/security-and-hardening` (Claude Code, Cursor, Gemini CLI),
`$security-and-hardening` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentication, data storage, or external integrations, or when checking a login flow is safe against the OWASP Top Ten. Use when building any feature that accepts untrusted data, manages user sessions or session cookies, or interacts with third-party services. Use when auditing dependencies for known vulnerabilities, triaging package-manager audit findings, or assessing supply-chain risk in a new package. Use when personal data or privacy compliance (GDPR, CCPA) is involved.

## Sumber

<https://github.com/addyosmani/agent-skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
