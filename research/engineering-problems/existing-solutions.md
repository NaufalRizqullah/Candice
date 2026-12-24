# Solusi yang Ada dan Keterbatasannya (Existing Solutions)

Berikut adalah evaluasi terhadap solusi yang saat ini digunakan untuk mengatasi masalah rekayasa agen:

| Masalah | Solusi yang Ada Saat Ini | Keterbatasan Solusi |
|---|---|---|
| **Konteks Membengkak** | RAG konvensional, Auto-compaction bawaan model | RAG mengambil potongan teks secara reaktif tanpa akumulasi struktural; auto-compaction sering menghapus instruksi penting di awal. |
| **Kurangnya Verifikasi** | Menjalankan seluruh test suite di akhir (`npm test`) | Lambat, memboroskan token untuk log yang besar, dan gagal melacak akar penyebab kegagalan spesifik. |
| **Klaim Selesai Palsu** | Prompt sistem seperti "Pastikan kode Anda benar" | Prompt statis diabaikan oleh model saat konteks penuh; tidak ada mekanisme bukti fungsional yang memaksa pembuktian. |
| **Perencanaan Kaku** | Plan mode bawaan (Claude Code / Cursor) | Berupa teks statis yang tidak beradaptasi secara dinamis ketika lingkungan atau penemuan baru mengubah asumsi. |
| **Ledakan Perubahan (Blast Radius)** | Code review manual oleh manusia | Membebani developer dengan beban kognitif tinggi untuk menemukan efek samping tersembunyi dari perubahan agen. |
- Kurangnya mekanisme penegakan otomatis (enforcement) yang terintegrasi langsung dengan lifecycle agen.
- Ketergantungan berlebihan pada instruksi teks (prompts) alih-alih struktur dan alat deterministik (*Build the Lever*).
