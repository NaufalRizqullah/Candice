# Pengalaman pengguna

Candice muncul di percakapan tempat developer sudah bekerja. Satu respons ringkas memberi keputusan, perubahan penting, dan satu langkah berikutnya. Detail tes dan riwayat tersedia saat diperiksa. Contoh di bawah merupakan simulasi produk.

## Pola respons

| Urutan | Informasi yang harus langsung terlihat | Jika detail belum diketahui |
|---|---|---|
| Judul | Status keseluruhan, tugas dan revisi syarat | Beri alasan mengapa revisi belum bisa ditentukan |
| **Berubah** | Satu contoh dengan input yang sama dan keluaran lama → baru | Bedakan aturan lama yang terdokumentasi dari hasil yang benar-benar pernah diamati |
| **Tetap** | Pengecualian atau perilaku yang harus dipertahankan | Cantumkan batas cakupan. Jangan mengarang pengecualian bisnis |
| **Bukti** | Kriteria, observasi atau celah bukti paling menentukan, dan sumber | Jelaskan sebabnya jika data usang, tidak tersedia, atau tidak memadai |
| **Lanjut** | Satu cek, perbaikan atau keputusan yang paling membantu | Bila sudah lengkap, cukup beri ringkasan hasil. Tidak perlu menawarkan fitur tambahan |

Gunakan ID konsisten agar jawaban pendek tetap dapat ditelusuri. Tampilkan kegagalan dahulu. Jika banyak kriteria, sebutkan jumlah per status dan sediakan rincian lengkap. Status ditulis sebagai teks sehingga tetap bermakna di terminal tanpa warna. Bahasa mengikuti pengguna. Pertahankan ID, jalur file dan istilah status lintas host.

## Contoh A · Syarat berubah saat tes lama hijau

Permintaan pada tiket ONG-17 revisi 2 berbunyi *“Mulai sekarang gratis ongkir minimal Rp100.000. Area khusus tetap bayar.”* Pada revisi 1, transaksi reguler harus di atas Rp100.000. Belum ada perubahan kode. Dua tes lama memeriksa nominal di kedua sisi ambang.

> **Partial · ONG-17 · revisi 2**
>
> **Berubah** — AC-1. Belanja reguler tepat Rp100.000 sebelumnya berbayar, kini harus gratis.
>
> **Tetap** — AC-2. Area khusus tetap bayar. AC-3. Belanja reguler di bawah ambang tetap bayar.
>
> **Bukti** — Dua hasil lama untuk Rp99.999 dan Rp100.001 tidak membedakan kedua aturan. Belum ada hasil untuk nilai tepat di ambang atau area khusus.
>
> **Lanjut** — Periksa biaya kirim transaksi reguler Rp100.000 pada kode saat ini.

Setelah pemeriksaan, kandidat masih menagih ongkir. Status menjadi `Failed`. Agen asal memperbaiki ambang. Saat sesi berakhir, agen penerima mendapat catatan itu dan kode terbaru. Hasil sebelumnya tetap menjadi riwayat sampai penerima memeriksa ulang. Pemeriksaan lokal berikutnya menghasilkan contoh di bawah.

> **Failed · ONG-17 · revisi 2**
>
> **Berubah** — AC-1 kini benar. Transaksi reguler Rp100.000 mendapat ongkir gratis.
>
> **Tetap** — AC-2 belum terpenuhi. Transaksi area khusus Rp150.000 juga mendapat ongkir gratis.
>
> **Bukti** — Cek lokal RUN-8 mengamati biaya Rp0 pada area khusus. Aturan aktif mewajibkan biaya di atas Rp0.
>
> **Lanjut** — Periksa kondisi pengecualian area khusus sebelum memperluas cakupan patch.

Rincian yang dapat dibuka dari RUN-8, dengan nilai contoh berikut.

| Kriteria | Kasus | Harapan revisi 2 | Hasil kandidat | Status |
|---|---|---|---|---|
| AC-1 | Reguler Rp100.000 | Gratis | Gratis | Verified |
| AC-2 | Khusus Rp100.001 dan Rp150.000 | Keduanya berbayar | Berbayar dan gratis | Failed |
| AC-3 | Reguler Rp99.999 dan Rp100.001 | Berbayar dan gratis | Berbayar dan gratis | Verified |

Sesudah perbaikan, seluruh bukti atas kode sebelum edit kehilangan status aktif. Setelah semua cek wajib diulang dan lulus, ringkasan dapat berbunyi *“Verified untuk ONG-17 revisi 2. Lima contoh dari tiga kriteria sesuai pada RUN-9. Tarif area lain di luar lingkup pemeriksaan.”* Status tersebut tidak menyetujui merge.

## Contoh B · Format CLI berubah, perilaku galat tetap

Tiket EX-4 mengganti format ekspor bawaan dari teks bebas ke CSV. Opsi eksplisit `--format text` dan permintaan dengan input tidak valid harus mempertahankan perilaku semula.

| Bagian | Jawaban yang diharapkan |
|---|---|
| Berubah | Ekspor tanpa flag atas nama `Ayu, Putri` harus dapat dibaca kembali sebagai satu nilai oleh parser CSV. Contoh sederhana tanpa koma bisa menutupi bug. |
| Tetap | Format teks eksplisit tetap sama. Input tidak valid tetap keluar dengan kode 2 tanpa menulis baris data. |
| Bukti | Status proses 0 saja tidak menguji kolom. Jika parser menghasilkan dua nilai untuk nama tersebut, pemeriksaan gagal. |
| Lanjut | Periksa hasil parsing sebelum memeriksa ulang jalur lama dan jalur galat. |

Untuk refactor murni, gunakan satu contoh kesetaraan sebelum dan sesudah, lalu tulis “Perilaku publik harus tetap sama” di bagian Berubah. Jangan menciptakan perubahan yang tidak diminta.

## Ketika harus bertanya

Untuk “sekitar Rp100 ribu”, tanyakan *“Jika belanja tepat Rp100.000, apakah gratis ongkir?”* Tunjukkan dampak kedua pilihan. Untuk “minimal Rp100.000”, lanjutkan tanpa pertanyaan jika semua sumber konsisten. Bila konfigurasi tes hilang, jelaskan prasyarat teknisnya. Jangan meminta pemilik menebak cara kerja program.

## Perilaku lintas sesi

Catatan menyebut ID tugas dan revisi, sumber yang dapat diakses kembali, kriteria yang berubah dan tetap, hasil terakhir beserta kondisinya, alasan gugur dan cek berikut. Jangan salin seluruh log atau chat. Jika agen kedua belum memvalidasi data asal, bedakan “dilaporkan oleh pengirim” dan “diamati di sini”. [Kebutuhan lengkap](PRODUCT_REQUIREMENTS.md).
