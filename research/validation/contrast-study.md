# Eksperimen kecil · Tes mana yang membedakan dua aturan ongkir?

26 Desember 2026 · Python 3.13 · Data sintetis · Tanpa LLM

**Pertanyaan.** Saat “lebih dari” menjadi “minimal” Rp100.000, apakah dua contoh yang sebelumnya lolos akan membedakan perubahan itu? Apakah tes ambang juga menjaga pengecualian area khusus?

[Program penelitian](contrast_study.py) membentuk kombinasi tiga ambang bilangan bulat (99.999, 100.000, 100.001) dan empat aturan area khusus (selalu bayar, selalu gratis, mengikuti aturan biasa atau gratis mulai 150.000). Hanya kombinasi ambang 100.000 dan selalu bayar di area khusus yang benar menurut kontrak baru. Lima keluaran acuan ditulis eksplisit, terpisah dari fungsi kandidat.

Dari root repo jalankan `python research/validation/contrast_study.py`. Setiap baris menambah satu kasus ke baris sebelumnya.

| Set kasus kumulatif | Varian salah yang lolos | Aturan lama lolos | Acuan baru lolos |
|---|---:|---|---|
| Reguler 99.999 dan 100.001 | 7/11 | Ya | Ya |
| + reguler tepat 100.000 | 3/11 | Tidak | Ya |
| + area khusus 100.001 | 1/11 | Tidak | Ya |
| + area khusus 150.000 | 0/11 | Tidak | Ya |

**Implikasi.** Contoh tepat di batas menemukan aturan lama. Tiga varian yang menerima area khusus secara salah masih lolos. Satu kontrol tambahan tetap melewatkan kebocoran yang hanya aktif pada jumlah lebih besar. Candice sebaiknya menampilkan batas cakupan dan menganjurkan kasus tambahan berdasarkan risiko.

**Batas.** Keluarga varian dan kasus sengaja dirancang bersama, termasuk kontrol terakhir. Hasil nol hanya berlaku untuk varian yang dipilih. Belum ada bukti agen dapat menemukan contoh itu sendiri, alat ini menghemat token, atau Candice mengungguli alat lain. Jangan gunakan kasus terbuka ini sebagai data uji tersembunyi. [Rancangan evaluasi](benchmark-methodology.md) memisahkan keduanya.
