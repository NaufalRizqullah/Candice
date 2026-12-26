# Kekuatan dan ketergantungan

Analisis berikut merupakan interpretasi desain dari [sumber terpilih](../03-source-registry.md). Biaya dan kelemahan perlu diuji.

| Referensi | Kekuatan yang relevan | Ketergantungan atau risiko pengujian |
|---|---|---|
| GStack | Asal bukti, validitas kondisi kerja, audit rencana | Exit yang dapat direproduksi belum menjawab apakah pemeriksaan menguji maksud terbaru. |
| PStack | Permukaan nyata dan alur sesuai tugas | Akses ke sesi aplikasi, alat host dan jejak sebelumnya memengaruhi kelayakan. |
| Matt | Tes perilaku, diagnosis dan handoff | Batas publik dan ekspektasi harus dipilih dengan tepat. |
| Karpathy | Sintesis dan penelusuran keputusan | Perlu aturan rekonsiliasi dan perawatan sumber. |

Bandingkan masing-masing pada tugas yang sesuai. Jangan menganggap popularitas, panjang prompt atau jumlah skill sebagai ukuran kualitas.
