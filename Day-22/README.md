# Day 22: Trees and Binary Search Trees

## BST Property
For every node: left subtree values < node < right subtree values.

## Traversals
| Order | Visit sequence |
|---|---|
| Preorder | Node, Left, Right |
| Inorder | Left, Node, Right (sorted for a BST) |
| Postorder | Left, Right, Node |

```text
      50
     /  \
   30    70
  /  \
 20  40
```

Search and insert cost $O(h)$, where `h` is the height.

## Code Snippet
```python
def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))
```

## Library Examples
```python
from bisect import insort
import math

keys = []
for k in [50, 30, 70]:
    insort(keys, k)                 # a sorted-list alternative
print(keys)                         # [30, 50, 70]
print(math.ceil(math.log2(7 + 1)))  # 3: minimum height for 7 nodes
```

## Practice
Insert 60 and 80 into the tree above and list the inorder result.
