# Usulan pembeda Candice

**Saat syarat berubah, tunjukkan contoh yang membedakan versi lama dan baru, perilaku yang harus tetap sama, lalu bukti yang masih kurang.** Sasaran awal ialah developer yang meneruskan perubahan kecil dari Claude Code ke Codex atau sebaliknya. Satu tugas harus bisa dipahami tanpa membaca seluruh chat atau memasang layanan memori.

## Contoh pengalaman pengguna

Permintaan awal memberi gratis ongkir untuk belanja **di atas** Rp100.000. Pemilik kemudian mengubahnya menjadi **minimal** Rp100.000. Area khusus masih dikecualikan. Kode belum berubah. Dua tes lama untuk Rp99.999 dan Rp100.001 tetap hijau.

| Aturan | Contoh yang perlu ditunjukkan | Ekspektasi lama → baru | Saat diserahkan |
|---|---|---|---|
| AC-1 · ambang reguler | Rp100.000 | berbayar → gratis | `Partial`, contoh pembeda belum dijalankan |
| AC-2 · pengecualian | Rp100.001 di area khusus | berbayar → berbayar | `Partial`, kontrol belum tersedia |
| AC-3 · di bawah batas | Rp99.999 reguler | berbayar → berbayar | `Verified` hanya jika bukti lokal tetap sesuai |

**Langkah berikut untuk agen penerima.** Jalankan kasus tepat Rp100.000 terhadap versi yang diserahkan. Jika hasilnya berbayar, AC-1 menjadi `Failed`. Setelah perbaikan, ulangi kasus pembeda dan regresi yang terdampak. Jangan menyimpulkan AC-2 dari hasil AC-1. Tanpa pemetaan dependensi yang dapat dipercaya, ulangi seluruh set wajib.

Jika pengguna hanya menulis “sekitar Rp100 ribu”, ajukan satu pertanyaan konkret tentang hasil yang diharapkan untuk Rp100.000. Jika “minimal” sudah eksplisit dan konsisten dengan sumber, gunakan informasi itu. Agen tidak boleh membuat jawaban sendiri saat dua sumber otoritatif bertentangan.

## Apa yang dijual dan diuji

1. **Kejelasan perubahan.** Setiap aturan yang berubah ditampilkan bersama satu input yang akan memberi keputusan berbeda. Pertahankan satu kontrol untuk batas yang tidak boleh berubah. Bila tidak ada contoh yang dapat dibangun, tunjukkan ketidakpastian dan minta penilaian manusia bila perlu.
2. **Bukti per aturan.** Bedakan “perintah berhasil” dari “perilaku ini teramati”. Kaitkan hasil dengan versi syarat, contoh, scope kode dan identitas pemeriksaan. Perubahan syarat saja cukup untuk membuka kembali penilaian.
3. **Lanjut tanpa chat.** Sajikan hanya perubahan, larangan regresi, bukti yang gugur beserta sebabnya, dan pemeriksaan berikut. Penerima bisa mengulang pemeriksaan yang disetujui lokal. Tidak perlu mengoperasikan dua agen bersamaan.

[Studi kecil](../validation/contrast-study.md) menunjukkan mengapa contoh perlu dibedakan. [Pembanding langsung](prior-art-analysis.md) sudah memiliki sebagian besar komponen. Ciri khas yang diusulkan adalah pengalaman per tugas yang sederhana dan berorientasi perubahan maksud. Keunggulan komparatif masih hipotesis C039 di [matriks bukti](../evidence/claim-evidence-matrix.csv).

**Kapan usulan ini gugur?** Jika checklist tiga pertanyaan yang sama sudah memberi tingkat kesalahan dan waktu pemulihan setara pada biaya lebih rendah, terbitkan panduan ringan. Jika tugas biasanya tak punya perubahan maksud atau ekspektasi yang dapat diamati, jangan memaksakan contoh pembeda. Untuk refactor gunakan contoh kesetaraan. Untuk dokumentasi gunakan pemeriksaan isi dan format.
