# Mekanisme Orisinal Candice (Original Mechanisms)

Berikut adalah mekanisme orisinal yang dikembangkan untuk Candice (CStack):

## 1. Programmatic Evidence Gate (PEG)
- **Konsep:** Mekanisme penguncian eksekusi yang mencegah agen melaporkan "Selesai" kecuali file artefak bukti (`evidence.json` atau laporan tes tereksekusi) dihasilkan dan divalidasi oleh skrip deterministik.
- **Alur:**
  1. Tugas dimulai -> 2. Agen menulis kode -> 3. PEG menjalankan pemeriksaan otomatis (test suite, type check, lint) -> 4. Jika gagal, agen menerima error langsung dan dilarang mengklaim selesai -> 5. Jika sukses, laporan bukti dicatat secara otomatis.

## 2. AST-Guided Blast Radius Checker (ABRC)
- **Konsep:** Alat analisis dampak perubahan ringan yang berjalan sebelum perubahan diterapkan pada kode inti.
- **Alur:**
  1. Mengidentifikasi simbol yang akan diubah -> 2. Memindai graf AST lokal untuk menemukan direct callers dan transitive dependents -> 3. Menghasilkan laporan *blast radius* yang wajib dibaca oleh agen sebelum menulis patch.

## 3. Adaptive Workflow Selector (AWS)
- **Konsep:** Penentu otomatis profil alur kerja berdasarkan parameter tugas (jumlah file yang disentuh, jenis file konfigurasi vs core business logic, dan riwayat kegagalan).
- **Alur:** Analisis prompt -> Klasifikasi tingkat risiko (Low, Medium, High) -> Pemilihan subset skill yang relevan (menghindari pemuatan instruksi berlebih).
