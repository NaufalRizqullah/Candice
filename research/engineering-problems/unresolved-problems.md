# Masalah yang Belum Terpecahkan (Unresolved Problems)

Berdasarkan riset literatur dan analisis komparatif, berikut adalah masalah-masalah yang belum sepenuhnya dipecahkan oleh framework agen saat ini:

1. **Adaptive Workflow Selection (Pemilihan Workflow Adaptif):** Belum ada framework yang secara otomatis dan dinamis menyesuaikan kompleksitas proses rekayasa (apakah butuh TDD penuh, spesifikasi formal, atau cukup perbaikan langsung) berdasarkan risiko dan ukuran tugas.
2. **Cross-Agent Continuity (Kontinuitas Lintas Agen):** Pengetahuan dan status tugas yang dikerjakan di Claude Code tidak dapat dibawa secara mulus ke OpenAI Codex tanpa rekonstruksi konteks manual yang mahal.
3. **Evidence-Based Completion Enforced Programmatically (Penyelesaian Berbasis Bukti yang Ditegakkan Secara Programmatik):** Sebagian besar framework mengandalkan kejujuran agen ("Apakah tes sudah lulus?") alih-alih mewajibkan artefak bukti terstruktur (test execution summary, diff verification report) sebelum agen diizinkan berhenti.
4. **Cumulative Multi-Bug State Management (Manajemen Status Multi-Bug Kumulatif):** Seperti yang diungkap dalam penelitian CHAINSWE (2026), performa agen merosot hingga 70% dalam perbaikan bug beruntun karena akumulasi status kotor di repositori. Belum ada mekanisme pembersihan status antar sub-tugas secara otomatis.
5. **Intent-Aware Change Impact Analysis for Agents (Analisis Dampak Perubahan Sadar Niat):** Agen sering mengubah kode tanpa memetakan dependensi transitif (payload API, skema DB, konsumer eksternal) secara otomatis sebelum menulis patch.
