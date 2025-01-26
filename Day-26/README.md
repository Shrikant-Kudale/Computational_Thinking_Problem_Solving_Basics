# Day 26: Introduction to Dynamic Programming

## When It Applies
- Overlapping subproblems
- Optimal substructure

## Two Styles
| Style | Direction | Tool |
|---|---|---|
| Memoization | Top-down | Cache |
| Tabulation | Bottom-up | Table |

## Recurrences
- Stairs (1 or 2 steps): $W(n) = W(n-1) + W(n-2)$, $W(0)=W(1)=1$
- Min coins: $C(a) = 1 + \min_{c \le a} C(a-c)$, $C(0)=0$

## Code Snippet
```python
memo = {}
def fib(n):
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]
```

## Library Example (`functools.lru_cache`)
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def ways(n):
    return 1 if n < 2 else ways(n - 1) + ways(n - 2)

print(ways(10))            # 89
print(ways.cache_info())   # hits and misses
```

## Practice
Allow steps of 1, 2 or 3 and update the recurrence.
