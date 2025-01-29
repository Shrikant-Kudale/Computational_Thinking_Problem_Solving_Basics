# Day 29: Mini-Project 1, Student Gradebook

## Goal
Store marks, compute GPA and rank students from a small command-line menu.

## Formula
$GPA = \frac{\sum credit_i \times point_i}{\sum credit_i}$

| Marks | Points |
|---|---|
| 90+ | 10 |
| 80-89 | 9 |
| 70-79 | 8 |
| 60-69 | 7 |
| 50-59 | 6 |
| 40-49 | 5 |
| below 40 | 0 |

## Design
1. Decompose: grading, GPA, ranking, interface.
2. Data: `{name: {course: marks}}`

## Code Snippet
```python
from bisect import bisect_right
points = [0, 5, 6, 7, 8, 9, 10][bisect_right([40, 50, 60, 70, 80, 90], 85)]
print(points)   # 9
```

## Library Examples
```python
import heapq
from collections import Counter

gpas = {"Asha": 9.1, "Ravi": 8.2}
print(heapq.nlargest(1, gpas, key=gpas.get))   # ['Asha']
print(Counter(["A", "B", "A"]))                # grade distribution
```

Run: `python solution.py` for a demo, or `python solution.py --menu`.
