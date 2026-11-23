def quick_sort(values: list) -> None:
    def median_of_three(lo: int, hi: int) -> None:
        mid = (lo + hi) // 2
        if values[mid] < values[lo]:
            values[lo], values[mid] = values[mid], values[lo]
        if values[hi] < values[lo]:
            values[lo], values[hi] = values[hi], values[lo]
        if values[hi] < values[mid]:
            values[mid], values[hi] = values[hi], values[mid]

    stack = [(0, len(values) - 1)]
    while stack:
        lo, hi = stack.pop()
        while hi - lo >= 1:
            median_of_three(lo, hi)
            pivot = values[(lo + hi) // 2]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if values[i] < pivot:
                    values[lt], values[i] = values[i], values[lt]
                    lt += 1
                    i += 1
                elif values[i] > pivot:
                    values[i], values[gt] = values[gt], values[i]
                    gt -= 1
                else:
                    i += 1
            left = (lo, lt - 1)
            right = (gt + 1, hi)
            if left[1] - left[0] < right[1] - right[0]:
                if left[0] <= left[1]:
                    stack.append(left)
                lo, hi = right
            else:
                if right[0] <= right[1]:
                    stack.append(right)
                lo, hi = left
