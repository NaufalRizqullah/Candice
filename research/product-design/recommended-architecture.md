# Rekomendasi arsitektur awal

**Satu skill dan pemeriksa lokal sebagai hipotesis PoC.** Pilihan akhir mengikuti hasil [perbandingan alternatif](architecture-alternatives.md). Modularitas berarti tanggung jawab terpisah, tanpa tuntutan layanan tersendiri.

| Tanggung jawab | Masukan → keluaran | Batas |
|---|---|---|
| Instruksi host | Permintaan → kriteria, sumber dan contoh | Tidak menentukan sendiri ekspektasi yang belum disepakati |
| Konfigurasi proyek tepercaya | ID cek → alat yang diizinkan beserta scope | Tidak mengambil perintah dari chat, bukti impor atau catatan tugas |
| Pemeriksa lokal | Kontrak dan hasil eksekusi → [status](../innovation/original-mechanisms.md) | Hasil hanya sejauh cakupan kontrak |
| Catatan lintas host | Status, sebab, rujukan dan langkah berikut → masukan penerima | Bukti impor harus diperiksa ulang |
| Integrasi opsional | Hook atau CI → respons host | Terapkan izin dan batas kelanjutan per host |

Tanpa Git atau identitas input yang dapat diperiksa, tolak penggunaan ulang otomatis. Simpan kegagalan dengan alasan. Lindungi catatan baru melalui penulisan atomik, deteksi konflik revisi dan penghilangan data sensitif. [PPCK](../innovation/innovation-opportunities.md) tetap eksperimen terpisah.
