# AISongMeda4 Autopilot — paket awal cloud gratis

## Isi paket
- Dashboard web berbahasa Indonesia.
- Antrean ide/naskah video: Shorts dan video panjang.
- Tombol persetujuan dan penolakan.
- Endpoint pemeriksaan `/health`.
- Blueprint awal Render melalui `render.yaml`.

## Batasan yang wajib diketahui
Paket ini **belum merupakan mesin produksi video AI otomatis**. Dashboard hanya menyimpan ide/naskah ke antrean. Riset tren, pembuatan naskah AI, suara, video, dan upload YouTube belum terintegrasi. Tombol SETUJUI hanya mencatat persetujuan; tidak mengunggah video. Ini mencegah unggahan tak sengaja sebelum integrasi dan pengujian selesai.

Render paket gratis dapat tidur saat tidak digunakan dan penyimpanan lokal dapat hilang ketika instance diganti/redeploy. Jadi gratis 24 jam nonstop dan penyimpanan permanen tidak dapat dijamin. Jangan simpan token OAuth di SQLite atau repository.

## Cara deploy
1. Buat akun GitHub dan Render sendiri.
2. Unggah isi folder ini ke repository GitHub baru.
3. Di Render pilih **New + → Blueprint**, lalu hubungkan repository.
4. Deploy layanan gratis dan buka URL dashboard yang diberikan Render.
5. Uji dengan menambahkan satu ide video.

## Tahap berikutnya sebelum otomatis sungguhan
- Database persisten dan penyimpanan media.
- Worker terjadwal yang mematuhi kuota layanan gratis.
- Integrasi penyedia AI/voice/video yang memiliki kuota gratis.
- OAuth Google dengan callback HTTPS dan YouTube Data API.
- Upload hanya setelah persetujuan eksplisit; uji dahulu sebagai private.

## Keamanan
Jangan kirim password Google, OTP, `client_secret.json`, atau token OAuth lewat chat. Otorisasi YouTube dilakukan sendiri pada halaman resmi Google. Jangan commit file rahasia ke GitHub.
