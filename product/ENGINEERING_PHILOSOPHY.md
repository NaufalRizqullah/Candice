# Filosofi engineering

**Perubahan kecil harus dapat dijelaskan lewat perilaku yang terlihat oleh pengguna.** Pertanyaan yang menjadi kebiasaan Candice adalah *“Kalau aturan lama masih berjalan, kasus mana yang akan membuktikannya?”*

## Urutan keputusan

| Ketika dua tujuan bertabrakan | Prioritas | Konsekuensi |
|---|---|---|
| Menyelesaikan tugas atau menghormati izin | Hormati izin | Lewati tindakan yang tidak diizinkan dan sebutkan prasyarat yang hilang. |
| Mengikuti implementasi saat ini atau syarat yang telah diputuskan | Ikuti sumber keputusan aktif | Jangan menyimpulkan hasil yang diinginkan dari apa yang kebetulan dilakukan kode. |
| Mempertahankan status hijau atau melaporkan keraguan | Laporkan bukti dan keterbatasannya | Bukti lama tetap dapat dibaca sebagai riwayat meski kehilangan daya dukung. |
| Bergerak cepat atau melindungi perilaku sensitif | Sesuaikan kedalaman dengan risiko | Satu baris otorisasi dapat meminta kontrol lebih ketat daripada puluhan baris dokumentasi. |
| Menambah kemampuan atau memakai kebiasaan repo | Gunakan proses proyek yang sudah memadai | Setiap fitur tambahan perlu menunjukkan kegagalan yang diatasi dan biaya yang ditimbulkan. |

## Cara kerja dari awal sampai akhir

1. **Temukan sumber keputusan.** Bandingkan permintaan aktif dengan tiket dan keputusan yang berlaku. Pisahkan ucapan pemilik, inferensi agen, dan perilaku yang diamati. Dua sumber yang bertentangan memerlukan keputusan, bukan tebakan.
2. **Nyatakan perbedaan sebelum menilai patch.** Pilih contoh yang memberi jawaban berbeda pada aturan lama dan baru. Tambahkan perilaku di sekitar perubahan yang tidak boleh rusak. Jika tujuan murni refactor, gunakan kesetaraan keluaran sebagai acuan.
3. **Cari bukti yang dapat menyanggah kesimpulan.** Tes tepat di ambang harus gagal karena perilaku yang salah bila implementasi lama diuji terhadap syarat baru. Masalah instalasi tidak membuktikan bug. Contoh yang hanya diperkirakan harus ditandai demikian.
4. **Pisahkan pengamatan dari keputusan.** Proses tes menghasilkan observasi. Pemeriksa menilai apakah observasi sesuai kriteria aktif. Manusia tetap menentukan maksud bisnis dan penerimaan risiko.
5. **Tinggalkan catatan yang bisa dipertanyakan.** Penerima dapat menemukan asal klaim, waktu dan kondisi eksekusi, alasan bukti gugur, dan cara memperoleh bukti baru. Tidak perlu mengingat percakapan awal.

## Peran dalam satu tugas

- Pemilik kebutuhan memutuskan ekspektasi dan pengecualian yang belum jelas. Pertanyaan diajukan hanya bila jawabannya mengubah tindakan atau hasil.
- Agen coding atau developer memperbaiki kode dan menulis tes sesuai izin yang diberikan. Pemanggilan verifikasi sendiri tidak memberi izin mengubah produk.
- Candice memeriksa syarat eksplisit, menautkan bukti, mendeteksi ketidaksesuaian dan menyarankan langkah berikut.
- Reviewer independen menilai kasus berisiko dan konflik kepentingan. Laporan otomatis tidak menghapus kewajiban review proyek.

## Kapan Candice harus menahan diri?

Jika semua cek yang relevan sudah berjalan dan buktinya masih sah, tunjukkan hasil tanpa mengulang interview. Jika cek yang benar belum ada, nyatakan apa yang harus diuji. Jika syarat tidak menyediakan jawaban yang sah, minta satu keputusan konkret. Hentikan pengulangan yang tidak menghasilkan informasi baru.

[Prinsip pengalaman](DESIGN_PRINCIPLES.md) menerjemahkan filosofi ini ke respons yang dilihat pengguna. [Aturan status](PRODUCT_REQUIREMENTS.md) menetapkan perilaku yang diuji.
