# Day 28: Big-O Estimation

## Concept
Big-O describes how cost grows as input size `n` grows.

| Complexity | Example | Steps for n = 1024 |
|---|---|---|
| $O(1)$ | Index access | 1 |
| $O(\log n)$ | Binary search | about 10 |
| $O(n)$ | Linear scan | 1024 |
| $O(n \log n)$ | Merge sort | about 10240 |
| $O(n^2)$ | All pairs | about 1 million |

## Rules
1. Sequential blocks add; keep the largest term.
2. Nested loops multiply.
3. Drop constants.
4. Count extra memory for space complexity.

## Code Snippet
```python
for i in range(n):          # n times
    for j in range(n):      # n times each
        pass                # O(n^2)
```

## Library Examples
```python
import math
import timeit

print(math.log2(1024))                                    # 10.0
print(timeit.timeit("999 in s", "s=set(range(1000))", number=1000))
```

Timings vary by machine.

## Practice
What is the complexity of a loop that doubles `i` until it reaches `n`?
