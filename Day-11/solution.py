"""Day 11: Fixed and variable sliding windows."""


def max_fixed_window(values, k):
    """Largest sum of any k consecutive values."""
    if not 1 <= k <= len(values):
        raise ValueError("k must be between 1 and len(values)")
    window = sum(values[:k])
    best = window
    for i in range(k, len(values)):
        window += values[i] - values[i - k]   # slide by one
        best = max(best, window)
    return best


def shortest_at_least(values, target):
    """Shortest length with sum >= target (non-negative values), else 0."""
    left = 0
    window = 0
    best = len(values) + 1                    # "not found" marker
    for right, value in enumerate(values):
        window += value                       # expand
        while window >= target and left <= right:
            best = min(best, right - left + 1)
            window -= values[left]            # shrink
            left += 1
    return best if best <= len(values) else 0


def longest_unique(text):
    """Length of the longest substring with all distinct characters."""
    last_seen = {}
    start = best = 0
    for i, ch in enumerate(text):
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1         # jump past the repeat
        last_seen[ch] = i
        best = max(best, i - start + 1)
    return best


if __name__ == "__main__":
    print(max_fixed_window([2, 1, 5, 1, 3, 2], 3))    # 9  (5+1+3)
    print(shortest_at_least([2, 3, 1, 2, 4, 3], 7))   # 2  (4+3)
    print(shortest_at_least([1, 1], 5))               # 0
    print(longest_unique("abcabcbb"))                 # 3
