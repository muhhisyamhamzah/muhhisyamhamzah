"""Warna, huruf, dan bentuk dasar yang dipakai semua gambar di profil ini."""
import base64
from html import escape
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent

TUA = "#0E2E2C"      # latar utama
TUA2 = "#1B4642"     # bidang di atas latar tua
TOSKA = "#2ED3A4"
LIME = "#B3DE2F"
TERANG = "#EEF0EF"
REDUP = "#A7BAB6"    # teks kedua di atas latar tua


def _huruf(nama, tebal):
    data = (AKAR / "source/fonts" / f"chakra-petch-{nama}.woff2").read_bytes()
    b64 = base64.b64encode(data).decode()
    return (f"@font-face{{font-family:CP;font-weight:{tebal};"
            f"src:url(data:font/woff2;base64,{b64}) format('woff2')}}")


def svg(w, h, isi, judul, css=""):
    gaya = _huruf("Medium", 500) + _huruf("SemiBold", 600)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(judul, quote=True)}"><style>{gaya}'
            f'text{{font-family:CP,"Trebuchet MS",sans-serif;font-weight:500}}.b{{font-weight:600}}{css}</style>'
            f'{isi}</svg>\n')


def potong(x, y, w, h, c, warna, extra=""):
    """Kotak dengan sudut kiri atas dan kanan bawah terpotong."""
    d = f"M{x+c},{y}H{x+w}V{y+h-c}L{x+w-c},{y+h}H{x}V{y+c}Z"
    return f'<path d="{d}" fill="{warna}" {extra}/>'


def teks(x, y, isi, ukuran, warna, tebal=False, anchor="start", extra=""):
    kelas = ' class="b"' if tebal else ""
    return (f'<text x="{x}" y="{y}" font-size="{ukuran}" fill="{warna}" text-anchor="{anchor}"{kelas} {extra}>'
            f'{escape(isi)}</text>')


def garis(d, warna, tebal, extra=""):
    return f'<path d="{d}" fill="none" stroke="{warna}" stroke-width="{tebal}" {extra}/>'


def simpan(nama, isi):
    tujuan = AKAR / nama
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    tujuan.write_text(isi, encoding="utf-8")
    print(f"{nama}: {len(isi) / 1024:.0f} KB")
