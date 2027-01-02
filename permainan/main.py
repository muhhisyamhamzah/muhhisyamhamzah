"""Tebak kata di profil GitHub.

  python3 permainan/main.py gambar <folder>            gambar ulang papan
  HURUF=A PEMAIN=nama python3 permainan/main.py tebak <folder>

<folder> berisi keadaan.json dan papan.svg (cabang `permainan`).
Hanya memakai pustaka bawaan Python.
"""
import base64
import json
import os
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
KATA = [("REACT", "Alat untuk membuat tampilan web"), ("KONTRAK", "Dulu direkap di Excel"),
        ("SERVER", "Tempat aplikasi berjalan"), ("LOGBOOK", "Diisi petugas setiap hari"),
        ("TOKEN", "Dikirim otomatis ke grup WhatsApp"), ("KAMERA", "Bukti kerja wajib diambil dari sini"),
        ("EKSPRESI", "Senang, netral, atau negatif"), ("DOCKER", "Membungkus aplikasi"),
        ("LEMBUR", "Dicatat setelah jam kerja"), ("POSTGRES", "Tempat data disimpan"),
        ("JELANTAH", "Dijemput lewat bot WhatsApp saya"), ("MAKASSAR", "Kota tempat magang pertama saya")]
NYAWA = 6
MALAM, KREM = "#1d1850", "#fff6e6"
WARNA = ["#ff4d6d", "#ff9f1c", "#ffd84d", "#4cc2ff", "#8f6bff", "#ff8fc7"]
GELAP = ["#b8243f", "#b96a00", "#c29a12", "#1a83bb", "#5b3bc4", "#c4558d"]


def baru(nomor=0, tamu=None):
    return {"nomor": nomor % len(KATA), "huruf": [], "tamu": tamu or [], "terakhir": None, "selesai": None}


def baca(folder):
    f = Path(folder) / "keadaan.json"
    return json.loads(f.read_text()) if f.exists() else baru()


def tebak(k, huruf, pemain):
    """Ubah keadaan permainan dan kembalikan pesan untuk pemain."""
    if not re.fullmatch(r"[A-Z]", huruf) or not re.fullmatch(r"[A-Za-z0-9-]{1,39}(\[bot\])?", pemain):
        return k, "Tebakan tidak dikenali. Klik salah satu huruf di profil saya untuk mencoba lagi."
    if k["selesai"]:
        k = baru(k["nomor"] + 1, k["tamu"])
    kata = KATA[k["nomor"]][0]
    if huruf in k["huruf"]:
        return k, f"Huruf {huruf} sudah pernah ditebak. Coba huruf lain."
    k["huruf"].append(huruf)
    k["terakhir"] = huruf
    k["tamu"] = ([pemain] + [t for t in k["tamu"] if t != pemain])[:5]
    salah = [h for h in k["huruf"] if h not in kata]
    if all(h in k["huruf"] for h in kata):
        k["selesai"] = pemain
        return k, f"Tepat! Katanya {kata}, dan kamu yang membuka huruf terakhir. Tebakan berikutnya memulai kata baru."
    if len(salah) >= NYAWA:
        k["selesai"] = "-"
        return k, f"Huruf {huruf} tidak ada, dan kesempatan sudah habis. Katanya {kata}. Tebakan berikutnya memulai kata baru."
    if huruf in kata:
        return k, f"Benar! Huruf {huruf} ada di kata ini. Papan di profil diperbarui dalam beberapa menit."
    return k, f"Huruf {huruf} tidak ada. Sisa kesempatan: {NYAWA - len(salah)}."


def kubus(x, y, s, i, huruf, nyala, tunda):
    """Kubus dengan sisi atas dan samping; huruf yang baru terbuka berguling masuk."""
    d = s * .24
    w, g = (WARNA[i % 6], GELAP[i % 6]) if huruf else ("#3a3385", "#120e38")
    atas = "#fff" if huruf else "#5a52b0"
    badan = (f'<path d="M{x} {y}l{d:.1f}-{d:.1f}h{s}l-{d:.1f} {d:.1f}z" fill="{atas}" opacity=".9"/>'
             f'<path d="M{x + s} {y}l{d:.1f}-{d:.1f}v{s}l-{d:.1f} {d:.1f}z" fill="{g}"/>'
             f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{w}"/>')
    tulisan = huruf or "?"
    isi = (f'<text class="n" x="{x + s / 2:.1f}" y="{y + s * .77:.1f}" text-anchor="middle" font-size="{s * .76:.0f}" '
           f'fill="{MALAM if huruf else "#a9a1f0"}">{tulisan}</text>')
    kelas = "guling" if nyala else "ayun"
    return (f'<g class="{kelas}" style="animation-delay:{tunda:.2f}s;transform-origin:{x + s / 2:.1f}px {y + s:.1f}px">{badan}{isi}</g>')


def gambar(k):
    kata, petunjuk = KATA[k["nomor"]]
    salah = [h for h in k["huruf"] if h not in kata]
    font = "".join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,"
                   f"{base64.b64encode((AKAR / 'source/fonts' / f).read_bytes()).decode()})}}"
                   for n, f in (("b", "BricolageGrotesque-ExtraBold.woff2"), ("s", "BricolageGrotesque-SemiBold.woff2")))
    css = font + """text{font-family:s,sans-serif}.n{font-family:b,sans-serif}
.ayun{animation:ayun 3.2s ease-in-out infinite}@keyframes ayun{0%,24%,100%{transform:none}8%{transform:translateY(-20px) rotate(-3deg)}16%{transform:scale(1.05,.93)}}
.guling{animation:guling 3.2s cubic-bezier(.3,1.4,.5,1) infinite}@keyframes guling{0%{transform:translateY(-90px) rotate(-200deg)}22%,100%{transform:none}}
.hati{transform-box:fill-box;transform-origin:center;animation:hati 1.6s ease-in-out infinite}@keyframes hati{0%,40%,100%{transform:none}20%{transform:scale(1.22)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}"""
    n = len(kata)
    s = min(104, (720 - (n - 1) * 26) / n)
    x0 = (800 - (n * s + (n - 1) * 26 + s * .24)) / 2
    buka = bool(k["selesai"])
    s_ = "".join(kubus(x0 + i * (s + 26), 168 + (104 - s) / 2, s, i, h if (buka or h in k["huruf"]) else "",
                       h == k["terakhir"], i * .13) for i, h in enumerate(kata))
    hati = "".join(f'<g transform="translate({44 + i * 40} 376)"><path class="hati" style="animation-delay:{i * .12:.2f}s" d="M14 25C-6 11 3-3 14 6 25-3 34 11 14 25z" '
                   f'fill="{"#ff4d6d" if i < NYAWA - len(salah) else "#3a3385"}"/></g>' for i in range(NYAWA))
    if k["selesai"] == "-":
        info = "Belum tertebak. Tebakan berikutnya membuka kata baru"
    elif k["selesai"]:
        info = f"Terbuka oleh @{k['selesai']}. Lanjut ke kata berikutnya"
    else:
        info = petunjuk
    tamu = "  ".join("@" + t for t in k["tamu"][:3]) or "Belum ada, jadilah yang pertama"
    lbl = f"Papan tebak kata. {' '.join(h if (buka or h in k['huruf']) else 'kosong' for h in kata)}. Petunjuk: {petunjuk}. Sisa kesempatan {NYAWA - len(salah)}."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 490" width="800" height="490" role="img" aria-label="{lbl}"><style>{css}</style>'
            f'<rect width="800" height="490" rx="24" fill="{MALAM}"/><text class="n" x="44" y="72" font-size="40" fill="{KREM}">Tebak katanya</text>'
            f'<text x="44" y="112" font-size="27" fill="#c9c2ff">{info}</text>{s_}'
            f'<text x="44" y="352" font-size="27" fill="#ff9fb0">{"Salah: " + " ".join(salah) if salah else "Belum ada tebakan salah"}</text>{hati}'
            f'<text x="44" y="458" font-size="25" fill="#c9c2ff">Buku tamu</text><text class="n" x="190" y="458" font-size="25" fill="#ffd84d">{tamu}</text></svg>\n')


def simpan(folder, k):
    Path(folder).mkdir(parents=True, exist_ok=True)
    (Path(folder) / "keadaan.json").write_text(json.dumps(k, indent=2) + "\n")
    (Path(folder) / "papan.svg").write_text(gambar(k), encoding="utf-8")


if __name__ == "__main__":
    perintah, folder = sys.argv[1:3]
    k = baca(folder)
    if perintah == "tebak":
        k, pesan = tebak(k, os.environ["HURUF"], os.environ["PEMAIN"])
        print(pesan)
    simpan(folder, k)
