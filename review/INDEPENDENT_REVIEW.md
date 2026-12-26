# Candice · Arsip review sebelum revisi Stage 02

> Dokumen historis ini merekam temuan awal. Lihat [status terbaru](../research/RESEARCH_STATE.md) dan [bukti tindak lanjut](../research/review/REVISION_TRACEABILITY.md). Tautan lokal mengarah ke dokumen yang kini telah diperbarui.

26 Desember 2026 · Snapshot lokal `54ddd06` beserta perubahan yang belum di-commit · Claude Code dan Codex

**Rekomendasi saya, buka kembali validasi Stage 02.** Struktur riset Stage 01 lengkap. Sejumlah kesimpulan masih mencampur versi sumber, target dan hasil. Pekerjaan berikutnya adalah menyepakati satu masalah produk dan cara mengujinya. Belum ada skill Candice yang bisa dipasang.

**Usulan janji produk**
*Saat ganti agen, kamu tahu bagian mana yang sudah terbukti, apa yang berubah, dan tes apa yang masih perlu dijalankan.*

Uji janji itu dengan satu skill, `candice-verify`, sebelum membangun sistem memori atau orkestrasi. Penilaian ini merupakan rekomendasi untuk pemilik produk. Semua keputusan di [register pemilik](../research/08-owner-decision-register.md) masih berstatus `Pending Review`.

## 1. Posisi proyek

| Area | Yang ditemukan | Implikasi |
|---|---|---|
| Konsep | Roadmap versi 0.1 dan 15 entri ZIP berisi identitas, hipotesis, prompt, template dan tiga SVG. | Gunakan nama kerja Candice. Tagline dan perangkat visual masih draf. |
| Stage 01 | Seluruh 56 jalur keluaran yang diminta dalam daftar riset di ZIP ada di disk. Ada juga lima berkas kontinuitas. | Kelengkapan struktur sudah tercapai. Validitas klaim diperiksa terpisah. |
| Stage 02 | Delapan dokumen tersedia di [research/review](../research/review/). [Pelacak](../research/PROGRESS.md) menandai 13/13 selesai. Hasil cek saya mendukung satu keputusan, menemukan tujuh revisi parsial dan lima yang masih terbuka. | Koreksi sumber, klaim dan prioritas di bawah sebelum menandai validasi selesai. |
| Stage 03 dan selanjutnya | Katalog memuat enam ide skill. Repo awal berisi 67 Markdown dan tiga CSV, seluruhnya di `research/`. Tidak ada `SKILL.md`, runner, tes produk, adapter atau hasil benchmark. | [Handoff](../research/HANDOFF.md) menyebut implementasi di Stage 03. Dalam master roadmap, Stage 03 menetapkan produk, 04 spesifikasi, 05 PoC dan 06 MVP. |

**Cakupan Git.** Pada awal pemeriksaan, 59 file terlacak, lima di antaranya berubah. Ada 11 file baru yang belum terlacak, termasuk delapan dokumen review. Salinan dari commit `54ddd06` saja akan kehilangan revisi tersebut. Tinjau perubahan sebelum mencatatnya di Git. Jangan menghapus salah satu dokumen risiko sebelum menggabungkan isinya.

## 2. Uji pertama memakai masalah Candice sendiri

Contoh permintaan yang bisa dijadikan tes penerimaan *“Samakan inventaris dan jadikan semua skor Candice N/V dalam CSV yang bisa diimpor.”* Tiga pemeriksaan di bawah dijalankan langsung dengan pembaca CSV dan pemeriksaan teks. Ini simulasi penilaian, belum ada eksekusi Candice.

| Kriteria | Hasil aktual | Status yang tepat |
|---|---|---|
| AC-1 · Sembilan dimensi berlabel N/V | 9 dari 9 baris data di [matriks](../research/comparative-analysis/scoring-matrix.csv) menampilkan N/V. | Lulus untuk isi teks |
| AC-2 · CSV memiliki enam kolom konsisten | Parser membaca satu kolom untuk setiap baris data. Berkas memakai tabel Markdown, judul dan catatan. | Gagal |
| AC-3 · ID sumber sama di dua format | [Markdown](../research/skill-research/complete-skill-inventory.md) berisi delapan entri. [CSV](../research/skill-research/skill-inventory.csv) berisi enam. Dua prinsip PStack hanya di Markdown. Wiki memiliki ID `kh-wiki` dan `kh-llm-wiki`. | Gagal |

**Kesimpulan tugas harus `Failed`.** Agen berikutnya bisa langsung memperbaiki format dan menyatukan ID. Setelah perubahan, jalankan tiga cek lagi. Ini memberi demo yang lebih informatif daripada menunjukkan keberadaan `evidence.json`.

## 3. Apa yang layak diambil dari empat referensi

| Referensi | Pelajaran yang berguna | Cara menerapkannya di Candice |
|---|---|---|
| [GStack · Office Hours][office] dan [Ship][ship] | Uji asumsi dan batasi pekerjaan pada hasil yang dibutuhkan. | Tulis kriteria yang hasilnya bisa diuji. Tanyakan hanya ambiguitas yang mengubah hasil atau risiko. |
| [PStack · Poteto Mode][poteto] dan [pemeriksaan hasil][prove] | Pilih langkah sesuai tugas, buat perubahan kecil dan amati produk sebenarnya. | Untuk CSV, uji dengan parser. Untuk fitur web, periksa interaksi pengguna yang relevan. |
| [Matt Pocock · TDD][tdd] dan [handoff][matt-handoff] | Tes perilaku melalui antarmuka publik, satu perubahan kecil per siklus. | Reproduksi bug, tunjukkan tes gagal lalu lulus. Catat tes yang tersisa agar agen lain bisa meneruskan. |
| [Karpathy · LLM Wiki][wiki] | Pisahkan sumber, pengetahuan hasil sintesis dan aturan pemeliharaan. | Simpan keputusan ringkas beserta sumber dan kapan harus diperiksa ulang. Mulai dengan catatan per tugas. |

### Yang mengubah strategi

- **Bukti otomatis sudah ada.** GStack memiliki [pencatat eksekusi][ledger] dengan identitas perintah, hasil, jumlah tes untuk runner tertentu dan pemeriksaan kebaruan. Ada [Stop hook][gate] untuk perintah yang dipercaya serta [audit rencana][plan-audit]. PStack dapat [membuat skill verifikasi proyek][pverify] dan punya [alur melanjutkan sesi][pickup]. Jadi, klaim umum di [analisis gap](../research/comparative-analysis/gap-analysis.md) terlalu luas.
- **Handoff juga sudah ada.** [Codex–Claude Handoff][direct] mendokumentasikan status bersama dan [hasil verifikasi][direct-verify]. [SDD Skill][sdd] mendokumentasikan penguji yang terpisah. Bandingkan beban setup, akurasi bukti per kriteria dan waktu pemulihan. Keduanya ditinjau dari dokumentasi, belum diuji secara langsung.
- **Soal “AStack”.** Saya mengikuti empat sumber di kit. Karpathy menulis pola LLM Wiki. Dua proyek lain dengan nama serupa juga relevan. [arfan-rfn/astack][arfan] mencatat bukti per alur dan revisi. [ADWilkinson/astack][wilkinson] menggabungkan pengerjaan dan pemeriksaan produk. Keduanya pembanding tambahan.
- **Hipotesis tersisa.** Bisakah developer berpindah agen tanpa menyalin percakapan, tetap mendeteksi bukti yang tidak relevan atau kedaluwarsa, dan mendapat hasil yang bisa diperiksa sendiri dengan satu perintah lokal? Manfaat komparatifnya masih harus diukur.

## 4. Audit 13 revisi

Penilaian terhadap target yang disebut di [matriks revisi](../research/review/REVISION_TRACEABILITY.md). *Parsial* berarti ada substansi yang bisa dipertahankan. *Terbuka* berarti syarat utama belum dipenuhi atau bertentangan dengan berkas tujuan.

| No. | Penilaian | Bukti dan tindakan |
|---|---|---|
| 1 | Terbuka | Inventaris tidak sinkron. Pilih satu sumber data, hasilkan tampilan lainnya dari sumber itu. Tandai cakupan sebagai seleksi atau lengkapi sesuai indeks. |
| 2 | Parsial | SHA singkat di [technical review](../research/review/TECHNICAL_REVIEW.md) dapat diurai. [Registry](../research/03-source-registry.md) dan [snapshot](../research/evidence/repository-snapshots.md) belum mencantumkan versi yang mendukung tiap klaim. Pisahkan ID gist dari ID revisi. |
| 3 | Parsial | N/V benar. Perbaiki format CSV dan beri bukti per skor pembanding atau tandai N/V. Sebutan “Advanced” pada [perbandingan](../research/comparative-analysis/feature-comparison.md) masih target. |
| 4 | Parsial | [Review prior art](../research/review/PRIOR_ART_REVIEW.md) menambah CI dan traceability. Tambahkan pembanding langsung pada bagian 3. Turunkan klaim kebaruan menjadi hipotesis. |
| 5 | Parsial | [Review inovasi](../research/review/INNOVATION_REVIEW.md) memuat empat status. [Mekanisme](../research/innovation/original-mechanisms.md) belum menetapkan validitas, pembatalan bukti dan cara menggabungkan hasil per kriteria. |
| 6 | Parsial | Ada profil risiko. Belum ada contoh keputusan untuk perubahan kecil berisiko tinggi. Uji satu baris perubahan otorisasi dibanding satu baris dokumentasi. |
| 7 | Parsial | Sumber dan konflik disebut di review. [Desain wiki](../research/innovation/innovation-opportunities.md) masih otomatis memperbarui setiap fitur. Tentukan masa berlaku dan siapa yang memvalidasi perubahan. |
| 8 | Didukung | [Keputusan menunda AST khusus](../research/review/REVIEW_DECISIONS.md) masuk akal. Pertahankan diff, compiler atau LSP jika tersedia. Tandai analisis graf khusus sebagai eksperimen jangka panjang. |
| 9 | Terbuka | [Katalog](../research/product-design/proposed-skill-catalog.md) baru berisi ID, nama, kategori dan deskripsi. Definisikan pemicu, masukan, keluaran, kegagalan dan tes untuk skill prioritas dahulu. |
| 10 | Terbuka | [Kompatibilitas](../research/product-design/platform-compatibility.md) menyatukan Codex dan Copilot. Pisahkan dokumentasi dukungan dari hasil uji nyata per host. |
| 11 | Terbuka | [Governance](../research/governance/licensing-analysis.md) menyatakan MIT dipilih, [review](../research/review/REQUIRED_REVISIONS.md) menyatakan pending. Label MIT pada gist dan klaim nama bersih belum didukung. |
| 12 | Terbuka | [Acceptance criteria](../research/validation/acceptance-criteria.md) memakai +15% TSR dan −25% token sebagai syarat rilis. Jadikan hipotesis. [Metodologi](../research/validation/benchmark-methodology.md) perlu kelompok Codex sendiri dan pembanding yang dipisah. |
| 13 | Parsial | README, referensi tambahan dan delapan berkas review ada. Dokumen lama di `governance/governance/risk-assessment.md` dan [risiko baru](../research/governance/risk-assessment.md) masih sama-sama ada. Selaraskan juga handoff dan master roadmap. |

## 5. Yang perlu diperbaiki di sumber dan brand

### Versi sumber

[Indeks pendamping](reference-index.csv) memuat 311 baris dari daftar file GitHub pada versi tertentu. Di kolom `snapshot`, `rujukan` menunjukkan versi yang disebut dalam riset dan `pembanding` menunjukkan versi yang lebih baru. Satu berkas bisa muncul pada dua versi. Indeks mencatat jalur dan tautan. Saya memeriksa isi sumber yang relevan untuk klaim di laporan ini secara selektif.

| Sumber | Revisi rujukan | Snapshot pembanding | Temuan |
|---|---|---|---|
| GStack | [103a1b35][g0] · 34 | [5e799b65][g1] · 74 | [ETHOS lama][lake] memakai *Boil the Lake*. [Versi baru][ocean] memakai *Boil the Ocean*. Filosofi tersebut sendiri tidak menjamin coverage. |
| PStack | [1fcd4d62][p0] · 29 | [3f7f415a][p1] · 63 | Di antaranya ada 18 dan 24 file prinsip. Direktori playbook berisi 12 lalu 22 file Markdown. Angka 24 dan 22 cocok dengan pembanding. Commit yang dicantumkan dalam riset lebih lama. |
| Matt Pocock | [6654f6b6][m0] · 37 | [688f28b1][m1] · 39 | Pada versi rujukan, [refactoring](https://github.com/mattpocock/skills/blob/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76/skills/engineering/tdd/SKILL.md#L34-L38) dipindahkan ke review. |
| Karpathy | [ac46de1a][wiki] · 1 pola | Revisi sama | [Riwayat gist][gist-history] membedakan ID dokumen dan revisinya. |

Angka ketiga repo menghitung nama berkas persis `SKILL.md` di seluruh tree, dibatasi ke `pstack/` untuk Cursor. Termasuk root, contoh uji, otomasi, dan pekerjaan `in-progress` bila ada. Jumlah ini tidak mengukur berapa perintah yang siap pakai. Tambahkan 34 playbook dari dua revisi dan satu gist untuk memperoleh 311 baris. SHA GStack kedua di review, [562a6750][g-alt], juga valid. Jangan menggabungkan fitur beberapa versi menjadi satu klaim.

**Dampak pada [matriks bukti](../research/evidence/claim-evidence-matrix.csv).** Revisi C001 agar menyebut filosofi pada versi yang tepat. Tautkan C002 ke versi PStack yang sesuai. C003 dan C004 didukung sebagai deskripsi metode. Pertahankan C005 dan C006 sebagai usulan. Pisahkan keyakinan atas adanya fitur dari manfaat yang terukur.

**Literatur.** Delapan topik di [referensi tambahan](../research/reference-analysis/additional-references.md) memiliki sumber yang dapat ditelusuri. [ChainSWE][chain] terbit di EMNLP 2026. Penurunan hingga 70% pada rangkaian bug di eksperimen tersebut tidak membuktikan bahwa satu penyebab tunggal menjelaskan setiap kegagalan. Untuk metode evaluasi lihat [RigorBench][rigor], [RELY-SE][rely] dan [Trial by Trace][trace]. Untuk konteks dan dampak perubahan lihat [RIPPLE][ripple], [CodePlan][codeplan], [CodeMEM][codemem] dan [CAT][cat]. Ini pemeriksaan bibliografi dan klaim terpilih. Hasil makalah belum mengukur Candice.

### Nama dan lisensi

**Utamakan Candice. Tunda pemakaian CStack sebagai nama publik.** Ada proyek untuk [Claude Code][cclaude] dan [Codex][ccodex] yang memakai nama tersebut, termasuk [port PStack ke Codex][cport]. Nama paket `cstack` juga muncul di [npm][npm] dan [PyPI][pypi]. Risiko langsungnya adalah pengguna salah mencari atau memasang paket. Ini pemeriksaan nama di ekosistem perangkat lunak. Status merek hukum, domain dan hak pakai Candice masih terbuka. Uji logo tanpa subjudul CStack dan jelaskan manfaat lewat satu contoh kerja.

Lisensi pada snapshot [GStack][gl], [PStack][pl] dan [Matt Pocock][ml] bertuliskan MIT. Saya tidak menemukan pernyataan MIT di teks [LLM Wiki][wiki]. Hapus label MIT pada baris itu sampai ada bukti. Tulis instruksi dan skrip Candice sendiri. Catat asal inspirasi, pertahankan pemberitahuan lisensi yang berlaku jika memakai materi pihak lain, lalu putuskan lisensi Candice secara terpisah. [Panduan GitHub tentang lisensi][license] menjelaskan batas informasi yang dapat disimpulkan dari akses publik.

## 6. Urutan kerja yang saya sarankan

### Sekarang · Tutup selisih Stage 02

1. Satukan inventaris, perbaiki CSV, tautkan setiap klaim kunci ke versi dan lokasi sumber yang sesuai. Bedakan daftar terpilih dari katalog penuh.
2. Selaraskan pelacak, ringkasan, status lisensi, nama, benchmark dan register keputusan. Ubah rekomendasi DEC-04 menjadi persetujuan untuk **mendefinisikan produk**. Catat persetujuan pemilik hanya setelah diberikan.
3. Tinjau ulang contoh tiga pemeriksaan pada bagian 2. Jadikan hasil yang dapat diulang sebagai dasar untuk menutup tiap revisi.

### Stage 03 · Tetapkan satu pengguna, satu alur dan batas MVP

Target awal ialah developer yang sudah punya repo Git dengan tes lokal dan kadang berpindah antara Claude Code dan Codex. Mulai dari bug kecil atau perubahan CLI yang hasilnya bisa diamati. Gunakan satu pintu masuk `candice-verify`. Masukan berupa kriteria dan pemeriksaan yang dipercaya. Keluaran berupa status per kriteria, alasan, bukti dan langkah berikutnya. Jika alurnya terbukti membantu, pertimbangkan `candice-spec` dan `candice-implement`.

| Usulan | Keputusan yang disarankan |
|---|---|
| EDC dan PEG | Uji lebih dulu. Definisikan kapan sebuah klaim boleh diberi status `Verified`. |
| Kontinuitas dan PPCK | Simpan ringkasan per tugas yang dapat dibaca kedua host. Tunda wiki otomatis sampai ada bukti bahwa catatan kecil tidak cukup. |
| AEW | Awali dengan pemisahan sederhana antara pekerjaan rutin dan perubahan sensitif. Uji contoh salah klasifikasi sebelum membuat pembobotan. |
| Arsitektur | Gunakan satu pemeriksa lokal dan instruksi singkat per platform. Tunda daemon, AST kustom, orkestrasi paralel, OpenCode dan installer. |

### Stage 04–05 · Kontrak dan eksperimen pertama

- **Data minimal.** Untuk setiap kriteria, simpan ID, perilaku yang diharapkan, identitas pemeriksaan, versi kriteria, kondisi kode yang diuji termasuk perubahan lokal, lingkungan, hasil, jumlah tes yang benar-benar berjalan bila relevan, dan lokasi bukti. Batasi data sensitif. Jangan menjalankan perintah sembarang dari catatan handoff.
- **Aturan hasil.** `Failed` bila ada pemeriksaan wajib yang gagal. Jika tak ada kegagalan, `Blocked` saat prasyarat menghalangi pemeriksaan wajib. `Partial` bila bukti kedaluwarsa, kurang, dilewati atau tidak relevan. `Verified` hanya bila daftar kriteria tidak kosong dan setiap kriteria memiliki bukti valid. Pertahankan alasan per kriteria. Bukti tidak sah setelah perubahan relevan, termasuk perubahan setelah review. Bila dampaknya belum jelas, periksa ulang secara konservatif.
- **Platform.** [Claude Code][cs] membaca `.claude/skills/<nama>/SKILL.md`. [Codex][os] membaca `.agents/skills/<nama>/SKILL.md` di repo. `agents/openai.yaml` bersifat opsional. [Hook Claude][ch] dan [hook Codex][oh] dapat meminta agen meneruskan pekerjaan melalui `Stop`. Atur batas percobaan. Skill saja tidak bisa menjamin setiap jawaban agen atau memblokir merge. Gunakan hasil pemeriksa sebagai sumber status dan integrasikan ke CI jika kelak perlu memblokir merge. [OpenCode][oc] dapat dievaluasi terpisah.
- **Uji pergantian agen.** Jalankan tiga cek CSV di satu host. Lanjutkan di host lain tanpa chat awal, perbaiki kegagalan lalu ubah isi berkas setelah tes lulus. Ulangi arah sebaliknya. Agen kedua harus menjelaskan status dengan tepat, menolak bukti usang dan menyebut pemeriksaan yang diperlukan. Sertakan kontrol positif semua lulus, tes salah sasaran, nol tes, alat hilang dan laporan rusak.
- **Ukur nilai.** Per host, bandingkan agen standar, checklist singkat, lalu skill dengan pemeriksa. Tambahkan GStack atau alur handoff yang kompatibel sebagai pembanding dan catat perbedaan dukungan. Gunakan revisi awal, model per host, izin, waktu dan penilai independen yang sama. Mulai dengan tiga pengulangan per kasus dan laporkan jumlah mentah. Ukur klaim selesai yang salah dibagi seluruh klaim selesai, keberhasilan tugas dibagi seluruh percobaan, bukti sah yang keliru ditolak, akurasi resume, waktu dan token. Bila tak ada klaim selesai, metrik pertama tidak terdefinisi. Jangan beri skor sempurna karena agen selalu menjawab `Blocked`.
- **Putusan setelah PoC.** Lanjutkan ke MVP bila kedua host menghasilkan keputusan sesuai kasus kontrol dan ada manfaat dibanding checklist pada biaya yang dapat diterima. Bila checklist sama efektif, pertahankan versi sederhana. Tetapkan target persentase setelah memperoleh baseline.

**Batas review.** Pemeriksaan mencakup isi lokal, struktur arsip, konsistensi data, versi dan kode sumber terpilih serta dokumentasi resmi. Saya tidak memasang atau menjalankan proyek pembanding. Belum ada pengujian runtime Candice, pembuktian keunggulan ataupun keputusan final merek dan lisensi.

[office]: https://github.com/garrytan/gstack/blob/103a1b35dc627ba1efa5ddc74f572b9a2f7f9a9d/office-hours/SKILL.md#L1-L11
[ship]: https://github.com/garrytan/gstack/blob/103a1b35dc627ba1efa5ddc74f572b9a2f7f9a9d/ship/SKILL.md#L351-L357
[poteto]: https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/SKILL.md#L106-L110
[prove]: https://github.com/cursor/plugins/blob/1fcd4d626199fd8c018c9aa499e2153782a89cf7/pstack/skills/principle-prove-it-works/SKILL.md#L7-L27
[tdd]: https://github.com/mattpocock/skills/blob/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76/skills/engineering/tdd/SKILL.md#L14-L38
[matt-handoff]: https://github.com/mattpocock/skills/blob/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76/skills/productivity/handoff/SKILL.md#L1-L16
[wiki]: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f/ac46de1ad27f92b28ac95459c782c07f6b8c964a
[gist-history]: https://api.github.com/gists/442a6bf555914893e9891c11519de94f/commits
[ledger]: https://github.com/garrytan/gstack/blob/5e799b65190b66681baa41d6810e049fb21b4ea0/bin/gstack-evidence#L2-L66
[gate]: https://github.com/garrytan/gstack/blob/5e799b65190b66681baa41d6810e049fb21b4ea0/bin/gstack-verify-gate#L1-L25
[plan-audit]: https://github.com/garrytan/gstack/blob/5e799b65190b66681baa41d6810e049fb21b4ea0/ship/sections/plan-completion.md#L67-L113
[pverify]: https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-verification-skill/SKILL.md#L1-L16
[pickup]: https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/session-pickup.md#L1-L11
[direct]: https://github.com/siglernir-ai/codex-claude-handoff/blob/d797c9abe8386d9a845f81036cdc71ee154d1a50/README.md#L31-L46
[direct-verify]: https://github.com/siglernir-ai/codex-claude-handoff/blob/d797c9abe8386d9a845f81036cdc71ee154d1a50/README.md#L810-L835
[sdd]: https://github.com/fpapleux/sdd-skill/blob/ba0c60407320f02ca94bd6b4410608e3398d9f54/README.md#L250-L255
[arfan]: https://github.com/arfan-rfn/astack/blob/4b7ce49dc301f4e226c117c37f9a58719c8bf266/skills/workflow-verify/SKILL.md#L6-L23
[wilkinson]: https://github.com/ADWilkinson/astack/blob/6991e3f97885f1a1f921569872b3c84f4c3a2947/README.md#L66-L80
[g0]: https://github.com/garrytan/gstack/tree/103a1b35dc627ba1efa5ddc74f572b9a2f7f9a9d
[g1]: https://github.com/garrytan/gstack/tree/5e799b65190b66681baa41d6810e049fb21b4ea0
[lake]: https://github.com/garrytan/gstack/blob/103a1b35dc627ba1efa5ddc74f572b9a2f7f9a9d/ETHOS.md#L34-L43
[ocean]: https://github.com/garrytan/gstack/blob/5e799b65190b66681baa41d6810e049fb21b4ea0/ETHOS.md#L35-L58
[p0]: https://github.com/cursor/plugins/tree/1fcd4d626199fd8c018c9aa499e2153782a89cf7/pstack/skills
[p1]: https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills
[m0]: https://github.com/mattpocock/skills/tree/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76/skills
[m1]: https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills
[g-alt]: https://github.com/garrytan/gstack/commit/562a67503ab1308a711d5de17512e092912d0dac
[chain]: https://aclanthology.org/2026.emnlp-main.371/
[rigor]: https://arxiv.org/abs/2606.22678v2
[rely]: https://conf.researchr.org/details/ase-2026/ase-2026-tools-and-data-sets/62/RELY-SE-A-Dashboard-for-Measuring-Operational-Reliability-of-AI-Coding-Agents
[trace]: https://arxiv.org/abs/2610.32285
[ripple]: https://conf.researchr.org/details/icse-2026/icse-2026-research-track/223/From-Seed-to-Scope-Reasoning-to-Identify-Change-Impact-Sets
[codeplan]: https://www.microsoft.com/en-us/research/publication/codeplan-repository-level-coding-using-llms-and-planning/
[codemem]: https://aclanthology.org/2026.findings-acl.834/
[cat]: https://aclanthology.org/2026.findings-acl.1032/
[cclaude]: https://github.com/irg1008/cstack
[ccodex]: https://github.com/parthav09/cstack
[cport]: https://github.com/micic-mihajlo/cstack
[npm]: https://registry.npmjs.org/cstack
[pypi]: https://pypi.org/project/cstack/
[gl]: https://github.com/garrytan/gstack/blob/103a1b35dc627ba1efa5ddc74f572b9a2f7f9a9d/LICENSE
[pl]: https://github.com/cursor/plugins/blob/1fcd4d626199fd8c018c9aa499e2153782a89cf7/pstack/LICENSE
[ml]: https://github.com/mattpocock/skills/blob/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76/LICENSE
[license]: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
[cs]: https://code.claude.com/docs/en/skills
[os]: https://developers.openai.com/codex/skills/
[ch]: https://code.claude.com/docs/en/hooks#stop
[oh]: https://developers.openai.com/codex/hooks/
[oc]: https://opencode.ai/docs/skills/
