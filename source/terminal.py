"""Kartu terminal dengan huruf H 3D dari karakter yang berputar. Jalankan: python3 source/terminal.py (butuh numpy)."""
import base64
from pathlib import Path

import numpy as np

AKAR = Path(__file__).resolve().parent.parent
KOLOM, BARIS, JUMLAH, TANDA = 38, 21, 24, " .,-~:;=!*#$@"
KOTAK = [((-.68, 0, 0), (.27, 1, .3)), ((.68, 0, 0), (.27, 1, .3)), ((0, 0, 0), (.5, .24, .3))]
cahaya = np.array([.45, .55, -.7])
cahaya /= np.linalg.norm(cahaya)


def bingkai(i):
    """Tembakkan satu sinar per karakter ke huruf H yang diputar."""
    a, b = i / JUMLAH * 2 * np.pi, .3
    ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
    m = rx @ ry
    arah = m.T @ np.array([0, 0, 1.])
    hasil = []
    for y in range(BARIS):
        s = ""
        for x in range(KOLOM):
            asal = m.T @ np.array([(x - KOLOM / 2 + .5) / KOLOM * 2.9, -(y - BARIS / 2 + .5) / BARIS * 2.9, -5])
            dekat, normal = 1e9, None
            for c, h in KOTAK:
                with np.errstate(divide="ignore", invalid="ignore"):
                    t1, t2 = (np.array(c) - h - asal) / arah, (np.array(c) + h - asal) / arah
                lo, hi = np.fmin(t1, t2), np.fmax(t1, t2)
                k = int(np.argmax(lo))
                if lo[k] <= hi.min() and lo[k] < dekat:
                    dekat, normal = lo[k], np.eye(3)[k] * -np.sign(arah[k])
            s += "\u00a0" if normal is None else TANDA[1 + int(max(0, (m @ normal) @ cahaya) * 11.9)]
        hasil.append(s)
    return hasil


DATA = [("Peran", "Fullstack developer"), ("Lokasi", "Jakarta"), ("Kampus", "Institut Teknologi PLN"), ("Status", "Siap kerja penuh waktu"), None,
        ("Tampilan", "React, TypeScript"), ("Server", "FastAPI, Node.js"), ("Data", "PostgreSQL"), ("Otomasi", "Python, Playwright"), ("Model", "YOLO"), None,
        ("Proyek", "5 buah"), ("Tes bot", "107 lolos")]


def kartu(hp):
    f = "".join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode((AKAR / 'source/fonts' / p).read_bytes()).decode()})}}"
                for n, p in (("b", "BricolageGrotesque-ExtraBold.woff2"), ("s", "BricolageGrotesque-SemiBold.woff2")))
    w, h = (800, 1235) if hp else (1200, 580)
    ax, ay, lebar, tinggi, uk = (90, 112, 620, 26, 25) if hp else (40, 92, 460, 21.5, 20)
    dx, dy, jarak, ud, kol = (56, 672, 45, 33, 210) if hp else (560, 122, 34, 25, 160)
    dur = 4.8
    css = f + (f"text{{font-family:s,sans-serif}}.n{{font-family:b,sans-serif}}.a text{{font-family:ui-monospace,Menlo,Consolas,'DejaVu Sans Mono',monospace;font-weight:700}}"
               f".a{{visibility:hidden;animation:f {dur}s step-end infinite}}@keyframes f{{0%{{visibility:visible}}{100 / JUMLAH:.4f}%,100%{{visibility:hidden}}}}"
               f".k{{animation:k 1s step-end infinite}}@keyframes k{{50%{{opacity:0}}}}"
               f".d{{animation:d 9s cubic-bezier(.16,1,.3,1) both infinite}}@keyframes d{{0%{{opacity:0;transform:translateX(40px)}}7%,95%{{opacity:1;transform:none}}100%{{opacity:0}}}}"
               "@media(prefers-reduced-motion:reduce){*{animation:none!important}.a3{visibility:visible}}")
    s = f'<rect width="{w}" height="{h}" rx="24" fill="#1d1850"/><path d="M0 24A24 24 0 0 1 24 0H{w - 24}A24 24 0 0 1 {w} 24V56H0z" fill="#8f6bff"/>'
    s += "".join(f'<circle cx="{34 + i * 30}" cy="28" r="9" fill="{c}"/>' for i, c in enumerate(("#ff4d6d", "#ffd84d", "#4cc2ff")))
    s += f'<text class="n" x="{w / 2}" y="37" text-anchor="middle" font-size="24" fill="#1d1850">hisyam@jakarta</text>'
    s += '<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="%d" x2="0" y2="%d"><stop offset="0" stop-color="#ffd84d"/><stop offset=".5" stop-color="#ff7a59"/><stop offset="1" stop-color="#ff8fc7"/></linearGradient></defs>' % (ay, ay + tinggi * BARIS)
    for i in range(JUMLAH):
        s += f'<g class="a a{i}" fill="url(#g)" font-size="{uk}" style="animation-delay:{-dur + i * dur / JUMLAH - .001:.3f}s">'
        for y, b in enumerate(bingkai(i)):
            if b.strip("\u00a0"):
                s += f'<text x="{ax}" y="{ay + y * tinggi:.0f}" textLength="{lebar}" lengthAdjust="spacingAndGlyphs">{b}</text>'
        s += "</g>"
    for i, d in enumerate(DATA):
        if d:
            y = dy + i * jarak
            s += f'<g class="d" style="animation-delay:{i * .09:.2f}s"><text class="n" x="{dx}" y="{y}" font-size="{ud}" fill="#ffd84d">{d[0]}</text><text x="{dx + kol}" y="{y}" font-size="{ud}" fill="#fff">{d[1]}</text></g>'
    s += f'<rect class="k" x="{dx}" y="{dy + (len(DATA) - 1) * jarak + 16}" width="{ud * .6:.0f}" height="{ud}" fill="#ff8fc7"/>'
    alt = "Data diri Hisyam ala terminal. " + ". ".join(f"{a}: {b}" for a, b in filter(None, DATA)) + "."
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{alt}"><style>{css}</style>{s}</svg>\n'


for nama, hp in (("terminal", False), ("terminal-hp", True)):
    isi = kartu(hp)
    (AKAR / f"assets/{nama}.svg").write_text(isi, encoding="utf-8")
    print(nama, len(isi) // 1024, "KB")
