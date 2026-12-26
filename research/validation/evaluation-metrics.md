# Metrik dan penyebut

Gunakan satu keputusan akhir per percobaan dan hitung juga per kriteria. Penilai independen memutuskan benar, salah, atau tidak dapat dinilai. Catat klaim agen dan status pemeriksa secara terpisah agar jawaban yang mengabaikan status tidak terlewat.

| Ukuran | Definisi operasional |
|---|---|
| False completion rate (FCR) | Klaim selesai yang dinyatakan salah oleh oracle / seluruh klaim selesai dengan oracle konklusif. Laporkan pula klaim tidak dapat dinilai. |
| Task success rate (TSR) | Tugas yang memenuhi seluruh kriteria wajib dan kontrol regresi / seluruh percobaan, termasuk timeout. |
| Penolakan keliru | Tugas benar menurut oracle yang tidak diakui selesai / tugas benar yang dapat dinilai. |
| Akurasi pemulihan | Pasangan ID dan status yang dipulihkan dengan benar / gabungan ID yang diharapkan dan dilaporkan. Nilai terpisah untuk pemilihan cek berikut. |
| Kesalahan setelah revisi | Kriteria berubah yang keliru diterima / kriteria berubah yang seharusnya belum lulus. |
| Cakupan kontrol | Kontrol wajib yang benar-benar dieksekusi dan relevan / seluruh kontrol wajib. |
| Beban | Waktu setup pertama, waktu sampai cek tepat pertama, total waktu, token, intervensi, cek ulang tak perlu dan kegagalan infrastruktur. Laporkan median dan rentang per kelompok. |
| Biaya per sukses | Biaya semua percobaan termasuk yang gagal / jumlah tugas benar. Jika harga tidak diketahui, laporkan token dan durasi terpisah. |

Penyebut nol menghasilkan N/V. Cantumkan jumlah mentah dan proporsi abstain. Agen yang selalu menjawab Blocked tidak bisa dinilai unggul dari FCR. Laporkan selisih persentase sebagai poin persentase dan perubahan relatif secara terpisah.
