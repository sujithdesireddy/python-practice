"""Run from this folder with: python -m unittest"""

import unittest

from math_utils import divide, is_positive


class TestMathUtils(unittest.TestCase):
    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_positive(self):
        self.assertTrue(is_positive(3))
        self.assertFalse(is_positive(-1))


if __name__ == "__main__":
    unittest.main()
