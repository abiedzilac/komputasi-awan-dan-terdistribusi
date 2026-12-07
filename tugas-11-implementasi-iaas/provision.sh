#!/bin/bash
# Tugas 11 - Script Otomasi Perusahaan
#
# Pilih SATU skenario di bawah (atau buat versi kalian sendiri, jelaskan di README.md):
#   1. Backup otomatis terjadwal
#   2. Log rotation & cleanup
#   3. Health check periodik
#
# Skeleton ini memberi kerangka umum. Isi TODO sesuai skenario pilihan kelompok.

set -euo pipefail

SOURCE_DIR="/data/penting"
BACKUP_ROOT="/data/backup"
LOG_FILE="/opt/provision/provision.log"
CRON_FILE="/etc/cron.d/backup-otomatis"

mkdir -p "$(dirname "$LOG_FILE")" "$SOURCE_DIR" "$BACKUP_ROOT" 

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

run_backup() {
    local timestamp
    local destination

    timestamp="$(date '+%Y%m%d-%H%M%S')"
    destination="${BACKUP_ROOT}/backup-${timestamp}"

    mkdir -p "$destination"
    rsync -a "${SOURCE_DIR}/" "${destination}/"

    log "Backup berhasil: ${SOURCE_DIR} -> ${destination}"
}

#Jika di cron, jalankan data backup
if [[ "${1:-}" == "--backup" ]]; then
    run_backup
    exit 0
fi

log "Provisioning dimulai - simulasi VM baru menyala"

# TODO 1: implementasikan skenario otomasi yang kalian pilih di sini.
# Skenario yang dipilih

# Data contoh jika folder sumber masih kosong.
if [[ -z "$(find "$SOURCE_DIR" -mindepth 1 -maxdepth 1 -print -quit)" ]]; then
    printf 'Ini adalah data contoh untuk pengujian backup.\n' > "${SOURCE_DIR}/contoh-data.txt"
    log "Data contoh dibuat di ${SOURCE_DIR}"
fi

# Contoh skenario Backup:
#   SOURCE_DIR="/data/penting"
#   BACKUP_DIR="/data/backup"
#   mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"
#   cp -r "$SOURCE_DIR"/* "$BACKUP_DIR/backup-$(date +%Y%m%d-%H%M%S)/" 2>/dev/null || true
#   log "Backup selesai ke $BACKUP_DIR"
#
# Contoh skenario Log Rotation:
#   LOG_DIR="/var/log/aplikasi"
#   find "$LOG_DIR" -type f -mtime +7 -exec rm {} \;
#   log "Log lebih dari 7 hari dibersihkan"
#
# Contoh skenario Health Check:
#   while true; do
#     if ! curl -sf http://localhost:8000/health > /dev/null; then
#       log "PERINGATAN: service tidak merespons!"
#     else
#       log "Service sehat"
#     fi
#     sleep 30
#   done

# Membuat konfigurasi cron untuk backup setiap satu menit.
cat > "$CRON_FILE" <<'EOF'
* * * * * root /bin/bash /opt/provision/provision.sh --backup >> /opt/provision/cron.log 2>&1
EOF

chmod 0644 "$CRON_FILE"

# Menjalankan backup pertama saat provisioning.
run_backup

log "Cron aktif: backup otomatis dijalankan setiap satu menit"

log "Provisioning selesai"

# Jaga container tetap hidup agar bisa diamati (hapus baris ini jika skenario
# kalian memang dimaksudkan untuk exit setelah selesai, mis. one-shot backup).
cron
touch /opt/provision/cron.log
tail -F "$LOG_FILE" /opt/provision/cron.log
