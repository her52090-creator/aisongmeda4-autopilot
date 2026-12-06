from datetime import datetime, timezone
from pathlib import Path
import json

# Draf awal tanpa API berbayar. Ini template ide, bukan riset tren langsung
# dan bukan pembuatan video otomatis.
ideas = [
    {
        "format": "Shorts",
        "title": "Lagu pendek untuk menemani pagi",
        "concept": "Buat lagu original bernuansa ceria dengan pesan semangat memulai hari.",
        "status": "MENUNGGU PERSETUJUAN MANUAL"
    },
    {
        "format": "Shorts",
        "title": "Potongan reff lagu penuh perasaan",
        "concept": "Buat cuplikan lagu original dengan bagian reff yang mudah diingat.",
        "status": "MENUNGGU PERSETUJUAN MANUAL"
    },
    {
        "format": "Video panjang",
        "title": "Kumpulan lagu original untuk menemani aktivitas",
        "concept": "Susun beberapa lagu original menjadi satu video kompilasi setelah hak audio dan visual dipastikan.",
        "status": "MENUNGGU PERSETUJUAN MANUAL"
    }
]

now = datetime.now(timezone.utc).isoformat()
out = Path("output")
out.mkdir(exist_ok=True)
payload = {
    "channel": "https://youtube.com/@aisongmeda4",
    "generated_at_utc": now,
    "notice": "Draf template awal. Belum melalui riset tren atau generasi AI.",
    "upload_enabled": False,
    "approval_required": True,
    "ideas": ideas
}
(out / "daily-drafts.json").write_text(
    json.dumps(payload, ensure_ascii=False, indent=2),
    encoding="utf-8"
)
print("Draf berhasil dibuat. Tidak ada video yang diunggah.")
