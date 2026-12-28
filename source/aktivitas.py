"""Menggambar kartu aktivitas dari API GitHub (data publik saja).

Butuh GITHUB_TOKEN. Jalankan: python3 source/aktivitas.py <folder hasil>
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from gaya import LIME, REDUP, TERANG, TOSKA, TUA, TUA2, potong, svg, teks

AKUN = os.environ.get("AKUN", "muhhisyamhamzah")
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
QUERY = """query($login:String!){user(login:$login){
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""


def ambil():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": AKUN}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "kartu-aktivitas"})
    with urllib.request.urlopen(req, timeout=30) as r:
        jawaban = json.load(r)
    if jawaban.get("errors") or not jawaban["data"]["user"]:
        sys.exit(f"API GitHub menolak: {jawaban.get('errors')}")
    return jawaban["data"]["user"]


def tanggal(d):
    return f"{d.day} {BULAN[d.month - 1]} {d.year}"


def batang(minggu, x, y, lebar, tinggi, ukuran):
    """Satu batang per minggu; minggu kosong tetap terlihat sebagai garis pendek."""
    jumlah = [sum(h["contributionCount"] for h in m["contributionDays"]) for m in minggu]
    puncak = max(max(jumlah), 1)
    langkah = lebar / len(minggu)
    s, bulan_lalu, label_terakhir = "", None, -999
    for i, (m, n) in enumerate(zip(minggu, jumlah)):
        px, w = x + i * langkah, langkah - 4
        t = max(6, n / puncak * tinggi)
        c = min(6, t / 2)
        s += potong(round(px, 1), round(y + tinggi - t, 1), round(w, 1), round(t, 1), c,
                    TUA2 if n == 0 else LIME if n == puncak else TOSKA)
        b = int(m["contributionDays"][0]["date"][5:7])
        if b != bulan_lalu and px - label_terakhir > ukuran * 2.6 and px < x + lebar - ukuran * 1.6:
            s += teks(round(px, 1), y + tinggi + ukuran * 1.5, BULAN[b - 1], ukuran, REDUP)
            label_terakhir = px
        bulan_lalu = b
    return s


def gambar(user, folder):
    kal = user["contributionsCollection"]["contributionCalendar"]
    minggu, total = kal["weeks"], kal["totalContributions"]
    wib = timezone(timedelta(hours=7))
    kini = "Diperbarui " + tanggal(datetime.now(wib))
    judul = f"{total} kontribusi dalam 12 bulan terakhir"

    isi = potong(0, 0, 1200, 330, 40, TUA)
    isi += teks(52, 86, judul, 34, TERANG, True) + teks(1148, 86, kini, 23, REDUP, anchor="end")
    isi += batang(minggu, 52, 120, 1096, 130, 22)
    (folder / "aktivitas.svg").write_text(svg(1200, 330, isi, judul), encoding="utf-8")

    isi = potong(0, 0, 600, 390, 36, TUA)
    isi += teks(40, 80, f"{total} kontribusi", 40, TERANG, True) + teks(40, 120, "dalam 12 bulan terakhir", 27, REDUP)
    isi += batang(minggu, 40, 150, 520, 130, 25)
    isi += teks(40, 356, kini, 25, REDUP)
    (folder / "aktivitas-hp.svg").write_text(svg(600, 390, isi, judul), encoding="utf-8")
    print(judul)


if __name__ == "__main__":
    tujuan = Path(sys.argv[1] if len(sys.argv) > 1 else "hasil")
    tujuan.mkdir(parents=True, exist_ok=True)
    gambar(ambil(), tujuan)
