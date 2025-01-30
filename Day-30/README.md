# Day 30: Mini-Project 2, Campus Library Simulator

## Goal
Search books, check them out and return them.

## Design
| Data | Structure | Why |
|---|---|---|
| Books by ID | `dict` | Fast lookup |
| Loans | `dict` ID to student | Who holds what |
| Waiting list | `deque` per book | Fair FIFO order |

## Checkout Logic
1. Reject unknown IDs.
2. If free, lend it.
3. Otherwise join the waiting list once.
4. On return, lend to the next in line.

## Code Snippet
```python
query = "python"
titles = ["Python Basics", "Data Structures"]
print([t for t in titles if query in t.lower()])
```

## Library Examples
```python
from bisect import bisect_left
from collections import defaultdict, deque

titles = ["Algorithms", "Networks", "Python"]
print(bisect_left(titles, "Networks"))   # 1
waiting = defaultdict(deque)
waiting[101].append("Asha")
print(waiting[101].popleft())            # Asha
```

## Practice
Limit each student to two books.
