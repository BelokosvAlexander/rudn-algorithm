class HashTable:
    def __init__(self, capacity=8):
        self._capacity = max(1, capacity)
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0

    def _bucket_index(self, key):
        return hash(key) % self._capacity

    def put(self, key, value):
        index = self._bucket_index(key)
        bucket = self._buckets[index]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size > self._capacity:
            self._resize(self._capacity * 2)

    def get(self, key, default=None):
        index = self._bucket_index(key)
        for k, v in self._buckets[index]:
            if k == key:
                return v
        return default

    def delete(self, key):
        index = self._bucket_index(key)
        bucket = self._buckets[index]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return
        raise KeyError(key)

    def _resize(self, new_capacity):
        old_buckets = self._buckets
        self._capacity = new_capacity
        self._buckets = [[] for _ in range(self._capacity)]
        for bucket in old_buckets:
            for key, value in bucket:
                self._buckets[self._bucket_index(key)].append((key, value))

    def __len__(self):
        return self._size
