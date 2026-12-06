# AISongMeda4 Autopilot — mode gratis awal

Proyek ini memakai GitHub Actions, tanpa Render dan tanpa memasukkan kartu pembayaran.

## Otomatisasi yang tersedia
- Workflow terjadwal setiap hari pukul 08.00 WIB dan bisa dijalankan manual lewat tab **Actions**.
- Membuat 3 draf ide: 2 Shorts dan 1 video panjang.
- Jika tersedia file lagu original di `assets/original_track.mp3`, workflow merender 2 video vertikal 30 detik dan 1 video horizontal memakai FFmpeg.
- Hasil disimpan sebagai artefak GitHub Actions selama 7 hari.
- **Tidak ada upload YouTube otomatis. Persetujuan manual tetap wajib.**

## Cara menyediakan audio
1. Buka repositori, pilih **Add file → Create new file**.
2. Isi nama file: `assets/original_track.mp3` tidak bisa dibuat dari editor teks; gunakan **Add file → Upload files** untuk mengunggah MP3.
3. Pastikan Anda memiliki hak atas rekaman dan komposisinya.
4. Buka **Actions** → **Draft ide dan video AISongMeda4** → **Run workflow**.
5. Setelah selesai, unduh artefak **hasil-aisongmeda4**.

## Batasan yang masih ada
- Belum melakukan riset tren real-time.
- Belum menghasilkan komposisi musik atau vokal AI baru. Workflow hanya mengemas lagu original yang Anda sediakan menjadi video visualizer sederhana.
- Belum terhubung ke YouTube Data API; tidak ada video yang diunggah.
- Tidak berjalan sebagai server 24 jam. GitHub Actions berjalan saat jadwal atau saat dipicu, dengan batas pemakaian sesuai kebijakan GitHub.
- Audio harus berupa file MP3 dan durasinya menentukan panjang video utama.

## Biaya
Tidak memerlukan Render atau kartu pembayaran. Penggunaan GitHub Actions tunduk pada kebijakan dan batas gratis GitHub yang dapat berubah.
