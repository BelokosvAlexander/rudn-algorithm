class Deque:
    def __init__(self, values=None):
        self._items = [None] * 8
        self._head = 0
        self._size = 0
        if values is not None:
            for value in values:
                self._append(value)

    def __len__(self):
        return self._size

    def __iter__(self):
        for index in range(self._size):
            yield self._items[(self._head + index) % len(self._items)]

    def _resize(self, capacity):
        items = [None] * capacity
        for index, value in enumerate(self):
            items[index] = value
        self._items = items
        self._head = 0

    def _append(self, value):
        if self._size == len(self._items):
            self._resize(len(self._items) * 2)
        self._items[(self._head + self._size) % len(self._items)] = value
        self._size += 1

    def push_front(self, n):
        if self._size == len(self._items):
            self._resize(len(self._items) * 2)
        self._head = (self._head - 1) % len(self._items)
        self._items[self._head] = n
        self._size += 1
        print("ok")

    def push_back(self, n):
        self._append(n)
        print("ok")

    def pop_front(self):
        if not self._size:
            print("error")
            return
        value = self._items[self._head]
        self._items[self._head] = None
        self._head = (self._head + 1) % len(self._items)
        self._size -= 1
        print(value)

    def pop_back(self):
        if not self._size:
            print("error")
            return
        index = (self._head + self._size - 1) % len(self._items)
        value = self._items[index]
        self._items[index] = None
        self._size -= 1
        print(value)

    def front(self):
        print(self._items[self._head] if self._size else "error")

    def back(self):
        if self._size:
            print(self._items[(self._head + self._size - 1) % len(self._items)])
        else:
            print("error")

    def size(self):
        print(self._size)

    def clear(self):
        self._items = [None] * 8
        self._head = 0
        self._size = 0
        print("ok")


def sort_deque(values):
    items = list(values)
    n = len(items)
    if n < 2:
        return type(values)(items)
    width = 1
    buffer = [None] * n
    while width < n:
        for start in range(0, n, 2 * width):
            mid = min(start + width, n)
            end = min(start + 2 * width, n)
            left, right = start, mid
            out = start
            while left < mid and right < end:
                if items[left] <= items[right]:
                    buffer[out] = items[left]
                    left += 1
                else:
                    buffer[out] = items[right]
                    right += 1
                out += 1
            while left < mid:
                buffer[out] = items[left]
                left += 1
                out += 1
            while right < end:
                buffer[out] = items[right]
                right += 1
                out += 1
        items, buffer = buffer, items
        width *= 2
    return type(values)(items)
