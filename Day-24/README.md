# Day 24: Graphs, BFS and DFS

## Representations
| Form | Space | Edge check |
|---|---|---|
| Adjacency list | $O(V+E)$ | $O(degree)$ |
| Adjacency matrix | $O(V^2)$ | $O(1)$ |

## Traversals
- **BFS:** uses a queue and explores level by level. Gives shortest paths in unweighted graphs.
- **DFS:** uses recursion or a stack and goes deep first.

Both are $O(V+E)$ with adjacency lists.

## Code Snippet
```python
graph = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}
```

## Library Examples
```python
from collections import defaultdict, deque

g = defaultdict(list)
for u, v in [("A", "B"), ("A", "C")]:
    g[u].append(v)
    g[v].append(u)
q = deque(["A"])
print(q.popleft(), g["A"])    # A ['B', 'C']
```

## Practice
Count the connected components of a graph.
