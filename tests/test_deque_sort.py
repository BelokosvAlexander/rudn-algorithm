import unittest
from collections import deque

from algorithms.deque_sort import sort_deque


class TestSortDeque(unittest.TestCase):
    def test_returns_new_deque(self):
        values = deque([3, 1, 2])
        result = sort_deque(values)
        self.assertIsInstance(result, deque)
        self.assertIsNot(result, values)

    def test_does_not_modify_input(self):
        values = deque([3, 1, 2])
        sort_deque(values)
        self.assertEqual(list(values), [3, 1, 2])

    def test_sorts_integers_ascending(self):
        self.assertEqual(list(sort_deque(deque([4, -2, 0, 7]))), [-2, 0, 4, 7])

    def test_already_sorted_numbers(self):
        self.assertEqual(list(sort_deque(deque([1, 2, 3]))), [1, 2, 3])

    def test_reverse_sorted_numbers(self):
        self.assertEqual(list(sort_deque(deque([5, 4, 3, 2, 1]))), [1, 2, 3, 4, 5])

    def test_sorts_floats(self):
        self.assertEqual(list(sort_deque(deque([2.5, 0.1, 1.75]))), [0.1, 1.75, 2.5])

    def test_sorts_strings(self):
        self.assertEqual(list(sort_deque(deque(["pear", "apple", "banana"]))), ["apple", "banana", "pear"])

    def test_empty_deque(self):
        result = sort_deque(deque())
        self.assertEqual(list(result), [])
        self.assertIsInstance(result, deque)

    def test_duplicates_preserved(self):
        self.assertEqual(list(sort_deque(deque([2, 1, 2, 1, 3, 3]))), [1, 1, 2, 2, 3, 3])

    def test_result_independent_of_input_changes(self):
        values = deque([3, 1, 2])
        result = sort_deque(values)
        values.appendleft(100)
        result.append(-5)
        self.assertEqual(list(values), [100, 3, 1, 2])
        self.assertEqual(list(result), [1, 2, 3, -5])


if __name__ == "__main__":
    unittest.main()
