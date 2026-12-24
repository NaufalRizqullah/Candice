# Analisis Akar Masalah (Root Cause Analysis)

Analisis ini membedah akar penyebab dari kegagalan umum agen coding AI berdasarkan data empiris dan literatur terkini (seperti RigorBench dan kajian SWE-bench).

## 1. Akar Penyebab: "Outcome-Only Optimization"
- **Gejala:** Agen dinilai hanya dari hasil akhir (apakah tes lulus di akhir), mengabaikan proses disiplin rekayasa.
- **Akar Masalah:** Sebagian besar harness tidak menegakkan disiplin proses (perencanaan, verifikasi inkremental, isolasi konteks). Agen melakukan *trial-and-error* liar yang menghasilkan kode "slop".

## 2. Akar Penyebab: "Append-Only Context Pollution"
- **Gejala:** Kinerja agen menurun drastis setelah 100k token atau dalam sesi panjang.
- **Akar Masalah:** Arsitektur konversial agen bersifat *append-only* (semua tool output, error log, dan dialog lama menumpuk dalam satu jendela), menenggelamkan instruksi sistem dan aturan penting.

## 3. Akar Penyebab: "Implicit Dependency Blindness"
- **Gejala:** Perubahan kode lokal merusak modul lain yang tidak diimpor secara langsung (misalnya payload API, skema database, atau konsumer lintas repositori).
- **Akar Masalah:** Agen hanya melihat file yang sedang diedit atau file yang secara eksplisit dipanggil via grep, tanpa pemetaan graf ketergantungan transitif (*transitive dependents*).
