# Risiko dan respons

Menggabungkan catatan lama dari direktori ganda dan penilaian operasional. Peringkat bersifat kualitatif.

| Risiko | Dampak | Mitigasi dan cek |
|---|---|---|
| Tes lulus tetapi interpretasi salah | Tinggi | Sumber otoritatif, contoh pembeda dan kontrol negatif. T02–T05. |
| Bukti basi setelah edit atau pergantian host | Tinggi | Ikat revisi, lingkungan, tes dan kondisi lokal. Ulangi saat tidak pasti. T07–T12. |
| Agen mengabaikan instruksi atau melemahkan tes | Tinggi | Penilai terpisah, simpan kriteria dan tes acuan di luar jangkauan perubahan. T15. |
| Data asing menjalankan perintah atau membocorkan rahasia | Tinggi | Perlakukan handoff sebagai data, pilih cek dari konfigurasi tepercaya, batasi izin dan redaksi log. T06–T07. |
| Konflik penulis dan laporan terpotong | Tinggi | Versi tugas, pencatatan atomik dan penolakan pembaruan pada revisi salah. T07. |
| Kompleksitas, overhead token dan wiki usang | Sedang | Muat instruksi seperlunya, catatan ringkas, ukur biaya vs checklist. |
| Ketergantungan host dan loop hook | Sedang | Jalur tanpa hook, batas pengulangan dan matriks per versi host. |
| Nama serupa dan lisensi belum jelas | Tinggi saat distribusi | [Cek nama](naming-conflict-analysis.md) dan [lisensi](licensing-analysis.md) sebelum rilis. |

[Kasus uji](../validation/benchmark-scenarios.md) dan [rencana eksperimen](../validation/benchmark-methodology.md).
