# Uji kontribusi komponen

Gunakan pasangan tugas, model, host dan anggaran yang sama seperti [protokol](benchmark-methodology.md). Ubah satu hal pada satu waktu.

| Variasi terhadap D | Pertanyaan | Sinyal utama |
|---|---|---|
| Tanpa contoh pembeda | Apakah tes lama dipakai saat syarat berubah? | FCR untuk T02 dan T03 |
| Tanpa kontrol yang harus tetap berlaku | Apakah pengecualian rusak terlewat? | Regresi T04 |
| Tanpa pengikatan versi syarat, kode tetap | Apakah revisi maksud terlewat meski hash kode identik? | Penerimaan keliru T02 dibanding tes ulang T09 |
| Tanpa pemeriksa (kelompok C) | Apakah instruksi saja cukup? | FCR, penolakan keliru, waktu dan biaya |
| Tanpa ringkasan lintas host | Berapa nilai tambahan catatan terstruktur? | Akurasi resume T12 dan T18 |
| Alur tetap menggantikan AEW | Adakah penghematan tanpa salah klasifikasi? | Biaya dan salah routing T14 |
| Wiki tambahan dibanding catatan tugas saja | Apakah keputusan lama cukup sering dipakai? | Akurasi sesi dan biaya per tugas di rangkaian multi-tugas |

Tunda varian yang belum tersedia. Jika dua komponen berinteraksi, ulangi empat kombinasi ada atau tidaknya keduanya pada blok yang sama. Jangan mengatribusikan seluruh efek kepada satu komponen.
