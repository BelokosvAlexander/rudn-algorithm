import unittest

from algorithms.list_sort import sort_list


class TestSortList(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(sort_list([]), [])

    def test_single_element(self):
        self.assertEqual(sort_list([42]), [42])

    def test_already_sorted(self):
        self.assertEqual(sort_list([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assertEqual(sort_list([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_duplicates(self):
        self.assertEqual(sort_list([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negative_numbers(self):
        self.assertEqual(sort_list([-3, -1, -2]), [-3, -2, -1])

    def test_mixed_numbers(self):
        self.assertEqual(sort_list([3, -1, 0, 2.5, -4]), [-4, -1, 0, 2.5, 3])

    def test_strings(self):
        self.assertEqual(sort_list(["banana", "apple", "cherry"]), ["apple", "banana", "cherry"])

    def test_input_not_mutated(self):
        values = [3, 1, 2]
        sort_list(values)
        self.assertEqual(values, [3, 1, 2])

    def test_result_independent(self):
        values = [3, 1, 2]
        result = sort_list(values)
        result.append(99)
        self.assertEqual(values, [3, 1, 2])
        self.assertEqual(sort_list(values), [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
