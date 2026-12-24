# Analisis Referensi: Garry Tan (GStack)

## 1. Filosofi Engineering
- **"Boil the Ocean":** Dalam era AI, biaya marjinal untuk mencapai kelengkapan (completeness) mendekati nol. AI harus meng-cover semua persyaratan, kasus tepi (edge cases), dan jalur kesalahan (error paths) tanpa jalan pintas.
- **Evidence-Based Skills:** Setiap skill harus memiliki bukti (evidence) bahwa ia membantu atau setidaknya tidak merusak kualitas.

## 2. Prinsip Desain Utama
- **Think → Plan → Build → Review → Test → Ship → Reflect:** Workflow linear yang disiplin.
- **Selective Expansion:** Memperkuat scope saat ini sebelum mengekspansi.
- **Hold Scope:** Menjaga agar tidak ada fitur yang melenceng dari rencana awal.

## 3. Mekanisme Kunci
- **/office-hours:** Memaksa asumsi keluar ke permukaan sebelum kode ditulis. Berfungsi sebagai mekanisme "push back".
- **/gstack-ship:** Transformasi tugas menjadi tujuan yang dapat diverifikasi dengan eksekusi test-first.
- **/review:** Fokus pada bug produksi dan regresi.

## 4. Kekuatan (Strengths)
- Sangat disiplin dalam menjaga scope.
- Menekankan pada kelengkapan implementasi ("Boil the ocean").
- Workflow yang jelas dan mudah dipahami manusia.

## 5. Kelemahan (Weaknesses)
- Bisa menjadi terlalu verbose (konsumsi token tinggi) jika tidak dikelola dengan baik.
- Ketergantungan pada workflow linear mungkin menghambat kreativitas untuk tugas-tugas eksploratif kecil.

## 6. Pelajaran untuk Candice
- Konsep "Evidence-Based Skills" sangat penting untuk validasi fitur Candice.
- Mekanisme "Push Back" (seperti `/office-hours`) harus diintegrasikan untuk mencegah agen melakukan implementasi prematur.
