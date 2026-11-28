import unittest

from nexa_batch import add_to_batch


class AddToBatchTests(unittest.TestCase):
    def test_appends_to_explicit_batch(self):
        batch = ["seed"]
        self.assertEqual(add_to_batch("next", batch), ["seed", "next"])

    def test_returns_item_with_default_batch(self):
        self.assertEqual(add_to_batch("alpha"), ["alpha"])


if __name__ == "__main__":
    unittest.main()
