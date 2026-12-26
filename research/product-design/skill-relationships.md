# Hubungan kapabilitas

Pada percobaan pertama, pemilik menyediakan kontrak kecil dan host melakukan perubahan dengan alat yang biasa dipakai. Hanya `candice-verify` yang diusulkan menjadi skill khusus.

```mermaid
flowchart TD
    A[Permintaan dan revisi kontrak] --> B{Ekspektasi jelas?}
    B -->|Belum| C[Contoh pembeda untuk klarifikasi]
    C --> A
    B -->|Ya| D[Perubahan kecil oleh host]
    D --> E[candice-verify]
    E --> F[Status per aturan dan langkah berikut]
    F -->|Perlu perbaikan| D
    F -->|Pindah host| G[Periksa ulang sumber dan bukti]
    G --> E
    F -->|Terbukti| H[Review sesuai risiko]
    H -->|Ada edit| E
    H -->|Selesai| I[Ringkasan untuk pengguna]
```

Jika prasyarat hilang, berhenti dengan alasan. Hindari pengulangan tanpa perubahan input. Tidak ada commit, push atau rilis otomatis. [Katalog](proposed-skill-catalog.md) membedakan langkah host dan kandidat skill.
