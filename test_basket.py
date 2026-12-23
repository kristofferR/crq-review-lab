import unittest

from basket import total


class BasketTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([1.0, 2.5]), 3.5)


if __name__ == "__main__":
    unittest.main()
