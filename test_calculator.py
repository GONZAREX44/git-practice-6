
import unittest

from calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-2, 3), 1)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(5, 6), 30)
        self.assertEqual(multiply(-3, 2), -6)

    def test_divide(self):
        self.assertEqual(divide(8, 2), 4.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(8, 0)


if __name__ == "__main__":
    unittest.main()
