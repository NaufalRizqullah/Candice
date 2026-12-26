# Ruang lingkup produk

Candice menangani hubungan antara **permintaan yang berlaku, perilaku yang diamati, dan keputusan melanjutkan pekerjaan**. Pemilik tetap menentukan kebutuhan. Agen atau developer tetap bertanggung jawab atas desain dan implementasi.

## Pekerjaan yang dibantu

| Titik dalam pekerjaan | Peran Candice | Hasil yang dibawa ke tahap berikut |
|---|---|---|
| Memahami tiket | Temukan perbedaan perilaku dan hal yang harus dipertahankan. Jika ada dua tafsir, tunjukkan input yang membedakannya. | Ekspektasi aktif beserta sumber |
| Sebelum menulis kode | Cari atau usulkan satu tes yang dapat menunjukkan kekeliruan. Pilih kedalaman sesuai risiko. | Kandidat observasi dan kontrol |
| Setelah perubahan | Kaitkan hasil tes nyata dengan tiap ekspektasi dan laporkan batas bukti. | Keputusan per kriteria dan prioritas perbaikan |
| Saat review | Tampilkan apa yang belum diuji, berubah setelah tes, atau kehilangan bukti. | Dasar untuk menerima atau menahan klaim |
| Saat berganti sesi | Bawa sumber, keputusan aktif, pengecualian, bukti dan cek berikutnya. | Penerima bisa memeriksa ulang tanpa percakapan asal |

Titik masuk boleh di mana saja. Pengguna dengan patch siap diperiksa tidak perlu mengulang fase perencanaan. Candice harus bisa dipakai bersama proses TDD, review manual, atau skill lain tanpa mengharuskan seluruh tim mengadopsi satu metodologi.

## Kelayakan tugas

**Cocok untuk awal.** Repo Git yang sudah dapat menjalankan tes lokal. Satu tiket dengan batas publik yang dapat diamati, seperti logika harga, validasi, format CLI, respons API atau regresi fungsi. Tugas dapat berasal dari percakapan, issue atau dokumen lokal selama sumber aktifnya jelas dan dapat dirujuk.

**Cocok dengan batasan.** Untuk UI yang perlu dinilai secara visual, perubahan lintas layanan, atau persyaratan sensitif, Candice dapat menyebut bukti yang masih diperlukan. Bila pengamatan independen wajib dan belum ada, jangan simpulkan bahwa hasil teknis parsial mewakili keseluruhan pekerjaan.

**Di luar sasaran awal.** Pembuatan aplikasi utuh dari nol, deployment produksi, migrasi massal, penegakan kepatuhan, koordinasi tim banyak agen, dan audit formal seluruh repo. Lihat [batas eksplisit](NON_GOALS.md).

## Prioritas kemampuan

| Waktu | Kemampuan | Alasan dan kondisi perluasan |
|---|---|---|
| MVP | Satu skill `candice-verify`, pemeriksa lokal, ringkasan per tugas dan serah terima dua arah pada lingkungan uji | Menguji ketiga [kemampuan khas](SIGNATURE_CAPABILITIES.md) sebagai satu pengalaman |
| Setelah kebutuhan terukur | `candice-spec` | Pertimbangkan bila kriteria yang berkonflik berulang kali menghambat verifikasi dan klarifikasi ringan tidak cukup |
| Setelah kebutuhan terukur | `candice-implement` | Pertimbangkan bila agen sering gagal mengubah contoh yang sudah jelas menjadi patch kecil dan tes yang tepat |
| Setelah kebutuhan terukur | `candice-init`, `candice-review`, `candice-wiki` | Tinjau hanya jika setup mahal, penilaian independen sering diperlukan atau keputusan lintas tiket berulang kali hilang |
| Ekspansi | OpenCode, integrasi CI, hook, lebih banyak runner dan distribusi | Pertimbangkan sesudah manfaat inti serta biaya dukungan per host diketahui |

Nama di luar MVP adalah kandidat dari [katalog riset](../research/product-design/proposed-skill-catalog.md), bukan janji jadwal.

## Penemuan kebutuhan pengguna

Sebelum memperluas produk, bandingkan tiga konteks penggunaan. Pertama, satu developer mengganti agen karena batas sesi. Kedua, rekan mereview patch tanpa chat pembuatnya. Ketiga, developer yang tidak berganti agen mengubah syarat setelah semua tes hijau. Minta contoh tiket nyata yang telah dianonimkan dengan izin pemiliknya.

Amati bagian yang mereka baca ulang, tes yang mereka lewatkan dan kapan mereka menganggap tugas selesai. Bandingkan dengan catatan biasa. Bila kebanyakan waktu justru habis saat setup, prioritaskan penyederhanaan. Bila catatan jarang dibaca atau tidak mengubah keputusan, kecilkan peran serah terima. Ini rencana penelitian pengguna, belum ada hasil wawancara.
