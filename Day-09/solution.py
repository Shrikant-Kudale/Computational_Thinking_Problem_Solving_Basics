"""Day 09: Range sum queries with a prefix array."""
from itertools import accumulate


def build_prefix(values):
    """prefix[i] is the sum of the first i elements."""
    return list(accumulate(values, initial=0))


def range_sum(prefix, left, right):
    """Sum of values[left..right], both ends included."""
    if not 0 <= left <= right < len(prefix) - 1:
        raise IndexError("invalid range")
    return prefix[right + 1] - prefix[left]


def pivot_index(values):
    """First index whose left sum equals its right sum, else -1."""
    total = sum(values)
    left_sum = 0
    for i, value in enumerate(values):
        right_sum = total - left_sum - value
        if left_sum == right_sum:
            return i
        left_sum += value
    return -1


if __name__ == "__main__":
    daily_steps = [3, 1, 4, 1, 5, 9, 2]
    prefix = build_prefix(daily_steps)
    print(prefix)   # [0, 3, 4, 8, 9, 14, 23, 25]

    for left, right in [(0, 2), (2, 5), (6, 6)]:
        print(f"sum[{left}..{right}] =", range_sum(prefix, left, right))
    # Expected: 8, 19, 2

    print("pivot:", pivot_index([1, 7, 3, 6, 5, 6]))   # pivot: 3
    print("pivot:", pivot_index([1, 2, 3]))            # pivot: -1
