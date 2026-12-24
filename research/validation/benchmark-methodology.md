# Metodologi Benchmarking (Benchmark Methodology)

Untuk membuktikan keunggulan Candice secara objektif, dirancang metodologi benchmarking berbasis perbandingan kelompok (*control vs treatment*):

1. **Kelompok Perbandingan:**
   - Kelompok A: Claude Code standar tanpa skill tambahan.
   - Kelompok B: GStack / PStack.
   - Kelompok C: Candice (CStack) dengan kapabilitas lengkap.
2. **Kondisi Pengujian:** Menggunakan versi model yang sama (misalnya Claude 3.5 Sonnet / Gemini Flash), repositori awal yang sama, dan batas waktu eksekusi yang setara.
3. **Pengukuran Multi-Trial:** Setiap tugas dijalankan minimal 3 kali percobaan untuk memperhitungkan non-deterministik LLM (*multi-trial consistency*).
