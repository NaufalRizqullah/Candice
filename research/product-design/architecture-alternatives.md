# Alternatif arsitektur yang perlu dibandingkan

| Pilihan | Biaya setup | Kemampuan | Keterbatasan |
|---|---|---|---|
| Checklist tiga pertanyaan | Salin sekali | Mudah dipakai lintas host, cukup untuk tugas ringan | Penerima menilai validitas hasil secara manual |
| Satu skill dan pemeriksa lokal | Konfigurasi cek per proyek | Status berulang, inspeksi bukti dan kontrol eksplisit | Biaya pemeliharaan runner dan pemetaan semantik |
| Core modular dengan wiki, kebijakan dan adapter | Instalasi dan migrasi state | Mendukung banyak tugas dan pengetahuan tim | Konflik state, overhead dan risiko ketergantungan |
| Daemon dan orkestrator | Layanan terus aktif | Koordinasi proses dan pemulihan kompleks | Operasi, izin dan portabilitas tambahan |

Prioritaskan membandingkan dua opsi pertama. Pertimbangkan opsi lebih kompleks hanya bila frekuensi dan biaya kegagalan berulang membenarkannya. Ini estimasi desain, belum ada pengukuran biaya.
