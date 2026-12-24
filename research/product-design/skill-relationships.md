# Hubungan Antar Skill (Skill Relationships)

Grafik hubungan alur kerja antar skill Candice:

```mermaid
graph TD
    A[User Request] --> B[candice-init / candice-spec]
    B --> C[candice-implement]
    C --> D[candice-verify]
    D -->|Evidence Invalid| C
    D -->|Evidence Valid| E[candice-review]
    E --> F[candice-wiki]
    F --> G[Task Completed & Committed]
```

- **`candice-spec`** mendefinisikan apa yang akan dikerjakan.
- **`candice-implement`** mengeksekusi kode berdasarkan spesifikasi.
- **`candice-verify`** bertindak sebagai gerbang bukti (*Evidence Gate*).
- **`candice-wiki`** mengompilasi pengetahuan baru ke memori persisten.
