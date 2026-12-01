# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
Pada tahap awal, aplikasi Python dilengkapi agar membaca `INSTANCE_ID` dari environment variable dan mengembalikan identitas instance tersebut pada setiap HTTP response. Dengan demikian, request yang diterima dapat diketahui berasal dari instance yang mana.

Nginx dikonfigurasi menggunakan blok `upstream` bernama `app_backend`. Untuk skenario awal, upstream berisi tiga backend, yaitu `app1:8000`, `app2:8000`, dan `app3:8000`. Nginx meneruskan request dari port 80 ke backend melalui `proxy_pass`. Metode load balancing yang digunakan adalah round-robin bawaan Nginx.

Docker Compose dijalankan dengan perintah:
```powershell
docker compose up --build -d
```
Setelah proses selesai, container diperiksa menggunakan:

```powershell
docker compose ps
```

Hasil pemeriksaan menunjukkan empat container berjalan, yaitu `app1`, `app2`, `app3`, dan `nginx`. Seluruh container berstatus aktif sehingga aplikasi dan Load Balancer siap diuji.

**Kendala saat konfigurasi upstream:** Pada hasil akhir, konfigurasi upstream berhasil dijalankan dan seluruh container dapat aktif. Tidak ada kendala konfigurasi yang menghalangi pengujian.

## Hasil Load Test Horizontal (3 instance)
Pengujian dilakukan menggunakan 300 request dengan concurrency maksimum 30 thread. Load test mengirim request ke `http://localhost:8080/`, membaca ID instance dari response, lalu menghitung jumlah request yang ditangani masing-masing instance.

Hasil pengujian:

| Metrik | Hasil |
|---|---:|
| Total request | 300 |
| Request berhasil | 300 |
| Request gagal | 0 |
| Total waktu | 1,67 detik |
| Latensi rata-rata | 162,09 ms |
| Latensi maksimum | 1.025,58 ms |

**Distribusi request per instance:**

| Instance | Jumlah request | Persentase |
|---|---:|---:|
| app1 | 105 | 35,0% |
| app2 | 104 | 34,7% |
| app3 | 91 | 30,3% |
| **Total** | **300** | **100%** |

Ketiga instance menerima request. Jumlah request yang diterima setiap instance tidak harus sama persis karena request dikirim secara konkuren dan waktu pemrosesan dapat berbeda. Hasil ini membuktikan bahwa beban terdistribusi ke lebih dari satu instance, bukan hanya ditangani oleh satu instance.

## Hasil Setelah Scale-up (4 instance)
Setelah pengujian tiga instance selesai, dilakukan scale-up manual dengan menambahkan service `app4` pada konfigurasi Docker Compose dan menambahkan `server app4:8000;` ke dalam upstream Nginx.

Skenario tiga instance dihentikan menggunakan:

```powershell
docker compose down
```

Kemudian konfigurasi empat instance dijalankan menggunakan:

```powershell
docker compose -f docker-compose.4.yml up --build -d
```

Status container diperiksa dengan:

```powershell
docker compose -f docker-compose.4.yml ps
```

Hasil pemeriksaan menunjukkan lima container aktif, yaitu `app1`, `app2`, `app3`, `app4`, dan `nginx`.

Load test kembali dilakukan menggunakan 300 request dan concurrency maksimum 30 thread.

Hasil pengujian:

| Metrik | Hasil |
|---|---:|
| Total request | 300 |
| Request berhasil | 300 |
| Request gagal | 0 |
| Total waktu | 1,07 detik |
| Latensi rata-rata | 88,43 ms |
| Latensi maksimum | 489,22 ms |

**Distribusi request per instance:**

| Instance | Jumlah request | Persentase |
|---|---:|---:|
| app1 | 86 | 28,7% |
| app2 | 72 | 24,0% |
| app3 | 71 | 23,7% |
| app4 | 71 | 23,7% |
| **Total** | **300** | **100%** |

Keempat instance menerima request. Dibandingkan skenario tiga instance, skenario empat instance mencatat waktu pengujian dan latensi rata-rata yang lebih rendah. Pada pengujian ini, penambahan satu backend meningkatkan hasil performa simulasi.

## Hasil Vertical Scaling (1 instance besar)
Setelah pengujian empat instance selesai, konfigurasi tersebut dihentikan dan diganti dengan konfigurasi vertical scaling. Pada skenario ini hanya satu instance aplikasi yang dijalankan, dengan batas resource yang dikonfigurasi sebesar 2 CPU dan 1 GB RAM.

Perintah yang digunakan:

```powershell
docker compose -f docker-compose.4.yml down
docker compose -f docker-compose.vertical.yml up --build -d
```

Status container diperiksa menggunakan:

```powershell
docker compose -f docker-compose.vertical.yml ps
```

Hasil pemeriksaan menunjukkan dua container aktif, yaitu satu container aplikasi `app1` dan satu container `nginx`.

Load test kembali dilakukan dengan 300 request dan concurrency maksimum 30 thread.

Hasil pengujian:

| Metrik | Hasil |
|---|---:|
| Total request | 300 |
| Request berhasil | 300 |
| Request gagal | 0 |
| Total waktu | 1,80 detik |
| Latensi rata-rata | 140,78 ms |
| Latensi maksimum | 1.792,29 ms |

**Distribusi request per instance:**

| Instance | Jumlah request | Persentase |
|---|---:|---:|
| app1-vertical | 300 | 100% |
| **Total** | **300** | **100%** |

Seluruh request ditangani oleh satu instance aplikasi. Hasil ini sesuai dengan konsep vertical scaling, yaitu meningkatkan resource pada satu instance tanpa menambah jumlah instance aplikasi.

Jika dibandingkan dengan horizontal scaling empat instance, vertical scaling memiliki waktu pengujian lebih lama (1,80 detik dibandingkan 1,07 detik) dan latensi rata-rata lebih tinggi (140,78 ms dibandingkan 88,43 ms). Ketiga skenario sama-sama berhasil memproses 300 request tanpa kegagalan.

Pada simulasi ini, horizontal scaling empat instance memberikan hasil terbaik. Vertical scaling tetap dapat meningkatkan kapasitas satu server, tetapi seluruh request bergantung pada satu instance sehingga terdapat risiko single point of failure apabila instance tersebut mengalami gangguan.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 30 November 2026 | ChatGPT | Bagaimana melengkapi bagian TODO pada file `app.py` agar setiap instance mengembalikan ID masing-masing? | AI menyarankan mengambil `INSTANCE_ID` dari environment variable dan mengembalikannya melalui HTTP response. | Menggunakan saran AI untuk mengisi bagian TODO pada `app.py`, sedangkan struktur kode tetap mengikuti template dosen. |
| 30 November 2026 | ChatGPT | Bagaimana melengkapi konfigurasi Nginx agar dapat mendistribusikan request ke 3 instance aplikasi? | AI menjelaskan penggunaan blok `upstream` dan `proxy_pass` untuk menghubungkan Load Balancer dengan backend. | Mengisi konfigurasi `nginx.conf` menggunakan backend app1, app2, dan app3 sesuai instruksi tugas. |
| 01 Desember 2026 | ChatGPT | Bagaimana menambahkan instance app4 untuk melakukan simulasi horizontal scaling pada Docker Compose? | AI menyarankan menambahkan service app4, memperbarui `depends_on`, serta mendaftarkan app4 pada konfigurasi upstream Nginx. | Menambahkan konfigurasi app4 pada Docker Compose dan Nginx, kemudian memvalidasi serta menguji keempat instance menggunakan Docker Compose. |
| 01 Desember 2026 | ChatGPT | Bagaimana melengkapi `load_test.py` untuk mengirim 300 request dengan concurrency 30 dan menghitung distribusi request setiap instance? | AI menyarankan penggunaan `urllib.request`, `Counter`, `threading.Lock`, dan `threading.Semaphore` untuk mengatur request konkuren dan menghitung distribusi beban. | Mengimplementasikan saran tersebut pada bagian TODO, menyesuaikan ekstraksi ID instance dengan response aplikasi, serta menjalankan pengujian untuk membuktikan distribusi beban. |
