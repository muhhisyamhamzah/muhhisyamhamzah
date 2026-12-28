import unittest
from xml.dom.minidom import parseString

from main import KATA, NYAWA, baru, gambar, tebak


class TesTebak(unittest.TestCase):
    def test_benar_salah_dan_ulang(self):
        k, p = tebak(baru(), "R", "ani")
        self.assertIn("Benar", p)
        k, p = tebak(k, "R", "budi")
        self.assertIn("sudah pernah", p)
        self.assertEqual(k["tamu"], ["ani"])
        k, p = tebak(k, "Z", "budi")
        self.assertIn(str(NYAWA - 1), p)

    def test_menang_lalu_kata_baru(self):
        k = baru()
        for h in "REACT":
            k, p = tebak(k, h, "ani")
        self.assertEqual(k["selesai"], "ani")
        k, _ = tebak(k, "K", "budi")
        self.assertEqual((k["nomor"], k["huruf"], k["selesai"]), (1, ["K"], None))

    def test_kalah(self):
        k = baru()
        for h in "BDFGHI":
            k, p = tebak(k, h, "ani")
        self.assertEqual(k["selesai"], "-")
        self.assertIn("REACT", p)

    def test_masukan_aneh_ditolak(self):
        for h, n in (("AB", "ani"), ("a", "ani"), ("$(id)", "ani"), ("A", "<svg>"), ("", "ani")):
            k, p = tebak(baru(), h, n)
            self.assertEqual(k, baru())
            self.assertIn("tidak dikenali", p)

    def test_semua_kata_bisa_digambar(self):
        for i, (kata, _) in enumerate(KATA):
            self.assertRegex(kata, r"^[A-Z]+$")
            parseString(gambar(baru(i)))
        self.assertEqual(tebak(baru(len(KATA) - 1) | {"selesai": "-"}, "A", "ani")[0]["nomor"], 0)


if __name__ == "__main__":
    unittest.main()
