# Analisis Konflik

Analisis ini mengidentifikasi konflik instruksi dan filosofi antara framework referensi.

## 1. Konflik Utama

### Konflik 1: Perencanaan Kaku vs "Code as Spec" (Pocock vs PStack)
- **Matt Pocock / GStack:** Menekankan perencanaan eksplisit (`to-spec`, `/office-hours`) dan penentuan batas pengujian (*pre-agreed seams*) sebelum kode ditulis. Tujuannya adalah mencegah agen salah arah.
- **Lauren Tan (PStack):** Menyatakan "I don't believe in planning. The best spec is code." Mengandalkan iterasi cepat dan perbaikan langsung (*prototyping*).
- **Implikasi untuk Candice:** Candice harus mengadopsi *Adaptive Engineering Engine* (Inovasi H.1) yang menyesuaikan tingkat perencanaan berdasarkan kompleksitas tugas. Tugas kecil/sederhana langsung menggunakan pendekatan iteratif, sementara tugas arsitektural besar memerlukan spesifikasi dan penentuan batas (*seams*) yang jelas.

### Konflik 2: Tentukan Batas Ketat vs Otonomi Cepat
- Beberapa framework menuntut persetujuan manusia pada setiap tahap krusial, sementara yang lain menganjurkan otonomi penuh (*Never block on the human*).
- **Implikasi untuk Candice:** Menggunakan *Risk-Aware Autonomy* (Inovasi H.4) di mana otonomi disesuaikan dengan tingkat risiko perubahan (reversibilitas, dampak keamanan, perubahan skema).

### Konflik 3: Refactoring di Dalam TDD vs Pemisahan Sesi Review
- **TDD Tradisional:** Red-Green-Refactor dilakukan dalam satu siklus yang sama.
- **Matt Pocock:** Menghapus fase refactor dari `/tdd` karena agen jarang melakukannya dengan benar, memindahkannya ke sesi code review terpisah.
- **Implikasi untuk Candice:** Mengikuti pendekatan Matt Pocock—memisahkan siklus Red-Green dari fase Refactoring/Code Review untuk hasil yang lebih bersih dan teruji.
