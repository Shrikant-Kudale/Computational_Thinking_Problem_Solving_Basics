"""Day 10: Pair sum, reversal and partitioning with two pointers."""


def pair_sum(sorted_values, target):
    """Return indices (i, j) whose values add to target, else None."""
    left, right = 0, len(sorted_values) - 1
    while left < right:
        current = sorted_values[left] + sorted_values[right]
        if current == target:
            return left, right
        if current < target:
            left += 1       # need a bigger sum
        else:
            right -= 1      # need a smaller sum
    return None


def reverse_in_place(items):
    """Swap from both ends until the pointers meet."""
    i, j = 0, len(items) - 1
    while i < j:
        items[i], items[j] = items[j], items[i]
        i += 1
        j -= 1
    return items


def move_evens_first(items):
    """Partition so evens come first. Returns the count of evens."""
    slot = 0                         # next position for an even number
    for i in range(len(items)):
        if items[i] % 2 == 0:
            items[slot], items[i] = items[i], items[slot]
            slot += 1
    return slot


if __name__ == "__main__":
    print(pair_sum([1, 2, 4, 7, 11], 9))     # (1, 3) because 2 + 7 = 9
    print(pair_sum([1, 2, 4], 100))          # None
    print(reverse_in_place([1, 2, 3, 4]))    # [4, 3, 2, 1]

    data = [5, 2, 7, 8, 4]
    evens = move_evens_first(data)
    print(evens, data)                       # 3 [2, 8, 4, 5, 7]
