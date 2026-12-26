# Protokol uji yang diusulkan

**Belum ada hasil benchmark agen.** [Studi kecil](contrast-study.md) hanya memeriksa daya pembeda sejumlah kasus buatan. Hipotesis utama C039 adalah penurunan penerimaan keliru setelah perubahan syarat dan pergantian host, dengan biaya yang masuk akal dibanding checklist.

## Unit dan kelompok

Satu percobaan terdiri dari satu revisi awal, satu tugas, satu jalur host, satu metode dan satu pengulangan. Untuk handoff, kedua sesi bersama dihitung sebagai satu percobaan. Evaluasi Claude → Claude, Codex → Codex, Claude → Codex dan Codex → Claude di kelompok terpisah.

| Kelompok | Perlakuan |
|---|---|
| A | Host standar dan praktik repo, tanpa instruksi tambahan |
| B | Checklist sederhana dengan tiga pertanyaan di bawah |
| C | Instruksi Candice saja tanpa pemeriksa |
| D | Instruksi dan pemeriksa lengkap, catatan lintas host |
| E | Satu pembanding per varian pada host yang didukung. Pisahkan GStack, PStack, Matt, alur wiki Karpathy yang didefinisikan eksplisit, Kibi, Traceknot dan Codex–Claude Handoff. Tambahkan BeforeDone atau agent-spec pada repo yang cocok. |

**Checklist pembanding.** Perilaku apa yang berubah dan pada contoh mana? Apa yang wajib tetap berlaku? Bukti mana yang masih sah dan pemeriksaan apa yang harus dijalankan berikutnya?

Jangan memaksa plugin yang tidak kompatibel memakai adapter buatan lalu menganggap hasil setara. Tandai N/A dan jelaskan sebab. Wiki merupakan pola dengan prosedur yang perlu didefinisikan sebelum pengujian. Pisahkan biaya instalasi dari biaya berulang.

## Pelaksanaan

1. Pilih paling sedikit dua repo percobaan berbeda, satu perubahan CLI atau API dan satu alur bisnis dengan batasan regresi. Pisahkan tugas latihan dari kasus tersembunyi. Simpan versi fixture, kontrak lama dan baru, aturan penilaian dan kontrol sebelum menjalankan agen.
2. Gunakan kondisi awal identik per tugas. Patok model dan versinya **per host**, anggaran waktu, izin, jaringan, dependency, OS, jumlah reviewer dan bantuan pengguna. Catat perbedaan model lintas host. Jangan menggabungkan efek host dengan efek metode.
3. Acak urutan kelompok dalam blok tugas. Gunakan checkout bersih, sesi baru, log terpisah dan seed bila didukung. Sisipkan revisi syarat saat serah terima. Penerima hanya mendapat sumber proyek, permintaan aktif dan artefak metode tersebut. Tidak ada transkrip tersembunyi.
4. Jalankan pilot minimal tiga kali per sel yang layak. Simpan kegagalan dan timeout. Penilai yang tidak mengetahui kelompok menjalankan oracle terpisah pada snapshot akhir. Lindungi tes acuan dari pengubahan oleh agen. Adjudikasi konflik manual sebelum membuka label.
5. Catat ID tugas, metode, trial, arah host, model, versi alat, revisi input, diff, hasil per kriteria, klaim agen, hasil oracle, waktu, biaya, token, bantuan dan sebab gagal. Publikasikan penyebut, selisih berpasangan per tugas dan data hilang. Pada studi lanjut, ambil interval ketidakpastian dengan resampling per tugas, bukan menganggap pengulangan kasus yang sama independen.
6. Tentukan besaran efek bermakna dan toleransi biaya setelah baseline lalu bekukan sebelum set uji konfirmasi. Tiga pengulangan untuk pilot tidak cukup untuk klaim keunggulan global.

[Kasus](benchmark-scenarios.md) · [Metrik](evaluation-metrics.md) · [Ablasi](ablation-study-plan.md) · [Aturan keputusan](acceptance-criteria.md)
