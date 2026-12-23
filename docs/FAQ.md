# Tanya Jawab

## Apa itu skill agent?

Skill adalah folder berisi `SKILL.md`: instruksi cara kerja khusus untuk
satu jenis tugas (misalnya review kode, desain UI, audit keamanan), kadang
dilengkapi skrip dan referensi. Agent membacanya hanya saat tugas cocok,
jadi konteks tidak penuh oleh instruksi yang tidak relevan.

## Kenapa isi skill masih Bahasa Inggris, padahal repo ini Bahasa Indonesia?

Semua dokumentasi, katalog, penjelasan, dan installer di repo ini berbahasa
Indonesia. Isi `SKILL.md` dipertahankan dalam bahasa aslinya karena pemicu
otomatis, istilah teknis, dan skrip di dalamnya dirancang untuk teks itu;
menerjemahkannya membabi buta berisiko merusak cara kerjanya. Penjelasan
Bahasa Indonesia tiap skill ada di [KATALOG.md](../KATALOG.md) dan
`docs/penjelasan-skill/`. Kamu tetap bisa memberi perintah ke agent dalam
Bahasa Indonesia.

## Apakah harus memasang semua 99 skill?

Tidak. Pasang yang kamu butuhkan saja:
`python3 pasang.py --skill scroll-craft,humanizer`.
Memasang semua juga aman; agent hanya memuat skill yang relevan, tapi
daftar deskripsinya ikut terbaca di awal sesi.

## Apakah skill ini aman?

Skill adalah instruksi plus kadang skrip yang agent jalankan di komputermu.
Koleksi ini diambil dari repo open-source terkenal (lihat
[SUMBER-DAN-LISENSI.md](../SUMBER-DAN-LISENSI.md)), tetapi tetap baca isi
skill sebelum memakainya untuk tugas sensitif, terutama skill keamanan dan
mode 100x. Jangan pernah menempel API key ke dalam chat; skill yang butuh
kunci API menyebutkannya di dokumentasinya.

## Bagaimana cara memperbarui?

```bash
git pull
python3 pasang.py --timpa
```

## Bagaimana cara menghapus?

Hapus folder skill dari folder agent kamu, misalnya
`~/.agents/skills/scroll-craft` dan `~/.claude/skills/scroll-craft`.

## Bisakah dipakai di agent yang tidak disebut di sini?

Bisa, selama agent itu membaca format SKILL.md (folder `~/.agents/skills`
adalah standar bersama) atau menerima instruksi teks (pakai
`--paket-chat`). Lihat [PANDUAN-SEMUA-AGENT.md](PANDUAN-SEMUA-AGENT.md).
