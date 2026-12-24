# Analisis Referensi: Andrej Karpathy (LLM Wiki)

## 1. Filosofi Engineering
- **Persistent Knowledge:** Berbeda dengan RAG tradisional yang membuang konteks setelah sesi berakhir, LLM Wiki membangun pengetahuan yang terakumulasi.
- **Incremental Synthesis:** Pengetahuan baru diintegrasikan ke dalam struktur yang sudah ada, bukan sekadar ditambahkan.

## 2. Prinsip Desain Utama
- **The Wiki as Codebase:** Wiki adalah artefak yang terus berkembang, dikelola oleh LLM tetapi dapat dibaca oleh manusia (misalnya menggunakan Obsidian).
- **Compounded Artifact:** Cross-reference dan sintesis sudah dilakukan saat ingest, bukan saat query.

## 3. Arsitektur
- **Raw Sources:** Dokumen sumber yang tidak berubah (immutable).
- **The Wiki:** File markdown yang dihasilkan dan dipelihara oleh LLM (summary, entity pages, concept pages).
- **The Schema:** File instruksi (CLAUDE.md/AGENTS.md) yang mendefinisikan struktur dan workflow wiki.

## 4. Kekuatan (Strengths)
- Sangat efektif untuk proyek jangka panjang yang kompleks.
- Mengurangi kebingungan agen tentang "apa yang sudah dilakukan" dan "mengapa keputusan tertentu diambil".
- Memungkinkan sintesis informasi dari berbagai sumber secara mendalam.

## 5. Kelemahan (Weaknesses)
- Memerlukan "bookkeeping" yang konstan oleh agen, yang dapat mengonsumsi token jika tidak efisien.
- Risiko redundansi informasi jika schema tidak ketat.

## 6. Pelajaran untuk Candice
- Candice memerlukan sistem **Project Knowledge Base** yang serupa untuk mendukung kontinuitas lintas sesi.
- Schema instruksi harus mendefinisikan bagaimana pengetahuan "dikompilasi" agar efisien dalam jendela konteks.
