# Peluang Inovasi (Innovation Opportunities)

Berdasarkan riset dan celah kritis yang diidentifikasi, Candice mengusulkan beberapa peluang inovasi fundamental yang dirancang untuk memberikan keunggulan kompetitif tanpa menjadi sekadar kumpulan prompt.

## 1. Engine Rekayasa Adaptif (Adaptive Engineering Engine)
- **Masalah:** Alur kerja kaku membuang waktu pada tugas kecil dan kurang mendalam pada tugas besar.
- **Mekanisme Candice:** Menganalisis kompleksitas tugas, risiko keamanan, dan ukuran perubahan di awal untuk secara dinamis memilih profil alur kerja (Lightweight, TDD-Driven, atau Full Architectural Migration).

## 2. Penyelesaian Berbasis Bukti (Evidence-Driven Completion)
- **Masalah:** Agen sering mengklaim selesai secara prematur tanpa verifikasi nyata.
- **Mekanisme Candice:** Mengharuskan agen melampirkan artefak bukti terstruktur (hasil eksekusi tes, laporan diff, verifikasi regresi) sebelum mengizinkan penutupan tiket.

## 3. Analisis Dampak Perubahan Semantik (Semantic Change Impact Analysis)
- **Masalah:** Perubahan kode merusak dependensi transitif atau kontrak eksternal yang tidak terlihat.
- **Mekanisme Candice:** Membangun peta ketergantungan graf secara otomatis di sekitar kode yang akan diubah untuk menghitung *blast radius* sebelum patch ditulis.

## 4. Kompilasi Pengetahuan Proyek Persisten (Persistent Project Knowledge Compounding)
- **Masalah:** Hilangnya pemahaman proyek antar sesi.
- **Mekanisme Candice:** Mengintegrasikan pola *LLM Wiki* Karpathy di mana agen secara otomatis memperbarui dokumentasi struktur, entitas, dan keputusan arsitektur di folder `docs/wiki/` setiap kali sumber baru ditambahkan atau fitur diimplementasikan.
