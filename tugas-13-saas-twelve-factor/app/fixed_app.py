"""
Tugas 13 - Versi perbaikan berdasarkan prinsip Twelve-Factor App
Factor II: dependency dideklarasikan di requirements.txt.
Factor III: konfigurasi dibaca dari environment variable.
"""

import os
from pathlib import Path

import requests


def ambil_env(nama):
    """Mengambil environment variable yang wajib tersedia."""
    nilai = os.getenv(nama)
    if not nilai:
        raise RuntimeError(f"Environment variable {nama} belum diatur")
    return nilai


DATABASE_URL = ambil_env("DATABASE_URL")
PAYMENT_API_KEY = ambil_env("PAYMENT_API_KEY")
PAYMENT_API_URL = os.getenv(
    "PAYMENT_API_URL",
    "https://api.paymentgateway.example.com/v1/notify",
)

LOG_PATH = Path(os.getenv("LOG_PATH", "logs/app.log"))

def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi ke payment gateway eksternal."""
    response = requests.post(
        PAYMENT_API_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10,
    )
    response.raise_for_status()
    return response.status_code


def catat_log(pesan):
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(pesan + "\\n")


if __name__ == "__main__":
    print("Konfigurasi database berhasil dibaca dari environment variable.")
    catat_log("Aplikasi dimulai")
