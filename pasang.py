#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Installer universal 99 Skill AI.

Memasang skill dari folder `skills/` di repo ini ke folder skill milik
agent AI kamu, sekaligus mengubah formatnya jadi standar Agent Skills
(nama folder kebab-case + frontmatter `name`/`description` di SKILL.md)
supaya dikenali Claude Code, Codex, Gemini CLI, OpenCode, Cursor,
GitHub Copilot, Antigravity, dan agent lain yang membaca SKILL.md.

Contoh:
  python3 pasang.py                      # universal: ~/.agents + ~/.claude
  python3 pasang.py --semua              # semua folder native tiap agent
  python3 pasang.py --agent opencode     # hanya OpenCode
  python3 pasang.py --agent claude,codex # Claude Code + Codex
  python3 pasang.py --proyek .           # pasang ke proyek saat ini
  python3 pasang.py --skill scroll-craft,humanizer
  python3 pasang.py --daftar             # lihat daftar 99 skill
  python3 pasang.py --paket-chat         # buat paket prompt untuk ChatGPT/Gemini web/dll
  python3 pasang.py --timpa              # timpa skill yang sudah ada (update)
"""
import argparse
import base64
import hashlib
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent
SKILLS = ROOT / "skills"
HOME = pathlib.Path.home()

# Folder global (untuk semua proyek) tiap agent.
GLOBAL = {
    "claude": HOME / ".claude/skills",
    "codex": HOME / ".agents/skills",
    "gemini": HOME / ".gemini/skills",
    "opencode": HOME / ".config/opencode/skills",
    "cursor": HOME / ".cursor/skills",
    "copilot": HOME / ".copilot/skills",
    "antigravity": HOME / ".gemini/config/skills",
    "agents": HOME / ".agents/skills",  # folder bersama: Codex, Cursor, Gemini, OpenCode, Copilot
}
# Folder di dalam proyek (relatif terhadap root proyek).
PROYEK = {
    "claude": ".claude/skills",
    "codex": ".agents/skills",
    "gemini": ".gemini/skills",
    "opencode": ".opencode/skills",
    "cursor": ".cursor/skills",
    "copilot": ".github/skills",
    "antigravity": ".agents/skills",
    "agents": ".agents/skills",
}


def muat_katalog():
    data = json.loads((ROOT / "katalog.json").read_text(encoding="utf-8"))
    return {k["nama"]: k for k in data["skill"]}


def kebab(nama):
    return nama.replace("_", "-")


def rapikan_skill_md(teks, nama_universal, deskripsi):
    """Tambahkan frontmatter standar dan bersihkan catatan instalasi lokal."""
    # Buang komentar HTML instalasi di awal file (berisi path lokal pemilik repo).
    teks = re.sub(r"^\s*<!--.*?-->\s*", "", teks, count=1, flags=re.S)
    # Path lokal pemilik repo -> relatif terhadap folder skill.
    teks = teks.replace("~/workspace/custom-skills/", "")
    teks = teks.replace("`~/workspace/tools/100x-engineer-skill/bin/100x.mjs`",
                        "`100x` (CLI dari repo sumber 100x-engineer-skill)")
    teks = teks.replace("~/workspace/tools/100x-engineer-skill",
                        "folder CLI 100x dari repo sumbernya")
    desk = (deskripsi or nama_universal).replace('"', "'").strip()
    if len(desk) > 1000:
        desk = desk[:997].rstrip() + "..."
    front = f'---\nname: {nama_universal}\ndescription: "{desk}"\n---\n\n'
    return front + teks.lstrip("\n")


def pasang_satu(nama, info, tujuan_root, timpa):
    asal = SKILLS / nama
    tujuan = tujuan_root / kebab(nama)
    if tujuan.exists():
        if not timpa:
            return "lewati (sudah ada, pakai --timpa untuk update)"
        shutil.rmtree(tujuan)
    tujuan.mkdir(parents=True)
    for p in sorted(asal.rglob("*")):
        if p.is_dir():
            continue
        rel = p.relative_to(asal)
        q = tujuan / rel
        q.parent.mkdir(parents=True, exist_ok=True)
        if rel.as_posix() == "SKILL.md":
            q.write_text(rapikan_skill_md(p.read_text(encoding="utf-8", errors="ignore"),
                                           kebab(nama), info.get("deskripsi_asli", "")),
                         encoding="utf-8")
        else:
            shutil.copy2(p, q)
    return "terpasang"


def pasang_aset_biner(nama_terpilih, tujuan_root):
    """Dekode font/PDF dari aset-biner/*.b64 ke skill yang membutuhkannya."""
    manifest_path = ROOT / "aset-biner/manifest.json"
    if not manifest_path.exists():
        return
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for grup in ("font", "lain"):
        for item in manifest.get(grup, []):
            sumber = (ROOT / "aset-biner/font-canvas" / (item["nama"] + ".b64")
                      if grup == "font" else ROOT / "aset-biner" / (item["nama"] + ".b64"))
            if not sumber.exists():
                continue
            data = base64.b64decode(sumber.read_text(encoding="utf-8"))
            if hashlib.sha256(data).hexdigest() != item["sha256"]:
                print(f"  ! {item['nama']}: checksum tidak cocok, dilewati")
                continue
            for rel in item["tujuan"]:
                skill = rel.split("/")[0]
                if skill not in nama_terpilih:
                    continue
                sisa = "/".join(rel.split("/")[1:])
                q = tujuan_root / kebab(skill) / sisa
                q.parent.mkdir(parents=True, exist_ok=True)
                q.write_bytes(data)


def buat_paket_chat(katalog, nama_terpilih, keluar):
    """Paket prompt untuk agent chat tanpa folder skill (ChatGPT, Gemini web, Claude.ai, dll)."""
    keluar.mkdir(parents=True, exist_ok=True)
    for nama in nama_terpilih:
        info = katalog[nama]
        badan = (SKILLS / nama / "SKILL.md").read_text(encoding="utf-8", errors="ignore")
        badan = re.sub(r"^\s*<!--.*?-->\s*", "", badan, count=1, flags=re.S)
        isi = f"""# Paket Skill: {info['judul']} ({kebab(nama)})

Cara pakai: tempel seluruh isi file ini sebagai instruksi di awal chat,
atau unggah sebagai knowledge/instruksi proyek (Custom GPT, Projects,
Gemini Gems, dan sejenisnya), lalu sampaikan tugasmu.

Kategori: {info['kategori']}
Fungsi: {info['penjelasan']}
Contoh: {info['contoh_prompt']}

---

{badan}
"""
        (keluar / (kebab(nama) + ".md")).write_text(isi, encoding="utf-8")
    print(f"Paket chat dibuat: {len(nama_terpilih)} file di {keluar}")


def main():
    ap = argparse.ArgumentParser(description="Pasang 99 Skill AI ke agent kamu.")
    ap.add_argument("--agent", default="", help="claude,codex,gemini,opencode,cursor,copilot,antigravity,agents (pisah koma)")
    ap.add_argument("--semua", action="store_true", help="pasang ke semua folder native tiap agent")
    ap.add_argument("--proyek", nargs="?", const=".", default=None, help="pasang ke folder proyek (default: folder saat ini)")
    ap.add_argument("--skill", default="", help="hanya skill tertentu, pisah koma (nama snake_case atau kebab-case)")
    ap.add_argument("--tujuan", default="", help="folder tujuan khusus")
    ap.add_argument("--timpa", action="store_true", help="timpa skill yang sudah ada")
    ap.add_argument("--daftar", action="store_true", help="tampilkan daftar skill lalu keluar")
    ap.add_argument("--paket-chat", action="store_true", help="buat paket prompt untuk ChatGPT/Gemini web/Claude.ai/dll")
    args = ap.parse_args()

    katalog = muat_katalog()
    if args.daftar:
        for nama in sorted(katalog):
            k = katalog[nama]
            print(f"{kebab(nama):45s} [{k['kategori']}] {k['penjelasan']}")
        print(f"\nTotal: {len(katalog)} skill")
        return

    if args.skill:
        diminta = [s.strip().replace("-", "_") for s in args.skill.split(",") if s.strip()]
        tidak_ada = [s for s in diminta if s not in katalog]
        if tidak_ada:
            sys.exit(f"Skill tidak ditemukan: {', '.join(tidak_ada)}. Lihat --daftar.")
        terpilih = diminta
    else:
        terpilih = sorted(katalog)

    if args.paket_chat:
        buat_paket_chat(katalog, terpilih, ROOT / "paket-chat")
        return

    tujuan_list = []
    if args.tujuan:
        tujuan_list = [pathlib.Path(args.tujuan).expanduser()]
    elif args.proyek is not None:
        root_proyek = pathlib.Path(args.proyek).expanduser().resolve()
        agents = ([a.strip() for a in args.agent.split(",") if a.strip()]
                  or (list(PROYEK) if args.semua else ["agents", "claude"]))
        tujuan_list = [root_proyek / PROYEK[a] for a in agents if a in PROYEK]
    else:
        agents = ([a.strip() for a in args.agent.split(",") if a.strip()]
                  or (list(GLOBAL) if args.semua else ["agents", "claude"]))
        salah = [a for a in agents if a not in GLOBAL]
        if salah:
            sys.exit(f"Agent tidak dikenal: {', '.join(salah)}. Pilihan: {', '.join(GLOBAL)}")
        tujuan_list = [GLOBAL[a] for a in agents]

    # Dedupe tujuan yang sama (mis. codex dan agents sama-sama ~/.agents/skills).
    unik = []
    for t in tujuan_list:
        if t not in unik:
            unik.append(t)

    for tujuan_root in unik:
        tujuan_root.mkdir(parents=True, exist_ok=True)
        hasil = {}
        for nama in terpilih:
            status = pasang_satu(nama, katalog[nama], tujuan_root, args.timpa)
            hasil[status] = hasil.get(status, 0) + 1
        pasang_aset_biner(set(terpilih), tujuan_root)
        ringkas = ", ".join(f"{v} {k}" for k, v in sorted(hasil.items()))
        print(f"{tujuan_root}: {ringkas}")

    print("\nSelesai. Buka ulang agent kamu, lalu panggil skill dengan namanya,")
    print("misalnya /scroll-craft (Claude Code/Cursor/Gemini) atau $scroll-craft (Codex),")
    print("atau cukup jelaskan tugasnya dan agent memilih skill yang cocok.")


if __name__ == "__main__":
    main()
