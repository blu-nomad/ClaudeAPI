import math
import unittest

from Claudes_Text_Editing_Tool import calculate_pi


class TestCalculatePi(unittest.TestCase):
    def test_default_is_five_digits(self):
        self.assertEqual(calculate_pi(), 3.14159)

    def test_matches_math_pi_rounded_to_5_digits(self):
        self.assertEqual(calculate_pi(5), round(math.pi, 5))

    def test_other_digit_counts(self):
        for digits in range(0, 11):
            with self.subTest(digits=digits):
                self.assertEqual(calculate_pi(digits), round(math.pi, digits))

    def test_returns_float(self):
        self.assertIsInstance(calculate_pi(), float)

    def test_close_to_math_pi(self):
        self.assertAlmostEqual(calculate_pi(), math.pi, places=5)


if __name__ == "__main__":
    unittest.main()
