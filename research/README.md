# Candice · Riset dan validasi

**26 Desember 2026 · Arsip riset Stage 02.** Pemilik telah meminta [definisi produk Stage 03](../product/README.md). Lihat [status proyek](../PROJECT_STATE.md) untuk keputusan terkini. Belum ada skill Candice yang dirilis, hasil benchmark agen atau keputusan final merek dan lisensi.

> Saat aturan berubah, tunjukkan satu contoh yang hasilnya harus berubah, satu hal yang harus tetap benar, dan tes berikutnya untuk agen penerima.

[Ringkasan untuk pemilik](00-executive-summary.md) · [Contoh produk](innovation/signature-capabilities.md) · [Studi kecil](validation/contrast-study.md) · [Keputusan yang diperlukan](08-owner-decision-register.md)

## Mulai dari kebutuhan pembaca

| Tujuan | Dokumen |
|---|---|
| Menilai perbaikan | [Audit awal](../review/INDEPENDENT_REVIEW.md), [13 revisi](review/REVISION_TRACEABILITY.md), [audit ulang](review/RESEARCH_AUDIT.md) |
| Memeriksa sumber | [Registri](03-source-registry.md), [versi](evidence/repository-snapshots.md), [311 jalur](../review/reference-index.csv), [45 klaim](evidence/claim-evidence-matrix.csv) |
| Membandingkan alat | [Inventaris](skill-research/complete-skill-inventory.md), [perbandingan](comparative-analysis/feature-comparison.md), [prior art](innovation/prior-art-analysis.md) |
| Memilih ciri khas | [Masalah](engineering-problems/problem-catalog.md), [hipotesis](innovation/innovation-opportunities.md), [pembeda](innovation/differentiation-matrix.md) |
| Menilai kelayakan | [Kontrak status](innovation/original-mechanisms.md), [kandidat skill](product-design/proposed-skill-catalog.md), [host](product-design/platform-compatibility.md), [risiko](governance/risk-assessment.md) |
| Merancang eksperimen | [Metode](validation/benchmark-methodology.md), [kasus](validation/benchmark-scenarios.md), [metrik](validation/evaluation-metrics.md) |
| Melanjutkan pekerjaan | [Status](RESEARCH_STATE.md), [handoff](HANDOFF.md), [roadmap](05-proposed-development-roadmap.md) |

## Verifikasi lokal

Jalankan dari root repo menggunakan Python 3.10+ dan standard library.

```powershell
python -B research/validation/check_research.py
python -B research/validation/contrast_study.py
```

Perintah pertama memeriksa integritas artefak lokal dan menjalankan ulang kasus studi. Perintah kedua mencetak hasil tiap kelompok. Jika mengubah `skill-inventory.csv`, gunakan `python -B research/validation/check_research.py --render` untuk menyegarkan tabel Markdown. Pemeriksaan otomatis tidak menghubungi GitHub atau mengukur performa LLM.
