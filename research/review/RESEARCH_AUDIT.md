# Audit ulang riset

**Usulan status** · revisi dokumen Stage 02 siap ditinjau pemilik. [Review awal](../../review/INDEPENDENT_REVIEW.md) mendokumentasikan satu keputusan didukung, tujuh parsial dan lima terbuka sebelum revisi. [Tabel tindak lanjut](REVISION_TRACEABILITY.md) menautkan hasil per butir.

| Pemeriksaan awal | Hasil setelah perbaikan |
|---|---|
| AC-1 · sembilan N/V | Kolom Candice memuat sembilan N/V. Skor pembanding tanpa dasar juga dicabut. |
| AC-2 · berkas CSV | Parser membaca enam kolom dengan satu header dan sembilan baris data. Catatan dipindahkan ke Markdown. |
| AC-3 · identitas | Markdown dihasilkan dari 21 baris unik CSV. Dua prinsip PStack ada di keduanya dan ID pola wiki disatukan menjadi `kh-wiki`. |

Pemeriksaan URL berkunci revisi menjangkau 50 berkas sumber unik pada GitHub. Seluruh rentang yang dirujuk berada di dalam panjang berkas saat diperiksa. Pemeriksaan ini terpisah dari validasi lokal dan tidak menjamin setiap interpretasi benar.

Enam tree GitHub diperiksa kembali terhadap indeks, dengan filter yang dijelaskan di [snapshot](../evidence/repository-snapshots.md). Versi yang berbeda dipertahankan. [Studi sintetis](../validation/contrast-study.md) menguji contoh perilaku, bukan benchmark produk. Peninjauan isi tidak menemui bukti pengujian runtime Candice. Tidak ada keputusan pemilik yang diasumsikan.
