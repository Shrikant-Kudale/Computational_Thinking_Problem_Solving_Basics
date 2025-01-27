# Day 27: Modular Design and Edge-Case Testing

## Principles
- One function, one job.
- Return values instead of printing inside logic.
- Validate inputs at the boundary.

## Edge-Case Checklist
Empty input, single item, duplicates, negatives, boundary values, invalid types.

## Arrange, Act, Assert
1. Prepare the input.
2. Call the function.
3. Check the result.

## Code Snippet
```python
import unittest

class TestAbs(unittest.TestCase):
    def test_negative(self):
        self.assertEqual(abs(-3), 3)
```

Run tests with `python solution.py`.

## Library Examples
```python
import math
import statistics

print(math.isclose(0.1 + 0.2, 0.3))     # True: compare floats safely
print(statistics.median([3, 1, 2]))     # 2
```

## Practice
Add tests for a function that checks leap years.
