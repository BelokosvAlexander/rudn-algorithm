import unittest
from array import array

from algorithms.array_sort import sort_array


class TestSortArray(unittest.TestCase):
    def test_sorts_int_array(self):
        result = sort_array(array("i", [3, 1, 2]))
        self.assertEqual(list(result), [1, 2, 3])

    def test_sorts_float_array(self):
        result = sort_array(array("d", [2.5, 0.5, 1.5]))
        self.assertEqual(list(result), [0.5, 1.5, 2.5])

    def test_empty_array_returns_empty(self):
        result = sort_array(array("i", []))
        self.assertEqual(list(result), [])
        self.assertEqual(result.typecode, "i")

    def test_preserves_typecode_for_int(self):
        result = sort_array(array("i", [2, 1]))
        self.assertEqual(result.typecode, "i")

    def test_preserves_typecode_for_float(self):
        result = sort_array(array("f", [2.0, 1.0]))
        self.assertEqual(result.typecode, "f")

    def test_handles_duplicates(self):
        result = sort_array(array("i", [2, 2, 1, 1]))
        self.assertEqual(list(result), [1, 1, 2, 2])

    def test_does_not_modify_input(self):
        values = array("i", [3, 1, 2])
        sort_array(values)
        self.assertEqual(list(values), [3, 1, 2])

    def test_returns_new_object(self):
        values = array("i", [2, 1])
        result = sort_array(values)
        self.assertIsNot(result, values)

    def test_handles_negative_numbers(self):
        result = sort_array(array("i", [0, -5, 3, -1]))
        self.assertEqual(list(result), [-5, -1, 0, 3])

    def test_single_element(self):
        result = sort_array(array("i", [7]))
        self.assertEqual(list(result), [7])


if __name__ == "__main__":
    unittest.main()
