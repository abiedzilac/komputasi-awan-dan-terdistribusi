# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- Nama platform: PythonAnywhere (Free Tier)
- Alasan Pemilihan: PythonAnywhere dipilih karena mendukung deployment aplikasi Python Flask melalui lingkungan web terkelola. Platform menyediakan dashboard pengelolaan aplikasi, runtime Python, integrasi WSGI, dan domain publik tanpa perlu mengelola sistem operasi server secara langsung. Layanan gratis sesuai untuk kebutuhan praktikum aplikasi sederhana.

## Kendala saat deploy
- Error build/start yang ditemui dan cara mengatasinya:
  Pada tahap persiapan, terdapat kendala pada PowerShell ketika mengaktifkan virtual environment karena kebijakan Execution Policy Windows memblokir eksekusi script `Activate.ps1`.

  Kendala tersebut diatasi dengan menjalankan perintah:

  `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

  Setelah itu, berdasarkan catatan pengerjaan awal, virtual environment berhasil diaktifkan dan dependensi aplikasi diinstal menggunakan `pip install -r requirements.txt`.

  Panduan deployment awal menggunakan Render, tetapi hasil deployment akhir yang terdokumentasi menggunakan PythonAnywhere. Screenshot dashboard, instalasi library, halaman utama, dan health check menjadi bukti pengerjaan. Halaman utama menampilkan identitas kelompok dan waktu server, sedangkan endpoint `/health` menampilkan status `ok`. Tidak terdapat catatan error spesifik pada deployment PythonAnywhere dalam dokumentasi yang tersedia.
  
## Link aplikasi aktif
- Halaman utama: https://abied.pythonanywhere.com/
- Health check: https://abied.pythonanywhere.com/health 

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 29 Desember 2026 | ChatGPT | Membantu memahami instruksi tugas implementasi PaaS dan mengidentifikasi bagian kode Flask yang perlu dilengkapi. | Mendapatkan penjelasan mengenai bagian kode yang harus diisi serta fungsi endpoint aplikasi. | Memeriksa kode yang telah dilengkapi dan menyesuaikannya dengan struktur proyek tugas. |
| 29 Desember 2026 | ChatGPT | Membantu melengkapi kode aplikasi Flask dan menyusun jawaban analisis mengenai konsep PaaS dan Shared Responsibility. | Mendapatkan kode aplikasi yang dilengkapi serta penjelasan perbandingan tanggung jawab pengembang dan penyedia PaaS. | Meninjau hasil kode dan jawaban analisis agar sesuai dengan instruksi tugas. |
| 30 Desember 2026 | ChatGPT | Membantu mengatasi kendala aktivasi virtual environment pada PowerShell dan memberikan panduan pengujian aplikasi secara lokal. | Mendapatkan solusi Execution Policy serta langkah instalasi dependensi dan menjalankan aplikasi Flask. | Menjalankan perintah pada terminal VS Code dan memastikan aplikasi dapat diakses melalui localhost. |
| 30 Desember 2026 | ChatGPT | Meminta panduan mengunggah proyek ke GitHub, melakukan deployment menggunakan Render, serta menyusun README.md dan JURNAL.md. | Mendapatkan panduan konfigurasi deployment, struktur bukti screenshot, dan penyusunan dokumentasi tugas. | Memeriksa konfigurasi deployment, menguji endpoint aplikasi, dan melengkapi dokumentasi berdasarkan hasil aktual. |
