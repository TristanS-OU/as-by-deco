#!/usr/bin/env python3
"""Crée images/opt/*.webp et sizes.json à partir de images/src/*.jpg.  Usage : python3 optimize_images.py
Pour remplacer une photo : déposer le nouveau fichier sous le même nom dans images/src/, puis relancer."""
import json, pathlib, re, subprocess
H = pathlib.Path(__file__).parent
SRC, OUT = H / "images/src", H / "images/opt"
OUT.mkdir(exist_ok=True)
sizes = {}
run = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
for f in sorted(SRC.glob("*.jpg")):
    info = subprocess.run(["ffmpeg", "-i", str(f)], capture_output=True, text=True).stderr
    w, h = map(int, re.search(r"Video:.*? (\d{3,5})x(\d{3,5})", info).groups())
    widths = sorted({x for x in (360, 640, 960, 1440) if x < w} | {min(w, 1920)})
    sizes[f.stem] = {"w": w, "h": h, "widths": widths}
    for tw in widths:
        run("-i", str(f), "-vf", f"scale={tw}:-2", "-c:v", "libwebp", "-quality", "78", "-compression_level", "6", str(OUT / f"{f.stem}-{tw}.webp"))
run("-i", str(SRC / "accueil-triptyque-original.webp"), "-vf", "crop=1502:789:245:0,scale=1200:630:flags=lanczos", "-q:v", "3", str(H / "assets/partage.jpg"))
for n, s in (("favicon-32.png", 32), ("apple-touch-icon.png", 180), ("logo.png", 150)):
    run("-i", str(H / "images/logo-instagram.jpg"), "-vf", f"scale={s}:{s}:flags=lanczos", str(H / "assets" / n))
(OUT / "sizes.json").write_text(json.dumps(sizes, indent=1))
print(len(sizes), "photos")
