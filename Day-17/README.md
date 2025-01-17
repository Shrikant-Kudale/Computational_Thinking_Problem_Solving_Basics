# Day 17: Backtracking

## Concept
**Choose, explore, un-choose.** Build a partial answer and undo the last step before trying the next option.

## Counts
- Subsets of `n` items: $2^n$
- Permutations of `n` distinct items: $n!$

## Subset Decision Tree for `[1, 2]`
```text
          []
     take 1 / skip 1
      [1]          []
     /   \        /   \
  [1,2]  [1]    [2]    []
```

## Code Snippet
```python
path.append(item)    # choose
explore()
path.pop()           # un-choose
```

## Library Examples (`itertools`)
```python
from itertools import permutations, combinations, chain

items = [1, 2, 3]
print(list(permutations(items)))                  # 6 tuples
subsets = chain.from_iterable(combinations(items, r) for r in range(4))
print(list(subsets))                              # 8 subsets
```

## Practice
Generate all binary strings of length 3.
