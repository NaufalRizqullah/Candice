# Masalah yang layak diuji

Sinyal berasal dari [literatur dan praktik](../evidence/claim-evidence-matrix.csv). Prioritas berikut merupakan pilihan riset, belum hasil wawancara pasar.

| Prioritas | Masalah | Kejadian yang dapat diamati | Acuan |
|---|---|---|---|
| P0 | Tujuan berubah tanpa perubahan kode | Hasil lama dianggap masih memenuhi aturan baru | T02, T03 |
| P0 | Bukti menguji hal lain | Tes antarmuka internal lulus, perilaku pengguna atau kontrol gagal | T04, T05, T13 |
| P0 | Hilang konteks lintas host | Penerima tidak mengetahui keputusan terakhir atau mengulang langkah yang salah | T12, T18 |
| P1 | Implementasi prematur dan berlebihan | Kriteria ambigu, diff melampaui permintaan atau perubahan tidak bisa dipulihkan | T11, T14 |
| P1 | Proses verifikasi rusak | Setup gagal, tes dilewati, asersi dilemahkan atau hasil tidak stabil | T06–T08, T15–T16 |
| P2 | Degradasi konteks, asumsi API dan dampak transisi lintas modul | Kesalahan berulang pada sesi panjang dan konsumsi token tinggi | Perlu studi longitudinal |

[Definisi kasus](../validation/benchmark-scenarios.md). Angka ChainSWE berkaitan dengan set uji penulis dan tidak dapat menjadi perkiraan otomatis untuk proyek ini.
