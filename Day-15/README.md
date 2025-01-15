# Day 15: Divide and Conquer

## Concept
Divide the problem, solve the parts, combine the results.

## Merge Sort
1. Split in half.
2. Sort each half recursively.
3. Merge two sorted halves.

$T(n) = 2T(n/2) + O(n) = O(n \log n)$

## Quick Sort
1. Choose a pivot.
2. Partition into smaller, equal and larger.
3. Sort the smaller and larger parts.

Average $O(n \log n)$, worst $O(n^2)$ with poor pivots.

## Code Snippet
```python
def quick(a):
    if len(a) <= 1:
        return a
    p = a[len(a) // 2]
    return (quick([x for x in a if x < p])
            + [x for x in a if x == p]
            + quick([x for x in a if x > p]))
```

## Library Example (`heapq.merge`)
```python
from heapq import merge

print(list(merge([1, 4, 9], [2, 3, 10])))  # [1, 2, 3, 4, 9, 10]
```

## Practice
Draw the split tree for `[8, 3, 5, 1]`.
