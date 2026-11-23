import unittest

from algorithms.bubble_sort import bubble_sort


class TestBubbleSort(unittest.TestCase):
    def test_empty_list(self):
        values = []
        bubble_sort(values)
        self.assertEqual(values, [])

    def test_single_element(self):
        values = [42]
        bubble_sort(values)
        self.assertEqual(values, [42])

    def test_sorted_list(self):
        values = [1, 2, 3, 4, 5]
        bubble_sort(values)
        self.assertEqual(values, [1, 2, 3, 4, 5])

    def test_reverse_sorted_list(self):
        values = [5, 4, 3, 2, 1]
        bubble_sort(values)
        self.assertEqual(values, [1, 2, 3, 4, 5])

    def test_duplicates(self):
        values = [3, 1, 2, 1, 3, 2]
        bubble_sort(values)
        self.assertEqual(values, [1, 1, 2, 2, 3, 3])

    def test_negatives(self):
        values = [-1, -5, 3, 0, -2, 7]
        bubble_sort(values)
        self.assertEqual(values, [-5, -2, -1, 0, 3, 7])

    def test_strings(self):
        values = ["banana", "apple", "cherry"]
        bubble_sort(values)
        self.assertEqual(values, ["apple", "banana", "cherry"])

    def test_partly_sorted(self):
        values = [1, 2, 3, 5, 4, 6, 8, 7]
        bubble_sort(values)
        self.assertEqual(values, [1, 2, 3, 4, 5, 6, 7, 8])

    def test_returns_none(self):
        values = [2, 1]
        result = bubble_sort(values)
        self.assertIsNone(result)

    def test_repeated_calls(self):
        values = [3, 1, 2]
        bubble_sort(values)
        bubble_sort(values)
        self.assertEqual(values, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
