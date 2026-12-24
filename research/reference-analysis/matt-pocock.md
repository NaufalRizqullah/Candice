# Analisis Referensi: Matt Pocock (Skills)

## 1. Filosofi Engineering
- **"Real Engineering, Not Vibe Coding":** Menolak pendekatan berbasis intuisi semata, menggantinya dengan loop feedback yang disiplin.
- **Feedback Loops:** Mengandalkan tipe statis, akses browser, dan pengujian otomatis sebagai "speed limit".

## 2. Prinsip Desain Utama
- **Red-Green-Refactor (Modified):** Menulis tes yang gagal dahulu, lalu kode minimal. Refactoring dipindahkan ke sesi review.
- **Vertical Slice (Tracer Bullet):** Membangun fitur satu jalur end-to-end secara vertikal, bukan batch horizontal.
- **Pre-agreed Seams:** Menentukan batas publik (boundary) untuk pengujian sebelum menulis kode.

## 3. Mekanisme Kunci
- **/tdd:** Mengarahkan agen untuk bekerja dengan siklus TDD yang ketat.
- **/implement:** Menjalankan tugas yang sudah diputuskan tanpa fase klarifikasi tambahan (mencegah "redesign" yang tidak perlu).
- **/diagnosing-bugs:** Loop diagnosis disiplin untuk bug sulit.

## 4. Kekuatan (Strengths)
- Sangat efektif dalam menghasilkan kode yang memiliki test coverage tinggi dan benar secara fungsional.
- Menghindari anti-pola seperti "tautological tests" (tes yang hanya mengulang implementasi).
- Komposabilitas skill yang baik.

## 5. Kelemahan (Weaknesses)
- Fase `/tdd` terkadang terasa lambat bagi developer yang ingin iterasi cepat.
- Ketergantungan pada "pre-agreed seams" bisa membingungkan jika tidak didefinisikan dengan baik di awal (seperti yang diakui Matt Pocock dalam issue #607).

## 6. Pelajaran untuk Candice
- Mekanisme pengujian harus fokus pada **perilaku (behavior)**, bukan implementasi.
- "Pre-agreed seams" adalah konsep krusial untuk verifikasi bukti fungsional di Candice.
- Pemisahan antara "deciding what to build" (`/to-spec`) dan "implementing" (`/implement`) sangat efektif untuk menjaga fokus agen.
