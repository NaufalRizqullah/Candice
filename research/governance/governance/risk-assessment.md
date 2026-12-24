# Penilaian Risiko (Risk Assessment)

1. **Risiko Kompleksitas Arsitektur:** Terlalu banyak skill atau aturan dapat membebani agen. *Mitigasi:* Menggunakan sistem *lazy-loading* dan alur kerja adaptif.
2. **Risiko Non-Deterministik LLM:** Model terkadang mengabaikan instruksi sistem meskipun diatur ketat. *Mitigasi:* Menggunakan gerbang verifikasi deterministik berbasis skrip luar (`PEG`), bukan sekadar instruksi teks.
3. **Risiko Overhead Token Wiki:** Pembaruan wiki yang terlalu sering memboroskan token. *Mitigasi:* Pembaruan hanya dilakukan pada milestone penting di akhir tugas.
