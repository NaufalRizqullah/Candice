# Metodologi audit revisi

1. Bandingkan master roadmap, 15 entri kit konsep, isi lokal dan review awal. Bedakan keadaan awal di commit `54ddd06` dari perubahan lokal. Dokumen perencanaan menunjukkan maksud, bukan bukti eksekusi.
2. Ambil enam Git tree pada SHA tertentu, batasi Cursor ke PStack dan cek penanda pemotongan. Cocokkan set jalur dengan [indeks](../review/reference-index.csv) dan periksa revisi gist. [Aturan penghitungan](evidence/repository-snapshots.md).
3. Pilih 21 entri untuk pemeriksaan isi berdasarkan kaitan dengan requirement, pekerjaan, uji, memori atau handoff. Periksa juga skrip pendukung dan kompetitor yang dapat membantah klaim pembeda. Catat versi, file, baris dan batas dalam [matriks](evidence/claim-evidence-matrix.csv). Klaim publik dan dokumentasi tidak dijadikan hasil benchmark.
4. Bandingkan cara kerja, input, risiko salah interpretasi dan alternatif sederhana. Tahan skor 0–5 kecuali ada definisi per dimensi dan bukti pembanding yang setara. N/V tidak berarti fitur absen.
5. Jalankan audit data dengan parser CSV, cek ID, tautan lokal dan kasus sintetis. Pisahkan percobaan kecil dari [evaluasi agen yang direncanakan](validation/benchmark-methodology.md). Simpan metode yang dapat menggugurkan usulan.
6. Periksa [batas riset](06-research-limitations.md), [nama](governance/naming-conflict-analysis.md) dan [lisensi](governance/licensing-analysis.md). Rekomendasi reviewer tidak mengubah register persetujuan.
