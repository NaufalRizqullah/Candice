# Peluang yang layak diuji

| Hipotesis awal | Pilihan paling ringan | Bukti yang dapat menggugurkan |
|---|---|---|
| Workflow adaptif (AEW) | [Aturan risiko](../product-design/workflow-concepts.md) dengan contoh pembanding | Perubahan sensitif salah masuk jalur rutin |
| Konteks | Baca hanya sumber yang memengaruhi kriteria aktif | Sumber penting sering hilang |
| Penyelesaian berbukti (EDC/PEG) | [Kontrak per aturan](original-mechanisms.md) | Status tidak lebih tepat daripada checklist |
| Otonomi | Hormati izin host dan batasi eksekusi pada cek terpercaya | Langkah tak diizinkan atau terlalu banyak interupsi |
| Belajar dari kegagalan | Pertahankan tes regresi untuk kesalahan berulang | Catatan bertambah tanpa penurunan pengulangan |
| Dampak perubahan (ABRC) | Mulai dengan diff, compiler, LSP dan seluruh set tes terkait | Dampak tersembunyi tetap tinggi setelah langkah sederhana |
| Biaya penggunaan skill | Satu pintu masuk, detail sesuai tugas | Biaya tiap tugas benar meningkat |
| Kontinuitas | [Contoh pembeda serta kontrol yang dipertahankan](signature-capabilities.md) | Penerima tetap menebak alasan perubahan |

## PPCK · pengetahuan proyek yang dapat ditinjau ulang

Pisahkan **catatan tugas** yang berakhir saat tugas ditutup dan **keputusan jangka panjang** yang masih dipakai di tugas lain. Satu keputusan mencatat ID, pernyataan, lingkup, sumber dan revisi, alasan, pemilik, tanggal pemeriksaan, kondisi pembatalan dan ID yang digantikan. Utamakan aturan yang telah dikonfirmasi dan rujuk kembali artefak asli.

Contoh K-17 menyimpan keputusan bahwa transaksi wilayah khusus tetap berbayar, dengan rujukan AC-2 versi 2. Ketika kebijakan wilayah berganti, tandai K-17 perlu ditinjau. Jangan mewariskan status lulus atau menghapus rekam lama. Bila dua keputusan aktif saling bertentangan, tahan kriteria terkait sampai pemilik menentukan sumber yang berlaku. Jangan mengumpulkan percakapan, token akses atau data pelanggan.

Muat tugas aktif dan referensi terkait saja. Tambahkan catatan baru hanya bila keputusan akan digunakan ulang dan tidak lebih baik diwujudkan dalam tes atau lint. Uji apakah wiki otomatis memang dibutuhkan melalui [ablasi](../validation/ablation-study-plan.md).
