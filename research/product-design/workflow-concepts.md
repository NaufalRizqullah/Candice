# AEW · keputusan berdasarkan risiko

Mulai dengan aturan yang bisa dijelaskan, tanpa skor numerik. Masukan meliputi efek eksternal, reversibilitas, sensitivitas data, batas modul, perubahan kontrak, kelengkapan tes, riwayat gagal serta izin yang tersedia. Ukuran diff hanya petunjuk. Evaluasi sebelum kerja, setelah melihat diff, dan ketika kriteria berubah.

| Urutan | Kondisi pertama yang berlaku | Tindakan | Contoh |
|---|---|---|---|
| 1 | Izin belum ada untuk aksi yang memerlukannya, sumber bertentangan atau risiko belum dapat dibatasi | Tahan aksi terkait, lanjutkan inspeksi aman, jelaskan apa yang diperlukan | Akses produksi belum diberikan |
| 2 | Otorisasi, data sensitif, perubahan destruktif, publikasi, kontrak eksternal atau migrasi sulit dibalik | Rencana dampak, kontrol negatif, cara pulih dan peninjauan independen sebelum tindakan sensitif | Satu baris perubahan hak akses |
| 3 | Perilaku berubah, pengaruh lintas modul atau verifikasi sebelumnya gagal | Contoh pembeda atau reproduksi, kontrol regresi dan cek lintas modul yang relevan | Ambang gratis ongkir diubah |
| 4 | Perubahan lokal, jelas, dapat dibalik dan tidak memengaruhi perilaku | Cek fokus pada artefak dan review diff | Typo satu baris di README |

Aturan ini menentukan kedalaman pemeriksaan, tidak memberikan izin baru. Eskalasi jika muncul risiko tambahan. Jangan turunkan jalur semata-mata karena anggaran token. Untuk refactor tanpa perubahan perilaku, gunakan contoh kesetaraan. Untuk dokumen yang dikonsumsi program, uji parser. Bandingkan dengan jalur tetap menggunakan [rencana ablasi](../validation/ablation-study-plan.md).
