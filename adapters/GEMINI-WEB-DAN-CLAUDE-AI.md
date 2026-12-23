# Memakai Skill Ini di Gemini Web, Claude.ai, dan Chat AI Lain

Sama seperti ChatGPT: gunakan **paket prompt** dari
`python3 pasang.py --paket-chat` (hasil di folder `paket-chat/`).

- **Gemini (web)**: buat Gem baru, tempel isi file paket sebagai instruksi Gem.
- **Claude.ai**: buat Project, tambahkan file paket ke project knowledge.
- **Grok / DeepSeek / chat AI lain**: tempel isi file paket di pesan pertama,
  lalu sampaikan tugasmu di pesan berikutnya.

Untuk Gemini CLI dan Claude Code (versi terminal), jangan pakai paket prompt;
pasang native dengan `python3 pasang.py --agent gemini` atau
`python3 pasang.py --agent claude`. Lihat
[docs/PANDUAN-SEMUA-AGENT.md](../docs/PANDUAN-SEMUA-AGENT.md).
