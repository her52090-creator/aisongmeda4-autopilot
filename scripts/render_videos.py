"""Buat video visualizer dari audio original yang disediakan pemilik channel."""
from pathlib import Path
import subprocess
import textwrap
from PIL import Image, ImageDraw, ImageFont

AUDIO = Path("assets/original_track.mp3")
OUT = Path("output")
OUT.mkdir(exist_ok=True)

def font(size):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def make_cover(path, title, size):
    w, h = size
    im = Image.new("RGB", size)
    px = im.load()
    for y in range(h):
        for x in range(w):
            t = (x / max(w, 1) + y / max(h, 1)) / 2
            px[x, y] = (int(20 + 40*t), int(28 + 35*t), int(65 + 90*t))
    d = ImageDraw.Draw(im)
    f = font(max(28, w // 13))
    lines = textwrap.wrap(title, width=18 if w < h else 28)[:4]
    line_h = f.size + 18
    y = h // 2 - (len(lines) * line_h) // 2
    for line in lines:
        box = d.textbbox((0, 0), line, font=f, stroke_width=2)
        x = (w - (box[2] - box[0])) // 2
        d.text((x, y), line, font=f, fill="white", stroke_width=2, stroke_fill="#10152b")
        y += line_h
    sub = font(max(16, w // 32))
    d.text((w//2, int(h*.88)), "AISongMeda4 • DRAF VIDEO", anchor="mm", font=sub, fill="#e7eaff")
    im.save(path)

def run(cmd):
    subprocess.run(cmd, check=True)

if not AUDIO.exists():
    (OUT / "CARA_MEMBUAT_VIDEO.txt").write_text(
        "Belum ada video yang dirender.\n"
        "Letakkan lagu ORIGINAL milik Anda di assets/original_track.mp3 lalu jalankan workflow lagi.\n"
        "Pastikan Anda memiliki hak atas audio tersebut. Tidak ada upload otomatis.\n",
        encoding="utf-8"
    )
    print("Audio belum tersedia; instruksi disimpan.")
    raise SystemExit(0)

def duration():
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(AUDIO)],
        capture_output=True, text=True, check=True
    )
    return max(1, float(p.stdout.strip()))

total = duration()
title = "Lagu Original AISongMeda4"
# Dua Shorts: cuplikan 30 detik dari awal dan bagian tengah bila cukup panjang.
for idx, start in enumerate([0, max(0, total/2 - 15)], start=1):
    cover = OUT / f"short-{idx}-cover.png"
    video = OUT / f"short-{idx}.mp4"
    make_cover(cover, title, (720, 1280))
    length = min(30, max(1, total-start))
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(cover),
         "-ss", str(start), "-i", str(AUDIO), "-t", str(length),
         "-vf", "scale=720:1280,format=yuv420p", "-r", "30",
         "-c:v", "libx264", "-preset", "ultrafast", "-tune", "stillimage",
         "-c:a", "aac", "-b:a", "160k", "-shortest", str(video)])

# Video panjang memakai keseluruhan track, format 16:9.
cover = OUT / "long-cover.png"
make_cover(cover, title, (1280, 720))
run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(cover),
     "-i", str(AUDIO), "-vf", "scale=1280:720,format=yuv420p", "-r", "30",
     "-c:v", "libx264", "-preset", "ultrafast", "-tune", "stillimage",
     "-c:a", "aac", "-b:a", "192k", "-shortest", str(OUT / "video-panjang.mp4")])
print("Tiga draf video selesai dibuat. Belum diunggah ke YouTube.")
