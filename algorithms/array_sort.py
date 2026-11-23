def sort_array(values):
    items = list(values)
    n = len(items)
    width = 1
    while width < n:
        result = []
        for start in range(0, n, 2 * width):
            left = items[start:start + width]
            right = items[start + width:start + 2 * width]
            i = 0
            j = 0
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
            result.extend(left[i:])
            result.extend(right[j:])
        items = result
        width *= 2
    return type(values)(values.typecode, items)
