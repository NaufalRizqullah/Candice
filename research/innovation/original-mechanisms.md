# Kontrak verifikasi yang diusulkan

Draf keputusan Stage 02 untuk menguji hipotesis. Nama historis EDC merujuk pada hubungan kriteria dengan bukti. PEG merujuk pada pemeriksa yang menghitung status. Tidak ada runner Candice yang telah dirilis.

## Masukan dan keluaran

| Rekaman | Data minimum | Yang membuatnya tidak sah |
|---|---|---|
| Tugas | ID, repo, revisi kontrak, sumber permintaan, daftar kriteria wajib dan batas perubahan | daftar kosong, ID ganda, kriteria wajib dihapus tanpa keputusan |
| Kriteria | ID stabil, versi, perilaku lama bila diketahui, ekspektasi kini, contoh pembeda atau kesetaraan, larangan regresi, jenis dan ID cek | sumber bertentangan, hasil yang diharapkan tidak jelas, contoh tanpa observasi |
| Pemeriksaan | ID dan versi dari konfigurasi lokal tepercaya, ruang kerja, input, batas waktu, hasil yang diamati, tes terpilih, identitas lingkungan dan aturan penilaian | dipilih oleh berkas handoff saja, scope ambigu, tes tidak relevan atau dilemahkan |
| Bukti per eksekusi | ID eksekusi, produsen, waktu, ID kriteria dan cek, kondisi sebelum dan sesudah, versi tes dan fixture, status proses, jumlah tes relevan, aktual vs ekspektasi, rujukan log teredaksi | hasil parsial, perubahan input selama eksekusi, artefak hilang atau produsen tidak dipercaya |
| Laporan | revisi tugas, hasil per kriteria dan keseluruhan, alasan, bukti sah dan gugur, langkah berikutnya | hanya ringkasan chat, klaim tanpa rekaman eksekusi |

## Keputusan

1. Cocokkan tugas dan versi sumber yang disepakati. Tandai kriteria baru, diubah, dipertahankan dan dihapus. Perubahan yang belum disepakati menahan penilaian. Menafsirkan makna tetap memerlukan pertimbangan manusia atau agen. Pemeriksa hanya mengevaluasi kontrak eksplisit.
2. Baca data penerima tanpa mengeksekusi teks, URL atau perintah impor. Pilih cek yang diizinkan konfigurasi lokal. Output tersalin dari host lain hanya petunjuk sampai diperiksa ulang atau berasal dari produsen tepercaya dengan identitas yang bisa diverifikasi.
3. Bandingkan versi kriteria, isi sumber yang diuji, test case, fixture, konfigurasi, dependensi dan runtime. Sertakan perubahan staged, unstaged dan berkas baru relevan. `HEAD` saja tidak cukup. Pisahkan log keluaran dari input. Perubahan yang tidak dapat dipetakan membatalkan seluruh bukti terkait tugas. Pada versi awal, ulangi semua cek wajib setelah perubahan kode. Pertahankan hasil lain hanya jika independensinya dapat ditunjukkan.
4. Jalankan cek pada lingkungan terisolasi sesuai izin. Untuk perubahan perilaku, bandingkan hasil lama dan baru dengan ekspektasi yang sama bila aman. Kegagalan awal harus berasal dari perilaku yang ditargetkan. Tes yang gagal karena alat hilang tidak membuktikan bug. Kegagalan pada versi lama adalah observasi pembanding, bukan kegagalan kandidat baru.
5. Simpan bukti per eksekusi secara atomik. Kegagalan baru tidak dapat ditutupi hasil lulus lama. Hasil tak stabil tetap terbuka sampai penyebabnya jelas. Evaluasi lagi setelah review atau refactor. Laporkan semua alasan agar status gabungan tidak menyembunyikan hambatan lain.

| Prioritas | Status | Kondisi pada versi aktif |
|---|---|---|
| 1 | `Failed` | Ada perilaku wajib yang terbukti salah atau regresi terkonfirmasi pada kandidat. |
| 2 | `Blocked` | Tidak ada kegagalan terkonfirmasi dan ada prasyarat wajib yang tidak tersedia, izin ditolak, konflik sumber, timeout infrastruktur, kontrak kosong atau tidak valid. |
| 3 | `Partial` | Masih ada bukti hilang, basi, tidak tepercaya, rusak, tidak relevan, hasil flaky, cek dilewati, nol tes atau jumlah tes wajib tidak diketahui. |
| 4 | `Verified` | Daftar wajib valid dan tidak kosong, setiap cek relevan lulus terhadap ekspektasi yang disepakati, kontrol regresi terpenuhi, bukti mutakhir dan tidak ada konflik. |

Gunakan prioritas dari atas per kriteria lalu untuk seluruh tugas. Pemeriksaan manual membutuhkan penilai dan bukti eksplisit. Hasil hijau dari lint tidak menggantikan uji perilaku. Jika cek manual tak dapat dilakukan karena akses, statusnya `Blocked`. Jika akses tersedia namun cek belum dilakukan, statusnya `Partial`.

**Batas penegakan.** Satu sumber status untuk laporan dan CI jika diintegrasikan. Hook hanya meminta kelanjutan secara terbatas. Bila perbaikan tidak maju, laporkan penyebab dan berhenti. Agen dengan hak menulis kebijakan dan bukti tidak memberi jaminan independen. Perubahan berisiko tinggi perlu penilai atau CI terpisah.

Lihat [contoh](signature-capabilities.md), [routing risiko](../product-design/workflow-concepts.md) dan [kasus uji](../validation/benchmark-scenarios.md).
