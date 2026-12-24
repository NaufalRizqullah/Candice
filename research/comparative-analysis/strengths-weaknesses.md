# Kekuatan dan Kelemahan Framework Referensi

## 1. Garry Tan's GStack
- **Kekuatan:** Sangat kuat dalam filosofi produk, penegakan kelengkapan (*Boil the ocean*), dan pencegahan asumsi keliru melalui `/office-hours`.
- **Kelemahan:** Alur sprint yang linear dan kaku kurang cocok untuk eksplorasi cepat atau perbaikan bug kecil; overhead prompt yang cukup tinggi.

## 2. Lauren Tan's PStack
- **Kekuatan:** Pendekatan *anti-slop* yang sangat disiplin, penekanan pada struktur data (*Foundational thinking*), dan pengelolaan prinsip yang bersih.
- **Kelemahan:** Menolak perencanaan formal (*planning*), yang pada proyek skala besar dapat menyebabkan agen kehilangan arah atau salah mendesain arsitektur.

## 3. Matt Pocock's Skills
- **Kekuatan:** Penerapan TDD vertikal yang sangat terstruktur (`/tdd`, `/implement`), fokus pada perilaku publik (*pre-agreed seams*), dan feedback loop yang ketat.
- **Kelemahan:** Ketergantungan pada pemilihan seam yang tepat sering membingungkan pengguna jika tidak dipandu dengan baik (issue #607); pemisahan refactoring terkadang membuat kode menumpuk hutang teknis jika tidak direview secara disiplin.

## 4. Andrej Karpathy's LLM Wiki Pattern
- **Kekuatan:** Memecahkan masalah hilangnya pengetahuan antar sesi dengan wiki persisten yang dikompilasi secara inkremental.
- **Kelemahan:** Membutuhkan housekeeping konstan oleh agen, yang dapat menambah latensi dan konsumsi token jika skema tidak dioptimalkan.
