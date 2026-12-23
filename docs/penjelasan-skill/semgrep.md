# semgrep (`semgrep`)

> Kategori: **Keamanan Siber (Trail of Bits)** · Folder asli: [`skills/semgrep`](../../skills/semgrep) · 11 file teks

## Fungsinya apa?

Memindai kode dengan aturan Semgrep untuk pola berbahaya yang dikenal.

## Contoh cara memanggilnya

```text
Pakai semgrep, pindai repo ini.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/semgrep` (Claude Code, Cursor, Gemini CLI),
`$semgrep` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Runs a Semgrep security scan over a codebase: detects languages, selects rulesets, presents the plan for explicit approval, then runs every approved ruleset through scripts/run-scans.sh, which batches the semgrep processes and writes scans.json, and merges the output to SARIF. Supports two scan modes, \"run all\" for full ruleset coverage and \"important only\" for security findings at medium-to-high confidence and impact. Uses Semgrep Pro for cross-file taint analysis when it is available. Use when asked to scan code for vulnerabilities, run a security audit with Semgrep, find bugs, or perform static analysis. For the same scan without the approval gate, use the /static-analysis:semgrep-scan workflow.

## Sumber

<https://github.com/trailofbits/skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
