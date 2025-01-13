# Day 13: Linear and Binary Search

## Concept
- **Linear search:** check items one by one, $O(n)$.
- **Binary search:** on sorted data, halve the range each step, $O(\log n)$.

## Binary Search Steps
1. `low = 0`, `high = n - 1`
2. `mid = (low + high) // 2`
3. Equal: found. Smaller: `low = mid + 1`. Larger: `high = mid - 1`.
4. Stop when `low > high`.

## Trace: find 23 in `[3, 8, 12, 23, 31]`
| low | high | mid | value |
|---|---|---|---|
| 0 | 4 | 2 | 12 |
| 3 | 4 | 3 | 23 |

## Code Snippet
```python
def linear(a, t):
    return next((i for i, x in enumerate(a) if x == t), -1)
```

## Library Examples (`bisect`)
```python
from bisect import bisect_left, bisect_right, insort

a = [1, 3, 3, 5]
print(bisect_left(a, 3), bisect_right(a, 3))  # 1 3
insort(a, 4)
print(a)                                      # [1, 3, 3, 4, 5]
```

## Practice
Count occurrences of a value in a sorted list using `bisect`.
