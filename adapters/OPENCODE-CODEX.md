# Memakai Skill Ini di OpenCode dan Codex

Keduanya membaca format SKILL.md secara native.

```bash
python3 pasang.py --agent opencode   # ~/.config/opencode/skills
python3 pasang.py --agent codex      # ~/.agents/skills
```

- **OpenCode** juga membaca `~/.claude/skills` dan `~/.agents/skills`,
  jadi instalasi universal (`python3 pasang.py`) sudah cukup.
- **Codex** memanggil skill dengan `$nama-skill` atau lewat `/skills`,
  dan juga memilih otomatis dari deskripsi skill.

Setelah memasang, buka ulang agent agar skill baru terdeteksi.
