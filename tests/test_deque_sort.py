import io
import unittest
from collections import deque
from contextlib import redirect_stdout

from algorithms.deque_sort import Deque, sort_deque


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


class TestDeque(unittest.TestCase):
    def test_push_front_and_back(self):
        values = Deque()
        output = io.StringIO()
        with redirect_stdout(output):
            values.push_back(2)
            values.push_front(1)
            values.push_back(3)
        self.assertEqual(list(values), [1, 2, 3])
        self.assertEqual(output.getvalue(), "ok\nok\nok\n")

    def test_pop_front(self):
        values = Deque([1, 2])
        output = io.StringIO()
        with redirect_stdout(output):
            values.pop_front()
        self.assertEqual(output.getvalue(), "1\n")
        self.assertEqual(list(values), [2])

    def test_pop_back(self):
        values = Deque([1, 2])
        output = io.StringIO()
        with redirect_stdout(output):
            values.pop_back()
        self.assertEqual(output.getvalue(), "2\n")
        self.assertEqual(list(values), [1])

    def test_front_and_back(self):
        values = Deque([1, 2, 3])
        output = io.StringIO()
        with redirect_stdout(output):
            values.front()
            values.back()
        self.assertEqual(output.getvalue(), "1\n3\n")
        self.assertEqual(list(values), [1, 2, 3])

    def test_empty_operations(self):
        values = Deque()
        output = io.StringIO()
        with redirect_stdout(output):
            values.pop_front()
            values.pop_back()
            values.front()
            values.back()
        self.assertEqual(output.getvalue(), "error\n" * 4)

    def test_size(self):
        values = Deque([1, 2])
        output = io.StringIO()
        with redirect_stdout(output):
            values.size()
            values.pop_back()
            values.size()
        self.assertEqual(output.getvalue(), "2\n2\n1\n")
        self.assertEqual(len(values), 1)

    def test_clear(self):
        values = Deque([1, 2, 3])
        output = io.StringIO()
        with redirect_stdout(output):
            values.clear()
            values.size()
            values.front()
        self.assertEqual(output.getvalue(), "ok\n0\nerror\n")
        self.assertEqual(list(values), [])

    def test_wrap_around(self):
        values = Deque(range(8))
        with redirect_stdout(io.StringIO()):
            for _ in range(6):
                values.pop_front()
            for value in range(8, 14):
                values.push_back(value)
        self.assertEqual(list(values), list(range(6, 14)))

    def test_growth_in_both_directions(self):
        values = Deque()
        with redirect_stdout(io.StringIO()):
            for value in range(10):
                values.push_back(value)
            for value in range(-1, -11, -1):
                values.push_front(value)
        self.assertEqual(list(values), list(range(-10, 10)))
        self.assertEqual(len(values), 20)

    def test_sorts_own_deque(self):
        values = Deque([4, 1, 3, 2])
        result = sort_deque(values)
        self.assertIsInstance(result, Deque)
        self.assertEqual(list(result), [1, 2, 3, 4])
        self.assertEqual(list(values), [4, 1, 3, 2])


if __name__ == "__main__":
    unittest.main()
