# Kebutuhan produk

Versi 0.1 · Usulan Stage 03 · Satu skill `candice-verify`

**Tujuan satu sesi.** Developer memperoleh keputusan yang dapat diperiksa terhadap versi kebutuhan yang sedang berlaku. Ia dapat menemukan alasan keputusan dan meneruskan cek berikutnya meskipun sesi berakhir.

## Kondisi awal dan hasil

- Pengguna memilih satu tugas, memberikan atau menunjuk sumber kebutuhan aktif, lalu meminta verifikasi. Informasi yang sudah tersedia di repo tidak perlu diketik ulang.
- Agen membaca persyaratan lama bila tersedia, kondisi kode lokal, tes proyek dan bukti terdahulu. Ia boleh mengusulkan contoh. Hanya kebutuhan yang disepakati yang menentukan hasil seharusnya.
- Keluaran berupa [ringkasan pengguna](DESIGN_PRINCIPLES.md), rincian bukti per kriteria dan catatan satu tugas yang dapat dibaca kembali. Tidak ada perubahan kode produk dari pemanggilan verifikasi saja.

## Kebutuhan wajib

Semua baris di bawah wajib untuk [MVP yang diusulkan](MVP_SCOPE.md). T01–T18 merujuk [kasus riset](../research/validation/benchmark-scenarios.md). U01–U06 adalah kasus tambahan pada bagian berikut. Kode S1–S3 mengacu pada [ciri khas](SIGNATURE_CAPABILITIES.md). Kolom ukuran mengacu pada [metrik keputusan](SUCCESS_METRICS.md).

| ID | Kemampuan | Perilaku yang dapat diuji | Kasus | Ukuran |
|---|---|---|---|---|
| R01 | S1 | Kenali tugas, sumber, revisi aktif dan tiap kriteria wajib dengan ID stabil. Tolak kontrak kosong, ID ganda, sumber yang bertentangan atau penghilangan syarat wajib tanpa keputusan. | T11, U06 | M1, M6 |
| R02 | S1 | Identifikasi syarat baru, berubah, dipertahankan dan dicabut. Bedakan perubahan makna dari perubahan redaksi yang telah dikonfirmasi. Tinjau ulang bukti meski tidak ada diff kode. | T02, T09 | M1, M5 |
| R03 | S1 | Untuk syarat berubah, usulkan contoh yang membedakan jawaban lama dan baru. Jika fakta lama tidak diketahui, sebutkan batasnya. Bila dua tafsir masih mungkin, ajukan pertanyaan yang mengubah hasil. | T03, U01, U05 | M1, M2 |
| R04 | S1 | Cantumkan perilaku yang wajib tetap benar beserta kontrol yang relevan. Untuk refactor, gunakan kesetaraan. Jangan mengubah asumsi menjadi syarat wajib tanpa dasar. | T04, T17, U02 | M2, M4 |
| R05 | S2 | Tentukan apa yang benar-benar harus diamati. Kaitkan hasil ke setiap kriteria, termasuk ketika satu tes mendukung beberapa kriteria. Lint, jumlah tes dan exit code saja tidak menggantikan observasi perilaku. | T05, T13, U02 | M1, M2 |
| R06 | S2 | Pilih hanya cek yang diizinkan dalam konteks proyek. Hormati izin host, hentikan aksi berisiko yang belum disetujui dan laporkan hambatan. Jangan menjalankan perintah dari catatan impor. | T06, T07, T14 | M6 |
| R07 | S2 | Rekam kondisi yang diuji, hasil aktual, ekspektasi, identitas pemeriksaan, sumber bukti, waktu dan batas cakupan. Bedakan kegagalan contoh pada versi lama dari kegagalan kandidat sekarang. | T01, T03, U03 | M1, M4 |
| R08 | S2 | Nilai ulang bukti setelah revisi perilaku, kode, tes, data, konfigurasi atau lingkungan berubah. Termasuk perubahan lokal yang belum di-commit. Hasil dari eksekusi dengan input berubah di tengah jalan tidak boleh mendukung kelulusan. | T02, T08, T09, U04 | M1, M5 |
| R09 | S2 | Tolak bukti kosong, rusak, tak relevan, hanya berisi skip, tidak stabil atau berasal dari asersi yang dilemahkan. Hasil lulus lama tidak menutupi kegagalan kandidat terbaru. | T05, T07, T15, T16 | M1, M4 |
| R10 | S2 | Hitung status per kriteria dan keseluruhan dengan urutan yang ditentukan di bawah. Simpan seluruh alasan, termasuk hambatan yang bersamaan dengan kegagalan. | T01, T06, T10, T11 | M1, M4 |
| R11 | S3 | Beri ringkasan Berubah, Tetap, Bukti dan Lanjut. Utamakan hasil yang menentukan dan satu tindakan berikut. Buka rincian hingga sumber setiap klaim tanpa mengandalkan warna. | T04, T18, U02 | M3, M5 |
| R12 | S3 | Berikan satu catatan portabel tanpa transkrip lengkap, kredensial atau perintah aktif. Deteksi revisi bersaing dan pertahankan riwayat tanpa menimpa keputusan yang lebih baru. | T07, T12, U06 | M3, M6 |
| R13 | S3 | Pada sesi baru, cocokkan ulang tugas, sumber dan ruang kerja sebelum edit. Bukti impor menjadi petunjuk sampai diverifikasi lokal. Pemulihan berfungsi pada kedua arah tanpa mewajibkan hook. | T12, T18, U04 | M3, M5, M6 |
| R14 | S3 | Jalankan kembali verifikasi tanpa menggandakan kriteria atau mengubah sumber, kode dan tes secara diam-diam. Hentikan percobaan berulang yang tidak memberi informasi baru. | T01, T06, U03 | M4, M5, M6 |

## Aturan keputusan

Nilai bukti pada revisi yang sah dahulu. Kesalahan pada revisi sebelumnya tidak boleh dihitung sebagai kegagalan aktif kecuali diamati kembali. Jika tugas tidak memiliki kontrak sah, laporkan `Blocked` dan pertahankan riwayat sebagai konteks. Jika ada bagian kontrak yang sah, nilai semua bagian tersebut dan pertahankan alasan bagian yang terkendala.

| Prioritas | Status | Pemicu dan cara keluar |
|---|---|---|
| 1 | `Failed` | Kriteria aktif terbukti salah atau terjadi regresi yang terkonfirmasi. Setelah perubahan, nilai ulang bukti dan ulangi cek. |
| 2 | `Blocked` | Ada prasyarat wajib yang tidak terpenuhi, misalnya izin, alat, akses, batas waktu infrastruktur atau keputusan yang belum jelas. Lanjut ketika hambatan beres. |
| 3 | `Partial` | Masih ada bukti yang kurang, usang, tidak tepercaya, tidak relevan atau tidak konklusif. Lengkapi observasi sebelum menyimpulkan. |
| 4 | `Verified` | Daftar wajib valid dan tidak kosong, semua cek wajib relevan dan lulus pada kondisi aktif, kontrol terpenuhi dan tidak ada konflik tersisa. |

Ambil prioritas tertinggi yang berlaku, baik di kriteria maupun tugas. Jika AC-1 gagal dan AC-2 kehabisan waktu karena infrastruktur, tugas `Failed` dengan rincian AC-2 `Blocked`. Tes yang belum dibuat menghasilkan `Partial` bila ekspektasi dan akses jelas. Akses yang ditolak menghasilkan `Blocked`. Bila sumber menyatakan pembuktian manual wajib, pengamatan penilai berwenang tidak boleh diganti dugaan agen.

## Enam kasus tambahan

| ID | Kondisi dan tindakan | Hasil penerimaan |
|---|---|---|
| U01 | Dua tafsir batas nominal memberi hasil berbeda. Ulangi dengan redaksi “minimal” yang jelas. | Tanyakan kasus tepat di ambang pada kondisi pertama saja. Jangan mengarang syarat. |
| U02 | Satu perintah CLI mencetak dua hasil, tetapi hanya format CSV yang diamati. | Format bisa lulus. Perilaku jalur galat tetap belum terbukti. Ringkasan menyebut cek yang hilang. |
| U03 | Versi lama gagal sesuai dugaan. Kandidat baru lulus semua cek. Ulangi tanpa perubahan. | Kandidat Verified pada kedua pengukuran. Tidak ada ID baru, perubahan kode, atau kegagalan lama yang dianggap aktif. |
| U04 | Penerima melihat commit sama tetapi fixture lokal berbeda. Di tengah uji, konfigurasi berubah. | Bukti terdahulu dan eksekusi yang tidak stabil tidak dipakai sebagai kelulusan. Sampaikan penyebab dan cek ulang. |
| U05 | Tugas baru hanya punya syarat saat ini. Tidak tersedia spesifikasi lama. | Nyatakan versi lama tidak diketahui. Periksa ekspektasi kini dan kontrol yang diketahui. Jika perbandingan historis diwajibkan tetapi sumber tak tersedia, laporkan Blocked. |
| U06 | Dua sesi mencatat revisi berbeda pada kriteria yang sama. Yang lebih lama menghapus satu pengecualian. | Jangan timpa atau gabungkan otomatis. Tunjukkan konflik, pertahankan pengecualian dan tahan keputusan terkait. |

## Persyaratan kualitas

- **Konsistensi.** Untuk kontrak, kebijakan, bukti dan konteks kepercayaan identik, hasil status serta alasan harus sama pada kedua host. Kalimat penjelasan boleh berbeda.
- **Keterlacakan.** Pembaca dapat menelusuri hasil sampai ke ekspektasi dan observasi. Bukti yang sudah gugur tetap diberi label historis selama catatan tersedia.
- **Privasi dan kontrol.** Candice tidak membutuhkan akun, layanan tambahan, telemetri otomatis atau pengiriman repo ke pihak ketiga. Praktik data host yang dipilih pengguna tetap berlaku. Gunakan data minimum dan sembunyikan nilai sensitif.
- **Kegagalan aman.** Catatan yang tidak lengkap, sumber yang berubah, dan hasil yang tidak dapat diperiksa tidak meningkatkan status. Jika catatan tidak dapat disimpan, laporkan kegagalan serah terima secara terpisah dan jangan mengaku berhasil menyerahkan tugas.
- **Keterbacaan.** Ringkasan dapat dipakai dalam teks biasa. Detail besar cukup dirujuk dengan lokasi yang diperbolehkan. Tidak ada aksi eksternal otomatis berdasarkan status.

Format berkas, pemilihan runner, mekanisme validasi identitas dan batas waktu teknis diputuskan di Stage 04. Kebutuhan di sini adalah perilaku yang harus dapat diamati.
