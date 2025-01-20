# Day 20: Queues and Deques

## Concept
First In, First Out. A `deque` adds and removes at both ends in $O(1)$. `list.pop(0)` is $O(n)$.

## Round-Robin Scheduling
1. Take the task at the front.
2. Run it for at most one time slice (quantum).
3. If work remains, put it at the back.

## Code Snippet
```python
from collections import deque

q = deque(["A", "B"])
q.append("C")
print(q.popleft())   # A
```

## Library Examples (`collections.deque`)
```python
from collections import deque

d = deque([1, 2, 3])
d.appendleft(0)
d.rotate(1)
print(d)                       # deque([3, 0, 1, 2])
recent = deque(maxlen=2)
recent.extend([1, 2, 3])
print(recent)                  # keeps 2, 3
```

## Practice
Simulate a print queue with three documents.
