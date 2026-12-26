# Snapshot sumber

Pemeriksaan 26 Desember 2026. Tanggal perubahan di bawah mengikuti tanggal penulis commit GitHub (UTC, 2026). Bekukan revisi untuk perbandingan. Rujukan mengikuti versi utama yang dicantumkan review awal. Pembanding memakai revisi lebih baru di indeks audit pada tanggal pemeriksaan. Keduanya tidak otomatis merepresentasikan setiap instalasi.

| Proyek | Versi | Tanggal | SHA penuh | SKILL.md | Catatan |
|---|---|---|---|---:|---|
| GStack | rujukan | 03 Apr | [103a1b35dc627ba1efa5ddc74f572b9a2f7f9a9d](https://github.com/garrytan/gstack/tree/103a1b35dc627ba1efa5ddc74f572b9a2f7f9a9d) | 34 | termasuk satu root |
| GStack | pembanding | 25 Des | [5e799b65190b66681baa41d6810e049fb21b4ea0](https://github.com/garrytan/gstack/tree/5e799b65190b66681baa41d6810e049fb21b4ea0) | 74 | termasuk dua fixture uji |
| PStack | rujukan | 23 Mei | [1fcd4d626199fd8c018c9aa499e2153782a89cf7](https://github.com/cursor/plugins/tree/1fcd4d626199fd8c018c9aa499e2153782a89cf7/pstack/skills) | 29 | 18 prinsip, 12 playbook terpisah |
| PStack | pembanding | 24 Des | [3f7f415a493a0d5d42c8a178469f0146e8e7f6a1](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills) | 63 | 24 prinsip, 22 playbook terpisah |
| Matt Pocock | rujukan | 24 Agu | [6654f6b60cd9d5be8b54c6fafe44346dabeb3b76](https://github.com/mattpocock/skills/tree/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76/skills) | 37 | termasuk in-progress |
| Matt Pocock | pembanding | 23 Des | [688f28b1fffc493a91d0d92f4a41ec1a8a853194](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills) | 39 | termasuk in-progress |

Karpathy [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f/ac46de1ad27f92b28ac95459c782c07f6b8c964a) adalah satu pola. ID gist `442a6bf555914893e9891c11519de94f`, [revisi](https://api.github.com/gists/442a6bf555914893e9891c11519de94f/commits) `ac46de1ad27f92b28ac95459c782c07f6b8c964a`, 4 April 2026. [GStack 562a67503ab1308a711d5de17512e092912d0dac](https://github.com/garrytan/gstack/commit/562a67503ab1308a711d5de17512e092912d0dac) adalah snapshot tambahan 1 April untuk konteks checkpoint, tidak dijumlahkan lagi.

## Cara menghitung

[Indeks 311 jalur](../../review/reference-index.csv) menyimpan revisi, jenis, kelompok, jalur dan URL. Untuk setiap repo gunakan Git Trees API dengan SHA di atas dan `recursive=1`. Pastikan `truncated=false`. Hitung blob dengan nama akhir tepat `SKILL.md`, dibatasi ke `pstack/` untuk Cursor. Labeli direktori prinsip, fixture dan otomasi, tanpa menghitungnya dua kali. Hitung Markdown di `pstack/skills/poteto-mode/playbooks/` secara terpisah. Jumlah akhir 100 + 176 berkas skill, 12 + 22 playbook dan satu gist. Jalur identik pada dua snapshot adalah dua observasi versi.

Untuk C002, jumlah berasal dari pohon berkas. Bahkan [README awal](https://github.com/cursor/plugins/blob/1fcd4d626199fd8c018c9aa499e2153782a89cf7/pstack/README.md#L29-L40) menyebut tujuh playbook saat pohon memuat dua belas. [README pembanding](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md#L51-L66) menyebut 22. Jangan menyamakan hitungan berkas dengan jumlah perintah yang didukung host.

Tanggal rilis dan status pemeliharaan jangka panjang tidak disimpulkan dari tanggal commit. [Katalog terpilih](../skill-research/complete-skill-inventory.md) menelaah isi, [matriks](claim-evidence-matrix.csv) menyimpan lokasi bukti spesifik.
