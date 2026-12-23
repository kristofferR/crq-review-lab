import unittest

from basket import most_expensive, total, under


class BasketTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([1.0, 2.5]), 3.5)

    def test_most_expensive_returns_highest_price(self):
        self.assertEqual(most_expensive([1.0, 5.0, 3.0]), 5.0)

    def test_most_expensive_rejects_empty_basket(self):
        with self.assertRaises(ValueError):
            most_expensive([])

    def test_under_includes_limit(self):
        self.assertEqual(under([1.0, 5.0, 6.0], 5.0), [1.0, 5.0])


if __name__ == "__main__":
    unittest.main()
