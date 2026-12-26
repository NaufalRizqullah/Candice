# Ciri khas dan pembanding

**Candice menjadikan perubahan syarat terlihat dalam satu contoh yang membedakan dua jawaban.** Contoh itu ikut terbawa sampai review dan serah terima. Bila ekspektasi berubah lagi, status sebelumnya ditinjau ulang sekalipun kode belum disentuh.

## Tiga kemampuan yang harus hadir bersama

| Kemampuan | Yang pengguna lihat | Yang membedakannya dalam pekerjaan sehari-hari | Cara membuktikannya |
|---|---|---|---|
| **S1 · Perubahan dan pengecualian** | Input, ekspektasi lama, jawaban baru dan kontrol yang tetap | Developer dapat mengoreksi salah tafsir sebelum patch atau tes ditulis. Contoh yang kedua versinya sama tidak cukup untuk membuktikan perubahan. | Sisipkan dua implementasi yang sama-sama lulus tes lama. Nilai pemilihan kasus pembeda dan deteksi regresi. |
| **S2 · Bukti per versi aturan** | Setiap kriteria memiliki alasan, observasi dan asal bukti. Perubahan syarat saja dapat membatalkan kesimpulan. | Satu hasil lama dapat tetap benar secara historis tetapi tidak lagi menjawab pertanyaan pengguna. | Bekukan kode dan ganti ekspektasi. Lakukan kontrol kebalikan dengan hanya mengubah redaksi. Ukur penerimaan keliru dan kerja ulang. |
| **S3 · Serah terima yang dapat diuji ulang** | Satu catatan berisi aturan aktif, hal yang tetap, bukti yang gugur, dan satu pemeriksaan berikutnya | Penerima memulai dari persoalan yang belum terbukti tanpa menyalin chat atau menjalankan instruksi asing. | Tukar Claude Code dan Codex. Nilai pilihan cek pertama sebelum edit, akurasi status dan waktu pemulihan di kedua arah. |

Tanpa S1, tes yang salah dapat lulus berkali-kali. Tanpa S2, jawaban lama dapat terbawa setelah revisi. Tanpa S3, pengguna masih harus menerjemahkan kedua hal itu setiap kali agen berganti. Satu alur **Berubah · Tetap · Bukti · Lanjut** menyatukan ketiganya.

## Perbandingan dengan empat referensi

Rujukan mengikuti snapshot [Stage 02](../research/evidence/repository-snapshots.md). Ini membandingkan fokus rancangan. Tidak ada kesimpulan bahwa suatu proyek sama sekali tidak memiliki kemampuan lain.

| Referensi dan kekuatan yang dipertahankan | Pilihan khusus Candice | Uji yang dapat membatalkan keunggulan |
|---|---|---|
| [GStack · catatan dan validasi eksekusi](https://github.com/garrytan/gstack/blob/5e799b65190b66681baa41d6810e049fb21b4ea0/bin/gstack-evidence#L2-L66) serta [audit rencana](https://github.com/garrytan/gstack/blob/5e799b65190b66681baa41d6810e049fb21b4ea0/ship/sections/plan-completion.md#L67-L113) | Tunjukkan kriteria mana yang berubah ketika perintah dan kode identik. Arahkan ke contoh dengan jawaban baru, walau verifikasi dilakukan jauh sebelum rilis. | Jika menggunakan alur GStack yang sesuai sama akurat dan sama ringan dalam mendeteksi perubahan syarat, jangan klaim keunggulan tersebut. |
| [PStack · reproduksi pada permukaan nyata](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/bug-fix.md#L7-L15) dan [pemulihan sesi](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/session-pickup.md#L1-L11) | Sertakan pengecualian yang wajib dipertahankan dalam catatan satu tugas. Penerima dapat memilih cek berikut tanpa riwayat sesi asal. | Berikan kasus ketika gejala utama hilang tetapi pengecualian rusak. Bandingkan deteksi dan biaya pemulihan tanpa transkrip. |
| [Matt Pocock · TDD pada antarmuka publik](https://github.com/mattpocock/skills/blob/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76/skills/engineering/tdd/SKILL.md#L14-L38) dan [handoff](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/handoff/SKILL.md#L8-L18) | Bawa ekspektasi lama, ekspektasi baru dan kekuatan bukti dari perencanaan sampai peninjauan. Tetap berguna untuk patch yang sudah terlanjur dibuat. | Ubah kriteria di antara dua sesi setelah tes hijau. Bandingkan dengan TDD dan handoff tertulis yang dikerjakan dengan baik. |
| [Karpathy · LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f/ac46de1ad27f92b28ac95459c782c07f6b8c964a) menghubungkan pengetahuan ke sumber | Pisahkan keputusan yang masih berlaku dari bukti sementara. Satu tiket dapat diteruskan tanpa memelihara wiki proyek. | Bandingkan dengan prosedur wiki yang didefinisikan lebih dulu. Ukur ketepatan ingatan dan biaya pada satu tugas serta tugas berulang. |

Karya Karpathy adalah pola pengelolaan pengetahuan. Penilaian terhadapnya perlu menyebut implementasi yang dipilih. Pembanding lain hanya diuji pada host dan tugas yang kompatibel.

## Kompetitor yang paling menantang

[Kibi, Traceknot, agent-spec, BeforeDone, SDD Skill dan Codex–Claude Handoff](../research/innovation/prior-art-analysis.md) sudah memiliki sebagian mekanisme yang beririsan. Pengujian pertama perlu melibatkan Kibi untuk perubahan syarat dan Codex–Claude Handoff untuk pemulihan. Checklist tiga pertanyaan tetap menjadi pembanding biaya terendah.

Keuntungan yang dibidik adalah **lebih sedikit keputusan salah saat aturan berubah, dengan biaya memulai yang layak untuk satu tiket**. Pesaing dapat meniru format empat baris. Alasan untuk terus memakai Candice harus datang dari kualitas contoh, konsistensi dua host, transparansi keputusan, dan kumpulan kasus regresi yang terus diperbaiki.

## Klaim yang pantas dipublikasikan

Saat ini deskripsikan Candice sebagai rancangan skill yang membantu memeriksa perubahan kebutuhan dan meneruskan verifikasi. Tunda istilah “pertama”, “terbaik”, angka penghematan dan janji nol kesalahan. Publikasikan perbandingan hanya untuk kondisi yang benar-benar diuji, lengkap dengan versi, ukuran sampel dan hasil yang tidak menguntungkan. [Aturan pembuktian](SUCCESS_METRICS.md).
