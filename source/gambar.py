"""Membuat hero, tombol, dan kartu proyek. Jalankan: python3 source/gambar.py"""
from gaya import (LIME, REDUP, TERANG, TOSKA, TUA, TUA2, garis, potong, simpan, svg, teks)

# Tiap huruf satu garis tanpa putus, supaya satu sinyal bisa menelusurinya. Tinggi 200, lebar w.
def huruf(lebar, sela):
    """lebar dan sela (jarak ke huruf berikutnya) untuk H, I, S, Y, A, M."""
    h, _, s, y, a, m = lebar
    bentuk = [
        ("Kebutuhan", f"M0,200V-18V100H{h}V-18V200"),
        ("Desain", "M0,0V200"),
        ("Frontend", f"M{s},0H30L0,30V70L30,100H{s-30}L{s},130V170L{s-30},200H0"),
        ("Backend", f"M0,0V60L40,100H{y-40}L{y},60V-18V60L{y-40},100H{y/2}V200"),
        ("Database", f"M0,200V40L40,0H{a-40}L{a},40V130H0H{a}V200"),
        ("Server", f"M0,200V0H14L{m/2},84L{m-14},0H{m}V200"),
    ]
    return [(label, w, d, g) for (label, d), w, g in zip(bentuk, lebar, sela)]


TEBAL = 36
JEDA = 1.1  # detik antarhuruf


def css_hero():
    return """
.s{stroke-dasharray:22 200;stroke-dashoffset:22;animation:jalan 9s linear 3 both}
.t{animation:nyala 9s linear 3 both}
@keyframes jalan{0%{stroke-dashoffset:22}14%,100%{stroke-dashoffset:-100}}
@keyframes nyala{0%{fill:#A7BAB6}2%,16%{fill:#B3DE2F}22%,100%{fill:#A7BAB6}}
@media (prefers-reduced-motion:reduce){.s{animation:none;opacity:0}.t{animation:none}}
"""


def kata(daftar, x, y, mulai, ukuran_label):
    keluar = ""
    for i, (label, lebar, d, sela) in enumerate(daftar):
        tunda = f'style="animation-delay:{(mulai + i) * JEDA:.1f}s"'
        cx = x + TEBAL / 2
        # Ujung huruf dibuat rata dengan garis atas dan bawah (tebal garis dihitung).
        keluar += (f'<g transform="translate({cx},{y})">'
                   + garis(d, TERANG, TEBAL, 'stroke-linejoin="miter" stroke-linecap="square"')
                   + garis(d, LIME, 10, f'class="s" pathLength="100" {tunda}')
                   + "</g>")
        keluar += teks(x, y + 200 + TEBAL / 2 + ukuran_label * 1.7, label, ukuran_label, REDUP,
                       extra=tunda).replace("<text ", '<text class="t" ', 1)
        x += lebar + TEBAL + sela
    return keluar


ALT_HERO = ("Hisyam. Muh Hisyam Hamzah, fullstack developer di Jakarta. Enam huruf namanya menjadi enam tahap kerja: "
            "kebutuhan, desain, frontend, backend, database, server.")


def hero():
    w, h = 1200, 590
    isi = potong(0, 0, w, h, 44, TUA)
    isi += kata(huruf((122, 0, 122, 132, 132, 164), (34, 60, 34, 34, 34, 0)), 56, 84, 0, 23)
    # Panel bawah
    isi += potong(56, 402, 1088, 132, 28, LIME)
    isi += teks(96, 460, "Muh Hisyam Hamzah", 40, TUA, True)
    isi += teks(96, 502, "Fullstack developer, Jakarta", 27, TUA)
    isi += teks(1104, 460, "Dari mengumpulkan kebutuhan", 27, TUA, anchor="end")
    isi += teks(1104, 502, "sampai aplikasinya jalan di server.", 27, TUA, anchor="end")
    simpan("assets/hero.svg", svg(w, h, isi, ALT_HERO, css_hero()))

    w, h = 600, 920
    isi = potong(0, 0, w, h, 36, TUA)
    hp = huruf((124, 0, 124, 110, 110, 136), (82, 82, 0, 28, 28, 0))
    isi += kata(hp[:3], 40, 72, 0, 27)
    isi += kata(hp[3:], 40, 384, 3, 27)
    isi += potong(40, 684, 520, 196, 28, LIME)
    isi += teks(72, 742, "Muh Hisyam Hamzah", 38, TUA, True)
    isi += teks(72, 782, "Fullstack developer, Jakarta", 28, TUA)
    isi += teks(72, 844, "Dari kebutuhan sampai server.", 28, TUA)
    simpan("assets/hero-hp.svg", svg(w, h, isi, ALT_HERO, css_hero()))


def tombol():
    for nama, label, lebar, utama in [("portofolio", "Lihat portofolio", 250, True), ("cv", "Unduh CV", 164, False),
                                      ("linkedin", "LinkedIn", 152, False), ("email", "Kirim email", 180, False)]:
        latar, warna = (LIME, TUA) if utama else (TUA, TERANG)
        isi = potong(0, 0, lebar, 60, 14, latar) + teks(lebar / 2, 39, label, 25, warna, True, "middle")
        simpan(f"assets/tombol-{nama}.svg", svg(lebar, 60, isi, label))


# ---------- diagram proyek, masing-masing digambar di bidang 740 x 250 ----------

def d_kontrak(lebar=740):
    """Masa kontrak dengan pengingat 3, 2, dan 1 bulan sebelum berakhir."""
    akhir = lebar - 60
    satu = 110
    s = potong(0, 92, akhir, 56, 16, TUA2)
    s += potong(0, 92, akhir - 3 * satu, 56, 16, TOSKA)
    s += teks(24, 129, "Kontrak berjalan", 26, TUA, True)
    for n in (3, 2, 1):
        x = akhir - n * satu
        s += garis(f"M{x},56V148", LIME, 6)
        s += teks(x, 40, f"{n} bulan", 25, LIME, True, "middle")
    s += garis(f"M{akhir},56V184", TERANG, 6)
    s += teks(akhir + 3, 218, "Berakhir", 26, TERANG, True, "end")
    s += teks(akhir - 3 * satu, 190, "Pengingat muncul", 26, REDUP)
    return s


def d_sismon():
    """Lima jenis petugas masuk ke satu logbook."""
    s = ""
    for i, nama in enumerate(["Security", "Office boy", "Cleaning service", "Messenger", "Driver"]):
        y = i * 50
        s += potong(0, y, 250, 42, 10, TUA) + teks(20, y + 29, nama, 25, TERANG)
        s += garis(f"M250,{y+21}H340", TUA, 4)
    s += garis("M340,19V223", TUA, 4) + garis("M340,121H430", TUA, 4)
    s += potong(430, 26, 310, 190, 24, TUA)
    for i, t in enumerate(["Logbook harian", "Laporan kendala", "Lembur"]):
        s += f'<rect x="458" y="{61 + i * 48}" width="16" height="16" fill="{LIME}"/>'
        s += teks(490, 78 + i * 48, t, 27, TERANG, True)
    return s


def d_token():
    """Google Sheets, AP2T, lalu grup WhatsApp."""
    s = garis("M200,110H270", TUA, 6) + garis("M470,110H540", TUA, 6)
    for x, atas, bawah in [(0, "Google", "Sheets"), (270, "AP2T", "Token"), (540, "WhatsApp", "Token + PDF")]:
        s += potong(x, 40, 200, 140, 24, TUA)
        s += teks(x + 100, 104, atas, 32, LIME, True, "middle") + teks(x + 100, 144, bawah, 27, TERANG, False, "middle")
    for x in (258, 528):
        s += f'<path d="M{x-16},94L{x+4},110L{x-16},126Z" fill="{TUA}"/>'
    return s


def d_bot():
    """Percakapan dengan tiga tombol seperti di bot aslinya."""
    s = potong(590, 0, 150, 52, 14, LIME) + teks(665, 35, "halo", 28, TUA, True, "middle")
    s += potong(0, 40, 480, 82, 18, TUA2) + teks(26, 91, "Halo, aku Lara. Mau apa hari ini?", 27, TERANG)
    x = 0
    for label, w in [("Info produk", 180), ("Jadwal", 130), ("Cara pesan", 180)]:
        s += garis(f"M{x+15},138H{x+w-1}V178L{x+w-14},191H{x+1}V152Z", TOSKA, 3)
        s += teks(x + w / 2, 174, label, 26, TOSKA, True, "middle")
        x += w + 14
    s += potong(540, 200, 200, 52, 14, LIME) + teks(640, 235, "Info produk", 27, TUA, True, "middle")
    return s


def d_skripsi():
    """Wajah yang sama pada kondisi uji berbeda, di dalam kotak deteksi."""
    s = ""
    for i, (label, putar, kulit) in enumerate([("Asli", 0, TOSKA), ("Miring", 30, TOSKA), ("Gelap", 0, "#1C7A62"),
                                               ("Terang", 0, "#A9F0DA")]):
        x = i * 190
        s += f'<rect x="{x}" y="10" width="170" height="180" fill="{TUA}"/>'
        s += (f'<g transform="translate({x+85},100) rotate({putar})">'
              f'<path d="M-30,-56H30L48,-36V28L24,56H-24L-48,28V-36Z" fill="{kulit}"/>'
              f'<rect x="-26" y="-18" width="12" height="12" fill="{TUA}"/><rect x="14" y="-18" width="12" height="12" fill="{TUA}"/>'
              + garis("M-22,16L-10,28H10L22,16", TUA, 6) + "</g>")
        for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):  # sudut kotak deteksi
            px, py = x + 85 - sx * 70, 100 - sy * 76
            s += garis(f"M{px},{py + sy*26}V{py}H{px + sx*26}", LIME, 5)
        s += teks(x + 85, 226, label, 27, TUA, True, "middle")
    return s


def kartu(nama, judul, baris, gambar, latar, gelap):
    w, h = 820, 540
    utama, kedua = (TERANG, REDUP) if gelap else (TUA, TUA)
    isi = potong(0, 0, w, h, 32, latar)
    isi += f'<g transform="translate(40,44)">{gambar}</g>'
    isi += teks(40, 378, judul, 44, utama, True)
    for i, b in enumerate(baris):
        isi += teks(40, 430 + i * 40, b, 30, kedua)
    simpan(f"assets/proyek-{nama}.svg", svg(w, h, isi, judul + ". " + " ".join(baris)))


def proyek():
    ringkas = ["Pengganti rekap kontrak di Excel. Status dihitung", "otomatis dan setiap perubahan tercatat."]
    # Kartu lebar untuk layar besar, kartu biasa untuk HP
    w, h = 1200, 400
    isi = potong(0, 0, w, h, 40, TUA)
    isi += teks(52, 98, "Contract Management", 42, TERANG, True)
    for i, b in enumerate(["Pengganti rekap kontrak di Excel", "Badan Bank Tanah. Status dihitung",
                           "otomatis, dan setiap perubahan", "tercatat siapa dan kapan."]):
        isi += teks(52, 156 + i * 38, b, 27, REDUP)
    isi += teks(52, 340, "React, FastAPI, PostgreSQL", 27, TOSKA, True)
    isi += f'<g transform="translate(560,84)">{d_kontrak(640)}</g>'
    simpan("assets/proyek-kontrak.svg", svg(w, h, isi, "Contract Management. " + " ".join(ringkas)))
    kartu("kontrak-hp", "Contract Management", ringkas, d_kontrak(), TUA, True)

    kartu("sismon", "Sistem Monitoring Petugas",
          ["Pekerjaan harian lima jenis petugas dalam satu", "aplikasi, dengan hak akses per peran."], d_sismon(), TOSKA, False)
    kartu("bot", "Bot WhatsApp Kopi Lereng",
          ["Demo toko fiktif: pesan lewat tombol, pesanan", "langsung tercatat. Lolos 107 tes otomatis."], d_bot(), TUA, True)
    kartu("token", "Otomasi token PLN",
          ["Skrip Python yang mengurus permintaan token", "meter dari awal sampai terkirim ke petugas."], d_token(), LIME, False)
    kartu("skripsi", "Deteksi ekspresi wajah",
          ["Skripsi: membandingkan YOLOv8s dan YOLOv10s", "saat wajah miring, gelap, atau terlalu terang."], d_skripsi(), TERANG, False)


if __name__ == "__main__":
    hero()
    tombol()
    proyek()
