# entry-point-analyzer (`entry-point-analyzer`)

> Kategori: **Keamanan Siber (Trail of Bits)** · Folder asli: [`skills/entry_point_analyzer`](../../skills/entry_point_analyzer) · 12 file teks

## Fungsinya apa?

Memetakan titik masuk yang bisa diserang dari luar sistem.

## Contoh cara memanggilnya

```text
Pakai entry-point-analyzer, petakan permukaan serangan aplikasi.
```

Di agent yang mendukung skill secara native, kamu juga bisa menyebut namanya
langsung, misalnya `/entry-point-analyzer` (Claude Code, Cursor, Gemini CLI),
`$entry-point-analyzer` (Codex), atau cukup jelaskan tugasnya dan agent akan
memilih skill yang cocok dari deskripsinya.

## Deskripsi asli (Bahasa Inggris, untuk pemicu otomatis agent)

> Analyzes smart contract codebases to identify state-changing entry points for security auditing. Detects externally callable functions that modify state, categorizes them by access level (public, admin, role-restricted, contract-only), and generates structured audit reports. Excludes view/pure/read-only functions. Use when auditing smart contracts (Solidity, Vyper, Solana/Rust, Move, TON, CosmWasm) or when asked to find entry points, audit flows, external functions, access control patterns, or privileged operations.

## Sumber

<https://github.com/trailofbits/skills>

Lisensi mengikuti repo sumbernya; file `LICENSE`/`LICENSE.txt` di dalam folder
skill (bila ada) adalah acuan resminya. Ringkasannya ada di
[SUMBER-DAN-LISENSI.md](../../SUMBER-DAN-LISENSI.md).
