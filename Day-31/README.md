# Day 31: Capstone, Maze Pathfinding and Expense Splitter

## Part A: Maze (BFS)
`S` start, `E` exit, `#` wall.
1. Locate `S`.
2. BFS over four neighbours, storing each cell's parent.
3. When `E` is reached, walk parents backwards.

BFS gives a shortest path: $O(R \times C)$.

## Part B: Expense Splitter
1. $balance = paid - fair\ share$
2. Debtors pay creditors until balances reach zero.

Work in **paise or cents (integers)** to avoid rounding errors. This greedy settlement is simple but does not guarantee the fewest transfers in every case.

## Code Snippet
```python
share, extra = divmod(1000, 3)
print(share, extra)    # 333 1
```

## Library Examples
```python
from collections import deque
from itertools import product
import heapq

print(list(product((0, 1), repeat=2)))     # grid coordinates
q = deque([(0, 0)])
h = [(-500, "Asha"), (-200, "Ravi")]
heapq.heapify(h)
print(heapq.heappop(h))                    # largest amount first
```

## Review
This capstone uses decomposition, graphs, queues, greedy choice and testing ideas.
