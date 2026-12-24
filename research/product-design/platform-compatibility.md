# Kompatibilitas Platform (Platform Compatibility)

Candice dirancang dengan pemisahan tegas antara inti kerangka kerja dan adapter platform:

1. **Claude Code:** Menggunakan mekanisme `SKILL.md` dan custom hooks untuk memuat skill Candice secara on-demand.
2. **OpenAI Codex / GitHub Copilot CLI:** Menggunakan konfigurasi `agents/openai.yaml` dan aturan prompt terstruktur.
3. **OpenCode (Rune):** Menggunakan integrasi eksekusi Code Mode dan tool mcp untuk menjalankan skrip verifikasi deterministik secara lokal.
