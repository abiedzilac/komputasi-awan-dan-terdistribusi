# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [Falih, Zapri, Abied]

## Factor I — Codebase

**Temuan:** Pada `bad_app.py` tidak terlihat bukti langsung adanya pelanggaran codebase karena file kode saja tidak menunjukkan bagaimana version control dan proses deploy dikelola. Namun, agar sesuai Factor I, aplikasi harus dikelola dalam satu repository/version control dan setiap deploy menggunakan codebase yang sama. Perbedaan lingkungan/deploy seharusnya ditangani melalui konfigurasi, bukan membuat salinan kode yang berbeda.

**Perbaikan:** Simpan kode aplikasi dalam satu repository Git. Gunakan codebase yang sama untuk setiap deploy, sedangkan perbedaan konfigurasi tiap lingkungan diberikan melalui environment variable. File `bad_app.py` dipertahankan sebagai bukti sebelum audit dan perbaikan dibuat pada `fixed_app.py`.

## Factor II — Dependencies

**Temuan:** `bad_app.py` mengimpor package `requests`, tetapi dependency tersebut tidak dideklarasikan dalam file dependency. Akibatnya, aplikasi dapat berjalan di laptop developer yang sudah memiliki package tersebut, tetapi gagal di lingkungan lain yang belum memasangnya.

**Perbaikan:** Tambahkan `app/requirements.txt` dan kunci versi dependency yang digunakan:

```text
requests==2.32.4
```

Dependency dapat dipasang dengan perintah:

```bash
pip install -r app/requirements.txt
```

## Factor III — Config

**Temuan 1:** URL/kredensial database (`DATABASE_URL`) dan API key pembayaran (`PAYMENT_API_KEY`) ditulis langsung di dalam kode. URL endpoint payment gateway juga ditulis langsung pada pemanggilan `requests.post()`.

**Perbaikan 1:** Pindahkan nilai konfigurasi tersebut ke environment variable. Pada `fixed_app.py`, aplikasi membaca `DATABASE_URL` dan `PAYMENT_API_KEY` menggunakan `os.getenv()` melalui fungsi `ambil_env()`. Endpoint pembayaran dibaca dari `PAYMENT_API_URL`. Dengan demikian, nilai konfigurasi tidak perlu ditanam di source code dan dapat dibedakan antarlingkungan.

Contoh pengaturan environment variable (gunakan nilai milik lingkungan masing-masing, bukan kredensial asli):
```bash
# Linux/macOS
export DATABASE_URL="postgresql://user:password@localhost:5432/orders"
export PAYMENT_API_KEY="isi_api_key_di_environment"
export PAYMENT_API_URL="https://api.paymentgateway.example.com/v1/notify"
export LOG_PATH="logs/app.log"
```


**Temuan 2:** Lokasi file log menggunakan path absolut `/Users/developer-a/foodgo/logs/app.log`. Path tersebut hanya sesuai dengan struktur direktori komputer developer tertentu dan belum tentu tersedia di server lain.
**Perbaikan 2:** Pindahkan lokasi log ke environment variable `LOG_PATH` dengan nilai default berupa path relatif `logs/app.log`. `fixed_app.py` juga membuat direktori induk log secara otomatis jika belum tersedia.

## Ringkasan Perubahan di `fixed_app.py`

1. Menambahkan pembacaan konfigurasi melalui environment variable `DATABASE_URL`, `PAYMENT_API_KEY`, `PAYMENT_API_URL`, dan `LOG_PATH`.
2. Menghapus kredensial dan URL database yang ditulis langsung di source code.
3. Mengubah endpoint payment gateway menjadi konfigurasi yang dapat diatur melalui environment variable.
4. Mengganti path log absolut milik developer dengan path relatif yang dapat dikonfigurasi.
5. Menambahkan pembuatan direktori log otomatis.
6. Menambahkan timeout dan pemeriksaan status pada request ke payment gateway.
7. Mendeklarasikan dependency `requests` dengan versi terkunci pada `requirements.txt`.
8. Mempertahankan `bad_app.py` tanpa perubahan sebagai bukti kondisi sebelum audit.
