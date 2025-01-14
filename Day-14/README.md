# Day 14: Elementary Sorting

## Algorithms
| Sort | Idea | Best | Worst | Stable |
|---|---|---|---|---|
| Bubble | Swap adjacent pairs | $O(n)$ with early exit | $O(n^2)$ | Yes |
| Selection | Pick the minimum | $O(n^2)$ | $O(n^2)$ | No |
| Insertion | Insert into sorted prefix | $O(n)$ | $O(n^2)$ | Yes |

## Trace: bubble sort on `[5, 1, 4]`
Pass 1: `[1, 4, 5]`. Pass 2: no swaps, so stop.

## Code Snippet
```python
def insertion(a):
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
```

## Library Examples
```python
from bisect import insort
from functools import cmp_to_key

result = []
for x in [5, 1, 4]:
    insort(result, x)          # insertion sort in spirit
print(result)                  # [1, 4, 5]
print(sorted([5, 1, 4], key=cmp_to_key(lambda a, b: b - a)))  # [5, 4, 1]
```

## Practice
Count the swaps bubble sort makes on a reversed list of 5 items.
