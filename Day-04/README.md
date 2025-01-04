# Day 04: Dry Runs and Loop Invariants

## Concept
A **dry run** traces variables by hand. A **loop invariant** is a statement that is true before and after every iteration.

## Trace Table: sum of `[3, 5, 2]`
| Step | x | total |
|---|---|---|
| start | - | 0 |
| 1 | 3 | 3 |
| 2 | 5 | 8 |
| 3 | 2 | 10 |

Invariant: `total` equals the sum of the elements processed so far.

## Checking an Invariant
1. **Initialisation:** true before the first iteration.
2. **Maintenance:** if true before an iteration, it stays true after it.
3. **Termination:** when the loop ends, it gives the answer.

## Code Snippet
```python
values = [3, 5, 2]
total = 0
for i, x in enumerate(values):
    total += x
    assert total == sum(values[:i + 1])  # invariant check
```

## Library Examples
```python
from itertools import accumulate
import math

print(list(accumulate([3, 5, 2])))       # [3, 8, 10], the "total" column
print(list(accumulate([3, 5, 2], max)))  # [3, 5, 5]
print(math.fsum([0.1] * 10))             # 1.0
```

## Practice
State the invariant for a loop that finds the minimum of a list.
