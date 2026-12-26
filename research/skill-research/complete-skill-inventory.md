# Inventaris kapabilitas dan cakupan sumber

[Indeks lengkap](../../review/reference-index.csv) memuat 311 jalur berversi. [Metode hitung](../evidence/repository-snapshots.md) memisahkan fixture, prinsip, playbook dan pola.

Tabel ini merangkum 21 entri terpilih yang membantu menilai penetapan syarat, implementasi, pemeriksaan dan pemulihan sesi. Pilihan ini tidak mewakili seluruh katalog setiap penerbit. Detail kondisi gagal, konteks, lisensi dan keterbatasan ada di [CSV sumber](skill-inventory.csv). N/V pada portabilitas berarti belum diuji.

Setelah mengubah CSV jalankan `python research/validation/check_research.py --render` dari root repo.

| ID | Referensi | Jenis | Masukan → hasil | Cara memeriksa |
|---|---|---|---|---|
| `gt-office-hours` | [office-hours](https://github.com/garrytan/gstack/blob/5e799b65190b66681baa41d6810e049fb21b4ea0/office-hours/SKILL.md#L1-L10) | Skill | Ide dan calon pengguna → Pertanyaan dan dokumen desain | Cek asumsi dan hasil eksplisit |
| `gt-ship` | [gstack-ship](https://github.com/garrytan/gstack/blob/5e799b65190b66681baa41d6810e049fb21b4ea0/ship/SKILL.md#L65-L70) | Skill | Branch dan diff → PR serta hasil cek | Tinjau hasil tes dan lingkup PR |
| `gt-review` | [review](https://github.com/garrytan/gstack/blob/5e799b65190b66681baa41d6810e049fb21b4ea0/review/SKILL.md#L1-L8) | Skill | Diff → Temuan | Uji ulang temuan |
| `gt-checkpoint` | [checkpoint](https://github.com/garrytan/gstack/blob/103a1b35dc627ba1efa5ddc74f572b9a2f7f9a9d/checkpoint/SKILL.md#L463-L480) | Skill | Kondisi kerja → Checkpoint | Bandingkan dengan Git saat ini |
| `pt-poteto-mode` | [poteto-mode](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/SKILL.md#L106-L110) | Skill | Permintaan → Pilihan playbook | Cocokkan langkah dengan kelas tugas |
| `pt-laziness` | [principle-laziness-protocol](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-laziness-protocol/SKILL.md#L1-L10) | Principle | Patch → Alternatif lebih kecil | Jalankan regresi pada patch kecil |
| `pt-foundational` | [principle-foundational-thinking](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-foundational-thinking/SKILL.md#L1-L13) | Principle | Tipe dan batas → Pilihan representasi | Uji tipe dan kasus tepi |
| `pt-prove` | [principle-prove-it-works](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-prove-it-works/SKILL.md#L1-L11) | Principle | Artefak → Observasi langsung | Ulangi aksi pengguna |
| `pt-lessons` | [principle-encode-lessons-in-structure](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-encode-lessons-in-structure/SKILL.md#L1-L11) | Principle | Pola galat → Aturan teruji | Uji kontrol positif dan negatif |
| `pt-verify` | [create-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-verification-skill/SKILL.md#L7-L16) | Skill | Permukaan aplikasi → Skill verifikasi proyek | Coba alur end-to-end |
| `pt-maintain` | [maintain-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-verification-skill/SKILL.md#L21-L39) | Skill | Peta dan sumber → Koreksi peta | Periksa ulang fitur |
| `pt-bug` | [bug-fix](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/bug-fix.md#L7-L15) | Playbook | Reproduksi → Hasil sebelum dan sesudah | Jalankan reproduksi yang sama |
| `pt-resume` | [session-pickup](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/session-pickup.md#L1-L11) | Playbook | Jejak dan repo → Titik lanjut | Bandingkan status dengan artefak |
| `mp-spec` | [to-spec](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/to-spec/SKILL.md#L1-L10) | Skill | Percakapan → Spesifikasi | Periksa dengan sumber permintaan |
| `mp-implement` | [implement](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/implement/SKILL.md#L7-L17) | Skill | Tiket atau spesifikasi → Perubahan dan review | Bandingkan dengan tiket |
| `mp-tdd` | [tdd](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/tdd/SKILL.md#L14-L39) | Skill | Antarmuka dan contoh → Tes perilaku | Periksa alasan gagal lalu lulus |
| `mp-debug` | [diagnosing-bugs](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/diagnosing-bugs/SKILL.md#L18-L59) | Skill | Gejala → Sinyal diagnosis | Buktikan sinyal dapat gagal |
| `mp-review` | [code-review](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/code-review/SKILL.md#L1-L11) | Skill | Diff dan spesifikasi → Temuan dua aspek | Triase temuan dengan contoh |
| `mp-design` | [codebase-design](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/codebase-design/SKILL.md#L1-L8) | Skill | Batas modul → Rancangan antarmuka | Uji melalui antarmuka |
| `mp-handoff` | [handoff](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/handoff/SKILL.md#L8-L18) | Skill | Percakapan dan sumber → Catatan bertanggal | Baca ulang sumber aktif |
| `kh-wiki` | [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f/ac46de1ad27f92b28ac95459c782c07f6b8c964a) | Pattern | Dokumen sumber → Wiki terhubung | Cocokkan catatan dengan sumber |
