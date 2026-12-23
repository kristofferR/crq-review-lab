import unittest

from basket import remove, total, with_tax


class BasketTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([1.0, 2.5]), 3.5)

    def test_with_tax_applies_percentage(self):
        self.assertAlmostEqual(with_tax([75.0, 25.0], 20), 120.0)

    def test_remove_returns_copy_without_first_match(self):
        prices = [10.0, 20.0, 10.0]

        self.assertEqual(remove(prices, 10.0), [20.0, 10.0])
        self.assertEqual(prices, [10.0, 20.0, 10.0])

    def test_remove_returns_copy_when_price_is_missing(self):
        prices = [10.0]
        result = remove(prices, 20.0)

        self.assertEqual(result, prices)
        self.assertIsNot(result, prices)


if __name__ == "__main__":
    unittest.main()
