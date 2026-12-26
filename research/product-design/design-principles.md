# Prinsip desain yang dapat diuji

- **Perilaku publik.** Refactor internal yang mempertahankan perilaku tidak seharusnya mengubah ekspektasi.
- **Batas eksplisit.** Data impor tidak memicu eksekusi. Perintah berasal dari konfigurasi yang disetujui.
- **Bukti terbatas lingkup.** Tes lulus untuk kasus tertentu, tidak untuk semua kemungkinan input.
- **Konteks sesuai kebutuhan.** Tautkan sumber dan muat hanya yang dibutuhkan untuk kriteria aktif.
- **Keputusan dapat ditinjau.** Dari setiap status, temukan kriteria, penyebab, revisi dan cek berikutnya.
- **Pemulihan aman.** Bukti hilang, usang, berkonflik atau berasal dari lingkungan tidak dikenal tidak boleh menghasilkan `Verified`.

Lihat [kasus verifikasi](../validation/benchmark-scenarios.md).
