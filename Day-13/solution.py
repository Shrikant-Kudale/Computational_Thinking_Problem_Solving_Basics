"""Day 13: Linear search, binary search and bisect."""
from bisect import bisect_left, bisect_right


def linear_search(values, target):
    """Works on any list. Returns index or -1."""
    for i, value in enumerate(values):
        if value == target:
            return i
    return -1


def binary_search(values, target):
    """Requires sorted input. Returns (index, comparisons)."""
    low, high = 0, len(values) - 1
    steps = 0
    while low <= high:
        mid = (low + high) // 2
        steps += 1
        if values[mid] == target:
            return mid, steps
        if values[mid] < target:
            low = mid + 1       # discard left half
        else:
            high = mid - 1      # discard right half
    return -1, steps


def count_occurrences(values, target):
    """Width of the block of equal values."""
    return bisect_right(values, target) - bisect_left(values, target)


def grade(score):
    """Map a score to a letter using breakpoints."""
    return "FDCBA"[bisect_right([40, 55, 70, 85], score)]


if __name__ == "__main__":
    data = [3, 8, 12, 23, 31, 31, 47]
    print(linear_search(data, 23))        # 3
    print(binary_search(data, 23))        # (3, 1), the first mid is index 3
    print(binary_search(data, 5))         # (-1, 3)
    print(count_occurrences(data, 31))    # 2
    print([grade(s) for s in (39, 40, 70, 92)])
    # Expected: ['F', 'D', 'B', 'A']
