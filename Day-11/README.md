# Day 11: Sliding Window Basics

## Concept
A window is a contiguous block. Update it incrementally instead of recomputing it.

## Fixed Window (size k)
1. Sum the first `k` items.
2. Slide: `window += a[i] - a[i-k]`
3. Track the best value.

## Variable Window
1. Expand the right end.
2. While the condition breaks, shrink from the left.
3. Record the answer.

Both run in $O(n)$. The shrinking-sum method needs non-negative values.

## Code Snippet
```python
def max_k(a, k):
    w = best = sum(a[:k])
    for i in range(k, len(a)):
        w += a[i] - a[i - k]   # add new, drop old
        best = max(best, w)
    return best
```

## Library Examples
```python
from collections import deque

window = deque(maxlen=3)   # old items drop automatically
for x in [1, 2, 3, 4]:
    window.append(x)
    print(list(window))
```

## Practice
Find the longest substring without repeated characters.
