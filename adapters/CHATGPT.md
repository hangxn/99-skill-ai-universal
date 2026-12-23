# Memakai Skill Ini di ChatGPT

ChatGPT tidak punya folder skill, jadi gunakan **paket prompt**:

1. Di komputer kamu, jalankan:
   ```bash
   python3 pasang.py --paket-chat --skill humanizer
   ```
   Ganti `humanizer` dengan skill yang kamu mau, atau hapus `--skill ...`
   untuk membuat paket semua 99 skill.
2. Hasilnya: `paket-chat/<nama-skill>.md`.
3. Pilih cara pakai:
   - **Custom GPT**: buat GPT baru, unggah file paket sebagai knowledge,
     tulis instruksi "Ikuti skill di file knowledge untuk setiap tugas."
   - **Project**: tambahkan file paket ke file Project.
   - **Chat biasa**: tempel seluruh isi file paket di pesan pertama,
     lalu sampaikan tugasmu.

Satu paket = satu skill. Untuk tugas berbeda, buat GPT/Project berbeda
atau ganti paketnya. Skill yang butuh skrip/terminal hanya bisa diikuti
sebagai panduan cara kerja di ChatGPT.
