# Taksonomi Kapabilitas Candice (CStack)

Taksonomi ini mengelompokkan kapabilitas rekayasa agen berdasarkan fungsi intinya, bukan berdasarkan pembuat aslinya.

## 1. Perencanaan & Penemuan Kebutuhan (Planning & Requirement Discovery)
- **Tujuan:** Mencegah implementasi prematur, asumsi tersembunyi, dan ruang lingkup yang tidak jelas.
- **Kapabilitas Utama:**
  - *Challenging Assumptions* (Mirip `/office-hours`): Mendorong asumsi ke permukaan sebelum kode ditulis.
  - *Spec Definition & Seam Agreement*: Menentukan batas pengujian dan spesifikasi fungsional sebelum eksekusi.

## 2. Manajemen Konteks & Memori (Context Management & Memory)
- **Tujuan:** Menghindari degradasi konteks, ledakan token, dan kehilangan pengetahuan proyek lintas sesi.
- **Kapabilitas Utama:**
  - *Incremental Knowledge Compounding* (Terinspirasi Karpathy LLM Wiki): Memelihara wiki proyek berbasis markdown di luar riwayat chat.
  - *Context Budgeting & Observation Masking*: Mengontrol ukuran konteks dan membersihkan hasil alat yang sudah kedaluwarsa.

## 3. Eksekusi Berbasis Disiplin (Disciplined Execution)
- **Tujuan:** Menghindari kode "slop" dan menjaga agar agen tidak mendesain ulang sistem di tengah jalan.
- **Kapabilitas Utama:**
  - *Ticket-Driven Implementation* (Terinspirasi Matt Pocock `/implement`): Menjalankan tugas yang sudah diputuskan tanpa interview ulang.
  - *Laziness & Simplicity Protocol* (Terinspirasi PStack): Bias pada penghapusan dan perubahan sekecil mungkin yang menyelesaikan masalah.

## 4. Verifikasi & Bukti Fungsional (Verification & Empirical Evidence)
- **Tujuan:** Memastikan kode benar-benar berfungsi dan dapat diuji secara empiris sebelum tugas dinyatakan selesai.
- **Kapabilitas Utama:**
  - *Red-Green Testing at Pre-agreed Seams* (Terinspirasi Matt Pocock `/tdd`): Pengujian berbasis perilaku melalui batas publik.
  - *Root Cause Debugging*: Melacak gejala ke akar masalah sebelum memperbaiki.

## 5. Orkorstrasi & Delegasi (Orchestration & Delegation)
- **Tujuan:** Mengelola eksekusi paralel dan delegasi ke sub-agen dengan aman.
- **Kapabilitas Utama:**
  - *Fearless Parallelism*: Menjalankan sub-agen dengan aturan yang ketat.
  - *Never Block on Human*: Mengambil keputusan otonom pada tugas yang reversibel.
