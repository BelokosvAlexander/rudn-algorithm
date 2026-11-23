import unittest

from algorithms.hash_table import HashTable


class CollidingKey:
    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 1

    def __eq__(self, other):
        return isinstance(other, CollidingKey) and self.value == other.value


class TestHashTable(unittest.TestCase):
    def test_put_and_get(self):
        table = HashTable()
        table.put("a", 1)
        table.put("b", 2)
        self.assertEqual(table.get("a"), 1)
        self.assertEqual(table.get("b"), 2)

    def test_put_updates_existing_key(self):
        table = HashTable()
        table.put("key", 1)
        table.put("key", 2)
        self.assertEqual(table.get("key"), 2)
        self.assertEqual(len(table), 1)

    def test_get_missing_key_returns_default(self):
        table = HashTable()
        self.assertIsNone(table.get("missing"))
        self.assertEqual(table.get("missing", 42), 42)

    def test_delete_removes_key(self):
        table = HashTable()
        table.put("a", 1)
        table.delete("a")
        self.assertIsNone(table.get("a"))
        self.assertEqual(len(table), 0)

    def test_delete_missing_key_raises_key_error(self):
        table = HashTable()
        with self.assertRaises(KeyError):
            table.delete("missing")

    def test_len_tracks_size(self):
        table = HashTable()
        self.assertEqual(len(table), 0)
        for i in range(5):
            table.put(i, i)
        self.assertEqual(len(table), 5)
        table.delete(0)
        self.assertEqual(len(table), 4)

    def test_collisions_with_same_hash(self):
        table = HashTable(capacity=4)
        keys = [CollidingKey(i) for i in range(10)]
        for i, key in enumerate(keys):
            table.put(key, i * 100)
        for i, key in enumerate(keys):
            self.assertEqual(table.get(key), i * 100)
        self.assertEqual(len(table), 10)

    def test_collision_delete_keeps_others(self):
        table = HashTable(capacity=4)
        first, second = CollidingKey(1), CollidingKey(2)
        table.put(first, "first")
        table.put(second, "second")
        table.delete(first)
        self.assertIsNone(table.get(first))
        self.assertEqual(table.get(second), "second")

    def test_resize_preserves_all_entries(self):
        table = HashTable(capacity=2)
        values = {f"key_{i}": i for i in range(50)}
        for key, value in values.items():
            table.put(key, value)
        self.assertEqual(len(table), 50)
        for key, value in values.items():
            self.assertEqual(table.get(key), value)
        self.assertGreaterEqual(table._capacity, 2)

    def test_various_hashable_key_types(self):
        table = HashTable()
        keys = [42, 3.14, "string", (1, 2), frozenset({1, 2}), True, None]
        for i, key in enumerate(keys):
            table.put(key, i)
        for i, key in enumerate(keys):
            self.assertEqual(table.get(key), i)
        self.assertEqual(len(table), len(keys))


if __name__ == "__main__":
    unittest.main()
