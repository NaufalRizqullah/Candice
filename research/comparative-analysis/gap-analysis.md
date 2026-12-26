# Celah yang perlu divalidasi

Pertanyaan utama adalah apakah kombinasi perilaku berubah dan kontrol tetap dapat dibawa antarhost secara murah pada satu tugas kecil. [Pembanding](../innovation/prior-art-analysis.md) telah mencakup gate, routing, memori dan replay dalam berbagai bentuk.

| Hipotesis | Bukti terdekat | Hal yang belum diketahui |
|---|---|---|
| Bukti dapat salah dipakai ketika syarat berubah tanpa perubahan kode | C008–C011, C021, C024–C025 | Apakah ringkasan pembeda mengurangi penerimaan keliru pada T02? |
| Kontrol yang tidak boleh berubah mudah terlewat | C013, C018, C026, C030 | Apakah pengecualian tetap terjaga tanpa review tambahan pada T04? |
| Sesi baru dapat menerima laporan yang sudah usang | C014, C016, C019, C020 | Apakah penerima dapat memilih tes berikut pada T12 tanpa chat? |

[Daftar bukti](../evidence/claim-evidence-matrix.csv) · [Kasus](../validation/benchmark-scenarios.md). Tidak ada dasar untuk menyimpulkan semua framework lain gagal pada kasus tersebut.
