# Simulasi "VM Linux kustom" - pakai base image OS penuh, BUKAN slim/alpine,
# supaya mendekati pengalaman provisioning VM (banyak tool tersedia).
FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

# TODO 1: install tool yang dibutuhkan script otomasi kalian.
# Install tools untuk kebutuhan otomasi backup
RUN apt-get update && apt-get install -y --no-install-recommends \
    cron \
    rsync \
    curl \
    ca-certificates \
    tzdata \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/provision

COPY provision.sh /opt/provision/provision.sh
RUN chmod +x /opt/provision/provision.sh

# TODO 2: tentukan entrypoint yang menjalankan provision.sh saat container start
# (simulasi user-data script yang jalan otomatis saat VM cloud pertama kali menyala).
ENTRYPOINT ["/opt/provision/provision.sh"]
