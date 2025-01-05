# Day 05: Conditionals, Guard Clauses and Truth Tables

## Concept
A **guard clause** rejects bad cases early so the main logic stays flat.

## Truth Table
| A | B | A and B | A or B | not A |
|---|---|---|---|---|
| T | T | T | T | F |
| T | F | F | T | F |
| F | T | F | T | T |
| F | F | F | F | T |

## Simplification Rules
- De Morgan: $\lnot(A \land B) = \lnot A \lor \lnot B$
- De Morgan: $\lnot(A \lor B) = \lnot A \land \lnot B$
- Absorption: $A \lor (A \land B) = A$

## Code Snippet
```python
def fee(age, is_student):
    if age < 0:                 # guard clause
        raise ValueError("invalid age")
    if age < 5:
        return 0
    return 50 if is_student else 100
```

## Library Example: generate a truth table
```python
from itertools import product

for a, b in product([True, False], repeat=2):
    print(a, b, (not (a and b)) == ((not a) or (not b)))  # always True
```

## Practice
Simplify `not (marks < 40 or attendance < 75)`.
