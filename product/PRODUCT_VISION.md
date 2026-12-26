# Visi produk Candice

**Developer bisa berganti agen tanpa kehilangan arti “selesai” untuk tugas yang sedang dikerjakan.**

Candice adalah skill verifikasi perubahan perangkat lunak untuk Claude Code dan Codex. Ketika pemilik produk mengubah satu aturan, Candice membantu developer membuktikan perilaku baru, memastikan pengecualian lama masih berlaku, dan meneruskan pekerjaan dengan bukti yang dapat diperiksa.

> **Build what you meant. Prove what works.**

Tagline ini usulan komunikasi. Nama kerja produk adalah **Candice**. CStack tetap alias historis di arsip karena [nama serupa sudah digunakan](../research/governance/naming-conflict-analysis.md). Nama distribusi dan lisensi masih terbuka.

## Siapa yang mendapat nilai pertama?

| Pengguna | Saat membutuhkan Candice | Hasil yang ingin dicapai |
|---|---|---|
| Developer yang memelihara repo Git dengan tes lokal | Syarat pada tiket berubah setelah kode ditulis, sesi terputus, atau agen hendak menyatakan selesai | Menemukan satu kasus yang akan membedakan implementasi lama dan baru sebelum menerima patch |
| Reviewer atau pemilik fitur | Hasil tes hijau tetapi ada pengecualian bisnis yang mudah terlupakan | Menelusuri setiap keputusan ke syarat, observasi dan bukti tanpa membaca ulang percakapan |
| Rekan yang meneruskan tugas | Menerima repo dan catatan dari agen lain | Menentukan pemeriksaan berikutnya sebelum mengubah kode |

Developer adalah pengguna utama. Reviewer dan penerima membaca artefak yang sama. Tim yang hanya membuat prototipe sekali pakai, belum memiliki cara mengamati hasil, atau sudah puas dengan proses pelacakan persyaratan yang lengkap bukan sasaran awal.

## Masalah yang dipilih

Bayangkan aturan pengiriman berubah dari **di atas Rp100.000** menjadi **minimal Rp100.000**. Tes untuk Rp99.999 dan Rp100.001 tetap lulus. Mengulang kedua tes itu tidak memberi informasi tentang titik yang berubah. Menyalin lognya ke sesi baru juga tidak menyelesaikan masalah.

Candice menempatkan **satu keputusan yang berubah** di depan daftar tes. Developer langsung melihat kasus Rp100.000, pengecualian area khusus, dan mana yang sudah diamati pada kode saat ini. Untuk tugas kedua, perubahan format keluaran CLI harus tetap menjaga kode keluar dan jalur galat. [Dua contoh pengalaman](DESIGN_PRINCIPLES.md) memperlihatkan cara menggunakan pola yang sama pada domain berbeda.

## Mengapa memilih jalur ini?

[Audit Stage 02](../research/innovation/prior-art-analysis.md) menunjukkan bahwa verifikasi, TDD, handoff dan memori telah memiliki banyak pendahulu. Peluang Candice terletak pada satu pengalaman yang tetap berguna ketika **syarat berubah walaupun kode belum berubah**. Produk harus bisa dipakai di tengah tiket yang sudah berjalan, tanpa mengganti alur kerja tim dan tanpa mengimpor riwayat chat.

### Tiga keputusan yang membentuk pengalaman

- **Unit kerja satu revisi tugas.** Keberhasilan dinilai terhadap hasil yang diminta sekarang. Riwayat hanya menjadi pembanding.
- **Unit bukti satu perilaku.** Perintah yang sama boleh mendukung beberapa kriteria bila setiap hasil bisa dibedakan.
- **Unit serah terima satu catatan.** Orang dan agen membaca ringkasan yang sama. Penerima mengetahui alasan untuk mengulang cek, termasuk saat semua log lama hijau.

## Arah pertumbuhan

Mulai dari satu perubahan kecil yang dapat diuji secara lokal. Jika pengguna sering berhenti karena aturan tidak jelas, evaluasi bantuan spesifikasi. Jika mereka kehilangan keputusan yang sama di banyak tiket, evaluasi memori lintas tugas. Keputusan perluasan mengikuti [bukti penggunaan](SUCCESS_METRICS.md), bukan jumlah skill yang dimiliki pembanding.

**Pertanyaan yang belum terjawab.** Seberapa sering masalah ini terjadi, apakah satu catatan cukup bagi penerima, dan apakah manfaatnya melebihi checklist singkat? [Ruang lingkup](PRODUCT_SCOPE.md) menentukan cara menyelidikinya sebelum memperbesar produk.
