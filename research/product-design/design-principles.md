# Prinsip Desain Candice (Design Principles)

1. **Explicit System Boundaries:** Batas sistem (CLI, config, jaringan, API eksternal) harus dijaga dengan validasi ketat; logika internal dijaga tetap murni.
2. **Test Behavior, Not Implementation:** Pengujian harus berfokus pada perilaku publik yang dapat diamati, bukan detail implementasi internal, sehingga tahan terhadap refactoring.
3. **Zero-Waste Context Window:** Lindungi jendela konteks dengan menghapus hasil tool yang kedaluwarsa dan memuat skill hanya saat relevan.
4. **Deterministic Gate Enforcement:** Gunakan skrip deterministik (`build.sh`, `test.sh`, linter) untuk menegakkan aturan kualitas, bukan sekadar mengandalkan instruksi teks.
5. **Traceable Decisions:** Setiap keputusan desain dan perubahan besar harus dapat dilacak kembali ke spesifikasi atau catatan wiki proyek.
