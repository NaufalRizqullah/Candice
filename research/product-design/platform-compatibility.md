# Dukungan host · pemeriksaan dokumentasi 26 Desember 2026

**Runtime Candice belum diuji.** Inspeksi PATH lokal Windows menemukan Codex CLI 0.180.0-alpha.5.1. Claude Code dan OpenCode tidak ditemukan di PATH sesi ini. Hal itu tidak menentukan apakah aplikasi terpasang di tempat lain. Tidak ada skill produk yang dipasang.

| Host | Dukungan yang didokumentasikan | Integrasi yang diusulkan | Uji yang masih perlu |
|---|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/<nama>/SKILL.md`, pemanggilan `/nama` dan pemilihan sesuai konteks. Panduan proyek di `CLAUDE.md`. [Stop](https://code.claude.com/docs/en/hooks#stop) dapat meminta kelanjutan dengan alasan. | Instruksi pendek memanggil pemeriksa lokal. Hook opsional dengan batas percobaan dan penanganan `stop_hook_active`. | Discovery, panggilan manual, kegagalan alat, batas kelanjutan, izin dan pemulihan dari Codex. |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/<nama>/SKILL.md` dengan `name` dan `description`. `agents/openai.yaml` opsional. Panduan proyek di `AGENTS.md`. [Stop](https://developers.openai.com/codex/hooks/) dapat membentuk prompt lanjutan. | Gunakan kontrak yang sama. Jangan masukkan isi mentah log atau data repo ke alasan kelanjutan. | Discovery dari subfolder, pemanggilan eksplisit, sandbox, izin, hook jika didukung versi terpasang dan pemulihan dari Claude. |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/<id>/SKILL.md` dan lokasi kompatibilitas yang didokumentasikan. | Kandidat sesudah dua host utama. Tidak diperlukan untuk menjalankan core. | Verifikasi konfigurasi dan izin secara terpisah sebelum klaim dukungan. |

GitHub Copilot CLI merupakan target terpisah di luar ruang lingkup ini. Jangan menyamakan kebijakan izin antaraplikasi. Format isi, contoh dan tes dapat dibagi. Jalur pemasangan, pemicu, kebijakan izin, dan hook harus diuji pada setiap versi. Integrasi MCP, subagen dan daemon tidak dibutuhkan oleh rancangan minimal.

## Protokol uji host

Untuk setiap kasus, simpan versi host dan model, sistem operasi, lokasi skill, izin aktif, cara pemanggilan, ID kasus dan hasil aktual. Gunakan repo percobaan dengan data sintetis. Ulangi tanpa hook. Pemeriksa harus tetap menghasilkan status yang sama jika masukan dan lingkungan sama. Hook tidak dapat menjadi satu-satunya alat penegakan. Gunakan CI terpisah bila merge perlu dikendalikan.
