import unittest
from aula_impostor import ronda, pagina, BANCOS

class TestAula(unittest.TestCase):
    def test_ocho(self):
        self.assertCountEqual(ronda("cat"), ["cat"] * 7 + [None])

    def test_dos(self):
        self.assertEqual(ronda("cat", 9, 2).count(None), 2)

    def test_limites(self):
        for args in [("", 8, 1), ("cat", 4, 2), ("cat", 8, 0)]:
            with self.assertRaises(ValueError):
                ronda(*args)

    def test_html(self):
        self.assertIn("&lt;cat&gt;", pagina(["<cat>"]))

    def test_bancos(self):
        for palabras in BANCOS.values():
            self.assertEqual(len(set(palabras)), len(palabras))
            self.assertGreaterEqual(len(palabras), 6)
            self.assertEqual(pagina(palabras).count("<article>"), 8 * len(palabras))
