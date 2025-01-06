# Day 06: Accumulators, Counters, Flags and Sentinels

## Concept
| Pattern | Role | Starts at |
|---|---|---|
| Accumulator | Builds a result | 0, 1, `""`, `[]` |
| Counter | Counts events | 0 |
| Flag | Remembers whether something happened | `False` |
| Sentinel | Special value that stops input | e.g. `-1` |

## Steps
1. Initialise before the loop.
2. Check for the sentinel first.
3. Update counters, accumulators and flags.
4. Handle the "no data" case after the loop.

Formula: $average = \frac{accumulator}{counter}$, only when the counter is above 0.

## Code Snippet
```python
total = count = 0
for x in [10, 20, -1, 99]:
    if x == -1:          # sentinel
        break
    total += x
    count += 1
print(total, count)      # 30 2
```

## Library Examples
```python
from itertools import takewhile
from collections import Counter

data = [10, 20, -1, 99]
print(list(takewhile(lambda x: x != -1, data)))  # [10, 20]
print(Counter(x % 2 == 0 for x in data))         # evens vs odds
```

## Practice
Add a flag that records whether any value exceeds 100.
