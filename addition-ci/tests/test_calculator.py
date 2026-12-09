import unittest

from calculator import addition


class TestAddition(unittest.TestCase):

    def test_addition_positive_numbers(self):
        self.assertEqual(addition(2, 3), 5)

    def test_addition_negative_numbers(self):
        self.assertEqual(addition(-4, -6), -10)

    def test_addition_positive_and_negative(self):
        self.assertEqual(addition(10, -3), 7)

    def test_addition_decimal_numbers(self):
        self.assertAlmostEqual(addition(0.1, 0.2), 0.3)

    def test_addition_invalid_input(self):
        with self.assertRaises(TypeError):
            addition("2", 3)


if __name__ == "__main__":
    unittest.main()
