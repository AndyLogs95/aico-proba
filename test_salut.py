import unittest

from salut import salut


class TestSalut(unittest.TestCase):
    def test_nume(self):
        self.assertEqual(salut("Ana"), "Salut, Ana!")

    def test_gol(self):
        with self.assertRaises(ValueError):
            salut("")

    def test_spatii(self):
        with self.assertRaises(ValueError):
            salut("   ")


if __name__ == "__main__":
    unittest.main()
