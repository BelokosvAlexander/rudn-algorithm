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
