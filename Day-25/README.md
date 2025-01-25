# Day 25: Greedy Thinking

## Concept
Take the best local choice at each step. This is correct only for problems where that choice never hurts the final answer.

## Coin Change
Greedy works for coins `{1, 2, 5, 10}` but fails for `{1, 3, 4}` with amount 6:
greedy gives `4+1+1` (3 coins), the best is `3+3` (2 coins).

## Activity Selection
1. Sort by finish time.
2. Pick an activity if its start is at or after the last finish.

Time $O(n \log n)$.

## Code Snippet
```python
amount = 18
for coin in (10, 5, 2, 1):
    count, amount = divmod(amount, coin)
    print(coin, count)
```

## Library Examples
```python
import heapq
from itertools import combinations_with_replacement

jobs = [(4, "b"), (2, "a")]
heapq.heapify(jobs)
print(heapq.heappop(jobs))    # (2, 'a'): earliest finish
print(any(sum(c) == 6 for c in combinations_with_replacement([1, 3, 4], 2)))  # True
```

## Practice
Find another coin set where greedy fails.
