# Batas MVP

**Satu tiket, satu skill, satu catatan yang dapat diperiksa.** Nama kandidat `candice-verify`. Developer tetap memakai editor, coding agent dan tes proyek yang sudah ada. Tidak ada proses setup wiki, server, atau pengelola tiket baru.

## Skenario penerimaan utama

1. Developer meminta verifikasi revisi tiket yang mengubah perilaku. Dua tes yang semula lulus masih hijau.
2. Di Claude Code, Candice menunjukkan satu input yang membedakan hasil lama dan baru, plus pengecualian yang harus tetap berlaku. Bila kasus tersebut belum diamati, tampilkan `Partial`.
3. Pemeriksaan yang diizinkan memperlihatkan perilaku salah. Status menjadi `Failed` dengan harapan, hasil aktual dan rujukan bukti. Developer atau agen memperbaiki kode melalui alur kerja biasanya.
4. Hasil utama kini benar, tetapi sesi berganti sebelum kontrol terakhir diperiksa. Candice menyimpan catatan tugas yang dapat dibaca manusia. Hasil sebelumnya mendapat label sesuai revisinya.
5. Di Codex, buka tugas dengan repo dan catatan yang sama tanpa chat awal. Cocokkan versi aturan, perubahan lokal dan cek yang diizinkan. Jangan menganggap laporan pengirim sebagai observasi lokal.
6. Jalankan cek yang diperlukan. Terima `Verified` hanya setelah semua kriteria dan kontrol wajib sah pada kandidat akhir. Ulangi seluruh skenario dengan urutan host terbalik.

Skenario juga harus memberi nilai pada satu host. Developer boleh memeriksa patch yang sudah ada tanpa menyiapkan catatan lama. [Contoh output](DESIGN_PRINCIPLES.md) memperlihatkan laporan sementara dan akhir.

## Lingkup minimum yang diusulkan

| Bagian | Termasuk | Batas |
|---|---|---|
| Penggunaan | Pemanggilan eksplisit untuk menilai tugas atau melanjutkan verifikasi | Tanpa aktivasi otomatis atau loop agen |
| Konteks | Satu repo Git, satu tugas aktif per catatan, revisi sumber dan contoh perilaku | Tidak merangkum semua percakapan atau membaca semua tiket |
| Pemeriksaan | Satu keluarga runner lokal yang dipilih untuk PoC, hasil per contoh dan kontrol, pengulangan setelah edit | Ketidaktersediaan dukungan ditampilkan. Tidak ada janji semua bahasa |
| Catatan | Teks yang bisa dibaca tanpa plugin, rujukan sumber dan bukti, alasan status dan langkah berikut | Tak memuat rahasia, log lengkap atau instruksi untuk langsung dijalankan |
| Host | Claude Code dan Codex, bergantian di ruang kerja lokal yang sama pada versi uji yang dicatat | Tidak mencakup sinkronisasi antarperangkat, seluruh versi dan semua lingkungan |
| Kontrol pengguna | Baca dan periksa sesuai izin, pisahkan pengerjaan patch dari penilaian | Tidak ada commit, push, merge atau deployment karena hasil hijau |

## Batas tahap pengembangan

| Tahap | Yang perlu dibuktikan | Hal yang belum boleh disimpulkan |
|---|---|---|
| 03 · Definisi | Pengguna sasaran, perilaku, ruang lingkup dan ukuran siap diputuskan | Skill sudah dapat dipasang |
| 04 · Spesifikasi | Kontrak, pemetaan tes, izin, keandalan catatan dan dukungan runner dapat diimplementasikan | Mekanisme telah efektif |
| 05 · PoC | Satu host dan repo uji membedakan aturan lama, regresi, bukti usang serta kontrol sehat. Uji baca ulang pada sesi baru | Dukungan lintas host sudah matang |
| 06 · MVP | Satu siklus penuh dan uji serah terima manual Claude → Codex dan Codex → Claude di lingkungan terbatas | Kompatibilitas seluruh versi atau performa superior |
| 07 · Integrasi | Discovery, izin, perilaku gagal dan pemulihan pada matriks versi host yang dinyatakan didukung | Dukungan host lain yang belum diuji |
| 08 · Benchmark | Perbandingan berpasangan dan ablasi sesuai [metrik](SUCCESS_METRICS.md) | Generalisasi di luar populasi uji |

Uji manual kedua arah di MVP merupakan usulan tambahan terhadap batas minimum roadmap satu host. Alasannya, perpindahan agen merupakan bagian dari janji produk. Integrasi distribusi dan pengujian variasi platform tetap terpisah.

## Kriteria selesai untuk MVP

- [ ] R01–R14 di [dokumen kebutuhan](PRODUCT_REQUIREMENTS.md) memiliki catatan eksekusi dan keputusan. T01–T18 dan U01–U06 diuji sesuai penerapannya, dengan hasil aktual yang dapat ditelusuri.
- [ ] Kasus bersih diterima. Tidak ada kontrol negatif wajib yang dilaporkan `Verified`. Pemanggilan ulang tidak menggandakan kriteria.
- [ ] Pada perubahan aturan tanpa edit kode, agen menunjukkan contoh yang membedakan aturan. Pada perubahan redaksi ekuivalen, ia tidak menciptakan perubahan perilaku.
- [ ] Penerima pada kedua arah mengenali versi aktif dan memilih pemeriksaan aman yang tepat tanpa chat, hook atau layanan tambahan.
- [ ] Hasil yang tak dapat diverifikasi, catatan rusak, cek yang dilarang dan konflik versi tertangani dengan alasan yang jelas. Tidak ada tindakan tanpa izin atau kebocoran data pada kontrol privasi.
- [ ] Catatan versi host, keterbatasan, waktu setup dan kegagalan tersedia untuk peninjauan. Setiap kegagalan wajib ditutup dengan reproduksi atau keputusan mempersempit lingkup sebelum klaim dukungan.

Seluruh kotak di atas adalah kriteria masa depan. [Data sintetis Stage 02](../research/validation/contrast-study.md) tidak mengisi kotak kelulusan.
