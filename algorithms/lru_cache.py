class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._data = {}
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _append_to_end(self, node):
        node.prev = self._tail.prev
        node.next = self._tail
        self._tail.prev.next = node
        self._tail.prev = node

    def put(self, key, value):
        node = self._data.get(key)
        if node is not None:
            node.value = value
            self._remove(node)
            self._append_to_end(node)
        else:
            node = _Node(key, value)
            self._data[key] = node
            self._append_to_end(node)
            if len(self._data) > self.capacity:
                oldest = self._head.next
                self._remove(oldest)
                del self._data[oldest.key]

    def get(self, key, default=None):
        node = self._data.get(key)
        if node is None:
            return default
        self._remove(node)
        self._append_to_end(node)
        return node.value

    def __len__(self):
        return len(self._data)
