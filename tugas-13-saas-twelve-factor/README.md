# Tugas 13 (Pekan 13) — SaaS & Twelve-Factor App

**Materi terkait:** Software as a Service (SaaS), Twelve-Factor App Methodology.

## Studi Kasus

Aplikasi SaaS sering **rusak saat dipindahkan** dari laptop developer ke lingkungan produksi ("kerja di laptop saya, kok di server error?"). Penyebab paling umum: konfigurasi hardcoded, dependency tidak terkunci versinya, dan asumsi lingkungan lokal yang tidak berlaku di server.

## Tugas Kelompok

Di folder `app/` disediakan **aplikasi contoh yang sengaja melanggar beberapa prinsip Twelve-Factor App** (`bad_app.py`). Tugas kalian:

## Ringkasan Hasil Audit

Berdasarkan hasil audit terhadap aplikasi, ditemukan beberapa ketidaksesuaian terhadap prinsip Twelve-Factor App, khususnya pada Factor I (Codebase), Factor II (Dependencies), dan Factor III (Config).

Pada Factor I (Codebase), pengelolaan codebase perlu menggunakan version control dan satu basis kode untuk setiap lingkungan deployment. Pemeriksaan melalui file aplikasi belum cukup untuk memastikan penerapan prinsip ini secara keseluruhan.

Pada Factor II (Dependencies), ditemukan bahwa aplikasi menggunakan library `requests`, tetapi dependency tersebut perlu dideklarasikan agar dapat dipasang secara konsisten pada lingkungan yang berbeda. Perbaikan dilakukan dengan menambahkan file `requirements.txt` yang berisi `requests==2.32.4`.

Pada Factor III (Config), ditemukan konfigurasi seperti URL database, API key pembayaran, endpoint payment gateway, dan lokasi file log yang sebelumnya ditulis langsung di dalam kode. Perbaikan dilakukan dengan memindahkan konfigurasi tersebut ke environment variable sehingga lebih fleksibel dan tidak bergantung pada lingkungan pengembangan tertentu.

Hasil pengujian menunjukkan bahwa dependency berhasil dikenali dan terpasang. Ketika aplikasi dijalankan tanpa mengatur `DATABASE_URL`, aplikasi menampilkan pesan error yang menunjukkan bahwa environment variable tersebut wajib diisi. Setelah konfigurasi dilengkapi, aplikasi dapat menjalankan proses inisialisasi dan menghasilkan file log. Pengujian tambahan dengan menghapus `PAYMENT_API_KEY` juga berhasil menunjukkan bahwa aplikasi dapat mendeteksi konfigurasi yang belum tersedia.

Secara keseluruhan, perbaikan berhasil meningkatkan kesesuaian aplikasi terhadap prinsip Twelve-Factor App, terutama dalam pengelolaan dependency dan konfigurasi. Aplikasi menjadi lebih fleksibel, portabel, serta lebih mudah dijalankan pada lingkungan yang berbeda.

## Petunjuk yang Harus Dicari di `bad_app.py`

Tanpa memberi tahu semua jawabannya (kalian yang harus menemukan), berikut kategori masalah yang perlu diwaspadai:
- Kredensial atau URL database yang ditulis langsung di kode.
- Dependency yang diimpor tapi tidak dicantumkan versinya di manapun (atau tidak ada `requirements.txt` sama sekali).
- Asumsi path file lokal (mis. `/Users/nama-developer/...`) yang tidak akan ada di server lain.

## Struktur Submission

```
tugas-13-saas-twelve-factor/
├── README.md          # Ringkasan hasil audit
├── AUDIT-TEMPLATE.md   # Isi dan simpan sebagai laporan audit
├── JURNAL.md
├── app/
│   ├── bad_app.py      # JANGAN diubah - bukti "before"
│   ├── fixed_app.py     # Versi perbaikan kalian
│   └── requirements.txt # Dependency dengan versi terkunci (bagian dari perbaikan)
└── bukti/
```

## Rubrik Penilaian (Tugas 13)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Kelengkapan temuan audit | 30% | Semua pelanggaran utama di 3 faktor (Codebase, Dependencies, Config) ditemukan |
| Kualitas perbaikan (`fixed_app.py`) | 35% | Config lewat env var, dependency terkunci versi, tidak ada path hardcoded |
| Kejelasan laporan audit | 20% | Pemetaan pelanggaran → perbaikan jelas dan spesifik |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI daftar 12 faktor secara umum untuk orientasi; **tidak boleh** meminta AI menemukan pelanggaran di `bad_app.py` atau menuliskan isi `fixed_app.py` untuk kalian. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `AUDIT-TEMPLATE.md` wajib menjelaskan **kenapa** menyimpan config di environment variable lebih baik daripada hardcoded — termasuk skenario konkret yang bisa gagal jika prinsip ini dilanggar (mis. kredensial ter-commit ke repo publik — akan dibahas lebih dalam di Tugas 14).
