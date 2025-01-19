# Day 19: Stacks

## Concept
Last In, First Out. `append` pushes and `pop` removes the top, both amortised $O(1)$.

## Balanced Parentheses
1. Push opening brackets.
2. On a closing bracket, the top must match.
3. At the end the stack must be empty.

## Postfix Evaluation: `3 4 + 2 *`
| Token | Stack |
|---|---|
| 3 | [3] |
| 4 | [3, 4] |
| + | [7] |
| 2 | [7, 2] |
| * | [14] |

## Code Snippet
```python
stack = []
stack.append(1)
stack.append(2)
print(stack.pop())   # 2
```

## Library Examples
```python
import math, operator
from collections import deque

ops = {"+": operator.add, "*": operator.mul}
print(ops["+"](3, 4))        # 7
s = deque([1, 2]); s.pop()   # deque also works as a stack
print(math.prod(s))          # 1
```

## Practice
Reverse a string using a stack.
