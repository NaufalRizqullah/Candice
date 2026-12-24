# Arsitektur yang Direkomendasikan (Recommended Architecture)

Candice merekomendasikan **Alternatif 2 (Modular Policy-Driven Core)** dengan struktur berlapis:

```mermaid
graph TD
    subgraph Core ["Platform-Independent Core"]
        A[Adaptive Engine / AWS] --> B[Skill Modules / candice-*]
        B --> C[Programmatic Evidence Gates / PEG]
    end

    subgraph Memory ["Persistence Layer"]
        D[Persistent Wiki / docs/wiki/]
        E[Project Rules / AGENTS.md]
    end

    subgraph Adapters ["Platform Adapters"]
        F[Claude Code Adapter]
        G[OpenAI Codex Adapter]
        H[OpenCode Rune Adapter]
    end

    Adapters --> Core
    Core --> Memory
```

- **Platform-Independent Core:** Berisi logika inti, manajemen skill, dan skrip verifikasi deterministik.
- **Persistence Layer:** Menyimpan wiki proyek dan aturan spesifik.
- **Platform Adapters:** Menerjemahkan instruksi agar kompatibel dengan Claude Code, OpenAI Codex, dan OpenCode.
