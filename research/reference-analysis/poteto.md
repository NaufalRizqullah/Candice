# Analisis Referensi: Lauren Tan (PStack)

## 1. Filosofi Engineering
- **"Anti-Slop":** AI cenderung menulis kode "slop" (berlebihan atau kurang berkualitas). PStack fokus pada kualitas di atas throughput.
- **"Go Deep First":** Jika ingin cepat, selami masalah secara mendalam terlebih dahulu.
- **Fearless Parallelism:** Memungkinkan banyak agen bekerja secara paralel dengan kepercayaan tinggi karena setiap agen mengikuti prinsip rekayasa yang ketat.

## 2. Prinsip Desain Utama
- **Laziness Protocol:** Bias terhadap penghapusan (deletion) dan perubahan sekecil mungkin.
- **Foundational Thinking:** Prioritas pada tipe data dan struktur sebelum logika.
- **Redesign from First Principles:** Mengintegrasikan persyaratan baru sebagai asumsi dasar, bukan sekadar tempelan.
- **Prove It Works:** Verifikasi terhadap artefak nyata, bukan sekadar "it compiles".

## 3. Mekanisme Kunci
- **/poteto-mode:** Entry point utama yang memilih dari 22 playbooks.
- **Playbooks:** Set instruksi spesifik untuk berbagai jenis tugas (refactoring, debugging, dll.).
- **Principles Index:** 24 prinsip pendek yang diindeks secara dinamis.

## 4. Kekuatan (Strengths)
- Sangat kuat dalam mencegah degradasi kualitas kode (anti-slop).
- Fokus pada struktur data ("Get the data structures right so downstream code becomes obvious").
- Mekanisme sub-agent yang terorganisir (`poteto-agent`).

## 5. Kelemahan (Weaknesses)
- Kurangnya penekanan pada fase perencanaan formal (Lauren Tan menyatakan kurang percaya pada planning tradisional, lebih pada "code as spec").
- Kompleksitas prinsip mungkin memerlukan model dengan penalaran tinggi (seperti Claude 3.5 Sonnet/Opus).

## 6. Pelajaran untuk Candice
- "Laziness Protocol" adalah kunci untuk efisiensi token dan kesederhanaan kode.
- "Foundational Thinking" harus menjadi dasar dalam desain skill arsitektur Candice.
- Penggunaan sub-agent khusus untuk tugas tertentu dapat meningkatkan keandalan.
