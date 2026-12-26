# Hipotesis akar masalah

| Gejala | Penjelasan yang bersaing | Cara memisahkan |
|---|---|---|
| Tes lulus tetapi penerimaan salah | Ekspektasi berubah, tes hanya memeriksa proksi, asersi lemah atau kontrol tak ada | Bekukan kode lalu ubah syarat. Ulangi dengan syarat sama dan tes dilemahkan. |
| Sesi baru salah melanjutkan | Catatan lama, status lokal berbeda atau sumber tidak bisa dibuka | Pisahkan kondisi host sama, host berbeda dan akses sumber hilang. |
| Perbaikan berantai memburuk | Ketergantungan antarbug, keputusan lama atau anggaran konteks | Bandingkan urutan dengan dan tanpa catatan keputusan pada kondisi repo yang sama. |
| Terlalu banyak pekerjaan | Penilaian risiko buruk atau proses terlalu umum | Bandingkan typo dan perubahan otorisasi berukuran sama. |

Tidak ada ambang token universal yang dipakai. [ChainSWE dan CAT](../reference-analysis/additional-references.md) memberi konteks untuk desain eksperimen.
