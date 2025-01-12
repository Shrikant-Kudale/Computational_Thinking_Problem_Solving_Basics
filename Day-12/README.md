# Day 12: 2D Matrices

## Concept
A matrix is a list of rows. Element `m[r][c]` has row `r` and column `c`.

## Key Ideas
- Row-wise traversal: outer loop over rows, inner over columns.
- Transpose: $T[c][r] = M[r][c]$
- Spiral walk: keep four boundaries (top, bottom, left, right) and shrink them.
- Neighbours: use direction pairs `(-1,0), (1,0), (0,-1), (0,1)`.

Visiting every cell costs $O(R \times C)$.

## Code Snippet
```python
grid = [[0] * 3 for _ in range(2)]   # correct: independent rows
# [[0] * 3] * 2 would repeat the SAME row object
```

## Library Examples
```python
from itertools import product, chain

m = [[1, 2, 3], [4, 5, 6]]
print(list(zip(*m)))                         # [(1, 4), (2, 5), (3, 6)]
print(list(chain.from_iterable(m)))          # [1, 2, 3, 4, 5, 6]
print(list(product(range(2), range(2))))     # all (row, col) pairs
```

## Practice
Rotate a square matrix 90 degrees clockwise.
