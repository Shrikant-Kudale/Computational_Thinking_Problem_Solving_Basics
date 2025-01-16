# Day 16: Recursion Fundamentals

## Concept
A recursive function calls itself on a smaller input. It needs:
1. A **base case** that stops.
2. A **recursive case** that moves toward the base case.

## Call Stack for `fact(3)`
```text
fact(3) = 3 * fact(2)
              fact(2) = 2 * fact(1)
                            fact(1) = 1
returns: 1 -> 2 -> 6
```

## Formulas
- $n! = n \times (n-1)!$
- $F(n) = F(n-1) + F(n-2)$
- Towers of Hanoi moves: $2^n - 1$

## Code Snippet
```python
def digit_sum(n):
    return n if n < 10 else n % 10 + digit_sum(n // 10)
```

## Library Examples
```python
import math, sys
from functools import lru_cache

print(math.factorial(5))          # 120
print(sys.getrecursionlimit())    # typically 1000

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

## Practice
Draw the recursion tree for `fib(4)`.
