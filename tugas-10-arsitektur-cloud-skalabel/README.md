# Tugas 10 (Pekan 10) — Arsitektur Cloud yang Skalabel

**Materi terkait:** Workload Distribution, Resource Pooling, Dynamic/Horizontal/Vertical Scalability, Load Balancing.

## Studi Kasus

Situs web tiket konser "TicketGo" **mogok total** karena tidak mampu menangani lonjakan **1 juta pengguna dalam 1 menit** saat penjualan tiket dibuka (fenomena *thundering herd*). Server tunggal mereka kehabisan koneksi dan CPU 100% dalam hitungan detik.

## Tugas Kelompok

Simulasikan (di laptop, memakai Docker Compose) sebuah arsitektur dengan **Load Balancer** di depan **beberapa instance aplikasi identik**, lalu buktikan dengan load test sederhana bahwa distribusi beban benar-benar terjadi.

### Yang Sudah Disediakan

- `app/app.py` — skeleton server HTTP super sederhana yang mengembalikan ID instance-nya sendiri (supaya kalian bisa melihat request mana ditangani instance mana).
- `nginx/nginx.conf` — skeleton konfigurasi Nginx sebagai Load Balancer, dengan 3 backend (`app1`, `app2`, `app3`).
- `docker-compose.yml` — skeleton yang menjalankan 3 instance `app` + 1 `nginx` sebagai LB.
- `load_test.py` — skeleton script pengirim request konkuren untuk menguji distribusi beban.

### Langkah Kerja

1. Lengkapi `# TODO` di `app/app.py` (kembalikan `INSTANCE_ID` dari environment variable di response).
2. Lengkapi `# TODO` di `nginx/nginx.conf` (buat `upstream` block berisi 3 backend, gunakan di `proxy_pass`).
3. Jalankan:
   ```bash
   docker compose up --build
   ```
4. Lengkapi `load_test.py` untuk mengirim **N request konkuren** (mis. 300 request, 30 thread) ke `http://localhost:8080/`, lalu hitung berapa kali masing-masing instance (`app1`/`app2`/`app3`) menangani request — buktikan beban **terdistribusi**, bukan selalu ke satu instance saja.
5. **Simulasikan scale-up manual**: tambah 1 instance lagi (`app4`) di `docker-compose.yml` + `nginx.conf`, restart, ulangi load test, bandingkan distribusi beban.
6. **Simulasikan Vertical Scaling** untuk perbandingan: jalankan **1 instance saja** tapi beri batas resource lebih besar (`docker run --cpus=2 --memory=1g ...` atau field `deploy.resources` di compose), lakukan load test yang sama, catat latensi/kegagalan dibanding skenario horizontal 3 instance.

## Analisis yang Wajib Ditulis di `README.md`

1. Bukti distribusi beban (angka request per instance) dari load test horizontal.
2. Perbandingan hasil **Horizontal Scaling (3-4 instance kecil)** vs **Vertical Scaling (1 instance besar)** — mana yang lebih tangguh untuk skenario *thundering herd* seperti TicketGo, dan kenapa.
3. Jelaskan **keterbatasan simulasi ini** dibanding *auto-scaling* cloud sungguhan (mis. AWS Auto Scaling Group): di sini kalian menambah instance **manual**, sedangkan cloud asli menambah/mengurangi instance **otomatis berdasarkan metrik** (CPU, jumlah request) tanpa campur tangan manusia. Jelaskan komponen apa yang dibutuhkan agar proses manual kalian bisa jadi otomatis (mis. metric collector + auto-scaler + health check).

## Struktur Submission

```
tugas-10-arsitektur-cloud-skalabel/
├── README.md
├── JURNAL.md
├── docker-compose.yml
├── app/
│   └── app.py
├── nginx/
│   └── nginx.conf
├── load_test.py
└── bukti/          # Output load test (horizontal vs vertical), screenshot docker compose ps
```


## Cara Menjalankan Pengujian

### 1. Horizontal Scaling — 3 Instance

```powershell
docker compose up --build -d
docker compose ps
python load_test.py
```

Pastikan `app1`, `app2`, `app3`, dan `nginx` aktif.

### 2. Horizontal Scaling — 4 Instance

```powershell
docker compose down
docker compose -f docker-compose.4.yml up --build -d
docker compose -f docker-compose.4.yml ps
python load_test.py
```

Pastikan `app1`, `app2`, `app3`, `app4`, dan `nginx` aktif.

### 3. Vertical Scaling — 1 Instance Besar

```powershell
docker compose -f docker-compose.4.yml down
docker compose -f docker-compose.vertical.yml up --build -d
docker compose -f docker-compose.vertical.yml ps
python load_test.py
```

Pastikan hanya satu instance aplikasi (`app1`) dan satu Nginx yang aktif. Konfigurasi menetapkan batas resource 2 CPU dan 1 GB RAM melalui `deploy.resources.limits`. Penerapan batas resource dapat bergantung pada versi/implementasi Docker Compose yang digunakan.

## 1. Bukti Distribusi Beban dari Load Test Horizontal

### Horizontal Scaling — 3 Instance

Pengujian menggunakan 300 request dengan concurrency maksimum 30 thread.

| Instance | Request | Persentase |
|---|---:|---:|
| app1 | 105 | 35,0% |
| app2 | 104 | 34,7% |
| app3 | 91 | 30,3% |
| **Total** | **300** | **100%** |

Seluruh 300 request berhasil diproses dan tidak terdapat request gagal. Hasil ini membuktikan bahwa Nginx mendistribusikan request ke ketiga backend aplikasi.

Metrik pengujian:
- Total waktu: 1,67 detik.
- Latensi rata-rata: 162,09 ms.
- Latensi maksimum: 1.025,58 ms.
- Request gagal: 0.

### Horizontal Scaling — 4 Instance

Setelah menambahkan app4, pengujian yang sama dilakukan kembali.

| Instance | Request | Persentase |
|---|---:|---:|
| app1 | 86 | 28,7% |
| app2 | 72 | 24,0% |
| app3 | 71 | 23,7% |
| app4 | 71 | 23,7% |
| **Total** | **300** | **100%** |

Seluruh 300 request berhasil diproses dan tidak terdapat request gagal. Keempat instance menerima request dari Nginx.

Metrik pengujian:
- Total waktu: 1,07 detik.
- Latensi rata-rata: 88,43 ms.
- Latensi maksimum: 489,22 ms.
- Request gagal: 0.

## 2. Perbandingan Horizontal Scaling dan Vertical Scaling

### Vertical Scaling — 1 Instance Besar

Pada skenario vertical scaling, seluruh request diarahkan ke satu instance aplikasi.

| Instance | Request | Persentase |
|---|---:|---:|
| app1-vertical | 300 | 100% |
| **Total** | **300** | **100%** |

Metrik pengujian:
- Total waktu: 1,80 detik.
- Latensi rata-rata: 140,78 ms.
- Latensi maksimum: 1.792,29 ms.
- Request gagal: 0.

### Ringkasan Perbandingan

| Metrik | Horizontal 3 | Horizontal 4 | Vertical 1 |
|---|---:|---:|---:|
| Jumlah instance aplikasi | 3 | 4 | 1 |
| Request berhasil | 300 | 300 | 300 |
| Request gagal | 0 | 0 | 0 |
| Total waktu | 1,67 s | **1,07 s** | 1,80 s |
| Latensi rata-rata | 162,09 ms | **88,43 ms** | 140,78 ms |
| Latensi maksimum | 1.025,58 ms | **489,22 ms** | 1.792,29 ms |

Berdasarkan hasil pengujian, Horizontal Scaling dengan empat instance memberikan performa terbaik di antara ketiga skenario, dengan waktu pengujian 1,07 detik dan latensi rata-rata 88,43 ms. Penambahan instance memungkinkan request dibagikan ke lebih banyak backend.

Vertical Scaling dengan satu instance besar juga berhasil memproses semua request, tetapi seluruh beban tetap bergantung pada satu instance. Jika instance tersebut gagal, tidak ada instance aplikasi lain dalam skenario ini yang dapat melanjutkan layanan. Horizontal Scaling dengan beberapa backend memberikan peluang ketersediaan yang lebih baik, selama Load Balancer memiliki health check dan dapat mengeluarkan backend yang tidak sehat.

Untuk skenario *thundering herd* TicketGo, Horizontal Scaling lebih sesuai sebagai pendekatan untuk menambah kapasitas aplikasi dengan menambahkan beberapa instance dan membagi request melalui Load Balancer. Namun, Load Balancer, database, cache, dan komponen lain tetap harus dirancang agar tidak menjadi bottleneck.

Hasil ini hanya menggambarkan pengujian lokal dengan 300 request. Pengujian tersebut tidak membuktikan bahwa sistem telah mampu menangani satu juta pengguna dalam satu menit. Performa juga dipengaruhi sumber daya laptop, Docker, jaringan lokal, dan variasi waktu eksekusi.

## 3. Keterbatasan Simulasi Dibandingkan Auto-scaling Cloud

Pada simulasi ini, penambahan instance dilakukan secara manual dengan memilih konfigurasi Docker Compose dan menjalankan perintah dari terminal. Sistem belum dapat mendeteksi lonjakan trafik dan menambah atau mengurangi instance secara otomatis.

Pada cloud sungguhan, misalnya AWS Auto Scaling Group, jumlah instance dapat disesuaikan otomatis berdasarkan metrik dan kebijakan yang ditentukan. Agar proses manual pada simulasi dapat dikembangkan menjadi otomatis, dibutuhkan komponen berikut:

1. **Metric collector/monitoring:** mengumpulkan metrik CPU, memori, jumlah request, jumlah koneksi, dan latency.
2. **Auto-scaler/policy:** mengevaluasi metrik dan menentukan kapan instance perlu ditambah atau dikurangi berdasarkan ambang batas.
3. **Orchestrator/provisioner:** membuat dan menghentikan instance sesuai keputusan auto-scaler.
4. **Health check:** memastikan instance sehat dan siap menerima request.
5. **Service discovery dan Load Balancer:** mendaftarkan instance baru ke pool backend dan berhenti mengirim trafik ke instance yang tidak sehat atau akan dihentikan.
6. **Cooldown serta batas minimum/maksimum:** mencegah scaling terlalu sering dan mengendalikan jumlah instance serta biaya.

Simulasi lokal juga belum mencakup seluruh kebutuhan sistem tiket produksi, seperti database, cache, antrean transaksi, proteksi pembelian tiket ganda, distribusi geografis, dan kapasitas jaringan.

## Kesimpulan

Praktikum berhasil membangun simulasi arsitektur cloud skalabel menggunakan Docker Compose dan Nginx sebagai Load Balancer. Hasil load test membuktikan request dapat didistribusikan ke tiga maupun empat instance aplikasi. Ketiga skenario berhasil memproses 300 request tanpa kegagalan.

Horizontal Scaling dengan empat instance memberikan hasil terbaik pada pengujian ini, sedangkan Vertical Scaling memproses seluruh request melalui satu instance. Praktikum juga menunjukkan bahwa penambahan instance masih dilakukan manual dan belum menggunakan mekanisme auto-scaling berbasis metrik.

## Bukti yang Dikumpulkan

Simpan bukti berikut di folder `bukti/`:
- Output load test dan screenshot skenario horizontal 3 instance.
- Output load test dan screenshot skenario horizontal 4 instance.
- Output load test dan screenshot skenario vertical scaling.
- Screenshot `docker compose ps` untuk setiap skenario.

## Rubrik Penilaian (Tugas 10)

| Komponen | Bobot | Kriteria |
|---|---|---|
| LB & multi-instance berjalan | 30% | Nginx berhasil mendistribusikan request ke ≥3 instance berbeda |
| Load test & bukti distribusi | 25% | Angka konkret request per instance, bukan klaim tanpa data |
| Analisis Horizontal vs Vertical | 25% | Perbandingan berbasis hasil eksperimen sendiri, bukan teori generik |
| Analisis keterbatasan vs auto-scaling nyata | 10% | Paham perbedaan simulasi manual vs mekanisme otomatis di cloud asli |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum load balancing ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py`, `nginx/nginx.conf`, atau `load_test.py`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib mencatat apa yang terjadi jika satu instance `app` dimatikan saat load test berjalan (jalankan skenario ini dan catat hasilnya, jangan cuma diklaim tanpa data).
