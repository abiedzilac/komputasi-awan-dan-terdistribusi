# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- Nama platform: Render (Web Service — Free)
- Alasan Pemilihan : Render dipilih karena mendukung deployment aplikasi Python Flask melalui repository GitHub. Proses build dan menjalankan aplikasi dapat dikonfigurasi melalui Build Command dan Start Command tanpa mengelola sistem operasi server secara manual. Tier Free dapat digunakan untuk kebutuhan praktikum, dengan memperhatikan batasan layanan gratis.

## Kendala saat deploy
- Error build/start yang ditemui dan cara mengatasinya:
  Pada tahap persiapan, terdapat kendala pada PowerShell ketika mengaktifkan virtual environment karena kebijakan Execution Policy Windows memblokir eksekusi script `Activate.ps1`.

  Kendalanya diatasi dengan menjalankan perintah:

  `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

  Setelah itu, virtual environment berhasil diaktifkan dan dependensi aplikasi dapat diinstal menggunakan perintah `pip install -r requirements.txt`.

  Pada proses deployment Render, konfigurasi dilakukan dengan menggunakan Root Directory `app`, Build Command `pip install -r requirements.txt`, dan Start Command `gunicorn app:app`.

## Link aplikasi aktif
- abied.pythonanywhere.com 

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 29 Desember 2026 | ChatGPT | Membantu memahami instruksi tugas implementasi PaaS dan mengidentifikasi bagian kode Flask yang perlu dilengkapi. | Mendapatkan penjelasan mengenai bagian kode yang harus diisi serta fungsi endpoint aplikasi. | Memeriksa kode yang telah dilengkapi dan menyesuaikannya dengan struktur proyek tugas. |
| 29 Desember 2026 | ChatGPT | Membantu melengkapi kode aplikasi Flask dan menyusun jawaban analisis mengenai konsep PaaS dan Shared Responsibility. | Mendapatkan kode aplikasi yang dilengkapi serta penjelasan perbandingan tanggung jawab pengembang dan penyedia PaaS. | Meninjau hasil kode dan jawaban analisis agar sesuai dengan instruksi tugas. |
| 30 Desember 2026 | ChatGPT | Membantu mengatasi kendala aktivasi virtual environment pada PowerShell dan memberikan panduan pengujian aplikasi secara lokal. | Mendapatkan solusi Execution Policy serta langkah instalasi dependensi dan menjalankan aplikasi Flask. | Menjalankan perintah pada terminal VS Code dan memastikan aplikasi dapat diakses melalui localhost. |
| 30 Desember 2026 | ChatGPT | Meminta panduan mengunggah proyek ke GitHub, melakukan deployment menggunakan Render, serta menyusun README.md dan JURNAL.md. | Mendapatkan panduan konfigurasi deployment, struktur bukti screenshot, dan penyusunan dokumentasi tugas. | Memeriksa konfigurasi deployment, menguji endpoint aplikasi, dan melengkapi dokumentasi berdasarkan hasil aktual. |
