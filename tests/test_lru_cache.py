import unittest

from algorithms.lru_cache import LRUCache


class TestLRUCache(unittest.TestCase):
    def test_zero_capacity_raises(self):
        with self.assertRaises(ValueError):
            LRUCache(0)

    def test_negative_capacity_raises(self):
        with self.assertRaises(ValueError):
            LRUCache(-1)

    def test_put_and_get_basic(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        self.assertEqual(cache.get("b"), 2)

    def test_len_tracks_size(self):
        cache = LRUCache(3)
        self.assertEqual(len(cache), 0)
        cache.put(1, 10)
        cache.put(2, 20)
        self.assertEqual(len(cache), 2)

    def test_evicts_least_recently_used_on_overflow(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        self.assertIsNone(cache.get("a"))
        self.assertEqual(cache.get("b"), 2)
        self.assertEqual(cache.get("c"), 3)
        self.assertEqual(len(cache), 2)

    def test_get_updates_recency(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.get("a")
        cache.put("c", 3)
        self.assertEqual(cache.get("a"), 1)
        self.assertIsNone(cache.get("b"))

    def test_put_existing_key_updates_recency(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("a", 11)
        cache.put("c", 3)
        self.assertEqual(cache.get("a"), 11)
        self.assertIsNone(cache.get("b"))

    def test_repeated_put_updates_value(self):
        cache = LRUCache(2)
        cache.put("k", 1)
        cache.put("k", 2)
        self.assertEqual(cache.get("k"), 2)
        self.assertEqual(len(cache), 1)

    def test_get_missing_returns_default(self):
        cache = LRUCache(2)
        self.assertIsNone(cache.get("missing"))
        self.assertEqual(cache.get("missing", 42), 42)

    def test_capacity_one_boundary(self):
        cache = LRUCache(1)
        cache.put("x", 1)
        cache.put("y", 2)
        self.assertIsNone(cache.get("x"))
        self.assertEqual(cache.get("y"), 2)
        self.assertEqual(len(cache), 1)


if __name__ == "__main__":
    unittest.main()
