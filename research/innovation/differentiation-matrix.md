# Matriks diferensiasi

| Masalah | Pembanding kuat | Desain yang diuji | Risiko | Ukuran pembeda |
|---|---|---|---|---|
| Spesifikasi berubah ketika kode diam | Kibi, agent-spec | Tunjukkan satu masukan dengan jawaban lama dan baru, lalu buka kembali kriteria | Edit redaksi memicu tes ulang | Penerimaan keliru dan tes ulang tak perlu |
| Tes hijau tetapi perilaku meleset | SDD Skill, PStack, Prove It | Pasangkan contoh yang harus berubah dan kontrol yang tetap | Contoh terlalu sempit | Varian salah yang lolos pada kasus tersembunyi |
| Berpindah host tanpa chat | Codex–Claude Handoff, Matt, GStack | Catatan per tugas dengan sebab pembatalan dan cek berikut | Penerima mempercayai bukti impor | Akurasi dan waktu pemulihan dua arah |
| Biaya setup | Checklist dan BeforeDone | Pemeriksa lokal pada repo yang sudah punya tes | Biaya konfigurasi melebihi manfaat | Menit mulai pertama kali dan biaya per tugas benar |

Semua baris merupakan hipotesis integrasi. [Landasan sumber](prior-art-analysis.md) dan [uji pembeda](../validation/benchmark-scenarios.md).
