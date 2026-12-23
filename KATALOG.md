# Katalog 99 Skill

Semua skill dalam koleksi ini, dikelompokkan per kategori. Klik nama skill untuk penjelasan lengkap berbahasa Indonesia, atau klik foldernya untuk melihat isi aslinya.

> Nama universal (kebab-case) adalah nama yang dipakai setelah dipasang dengan `pasang.py`, misalnya `scroll_craft` menjadi `scroll-craft`.


## Rekayasa Perangkat Lunak (26 skill)

| Skill | Fungsinya | Contoh prompt |
|---|---|---|
| [`using-agent-skills`](docs/penjelasan-skill/using_agent_skills.md) | Meta-skill: membantu agent memilih skill yang paling tepat untuk sebuah tugas dari koleksi ini. | "Pakai using-agent-skills, pilihkan skill yang tepat untuk tugas ini." |
| [`interview-me`](docs/penjelasan-skill/interview_me.md) | Menggali kebutuhan lewat tanya-jawab terarah sebelum mulai membangun, supaya tidak salah arah. | "Pakai interview-me, tanya saya sampai kebutuhannya jelas." |
| [`idea-refine`](docs/penjelasan-skill/idea_refine.md) | Mematangkan ide mentah jadi konsep yang tajam: masalah, pengguna, dan bentuk solusinya. | "Pakai idea-refine untuk mematangkan ide aplikasi ini." |
| [`spec-driven-development`](docs/penjelasan-skill/spec_driven_development.md) | Menulis spesifikasi dulu sebelum kode, jadi hasil akhir sesuai kesepakatan. | "Pakai spec-driven-development, buat spec fitur login dulu." |
| [`constraint-driven-development`](docs/penjelasan-skill/constraint_driven_development.md) | Membangun dengan batasan yang dinyatakan di awal (ukuran, teknologi, anggaran, tenggat). | "Pakai constraint-driven-development: situs harus di bawah 100 KB." |
| [`planning-and-task-breakdown`](docs/penjelasan-skill/planning_and_task_breakdown.md) | Memecah tugas besar jadi langkah kecil yang berurutan dan bisa diverifikasi. | "Pakai planning-and-task-breakdown, pecah proyek ini jadi tugas kecil." |
| [`incremental-implementation`](docs/penjelasan-skill/incremental_implementation.md) | Implementasi bertahap: satu potong kecil, verifikasi, lanjut potong berikutnya. | "Pakai incremental-implementation untuk fitur keranjang belanja." |
| [`test-driven-development`](docs/penjelasan-skill/test_driven_development.md) | Tulis tes dulu, baru implementasi sampai tes hijau (red-green-refactor). | "Pakai test-driven-development untuk fungsi hitung diskon." |
| [`context-engineering`](docs/penjelasan-skill/context_engineering.md) | Mengatur konteks yang diberikan ke agent agar hasil konsisten dan tidak melantur. | "Pakai context-engineering, rapikan konteks proyek ini." |
| [`source-driven-development`](docs/penjelasan-skill/source_driven_development.md) | Keputusan teknis berdasarkan dokumentasi/sumber resmi, bukan tebakan model. | "Pakai source-driven-development, cek dokumentasi resmi dulu." |
| [`doubt-driven-development`](docs/penjelasan-skill/doubt_driven_development.md) | Menyerang asumsi sendiri sebelum lanjut, untuk menangkap kesalahan sejak dini. | "Pakai doubt-driven-development, tantang rencana saya ini." |
| [`frontend-ui-engineering`](docs/penjelasan-skill/frontend_ui_engineering.md) | Membangun UI produksi: komponen, state, responsif, dan aksesibel. | "Pakai frontend-ui-engineering, buat halaman katalog produk." |
| [`api-and-interface-design`](docs/penjelasan-skill/api_and_interface_design.md) | Merancang API dan antarmuka modul yang bersih, konsisten, dan mudah dipakai. | "Pakai api-and-interface-design, rancang API pembayaran." |
| [`browser-testing-with-devtools`](docs/penjelasan-skill/browser_testing_with_devtools.md) | Menguji aplikasi web langsung di browser dengan DevTools: jaringan, konsol, performa. | "Pakai browser-testing-with-devtools, tes alur checkout." |
| [`debugging-and-error-recovery`](docs/penjelasan-skill/debugging_and_error_recovery.md) | Mencari akar masalah bug secara sistematis, bukan menambal gejala. | "Pakai debugging-and-error-recovery, cari akar bug ini." |
| [`code-review-and-quality`](docs/penjelasan-skill/code_review_and_quality.md) | Review kode menyeluruh: kebenaran, keamanan, performa, keterbacaan, tes. | "Pakai code-review-and-quality, review perubahan terakhir." |
| [`code-simplification`](docs/penjelasan-skill/code_simplification.md) | Menyederhanakan kode tanpa mengubah perilaku: lebih sedikit, lebih jelas. | "Pakai code-simplification, sederhanakan modul ini." |
| [`security-and-hardening`](docs/penjelasan-skill/security_and_hardening.md) | Audit dan pengerasan keamanan aplikasi: input, autentikasi, rahasia, dependensi. | "Pakai security-and-hardening, audit keamanan situs saya." |
| [`performance-optimization`](docs/penjelasan-skill/performance_optimization.md) | Mengukur dan memperbaiki performa berdasarkan data, bukan perasaan. | "Pakai performance-optimization, cari yang membuat situs lambat." |
| [`git-workflow-and-versioning`](docs/penjelasan-skill/git_workflow_and_versioning.md) | Alur Git rapi: branch, commit, versioning, dan rilis yang aman. | "Pakai git-workflow-and-versioning, siapkan rilis v1.2." |
| [`ci-cd-and-automation`](docs/penjelasan-skill/ci_cd_and_automation.md) | Otomasi tes dan deploy dengan pipeline CI/CD yang bisa dipercaya. | "Pakai ci-cd-and-automation, buat pipeline GitHub Actions." |
| [`deprecation-and-migration`](docs/penjelasan-skill/deprecation_and_migration.md) | Migrasi dan penghentian fitur lama secara aman tanpa mematahkan pengguna. | "Pakai deprecation-and-migration, rencanakan migrasi database." |
| [`documentation-and-adrs`](docs/penjelasan-skill/documentation_and_adrs.md) | Dokumentasi teknis dan catatan keputusan arsitektur (ADR) yang berguna. | "Pakai documentation-and-adrs, tulis ADR pilihan database." |
| [`observability-and-instrumentation`](docs/penjelasan-skill/observability_and_instrumentation.md) | Logging, metrik, dan tracing agar masalah produksi cepat ketahuan. | "Pakai observability-and-instrumentation, pasang logging terstruktur." |
| [`shipping-and-launch`](docs/penjelasan-skill/shipping_and_launch.md) | Checklist peluncuran: verifikasi akhir, rollback plan, dan pemantauan rilis. | "Pakai shipping-and-launch, siapkan checklist rilis besok." |
| [`accessibility-engineering`](docs/penjelasan-skill/accessibility_engineering.md) | Aksesibilitas web: kontras, fokus keyboard, label, dan pembaca layar. | "Pakai accessibility-engineering, audit aksesibilitas halaman ini." |

## Superpowers — Cara Kerja Agent (15 skill)

| Skill | Fungsinya | Contoh prompt |
|---|---|---|
| [`superpowers-using-superpowers`](docs/penjelasan-skill/superpowers_using_superpowers.md) | Meta-skill Superpowers: cara memilih dan memakai skill Superpowers lainnya. | "Pakai using-superpowers, skill apa yang cocok untuk tugas ini?" |
| [`superpowers-brainstorming`](docs/penjelasan-skill/superpowers_brainstorming.md) | Menggali apa yang benar-benar diinginkan pengguna sebelum membangun apa pun. | "Pakai brainstorming, gali dulu kebutuhan saya sebelum buat fitur." |
| [`superpowers-writing-plans`](docs/penjelasan-skill/superpowers_writing_plans.md) | Menulis rencana implementasi rinci yang siap dieksekusi langkah demi langkah. | "Pakai writing-plans, buat rencana implementasi fitur ini." |
| [`superpowers-executing-plans`](docs/penjelasan-skill/superpowers_executing_plans.md) | Mengeksekusi rencana tertulis dengan checkpoint dan verifikasi tiap tahap. | "Pakai executing-plans, jalankan rencana di file ini." |
| [`superpowers-subagent-driven-development`](docs/penjelasan-skill/superpowers_subagent_driven_development.md) | Membagi pekerjaan ke subagent dengan review dua tahap: spesifikasi dan kualitas. | "Pakai subagent-driven-development untuk tugas besar ini." |
| [`superpowers-dispatching-parallel-agents`](docs/penjelasan-skill/superpowers_dispatching_parallel_agents.md) | Menjalankan beberapa agent paralel untuk tugas yang saling bebas. | "Pakai dispatching-parallel-agents, kerjakan tiga modul sekaligus." |
| [`superpowers-test-driven-development`](docs/penjelasan-skill/superpowers_test_driven_development.md) | Disiplin TDD versi Superpowers: tidak ada kode produksi tanpa tes gagal dulu. | "Pakai test-driven-development versi superpowers." |
| [`superpowers-systematic-debugging`](docs/penjelasan-skill/superpowers_systematic_debugging.md) | Debugging sistematis empat fase: reproduksi, isolasi, hipotesis, perbaikan. | "Pakai systematic-debugging, bug ini belum ketemu akarnya." |
| [`superpowers-requesting-code-review`](docs/penjelasan-skill/superpowers_requesting_code_review.md) | Meminta review kode dengan konteks yang tepat sebelum merge. | "Pakai requesting-code-review untuk branch ini." |
| [`superpowers-receiving-code-review`](docs/penjelasan-skill/superpowers_receiving_code_review.md) | Menerima masukan review secara teknis: verifikasi dulu, baru terapkan. | "Pakai receiving-code-review, tanggapi komentar reviewer ini." |
| [`superpowers-using-git-worktrees`](docs/penjelasan-skill/superpowers_using_git_worktrees.md) | Bekerja di git worktree terpisah agar branch utama tetap bersih. | "Pakai using-git-worktrees, buat ruang kerja untuk fitur ini." |
| [`superpowers-finishing-a-development-branch`](docs/penjelasan-skill/superpowers_finishing_a_development_branch.md) | Menutup branch pengembangan: tes, pilihan merge/PR, dan bersih-bersih. | "Pakai finishing-a-development-branch, selesaikan branch ini." |
| [`superpowers-verification-before-completion`](docs/penjelasan-skill/superpowers_verification_before_completion.md) | Bukti dulu, baru klaim selesai: jalankan verifikasi sebelum menyatakan beres. | "Pakai verification-before-completion sebelum bilang selesai." |
| [`superpowers-writing-skills`](docs/penjelasan-skill/superpowers_writing_skills.md) | Menulis skill baru yang benar: pemicu jelas, isi padat, teruji. | "Pakai writing-skills, buatkan skill untuk alur kerja saya." |
| [`superpowers-diagnosing-superpowers`](docs/penjelasan-skill/superpowers_diagnosing_superpowers.md) | Mendiagnosis masalah pada skill Superpowers itu sendiri. | "Pakai diagnosing-superpowers, kenapa skill tidak terpicu?" |

## Keamanan Siber (Trail of Bits) (8 skill)

| Skill | Fungsinya | Contoh prompt |
|---|---|---|
| [`audit-context-building`](docs/penjelasan-skill/audit_context_building.md) | Membangun konteks audit keamanan: memetakan sistem sebelum mencari celah. | "Pakai audit-context-building sebelum audit kode ini." |
| [`differential-review`](docs/penjelasan-skill/differential_review.md) | Review perubahan kode dengan fokus regresi keamanan antar-versi. | "Pakai differential-review, periksa diff ini dari sisi keamanan." |
| [`semgrep`](docs/penjelasan-skill/semgrep.md) | Memindai kode dengan aturan Semgrep untuk pola berbahaya yang dikenal. | "Pakai semgrep, pindai repo ini." |
| [`sharp-edges`](docs/penjelasan-skill/sharp_edges.md) | Mencari API dan desain yang rawan disalahgunakan sampai jadi celah keamanan. | "Pakai sharp-edges, cari desain rawan di modul ini." |
| [`fp-check`](docs/penjelasan-skill/fp_check.md) | Memverifikasi temuan keamanan: asli atau false positive. | "Pakai fp-check, temuan ini asli atau bukan?" |
| [`entry-point-analyzer`](docs/penjelasan-skill/entry_point_analyzer.md) | Memetakan titik masuk yang bisa diserang dari luar sistem. | "Pakai entry-point-analyzer, petakan permukaan serangan aplikasi." |
| [`agentic-actions-auditor`](docs/penjelasan-skill/agentic_actions_auditor.md) | Audit workflow agent dan CI dari risiko injeksi dan kebocoran rahasia. | "Pakai agentic-actions-auditor, audit workflow GitHub Actions saya." |
| [`supply-chain-risk-auditor`](docs/penjelasan-skill/supply_chain_risk_auditor.md) | Audit risiko dependensi dan rantai pasok perangkat lunak. | "Pakai supply-chain-risk-auditor, periksa dependensi proyek ini." |

## UI/UX & Desain (15 skill)

| Skill | Fungsinya | Contoh prompt |
|---|---|---|
| [`ui-ux-pro-max`](docs/penjelasan-skill/ui_ux_pro_max.md) | Intelijen desain UI/UX: gaya, palet warna, tipografi, dan aturan UX yang bisa dicari lokal. | "Pakai ui-ux-pro-max, buatkan design system untuk aplikasi keuangan." |
| [`ui-styling`](docs/penjelasan-skill/ui_styling.md) | Styling UI dengan Tailwind, shadcn/ui, dan tema canvas yang konsisten. | "Pakai ui-styling, rapikan tampilan dashboard ini." |
| [`design`](docs/penjelasan-skill/design.md) | Desain visual menyeluruh: logo, identitas, ikon, dan aset sosial. | "Pakai design, buatkan arah identitas visual brand saya." |
| [`design-system`](docs/penjelasan-skill/design_system.md) | Membangun design system: token warna, tipografi, spacing, dan komponen. | "Pakai design-system, buat token desain dari brand ini." |
| [`brand`](docs/penjelasan-skill/brand.md) | Pedoman brand: suara, warna, tipografi, dan aturan pemakaian logo. | "Pakai brand, susun brand guideline sederhana." |
| [`banner-design`](docs/penjelasan-skill/banner_design.md) | Mendesain banner promosi untuk web, sosial media, dan iklan. | "Pakai banner-design, buat banner promo ukuran Instagram." |
| [`slides`](docs/penjelasan-skill/slides.md) | Membuat slide presentasi dengan tata letak dan visual yang rapi. | "Pakai slides, buat deck presentasi produk 8 slide." |
| [`frontend-design`](docs/penjelasan-skill/frontend_design.md) | Arah visual khas dan anti-generik untuk antarmuka web. | "Pakai frontend-design, buat landing page yang tidak pasaran." |
| [`scroll-craft`](docs/penjelasan-skill/scroll_craft.md) | Landing page sinematik berbasis scroll (scrollytelling) dengan verifikasi visual. | "Pakai scroll-craft, buat landing page portofolio yang sinematik." |
| [`canvas-design`](docs/penjelasan-skill/canvas_design.md) | Desain grafis di canvas: poster, sampul, dan karya visual statis. | "Pakai canvas-design, buat poster acara komunitas." |
| [`theme-factory`](docs/penjelasan-skill/theme_factory.md) | Membuat dan menerapkan tema visual ke artefak: slide, dokumen, halaman. | "Pakai theme-factory, buat tema gelap biru elektrik." |
| [`frontend-slides`](docs/penjelasan-skill/frontend_slides.md) | Presentasi HTML dari nol: slide web interaktif tanpa PowerPoint. | "Pakai frontend-slides, buat presentasi HTML tentang produk saya." |
| [`algorithmic-art`](docs/penjelasan-skill/algorithmic_art.md) | Seni generatif dengan p5.js: flow field, partikel, dan pola algoritmik. | "Pakai algorithmic-art, buat art generatif untuk hero situs." |
| [`claude-d3js`](docs/penjelasan-skill/claude_d3js.md) | Visualisasi data interaktif dengan D3.js: grafik, peta, dan diagram. | "Pakai d3-viz, buat grafik penjualan interaktif." |
| [`web-asset-generator`](docs/penjelasan-skill/web_asset_generator.md) | Menghasilkan favicon, ikon PWA, dan gambar Open Graph untuk situs. | "Pakai web-asset-generator, buatkan favicon dan gambar OG." |

## Mode 100x — Bangun Besar & Terverifikasi (13 skill)

| Skill | Fungsinya | Contoh prompt |
|---|---|---|
| [`100x`](docs/penjelasan-skill/100x.md) | Mode bangun besar: prototipe pertama yang mengesankan, lalu dibuktikan benar. Lama dan boros token, pakai saat memang perlu. | "Pakai 100x, bangun prototipe aplikasi ini sampai terbukti." |
| [`100x-setup`](docs/penjelasan-skill/100x_setup.md) | Menyiapkan lingkungan dan perkakas mode 100x sebelum mulai. | "Pakai 100x-setup, siapkan dulu perkakasnya." |
| [`100x-mockup`](docs/penjelasan-skill/100x_mockup.md) | Mockup cepat untuk menilai arah visual sebelum dibangun penuh. | "Pakai 100x-mockup, buat mockup halaman utama." |
| [`100x-grind`](docs/penjelasan-skill/100x_grind.md) | Mode kerja panjang dan tekun menyelesaikan daftar tugas besar. | "Pakai 100x-grind, selesaikan daftar tugas ini." |
| [`100x-solo`](docs/penjelasan-skill/100x_solo.md) | Mode mandiri: agent mengambil keputusan sendiri dan mencatatnya. | "Pakai 100x-solo, kerjakan tanpa menunggu saya." |
| [`100x-overnight`](docs/penjelasan-skill/100x_overnight.md) | Mode semalam: pekerjaan besar berjalan saat pemilik pergi, dengan catatan keputusan. | "Pakai 100x-overnight, lanjutkan pembangunan malam ini." |
| [`100x-judge`](docs/penjelasan-skill/100x_judge.md) | Penilaian ketat terhadap hasil kerja: apa yang benar-benar terbukti. | "Pakai 100x-judge, nilai hasil ini dengan ketat." |
| [`100x-bakeoff`](docs/penjelasan-skill/100x_bakeoff.md) | Membandingkan dua pendekatan dengan membangun keduanya dan memilih pemenang. | "Pakai 100x-bakeoff, bandingkan dua desain ini." |
| [`100x-adhd`](docs/penjelasan-skill/100x_adhd.md) | Format jawaban super ringkas dan mudah dipindai untuk mode 100x. | "Pakai 100x-adhd, jawab singkat saja." |
| [`100x-status`](docs/penjelasan-skill/100x_status.md) | Laporan status singkat pekerjaan 100x yang sedang berjalan. | "Pakai 100x-status, sampai mana progresnya?" |
| [`100x-report`](docs/penjelasan-skill/100x_report.md) | Laporan akhir pekerjaan 100x: hasil, bukti, dan sisa pekerjaan. | "Pakai 100x-report, buatkan laporan akhirnya." |
| [`100x-continue`](docs/penjelasan-skill/100x_continue.md) | Melanjutkan pekerjaan 100x yang terputus dari titik terakhir. | "Pakai 100x-continue, lanjutkan yang kemarin." |
| [`100x-wrapup`](docs/penjelasan-skill/100x_wrapup.md) | Menutup pekerjaan 100x dengan rapi: ringkasan, bersih-bersih, serah terima. | "Pakai 100x-wrapup, tutup pekerjaan ini." |

## Konten, Bisnis & Produktivitas (15 skill)

| Skill | Fungsinya | Contoh prompt |
|---|---|---|
| [`content-research-writer`](docs/penjelasan-skill/content_research_writer.md) | Riset dan menulis konten bersumber: artikel, esai, dan materi edukasi. | "Pakai content-research-writer, tulis artikel tentang topik ini." |
| [`changelog-generator`](docs/penjelasan-skill/changelog_generator.md) | Membuat changelog rapi dari riwayat commit Git. | "Pakai changelog-generator, buat changelog rilis terakhir." |
| [`competitive-ads-extractor`](docs/penjelasan-skill/competitive_ads_extractor.md) | Membedah iklan kompetitor untuk menemukan pola pesan yang bekerja. | "Pakai competitive-ads-extractor, bedah iklan kompetitor ini." |
| [`domain-name-brainstormer`](docs/penjelasan-skill/domain_name_brainstormer.md) | Brainstorming nama domain yang bagus dan memeriksa ketersediaannya. | "Pakai domain-name-brainstormer, carikan nama domain untuk toko saya." |
| [`file-organizer`](docs/penjelasan-skill/file_organizer.md) | Merapikan file dan folder yang berantakan jadi struktur yang masuk akal. | "Pakai file-organizer, rapikan folder unduhan saya." |
| [`image-enhancer`](docs/penjelasan-skill/image_enhancer.md) | Meningkatkan kualitas gambar: resolusi, ketajaman, dan warna. | "Pakai image-enhancer, perbaiki foto produk ini." |
| [`invoice-organizer`](docs/penjelasan-skill/invoice_organizer.md) | Merapikan invoice dan catatan tagihan jadi rekap yang jelas. | "Pakai invoice-organizer, rekap invoice bulan ini." |
| [`lead-research-assistant`](docs/penjelasan-skill/lead_research_assistant.md) | Riset calon klien: profil perusahaan, kontak, dan sudut pendekatan. | "Pakai lead-research-assistant, riset calon klien ini." |
| [`meeting-insights-analyzer`](docs/penjelasan-skill/meeting_insights_analyzer.md) | Mengambil keputusan dan tindak lanjut dari transkrip rapat. | "Pakai meeting-insights-analyzer, ringkas transkrip rapat ini." |
| [`raffle-winner-picker`](docs/penjelasan-skill/raffle_winner_picker.md) | Mengundi pemenang giveaway secara adil dan transparan. | "Pakai raffle-winner-picker, undi pemenang dari daftar ini." |
| [`slack-gif-creator`](docs/penjelasan-skill/slack_gif_creator.md) | Membuat GIF animasi untuk Slack dan chat tim. | "Pakai slack-gif-creator, buat GIF perayaan rilis." |
| [`tailored-resume-generator`](docs/penjelasan-skill/tailored_resume_generator.md) | CV yang disesuaikan dengan lowongan tertentu tanpa mengarang pengalaman. | "Pakai tailored-resume-generator, sesuaikan CV saya untuk lowongan ini." |
| [`twitter-algorithm-optimizer`](docs/penjelasan-skill/twitter_algorithm_optimizer.md) | Mengoptimalkan postingan X/Twitter agar jangkauannya lebih baik. | "Pakai twitter-algorithm-optimizer, perbaiki utas ini." |
| [`youtube-downloader`](docs/penjelasan-skill/youtube_downloader.md) | Mengunduh video YouTube untuk keperluan yang sah, misalnya materi belajar sendiri. | "Pakai youtube-downloader, unduh video tutorial ini." |
| [`doc-coauthoring`](docs/penjelasan-skill/doc_coauthoring.md) | Menulis dokumen bersama secara terstruktur: proposal, spesifikasi, keputusan. | "Pakai doc-coauthoring, susun proposal ini bersama saya." |

## Gaya Bahasa (4 skill)

| Skill | Fungsinya | Contoh prompt |
|---|---|---|
| [`humanizer`](docs/penjelasan-skill/humanizer.md) | Mengubah teks yang terdengar seperti AI jadi tulisan manusia, tanpa mengubah makna. | "Pakai humanizer, buat teks ini terdengar alami." |
| [`caveman`](docs/penjelasan-skill/caveman.md) | Mode jawaban padat ala manusia gua: jawaban dulu, basa-basi dibuang, fakta tetap utuh. | "/caveman — jawab padat mulai sekarang." |
| [`ultracave`](docs/penjelasan-skill/ultracave.md) | Kompresi maksimum: fragmen sependek mungkin, tiap fakta sekali saja. | "/ultracave — sepadat mungkin." |
| [`megacave`](docs/penjelasan-skill/megacave.md) | Mode padat register Tionghoa klasik (wenyan), jauh lebih sedikit karakter. | "/megacave — mode wenyan." |

## Membuat Skill & MCP, Pengujian Web (3 skill)

| Skill | Fungsinya | Contoh prompt |
|---|---|---|
| [`skill-creator`](docs/penjelasan-skill/skill_creator.md) | Membuat dan memperbaiki skill agent baru sesuai format standar. | "Pakai skill-creator, buatkan skill untuk alur kerja saya." |
| [`mcp-builder`](docs/penjelasan-skill/mcp_builder.md) | Membangun MCP server agar agent bisa memakai API dan data eksternal. | "Pakai mcp-builder, buat MCP server untuk API ini." |
| [`webapp-testing`](docs/penjelasan-skill/webapp_testing.md) | Menguji aplikasi web dengan Playwright: alur pengguna dan tangkapan layar bukti. | "Pakai webapp-testing, tes alur login dan belanja." |
