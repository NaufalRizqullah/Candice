# Konsep Workflow Candice (Workflow Concepts)

Alur kerja operasional Candice dirancang dalam tiga mode utama berdasarkan kompleksitas:

1. **Fast-Fix Mode (Tugas Kecil / Bug Ringan):**
   - Melewati fase spesifikasi berat. Langsung melakukan verifikasi tes fokus dan menutup tiket dengan bukti minimal.
2. **Standard Feature Mode (Fitur Standar):**
   - Menggunakan siklus lengkap: `candice-spec` -> `candice-implement` -> `candice-verify` -> `candice-wiki`.
3. **Architectural Migration Mode (Perubahan Besar / Refactoring):**
   - Melibatkan analisis dampak mendalam (*blast radius*), dekomposisi tugas DAG, dan peninjauan berlapis sebelum implementasi vertikal slice.
