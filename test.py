
from fractions import Fraction

import unittest

from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

    def test_list_fraction(self):
        """
        Test that it can sum a list of fractions
        """
        data = [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5)]
        result = sum(data)
        self.assertEqual(result, 1)

if __name__ == "__main__":
    unittest.main()

"""
These test results yield one passing test and one failing test.
The passing test is from test_list_int, that tests if a list of 1, 2, and 3 equal 6.
The failing test is from test_list_fraction, that tests if 1/4, 1/4, and 2/5 equal 1, which actually equals 9/10.
"""