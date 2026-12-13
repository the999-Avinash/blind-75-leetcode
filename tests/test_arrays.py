import unittest
from solutions.arrays import (
    two_sum, max_profit, contains_duplicate, product_except_self, max_subarray,
)

class ArrayTests(unittest.TestCase):
    def test_two_sum(self):
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(two_sum([3, 3], 6), [0, 1])
        self.assertEqual(two_sum([], 0), [])
        self.assertEqual(two_sum([1, 2], 10), [])

    def test_profit(self):
        self.assertEqual(max_profit([7, 1, 5, 3, 6, 4]), 5)
        self.assertEqual(max_profit([7, 6, 4, 3, 1]), 0)
        self.assertEqual(max_profit([]), 0)

    def test_duplicates(self):
        self.assertTrue(contains_duplicate([1, 2, 1]))
        self.assertFalse(contains_duplicate([1, 2, 3]))
        self.assertFalse(contains_duplicate([]))

    def test_products(self):
        self.assertEqual(product_except_self([1, 2, 3, 4]), [24, 12, 8, 6])
        self.assertEqual(product_except_self([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])
        self.assertEqual(product_except_self([0, 0, 3]), [0, 0, 0])
        self.assertEqual(product_except_self([]), [])

    def test_subarray(self):
        self.assertEqual(max_subarray([-2,1,-3,4,-1,2,1,-5,4]), 6)
        self.assertEqual(max_subarray([-8,-2,-5]), -2)
        self.assertEqual(max_subarray([3]), 3)
        with self.assertRaises(ValueError):
            max_subarray([])

if __name__ == '__main__':
    unittest.main()
