# Day 21: Singly Linked Lists

## Concept
Each node holds data and a reference to the next node.

`head -> [10|*] -> [20|*] -> [30|None]`

| Operation | Cost |
|---|---|
| Insert at head | $O(1)$ |
| Insert at tail (no tail pointer) | $O(n)$ |
| Search | $O(n)$ |

## Reversal Steps
1. Keep `prev = None`, `curr = head`.
2. Save `curr.next`.
3. Point `curr.next` to `prev`.
4. Advance both until `curr` is `None`.

## Code Snippet
```python
class Node:
    def __init__(self, data, nxt=None):
        self.data, self.next = data, nxt
```

## Library Examples
```python
from collections import deque
from itertools import islice

d = deque([10, 30])
d.insert(1, 20)               # deque offers fast end operations
print(list(islice(d, 2)))     # [10, 20]
```

## Practice
Find the middle node using slow and fast pointers.
