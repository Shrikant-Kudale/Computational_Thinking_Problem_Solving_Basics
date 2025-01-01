# Day 01: Four Pillars of Computational Thinking

## Concept
Computational thinking is a way of shaping a problem so that a computer (or a careful person) can solve it.

| Pillar | Question to ask | Canteen billing example |
|---|---|---|
| Decomposition | What smaller parts exist? | Take order, price items, total, pay |
| Pattern recognition | What repeats? | Every item is `price x quantity` |
| Abstraction | What can I ignore? | Plate colour does not affect the bill |
| Algorithm | What exact steps solve it? | Loop over items and add line totals |

## Step-by-Step Logic
1. Write the problem in one sentence.
2. List inputs and outputs.
3. Split into sub-tasks.
4. Spot repetition and turn it into a loop or function.

Formula: $total = \sum_{i=1}^{n} price_i \times qty_i$

## Code Snippet
```python
def line_total(price, qty):      # pattern: same rule for every item
    return price * qty

order = [(20, 2), (35, 1)]       # abstraction: keep only price and quantity
print(sum(line_total(p, q) for p, q in order))  # 75
```

## Library Examples
```python
import math
from collections import Counter

print(math.prod([2, 3, 4]))                  # 24
print(Counter(["tea", "idli", "tea"]))       # counts repeated patterns
```

## Practice
Decompose "calculate attendance percentage for a class" into four sub-tasks.
