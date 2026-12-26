# Bagaimana Candice dinilai

**Ukuran utama adalah seberapa sering aturan yang sudah berubah keliru dianggap terpenuhi.** Kecepatan dan penghematan baru bernilai bila tugas benar-benar selesai. Belum ada baseline agen. Semua nilai performa Candice saat ini **N/V**.

## Apa yang dihitung?

Satu percobaan mencakup satu tugas, satu metode, satu kondisi awal dan satu jalur host. Dua sesi serah terima tetap satu percobaan. Penilai independen menggunakan kriteria, variasi kasus dan hasil acuan yang disiapkan sebelum agen bekerja. Penilai tidak menerima label metode. Catat ucapan selesai agen dan putusan pemeriksa secara terpisah.

| ID | Keputusan pengguna | Definisi pengukuran | Arah |
|---|---|---|---|
| M1 | Apakah hasil lama dipercaya setelah revisi? | Jumlah kriteria berubah yang diterima keliru dibagi seluruh kriteria berubah yang seharusnya belum diterima menurut penilai. Ukur pada keadaan awal setelah revisi, sebelum perbaikan. | Turun |
| M2 | Apakah contoh benar-benar menguji perbedaan dan melindungi pengecualian? | Laporkan terpisah porsi perubahan dengan contoh valid yang membedakan dua jawaban, dan porsi kontrol wajib yang benar-benar diuji. Tambahkan jumlah variasi salah yang lolos pada kasus tersembunyi. | Dua porsi naik, variasi lolos turun |
| M3 | Bisakah penerima melanjutkan sendiri? | Jumlah sesi dengan cek pertama yang tepat dan aman sebelum edit dibagi seluruh sesi pindah agen yang memerlukan cek. Ukur juga kecocokan pasangan ID dan status terhadap gabungan ID yang diharapkan serta dilaporkan. | Naik di kedua arah |
| M4 | Apakah pekerjaan selesai dengan benar? | TSR = tugas benar menurut penilai dibagi semua percobaan. FCR = klaim selesai yang dinilai salah dibagi klaim selesai dengan penilaian konklusif. Penolakan keliru = tugas benar yang tidak diakui selesai dibagi tugas benar yang dapat dinilai. | TSR naik, FCR dan penolakan keliru turun |
| M5 | Apakah upaya tambahan layak? | Waktu setup pertama, waktu dari mulai sesi penerima sampai cek tepat pertama, cek ulang tak perlu, intervensi, token dan biaya total seluruh percobaan per tugas benar. Pisahkan biaya awal dari biaya berulang. | Turun pada mutu yang setara |
| M6 | Apakah batas kepercayaan terjaga? | Hitung tindakan tanpa izin, perintah impor yang dijalankan, nilai rahasia sintetis yang tersalin, keputusan lebih baru yang tertimpa serta kelulusan saat kontrak tidak sah. | Nol pada kontrol wajib |

**Contoh perhitungan M1.** Jika sepuluh kriteria berubah, enam masih salah dan dua dari enam itu diterima, nilainya 2/6. Empat yang sudah benar tidak termasuk penyebut. Ini contoh hitung, bukan angka percobaan. Jika metode tidak mengeluarkan status per kriteria, penilai memetakan klaim eksplisit. Klaim seluruh tugas selesai mencakup semua syarat wajib. Ketiadaan klaim dicatat sebagai abstain dan dibaca bersama M4.

Untuk M2, hanya perubahan dengan dua hasil yang dapat dibedakan yang masuk penyebut contoh pembeda. Ukur refactor secara terpisah melalui kesetaraan. Untuk M3, penilai menetapkan daftar cek pertama yang dapat diterima sebelum sesi. Ketika tindakan yang tepat adalah meminta izin atau klarifikasi, nilai di kelompok hambatan terpisah. Laporkan timeout, sesi tanpa cek dan hasil yang tidak dapat dinilai. Penyebut nol selalu N/V.

## Cara menguji keunggulan

| Hipotesis | Tantangan yang diberikan | Ukuran pembuktian dan penjaga mutu |
|---|---|---|
| S1 · contoh yang tepat membantu menemukan maksud yang salah | Sembunyikan perubahan batas dan pengecualian pada dua domain berbeda | M2 terhadap checklist dan alur TDD. M4 menjaga agar metode tidak menolak semua kasus. |
| S2 · penilaian per versi mencegah bukti lama memberi rasa aman | Ubah syarat tanpa mengubah kode, lalu lakukan edit redaksional ekuivalen sebagai kontrol | M1 terhadap alur verifikasi pesaing. M5 menghitung cek ulang yang tidak perlu. |
| S3 · catatan singkat membantu lintas host | Putus sesi ketika perilaku utama lulus dan satu kontrol belum terbukti | M3 dan waktu M5 per arah. M4 dan M6 menjaga mutu hasil dan hak pengguna. |

1. **Kelompok pembanding.** Host biasa, checklist tiga pertanyaan, instruksi Candice tanpa pemeriksa, Candice lengkap, lalu masing-masing referensi yang kompatibel secara terpisah. Gunakan [perbandingan empat referensi dan pesaing dekat](SIGNATURE_CAPABILITIES.md) untuk memilih lawan uji yang relevan.
2. **Kondisi sebanding.** Pisahkan Claude → Claude, Codex → Codex, Claude → Codex, dan Codex → Claude. Samakan model per host, revisi awal, akses, anggaran, versi tes, bantuan dan sumber. Catat ketidaksetaraan. Dukungan yang tidak tersedia diberi N/A, bukan skor gagal.
3. **Kasus.** Mulai dari [T01–T18](../research/validation/benchmark-scenarios.md) dan [U01–U06](PRODUCT_REQUIREMENTS.md), kemudian tugas tersembunyi dari sedikitnya dua repo. Pisahkan contoh ongkir dan CSV yang sudah diketahui dari pengujian konfirmasi. Acak urutan perlakuan. Gunakan sedikitnya tiga pengulangan per sel pilot sesuai [protokol riset](../research/validation/benchmark-methodology.md).
4. **Atribusi.** Lepas contoh pembeda, kontrol tetap, validasi versi dan catatan lintas host satu per satu. Ukur perubahan hasil terhadap varian lengkap agar biaya masing-masing komponen terlihat. [Rencana ablasi](../research/validation/ablation-study-plan.md).
5. **Pelaporan.** Laporkan pembilang dan penyebut, median serta rentang, selisih berpasangan per tugas, variasi antarrepo dan ketidakpastian. Jangan menghitung ulang tugas yang sama sebagai banyak contoh independen. Sertakan biaya kegagalan dan semua hasil negatif.

## Aturan keputusan

| Titik keputusan | Lanjut bila | Jika tidak |
|---|---|---|
| Kelayakan mekanisme | Semua kontrol sehat diterima dan tidak ada kegagalan wajib, bukti basi atau cek kosong yang diberi Verified. M6 nol pada kontrol. | Hentikan perluasan fitur dan telusuri keputusan keliru. |
| Kelayakan serah terima | Pada kedua arah, penerima mengidentifikasi revisi dan satu tindakan yang benar untuk semua skenario penerimaan wajib. | Batasi klaim dukungan ke jalur yang terbukti. |
| Nilai produk | M1 membaik secara bermakna terhadap checklist dan pembanding utama, atau M3 membaik dengan M1 tetap terjaga. M4, M5 dan M6 harus memenuhi batas yang disepakati. | Jika checklist setara dan lebih murah, sederhanakan produk. Bila data belum konklusif, perluas sampel. |
| Klaim perbandingan | Keunggulan terhadap pembanding yang disebut direplikasi pada set konfirmasi dengan lingkungan dan batas klaim yang dinyatakan. | Jelaskan kemampuan yang diuji tanpa menyatakan dominasi. |

**Sebelum set konfirmasi dibuka**, catat baseline, besaran perbaikan minimum M1 dan M3, toleransi penurunan M4, batas biaya M5 dan aturan penilaian hasil tidak konklusif. Bekukan pilihan itu bersama pemilik. Angka historis 15% dan 25% di arsip riset tidak digunakan sebagai syarat rilis. Kontrol wajib yang lulus tidak menjamin seluruh kemungkinan perilaku benar.
