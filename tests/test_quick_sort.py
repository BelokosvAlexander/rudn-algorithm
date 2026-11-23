import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from algorithms.quick_sort import quick_sort


class TestQuickSort(unittest.TestCase):
    def test_empty_list(self):
        values = []
        quick_sort(values)
        self.assertEqual(values, [])

    def test_single_element(self):
        values = [42]
        quick_sort(values)
        self.assertEqual(values, [42])

    def test_already_sorted(self):
        values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        quick_sort(values)
        self.assertEqual(values, list(range(1, 11)))

    def test_reverse_sorted(self):
        values = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        quick_sort(values)
        self.assertEqual(values, list(range(1, 11)))

    def test_duplicates(self):
        values = [5, 3, 5, 1, 3, 5, 1]
        quick_sort(values)
        self.assertEqual(values, [1, 1, 3, 3, 5, 5, 5])

    def test_negatives(self):
        values = [-3, 7, -10, 0, 4, -1, 2]
        quick_sort(values)
        self.assertEqual(values, [-10, -3, -1, 0, 2, 4, 7])

    def test_strings(self):
        values = ["pear", "apple", "orange", "banana", "apple"]
        quick_sort(values)
        self.assertEqual(values, ["apple", "apple", "banana", "orange", "pear"])

    def test_random_order(self):
        rng = random.Random(20261123)
        values = [rng.randint(-1000, 1000) for _ in range(500)]
        expected = sorted(values)
        quick_sort(values)
        self.assertEqual(values, expected)

    def test_returns_none(self):
        values = [3, 1, 2]
        result = quick_sort(values)
        self.assertIsNone(result)

    def test_large_repeated_dataset(self):
        values = [7, 3, 9, 3, 7] * 4000
        expected = sorted(values)
        quick_sort(values)
        self.assertEqual(values, expected)


if __name__ == "__main__":
    unittest.main()
