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
- Distribusi request per instance: ...

## Hasil Vertical Scaling (1 instance besar)
- Latensi/kegagalan dibanding horizontal: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
