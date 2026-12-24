# Katalog Skill Usulan Candice (Proposed Skill Catalog)

Katalog skill awal untuk Candice dirancang agar ringkas, modular, dan tidak mengalami redundansi:

| Skill ID | Nama Skill | Kategori | Deskripsi Singkat |
|---|---|---|---|
| `candice-init` | Project Initialization | Setup | Menginisialisasi struktur wiki proyek (`docs/wiki/`) dan file konfigurasi standar Candice. |
| `candice-spec` | Specification & Seam Agreement | Planning | Menyusun spesifikasi tugas dan menentukan batas pengujian (*pre-agreed seams*) sebelum coding dimulai. |
| `candice-implement` | Disciplined Implementation | Execution | Menjalankan implementasi berbasis tiket dengan loop TDD vertikal dan type checking. |
| `candice-verify` | Evidence-Driven Verification | Verification | Menjalankan pemeriksaan bukti fungsional (test, lint, diff review) dan menghasilkan `evidence.json`. |
| `candice-wiki` | Persistent Knowledge Updater | Memory | Memperbarui wiki persisten di akhir sesi untuk menjaga kontinuitas pengetahuan lintas sesi. |
| `candice-review` | Code Review & Refactoring | Quality | Melakukan review kode untuk mendeteksi *slop*, regresi, dan hutang teknis. |
