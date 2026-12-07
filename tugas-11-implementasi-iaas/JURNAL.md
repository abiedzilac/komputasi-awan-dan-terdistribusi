# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- **Skenario dipilih:** Backup otomatis terjadwal.
- **Alasan:** Perusahaan membutuhkan salinan data penting secara berkala untuk mengurangi risiko kehilangan data. Skenario ini dipilih karena prosesnya dapat dijalankan otomatis menggunakan cron dan hasilnya dapat diverifikasi melalui direktori backup yang memiliki timestamp.

## Kendala saat build/run
- **Build image:** Isi sesuai hasil yang kamu alami. Contoh jika tidak ada kendala: Proses build Docker berhasil menggunakan base image Ubuntu 22.04 dan paket cron serta rsync berhasil diinstal.
- **Menjalankan container:** Isi sesuai hasil pengujian. Contoh: Container berjalan dan script provisioning dieksekusi melalui ENTRYPOINT.
- **Otomasi cron:** Isi sesuai hasil pengujian. Contoh: Perlu menunggu pergantian menit untuk melihat direktori backup berikutnya dibuat secara otomatis.

## Bukti otomasi berjalan
- **Ringkasan hasil:** Saat container dinyalakan, provisioning membuat direktori sumber dan tujuan backup, menjalankan backup pertama, kemudian mengaktifkan cron. Backup berikutnya dijadwalkan setiap satu menit. Pastikan ringkasan ini sesuai dengan hasil pengujian aktual.
- **Detail bukti:** Disimpan di folder `bukti/`, meliputi proses build, container berjalan, log provisioning, cron aktif, hasil backup, dan backup periodik.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 6 Desember 2026 | Claude | [isi prompt aslimu, misalnya: meminta bantuan menyelesaikan Tugas 11 dengan melampirkan template provision.sh dan Dockerfile] | AI menyarankan skenario backup otomatis terjadwal (cron + rsync), merancang alur provisioning (/data/penting ke /data/backup, backup tiap 1 menit untuk demonstrasi), menyusun langkah pengujian Docker dan checklist bukti. Selain itu, AI juga menghasilkan draf Dockerfile, provision.sh, README.md, dan JURNAL.md. | [isi jujur apa yang kamu kerjakan, misalnya: menulis ulang provision.sh dan Dockerfile sendiri berdasarkan rancangan alur, menjalankan semua pengujian Docker sendiri, mengambil screenshot bukti sendiri, menguji hapus baris pada provision.sh dan mencatat hasilnya, mengedit README dan JURNAL dengan bahasa sendiri] |

