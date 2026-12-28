"""Ubah rekaman adegan menjadi WebP bergerak dan gambar diam: python3 jadikan_webp.py <folder rekaman> <folder hasil>  (butuh pillow)"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw


def ubah(tugas):
    asal, hasil = tugas
    fr = [Image.open(f) for f in sorted(asal.iterdir())]
    if fr[0].mode == "RGBA":  # pangkas ruang kosong yang sama di semua bingkai
        k = [f.getbbox() for f in fr]
        k = (min(b[0] for b in k), min(b[1] for b in k), max(b[2] for b in k), max(b[3] for b in k))
        fr = [f.crop(k) for f in fr]
    w, h = fr[0].size
    m = Image.new("L", (w * 3, h * 3))
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), 72, fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    if fr[0].mode == "RGB":  # gambar tembus pandang tidak perlu sudut membulat
        for f in fr:
            f.putalpha(m)
    fr[0].save(hasil / f"{asal.name}.webp", save_all=True, append_images=fr[1:], duration=1000 // 18, loop=0, quality=66, method=3)
    fr[len(fr) * 3 // 4 if asal.name != "hero" else 0].save(hasil / f"{asal.name}-diam.webp", quality=84)
    return f"{asal.name}: {(hasil / f'{asal.name}.webp').stat().st_size // 1024} KB"


if __name__ == "__main__":
    a, b = map(Path, sys.argv[1:3])
    with ProcessPoolExecutor(3) as p:
        print("\n".join(p.map(ubah, [(d, b) for d in sorted(a.iterdir()) if d.is_dir()])))
