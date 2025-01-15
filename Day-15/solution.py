"""Day 15: Merge sort and quick sort."""


def merge(left, right):
    """Combine two sorted lists into one sorted list."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:      # <= keeps the sort stable
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])          # leftovers are already sorted
    result.extend(right[j:])
    return result


def merge_sort(values):
    """Split, sort each half, merge."""
    if len(values) <= 1:             # base case
        return list(values)
    mid = len(values) // 2
    return merge(merge_sort(values[:mid]), merge_sort(values[mid:]))


def quick_sort(values):
    """Three-way partition around a middle pivot."""
    if len(values) <= 1:
        return list(values)
    pivot = values[len(values) // 2]
    smaller = [x for x in values if x < pivot]
    equal = [x for x in values if x == pivot]
    larger = [x for x in values if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10, 27]
    print(merge_sort(data))
    print(quick_sort(data))
    # Both: [3, 9, 10, 27, 27, 38, 43, 82]
    print(merge([1, 5], [2, 6, 7]))   # [1, 2, 5, 6, 7]
    print(merge_sort([]), quick_sort([1]))   # [] [1]
