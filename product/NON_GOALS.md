# Batas yang menjaga fokus Candice

## Batas prinsip

| Candice tidak akan menjanjikan | Respons yang benar |
|---|---|
| Menentukan sendiri maksud bisnis saat sumber berkonflik | Tunjukkan input yang memperlihatkan konflik, lalu tunggu keputusan yang diperlukan |
| Menjamin seluruh perangkat lunak benar hanya karena cek tertentu lulus | Nyatakan revisi, kasus yang diamati dan batas cakupan |
| Menganggap output agen sebagai keputusan independen | Tunjukkan asal hasil dan lakukan pemeriksaan lokal sesuai kepercayaan dan izin |
| Mengubah tes atau menghapus syarat agar hasil menjadi hijau | Pertahankan riwayat dan laporkan perubahan pada cara penilaian |
| Menyetujui tindakan eksternal atas nama pemilik | Patuhi izin repo dan host. Status verifikasi bukan otorisasi rilis |
| Mengambil alih proyek lain sebagai dependensi wajib | Tulis mekanisme dan instruksi Candice secara independen, catat atribusi dan lisensi bila terdapat penggunaan ulang |

## Yang ditunda dari MVP

| Ditunda | Pertimbangkan kembali bila |
|---|---|
| Wiki otomatis dan pencarian semantik seluruh repo | Bukti menunjukkan kehilangan keputusan lintas tiket meski catatan per tugas sudah dipakai |
| Mesin AST khusus dan prediksi ketergantungan | Pengulangan seluruh set wajib terlalu mahal dan tersedia data untuk menilai regresi yang terlewat |
| Orkestrasi paralel, daemon dan pemilihan model otomatis | Ada kebutuhan koordinasi nyata yang tidak terpecahkan dengan serah terima berurutan |
| Paket banyak skill, dashboard, studio dan marketplace | Alur pertama memberi nilai berulang dan pengguna dapat menyebut hambatan spesifik |
| OpenCode, sinkronisasi cloud, hook wajib, otomatisasi distribusi | Dukungan dan biaya pemeliharaan dua host pertama telah terukur |

**Contoh batas.** Bila diminta “cek lalu deploy”, hasil verifikasi hanya menjawab kelayakan lingkup yang diperiksa. Deployment mengikuti proses dan otorisasi terpisah. Bila diminta menilai warna tombol tanpa akses tampilan, jangan mengubah kelulusan build menjadi bukti visual.

Usulan fitur baru perlu menunjukkan masalah pengguna, contoh kegagalan, alternatif lebih sederhana dan [ukuran keputusan](SUCCESS_METRICS.md) yang akan berubah.
