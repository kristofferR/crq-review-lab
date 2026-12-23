import unittest

from basket import per_item, shipping, total


class BasketTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([1.0, 2.5]), 3.5)

    def test_shipping_is_free_at_threshold(self):
        self.assertEqual(shipping([50.0], 50.0, 5.0), 0.0)

    def test_shipping_ignores_float_drift_at_threshold(self):
        self.assertEqual(shipping([0.1] * 10, 1.0, 5.0), 0.0)
        self.assertEqual(shipping([0.7, 0.1], 0.8, 5.0), 0.0)
        self.assertEqual(shipping([0.7, 0.09], 0.8, 5.0), 5.0)

    def test_shipping_ignores_drift_in_computed_prices(self):
        self.assertEqual(shipping([0.7 + 0.1], 0.8, 5.0), 0.0)

    def test_shipping_is_charged_for_nan(self):
        self.assertEqual(shipping([float("nan")], 1.0, 5.0), 5.0)
        self.assertEqual(shipping([1.0], float("nan"), 5.0), 5.0)

    def test_per_item_splits_fee(self):
        self.assertEqual(per_item([10.0, 20.0], 6.0), [13.0, 23.0])
        self.assertEqual(per_item([], 6.0), [])


if __name__ == "__main__":
    unittest.main()
