# AISongMeda4 Autopilot — mode gratis awal

Repositori ini memakai GitHub Actions untuk menjalankan tugas terjadwal tanpa Render dan tanpa memasukkan kartu pembayaran.

## Yang sudah disiapkan
- Workflow harian pukul 01:00 UTC (08:00 WIB).
- Bisa dijalankan manual melalui tab **Actions**.
- Menghasilkan file `daily-drafts.json` sebagai artefak yang bisa diunduh.
- Tidak ada proses upload YouTube. Persetujuan manual tetap wajib.

## Batasan tahap awal
Workflow ini hanya menghasilkan 3 draf template. Ini belum melakukan riset tren langsung, belum memakai model AI untuk menulis naskah, belum membuat audio/video, dan belum terhubung ke YouTube. Tidak menjanjikan server aktif 24 jam.

## Cara menjalankan
1. Buka tab **Actions** di repositori.
2. Pilih **Draft ide harian AISongMeda4**.
3. Tekan **Run workflow**.
4. Setelah selesai, unduh artefak **draf-aisongmeda4**.

Workflow berjalan terjadwal setiap hari. GitHub Actions untuk repositori publik memiliki kebijakan dan batas penggunaan GitHub yang dapat berubah.
