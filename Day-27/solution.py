"""Day 27: Small functions with unittest edge cases."""
import math
import unittest


def mean(values):
    """Average of a non-empty list."""
    if not values:
        raise ValueError("values must not be empty")
    return math.fsum(values) / len(values)


def is_leap_year(year):
    """Divisible by 4, except centuries not divisible by 400."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


class TestMean(unittest.TestCase):
    def test_typical(self):
        self.assertEqual(mean([2, 4, 6]), 4)

    def test_single_item(self):
        self.assertEqual(mean([5]), 5)

    def test_floats(self):
        self.assertAlmostEqual(mean([0.1, 0.2]), 0.15)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            mean([])


class TestLeapYear(unittest.TestCase):
    def test_cases(self):
        cases = {2024: True, 2025: False, 1900: False, 2000: True}
        for year, expected in cases.items():
            with self.subTest(year=year):
                self.assertEqual(is_leap_year(year), expected)


if __name__ == "__main__":
    # Expected result: 5 tests run, all passing
    unittest.main(verbosity=2)
