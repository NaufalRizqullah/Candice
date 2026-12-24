# Katalog Masalah (Problem Catalog)

Berdasarkan riset literatur, analisis empiris agen coding, dan pengalaman pengembangan, berikut adalah katalog masalah fundamental yang dihadapi developer saat menggunakan agen coding AI:

1. **Incomplete Requirement Understanding (Pemahaman Kebutuhan yang Tidak Lengkap):** Agen sering langsung menulis kode tanpa memahami tujuan bisnis atau kasus tepi secara menyeluruh.
2. **Premature Implementation (Implementasi Prematur):** Agen melompat ke penulisan kode sebelum asumsi arsitektur divalidasi.
3. **Context Degradation & Token Explosion (Degradasi Konteks & Ledakan Token):** Riwayat chat yang panjang tanpa kompresi menyebabkan agen kehilangan fokus dan melupakan instruksi awal.
4. **Loss of Project Knowledge Across Sessions (Hilangnya Pengetahuan Proyek Antar Sesi):** Pengetahuan yang diperoleh selama sesi hilang ketika sesi ditutup, memaksa agen menemukan ulang dari awal di sesi berikutnya.
5. **Hallucinated APIs & Dependencies (API & Dependensi Halusinasi):** Agen sering menggunakan fungsi pustaka yang sudah deprecated atau tidak pernah ada.
6. **False Completion Claims (Klaim Selesai Palsu):** Agen menyatakan tugas selesai padahal tes gagal atau fungsionalitas belum terverifikasi secara nyata ("it compiles" fallacy).
7. **Unverified Code Changes & Regressions (Perubahan Kode Tanpa Verifikasi):** Perubahan merusak fungsionalitas yang sudah ada tanpa disadari oleh agen.
8. **Chain Errors in Multi-Bug Fixes (Error Rantai pada Perbaikan Multi-Bug):** Akumulasi perubahan status agen dalam perbaikan beruntun menurunkan tingkat keberhasilan hingga 70%.
9. **Unchecked Blast Radius (Radius Ledakan Perubahan yang Tidak Terkendali):** Perubahan pada satu komponen merusak dependensi transitif atau kontrak serialisasi yang tidak terlihat oleh agen.
