# Analisis Prior Art

Sebelum mengklaim inovasi, analisis prior art dilakukan terhadap mekanisme yang diusulkan:

1. **LLM Wiki / Persistent Knowledge:**
   - *Prior Art:* Andrej Karpathy's `llm-wiki` gist (April 2026), Obsidian-based agent workflows, Notion/Confluence MCP sync.
   - *Distinction Candice:* Candice mengintegrasikan wiki persisten langsung ke dalam struktur repositori kode (`docs/wiki/`) dengan pembaruan otomatis yang dipicu oleh skrip verifikasi agen, bukan sekadar catatan pribadi.
2. **Task Decomposition & TDD:**
   - *Prior Art:* Matt Pocock's skills (`/tdd`, `/implement`), PStack playbooks.
   - *Distinction Candice:* Candice menghubungkan dekomposisi tugas langsung ke *Adaptive Engineering Engine* yang secara otomatis menentukan apakah TDD diperlukan berdasarkan analisis risiko kode.
3. **Change Impact Analysis:**
   - *Prior Art:* CodePlan (2024), Ripple (ICSE 2026), Athena.
   - *Distinction Candice:* Integrasi ringan berbasis graf AST lokal dan riwayat commit yang dijalankan sebagai pra-cek sebelum agen menulis patch, tanpa memerlukan server eksternal yang berat.
