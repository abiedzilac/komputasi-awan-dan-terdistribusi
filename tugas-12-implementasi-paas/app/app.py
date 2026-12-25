"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "Kelompok Supreme"


@app.route("/")
def index():
    # TODO 1: kembalikan response yang menampilkan NAMA_KELOMPOK dan
    # waktu server saat ini (datetime.datetime.now()).
    waktu_server = datetime.datetime.now().astimezone().strftime("%d-%m-%Y %H:%M:%S %Z")
    return f"""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>FoodGo - Implementasi PaaS</title>
        <style>
            * {{ box-sizing: border-box; }}
            body {{
                margin: 0; min-height: 100vh; display: grid; place-items: center;
                padding: 24px; font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #eef2ff, #f8fafc); color: #172554;
            }}
            main {{
                width: min(100%, 650px); background: white; padding: 38px;
                border-radius: 18px; box-shadow: 0 12px 35px rgba(15, 23, 42, .10);
            }}
            .tag {{ color: #2563eb; font-size: 13px; font-weight: bold; letter-spacing: 1px; }}
            h1 {{ margin: 12px 0; font-size: clamp(28px, 5vw, 42px); }}
            p {{ color: #475569; line-height: 1.6; }}
            .info {{ margin-top: 26px; padding: 18px; border-radius: 12px; background: #eff6ff; }}
            .label {{ color: #64748b; font-size: 12px; text-transform: uppercase; }}
            .value {{ margin-top: 6px; font-weight: bold; overflow-wrap: anywhere; }}
            a {{ color: #2563eb; }}
            footer {{ margin-top: 25px; color: #94a3b8; font-size: 12px; }}
        </style>
    </head>
    <body>
        <main>
            <div class="tag">TUGAS 12 · PLATFORM AS A SERVICE</div>
            <h1>FoodGo</h1>
            <p>Aplikasi demonstrasi sederhana yang berjalan menggunakan Python Flask pada platform PaaS.</p>
            <section class="info">
                <div class="label">Nama Kelompok</div>
                <div class="value">{NAMA_KELOMPOK}</div>
            </section>
            <section class="info">
                <div class="label">Waktu Server</div>
                <div class="value">{waktu_server}</div>
            </section>
            <p>Status aplikasi: <strong style="color:#16a34a">Berjalan</strong></p>
            <p>Endpoint pemeriksaan: <a href="/health">/health</a></p>
            <footer>FoodGo · Implementasi PaaS dengan Flask</footer>
        </main>
    </body>
    </html>
    """


@app.route("/health")
def health():
    # TODO 2: kembalikan JSON status sehat, mis. {"status": "ok", "timestamp": ...}
    waktu_server = datetime.datetime.now(datetime.timezone.utc).isoformat()
    return jsonify({
        "status": "ok",
        "application": "FoodGo",
        "group": NAMA_KELOMPOK,
        "timestamp": waktu_server
    }), 200


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
