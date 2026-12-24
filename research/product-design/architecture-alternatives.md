# Alternatif Arsitektur Candice (Architecture Alternatives)

## Alternatif 1: Monolithic Prompt Bundle (Pendekatan Tradisional)
- **Deskripsi:** Semua instruksi digabung ke dalam satu file prompt besar (`CLAUDE.md`).
- **Kelebihan:** Sangat mudah diatur pada proyek kecil.
- **Kekurangan:** Menghabiskan token konteks secara masif, rentan terhadap "instruction drift" di mana model mengabaikan aturan di tengah sesi.

## Alternatif 2: Modular Policy-Driven Core (Rekomendasi Candice)
- **Deskripsi:** Inti kerangka kerja yang sangat ringan dengan skill modular yang dimuat secara dinamis (*lazy-loaded*) hanya saat dipanggil atau dipicu oleh kondisi tertentu, didukung oleh skrip deterministik eksternal dan file wiki persisten.
- **Kelebihan:** Sangat hemat token, modular, mudah diuji, dan tidak tergantung pada satu platform agen.
- **Kekurangan:** Membutuhkan infrastruktur skrip pendukung di direktori proyek.

## Alternatif 3: Heavy Daemon-Managed Orchestrator
- **Deskripsi:** Menggunakan server latar belakang terpisah untuk mengatur setiap tindakan agen secara real-time.
- **Kelebihan:** Kontrol otonomi yang sangat ketat.
- **Kekurangan:** Kompleksitas instalasi yang tinggi, melanggar filosofi "simplicity" dan portabilitas.
