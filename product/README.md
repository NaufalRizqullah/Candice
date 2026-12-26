# Candice · Definisi produk

**Stage 03 · Draf 0.1 untuk keputusan pemilik · 26 Desember 2026**

Candice membantu developer membuktikan bahwa patch memenuhi permintaan **terbaru**, termasuk pengecualian yang harus tetap berlaku. Hasilnya dapat diperiksa ulang di Claude Code maupun Codex tanpa meneruskan seluruh riwayat chat.

## Pengalaman yang ingin dimiliki Candice

> **Partial · ONG-17 · revisi 2**
>
> **Berubah** — Belanja reguler tepat Rp100.000 kini harus mendapat gratis ongkir.
>
> **Tetap** — Area khusus tetap dikenai ongkir.
>
> **Bukti** — Dua tes lama lulus pada Rp99.999 dan Rp100.001. Keduanya tidak menjawab kasus tepat di batas.
>
> **Lanjut** — Uji transaksi reguler Rp100.000 sebelum menerima patch.

Ini contoh rancangan. Pengguna harus bisa melihat *mengapa* kesimpulan lama kehilangan dasar meski tidak satu baris kode pun berubah. Setelah edit, agen penerima menilai bukti pada kondisi yang sedang dihadapinya.

## Keputusan produk yang disarankan

| Pertanyaan | Rekomendasi |
|---|---|
| Siapa pengguna awal? | Developer yang memelihara repo dengan tes lokal, terutama ketika syarat direvisi atau sesi berpindah. |
| Apa yang pertama kali dipakai? | Satu skill eksplisit `candice-verify`, satu catatan per tiket, dibaca oleh manusia dan agen. |
| Di mana nilai khasnya? | Perubahan perilaku dan pengecualian dipasangkan sejak klarifikasi, tetap terlihat saat tes, dan menjadi dasar cek pertama pada sesi berikutnya. |
| Kapan rancangan ini layak diperluas? | Setelah mengurangi keputusan keliru atau memperbaiki pemulihan dibanding checklist dan pembanding yang sesuai, pada biaya yang bisa diterima. |

## Sembilan dokumen Stage 03

| Dokumen | Keputusan yang dijelaskan |
|---|---|
| [01 · Visi produk](PRODUCT_VISION.md) | Pengguna, kebutuhan, positioning dan kondisi adopsi |
| [02 · Kebutuhan produk](PRODUCT_REQUIREMENTS.md) | R01–R14, empat status dan enam skenario tambahan |
| [03 · Filosofi engineering](ENGINEERING_PHILOSOPHY.md) | Cara menimbang kecepatan, bukti dan izin |
| [04 · Prinsip desain](DESIGN_PRINCIPLES.md) | Respons nyata yang diharapkan untuk ongkir dan ekspor CLI |
| [05 · Ciri khas](SIGNATURE_CAPABILITIES.md) | Tiga kemampuan terhubung, perbandingan empat referensi dan cara membantah klaim |
| [06 · Ruang lingkup](PRODUCT_SCOPE.md) | Titik masuk, sasaran dan pemicu perluasan |
| [07 · MVP](MVP_SCOPE.md) | Batas versi awal, uji dua arah dan syarat selesai |
| [08 · Non-goals](NON_GOALS.md) | Batas tanggung jawab dan hal yang ditunda |
| [09 · Ukuran keberhasilan](SUCCESS_METRICS.md) | M1–M6, kelompok uji dan keputusan lanjut atau sederhanakan |

## Status keputusan

Pemilik meminta penyusunan Stage 03. Pilihan segmen, bentuk MVP dan ukuran di atas merupakan rekomendasi untuk ditinjau. [Status proyek](../PROJECT_STATE.md) memisahkan keputusan yang telah diberikan dari usulan yang masih terbuka. [Audit Stage 02](../research/review/REVISION_TRACEABILITY.md) adalah landasan, bukan benchmark produk.

Tahap berikutnya adalah spesifikasi teknis bila arah produk disepakati. Tidak ada skill terpasang, hasil benchmark lintas agen, atau klaim keunggulan terbukti dalam paket ini.
