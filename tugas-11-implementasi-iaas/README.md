# Tugas 11 (Pekan 11) — Implementasi IaaS

**Materi terkait:** Infrastructure as a Service (IaaS).

## Studi Kasus

Sebuah perusahaan butuh **server Linux kustom** untuk menjalankan script otomasi internal (mis. backup rutin, pembersihan log, health check) dengan **biaya minimal**.

## Kenapa Docker, Bukan AWS/Azure Free Tier?

Materi IaaS biasanya diajarkan dengan provisioning VM sungguhan di AWS EC2/Azure Free Tier. Di kelas ini, kita **sengaja mengganti dengan Docker container** sebagai simulasi VM, supaya:
- Tidak ada risiko tidak sengaja kena biaya (VM cloud tetap bisa menagih walau "free tier" jika lupa dimatikan, kena data transfer, dsb).
- Tidak perlu kartu kredit/verifikasi identitas untuk daftar akun cloud.
- Semua bisa dikerjakan offline di laptop, kapan saja, tanpa kuota internet besar.

**Konsekuensi yang harus kalian sadari dan analisis** (bagian penting dari penilaian tugas ini): container Docker **bukan virtualisasi penuh** seperti VM sungguhan — container berbagi kernel dengan host, sedangkan VM (baik on-premise via VirtualBox maupun di cloud) punya kernel sendiri yang terisolasi penuh lewat hypervisor. Ini akan kalian bahas di bagian analisis.

## Tugas Kelompok

1. Buat `Dockerfile` yang mensimulasikan "VM Linux kustom" — mulai dari base image OS penuh (bukan `-slim`/`-alpine`), lalu install tools yang dibutuhkan skrip otomasi kalian (mis. `cron`, `rsync`, `curl`).
2. Tulis `provision.sh` — script Bash otomasi **perusahaan** yang benar-benar berguna, pilih salah satu skenario (atau buat versi kalian sendiri, jelaskan di README):
   - **Backup otomatis**: mem-backup sebuah folder ke folder lain terjadwal (pakai `cron`).
   - **Log rotation & cleanup**: menghapus/mengompres log lebih dari N hari.
   - **Health check**: mengecek periodik apakah sebuah service (mis. port tertentu) masih hidup, dan mencatat ke file log jika mati.
3. `Dockerfile` harus meng-copy `provision.sh` ke dalam image dan menjalankannya sebagai bagian dari startup container (simulasi: begitu "VM" menyala, otomasi langsung aktif — seperti *user data script* di EC2).
4. Buktikan otomasi benar-benar berjalan di dalam container (mis. tunjukkan file backup baru muncul, atau log rotation terjadi, atau health check mendeteksi service mati) — screenshot/log di `bukti/`.

## Cara Menjalankan

```bash
docker build -t foodgo-custom-vm .
docker run --rm -it foodgo-custom-vm
```

## Analisis yang Wajib Ditulis di `README.md`

### 1. Jelaskan mengapa skenario ini termasuk **IaaS** (bukan PaaS/SaaS) — kaitkan dengan siapa yang bertanggung jawab mengelola apa (OS, runtime, aplikasi) di model IaaS.

Implementasi ini mensimulasikan karakteristik **Infrastructure as a Service (IaaS)** karena pengguna mengelola sistem operasi dan lingkungan server yang digunakan untuk menjalankan aplikasi atau script. Pengguna menentukan base image, memasang paket yang dibutuhkan, mengatur direktori, membuat konfigurasi cron, dan menjalankan script otomasi.

Pada model IaaS, penyedia layanan bertanggung jawab terhadap infrastruktur fisik, jaringan, storage dasar, dan lapisan virtualisasi. Pengguna bertanggung jawab mengelola sistem operasi, konfigurasi server, middleware/runtime, aplikasi, serta data yang dijalankan di atasnya.

Perbedaannya dengan model lain:
- **IaaS:** pengguna memiliki kendali lebih besar terhadap OS, konfigurasi server, dan aplikasi.
- **PaaS:** penyedia mengelola OS dan runtime; pengguna lebih berfokus pada aplikasi dan data.
- **SaaS:** pengguna langsung memakai aplikasi jadi dan tidak mengelola server maupun OS.

Docker pada tugas ini adalah media simulasi untuk provisioning server. Docker container sendiri bukan layanan IaaS cloud yang sesungguhnya.

### 2. Jelaskan **perbedaan Docker container vs VM sungguhan** (isolasi kernel, overhead, use case mana yang lebih cocok untuk container vs VM) — dan kapan simulasi Docker ini **tidak cukup** merepresentasikan IaaS asli (mis. jika perusahaan butuh kernel Linux custom atau OS berbeda dari host).

| Aspek | Docker container | VM sungguhan |
|---|---|---|
| Kernel | Berbagi kernel dengan host | Memiliki kernel guest sendiri |
| Isolasi | Isolasi proses dan resource pada level OS | Isolasi melalui hypervisor |
| Overhead | Relatif ringan dan cepat dijalankan | Lebih besar karena menjalankan OS guest |
| Startup | Umumnya cepat | Umumnya lebih lama |
| Fleksibilitas OS | Menggunakan kernel host | Dapat menjalankan kernel/OS guest berbeda yang didukung hypervisor |
| Penggunaan | Aplikasi, service, dan otomasi ringan | Kebutuhan OS khusus, kernel khusus, atau isolasi VM yang lebih kuat |

Container cocok untuk aplikasi yang membutuhkan deployment cepat, penggunaan resource efisien, dan lingkungan yang konsisten. VM lebih sesuai ketika perusahaan membutuhkan kernel Linux yang dikustomisasi, sistem operasi berbeda dari host, atau batas isolasi virtualisasi yang lebih kuat.

Simulasi Docker ini tidak sepenuhnya merepresentasikan IaaS asli. Contohnya, container tidak menyediakan kernel Linux tersendiri. Jika perusahaan membutuhkan kernel custom atau OS yang berbeda dari host, perusahaan memerlukan VM sungguhan melalui hypervisor atau layanan cloud seperti Amazon EC2.

### 3. Estimasi kasar: jika ini benar-benar di-deploy ke VM cloud (mis. AWS EC2 t2.micro Free Tier), instance seperti apa yang dibutuhkan dan berapa biayanya jika keluar dari batas free tier?

Sebagai ilustrasi, instance **EC2 t2.micro** memiliki 1 vCPU dan RAM 1 GiB. Spesifikasi ini dapat digunakan untuk simulasi backup sederhana dengan volume data kecil dan aktivitas rendah.

Halaman resmi AWS menampilkan harga On-Demand Linux t2.micro sebesar **US$0,0116 per jam untuk region US East (N. Virginia)**. Dengan asumsi 730 jam per bulan:

- Perkiraan biaya instance: 730 × US$0,0116 = **US$8,47 per bulan**.
- Perkiraan tersebut belum memasukkan biaya EBS/storage, transfer data, alamat IPv4 publik, pajak, dan biaya tambahan lain.
- Harga tersebut bukan harga khusus region Jakarta. Harga aktual bergantung pada region dan konfigurasi yang dipilih.

Jika penggunaan melewati batas gratis yang berlaku pada akun dan periode penawaran, biaya akan mengikuti tarif layanan yang digunakan. Karena ketentuan Free Tier dapat berubah, estimasi akhir harus diperiksa kembali melalui AWS Pricing Calculator.

## Struktur Submission

```
tugas-11-implementasi-iaas/
├── README.md      # Analisis IaaS + perbedaan Docker vs VM
├── JURNAL.md
├── Dockerfile
├── provision.sh
└── bukti/          # Bukti otomasi berjalan (log, screenshot)
```

## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).
