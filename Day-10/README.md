# Day 10: Two-Pointer Technique

## Concept
Move two indices through a sequence to avoid nested loops.

## Pair Sum in a Sorted Array
1. Set `left = 0`, `right = n - 1`.
2. If `a[left] + a[right] == target`, done.
3. If the sum is too small, move `left` up.
4. If too large, move `right` down.

Time $O(n)$ instead of $O(n^2)$.

## Other Uses
- Reverse in place by swapping both ends.
- Partition: a slow pointer marks where the next matching item goes.

## Code Snippet
```python
def reverse(a):
    i, j = 0, len(a) - 1
    while i < j:
        a[i], a[j] = a[j], a[i]
        i, j = i + 1, j - 1
```

## Library Examples
```python
from itertools import combinations
from bisect import bisect_left

# brute force, useful for checking answers
print([p for p in combinations([1, 3, 5, 7], 2) if sum(p) == 8])  # [(1, 7), (3, 5)]
print(bisect_left([1, 3, 5, 7], 5))                              # 2
```

## Practice
Remove duplicates from a sorted list in place.
