# Analisis Overlap

Analisis ini membandingkan kapabilitas yang tumpang tindih di antara framework referensi (GStack, PStack, Matt Pocock's skills).

## 1. Matriks Overlap Fungsional

| Kapabilitas | GStack (`gstack-ship`) | PStack (`poteto-mode`) | Matt Pocock (`implement` / `tdd`) | Analisis Overlap |
|---|---|---|---|---|
| **Eksekusi Tugas** | Ya (Linear Pipeline) | Ya (Playbooks) | Ya (`/implement`) | Ketiganya menyediakan mekanisme untuk mengeksekusi tugas terstruktur, tetapi dengan pendekatan berbeda: GStack menggunakan pipeline sprint, PStack menggunakan playbook modular dengan prinsip ketat, dan Pocock menggunakan eksekusi berbasis tiket dan TDD. |
| **Pengujian / TDD** | Ya (Test-first di ship) | Ya ("Prove it works") | Ya (`/tdd` eksplisit) | Pocock memiliki skill TDD yang paling eksplisit dan mendalam. GStack dan PStack mewajibkan pengujian tetapi menyerahkannya pada alur umum. |
| **Perencanaan Awal** | Ya (`/office-hours`) | Minimal (Menolak planning kaku) | Ya (`to-spec`) | GStack dan Pocock sangat menekankan klarifikasi awal sebelum coding, sementara PStack lebih percaya pada "code as spec" dengan iterasi cepat. |
| **Manajemen Konteks** | Tidak eksplisit | Ya (`Guard the context window`) | Tidak eksplisit | PStack secara aktif memasukkan prinsip perlindungan jendela konteks dan delegasi sub-agen. |

## 2. Konklusi Overlap untuk Candice
- Pendekatan pipeline linear GStack terlalu kaku untuk eksplorasi cepat.
- Pendekatan modular PStack dengan prinsip-prinsip inti sangat efisien tetapi membutuhkan model penalaran tinggi.
- Pendekatan TDD Pocock sangat bagus untuk kualitas kode tetapi perlu diintegrasikan tanpa gesekan berlebih.
- Candice akan mengadopsi modularitas PStack, disiplin TDD Pocock, dan mekanisme pencegahan asumsi GStack dalam bentuk yang disederhanakan dan independen.
