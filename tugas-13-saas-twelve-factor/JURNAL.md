# Jurnal Proses — Tugas 13

## Proses audit
- Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang: Temuan awal berfokus pada konfigurasi yang ditulis langsung di kode, yaitu URL database, API key pembayaran, dan path log. Setelah pemeriksaan ulang, ditemukan juga dependency `requests` yang diimpor tetapi belum dideklarasikan. Untuk Factor I, file yang diberikan belum cukup untuk membuktikan ada atau tidaknya pengelolaan repository/deploy, sehingga bagian tersebut dicatat sebagai pemeriksaan alur kerja, bukan pelanggaran yang dipastikan dari kode.

## Proses perbaikan
- Kendala saat membuat `fixed_app.py`: Perbaikan perlu memindahkan konfigurasi dari source code ke environment variable tanpa mengubah file `bad_app.py` yang menjadi bukti before. Selain itu, lokasi log perlu dibuat portabel agar tidak bergantung pada path komputer developer. Dependency `requests` kemudian dicatat dengan versi terkunci di `requirements.txt`. 

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 20 Desember 2026 | ChatGPT | Identifikasi pelanggaran pada kode aplikasi berdasarkan prinsip Twelve-Factor App, khususnya Factor I, II, dan III. | AI membantu mengidentifikasi masalah pada dependency, konfigurasi aplikasi, dan pengelolaan codebase. | Hasil analisis digunakan sebagai acuan untuk memeriksa `bad_app.py` dan menentukan bagian yang perlu diperbaiki. |
| 20 Desember 2026 | ChatGPT | Bantu perbaiki kode aplikasi agar sesuai dengan prinsip Twelve-Factor App dan buatkan konfigurasi menggunakan environment variable. | AI menyarankan penggunaan `requirements.txt`, `os.getenv()`, serta path log yang lebih fleksibel. | Saran diterapkan pada `fixed_app.py` dengan menambahkan pembacaan environment variable dan membuat `requirements.txt` untuk dependency aplikasi. |
| 21 Desember 2026 | ChatGPT | Berikan cara menjalankan kode yang sudah diperbaiki serta bantu analisis hasil pengujian dan buat ringkasan audit. | AI memberikan langkah pengujian melalui VS Code dan PowerShell serta menjelaskan hasil validasi environment variable. | Kelompok menjalankan aplikasi, melakukan pengujian ketika konfigurasi tidak tersedia, memeriksa file log, dan menyusun ringkasan hasil audit berdasarkan bukti pengujian. |
