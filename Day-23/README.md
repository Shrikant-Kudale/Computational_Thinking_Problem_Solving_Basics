# Day 23: Priority Queues and Heaps

## Concept
A **min-heap** keeps the smallest item at index 0. Children of index `i` are at $2i+1$ and $2i+2$.

| Operation | Cost |
|---|---|
| Push / pop | $O(\log n)$ |
| Peek | $O(1)$ |
| Heapify | $O(n)$ |

## Top-K Largest
1. Keep a min-heap of size `k`.
2. Push each item.
3. If size exceeds `k`, pop the smallest.

Total $O(n \log k)$.

## Code Snippet
```python
import heapq
h = [5, 1, 4]
heapq.heapify(h)
print(heapq.heappop(h))   # 1
```

## Library Examples (`heapq`)
```python
import heapq

data = [7, 2, 9, 4]
print(heapq.nlargest(2, data))    # [9, 7]
print(heapq.nsmallest(2, data))   # [2, 4]
max_heap = [-x for x in data]     # negate for max-heap behaviour
heapq.heapify(max_heap)
print(-max_heap[0])               # 9
```

## Practice
Find the 3rd largest number in a list.
