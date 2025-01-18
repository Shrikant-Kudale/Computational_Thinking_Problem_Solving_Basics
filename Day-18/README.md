# Day 18: Hashing, Dictionaries and Sets

## Concept
A hash function maps a key to a bucket, giving **average** $O(1)$ lookup. The worst case is $O(n)$ when many keys collide.

| Need | Structure |
|---|---|
| Membership test | `set` |
| Key to value | `dict` |
| Key to group | `defaultdict(list)` |

## Two Sum Steps
1. For each value `x`, compute `need = target - x`.
2. If `need` was seen, return both indices.
3. Otherwise remember `x`.

## Code Snippet
```python
seen = set()
for x in [4, 7, 4]:
    if x in seen:
        print("duplicate", x)
    seen.add(x)
```

## Library Examples (`collections.defaultdict`)
```python
from collections import defaultdict

groups = defaultdict(list)
for name, branch in [("Asha", "CSE"), ("Ravi", "ECE"), ("Meena", "CSE")]:
    groups[branch].append(name)
print(dict(groups))
```

## Practice
Find the common elements of two lists using sets.
