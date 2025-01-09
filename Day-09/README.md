# Day 09: 1D Arrays and Prefix Sums

## Concept
A prefix array stores running totals so any range sum takes $O(1)$.

$P[0] = 0,\quad P[i+1] = P[i] + a[i]$

$sum(l..r) = P[r+1] - P[l]$

## Example
`a = [2, 4, 1, 5]` gives `P = [0, 2, 6, 7, 12]`.
Sum of indices 1..3 is `12 - 2 = 10`.

## Cost
| Method | Build | Each query |
|---|---|---|
| Direct loop | - | $O(n)$ |
| Prefix sum | $O(n)$ | $O(1)$ |

## Code Snippet
```python
def build(a):
    p = [0]
    for x in a:
        p.append(p[-1] + x)
    return p
```

## Library Examples
```python
from itertools import accumulate
from bisect import bisect_left

p = list(accumulate([2, 4, 1, 5], initial=0))
print(p)                   # [0, 2, 6, 7, 12]
print(bisect_left(p, 7))   # 3: first 3 items reach a total of 7
```

`bisect` works here because all values are non-negative, so `p` is sorted.

## Practice
Find an index where the left sum equals the right sum.
