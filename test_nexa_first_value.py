import unittest

from nexa_first_value import first_value


class FirstValueTests(unittest.TestCase):
    def test_returns_first_value(self):
        self.assertEqual(first_value(["alpha", "beta"]), "alpha")

    def test_returns_only_value(self):
        self.assertEqual(first_value(["only"]), "only")


if __name__ == "__main__":
    unittest.main()
