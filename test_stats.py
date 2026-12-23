import unittest

from stats import median


class StatsTest(unittest.TestCase):
    def test_odd(self):
        self.assertEqual(median([3.0, 1.0, 2.0]), 2.0)


if __name__ == "__main__":
    unittest.main()
