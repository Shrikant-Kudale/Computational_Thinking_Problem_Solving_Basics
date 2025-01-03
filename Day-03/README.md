# Day 03: Number Systems and Bitwise Basics

## Concept
A base-$b$ number has place values $b^0, b^1, b^2, \dots$

$value = \sum d_i \times b^i$

Example: $1011_2 = 8 + 0 + 2 + 1 = 11_{10}$

## Decimal to Base b
1. Divide the number by `b`.
2. Record the remainder.
3. Repeat with the quotient until it is 0.
4. Read remainders from bottom to top.

## Bitwise Operators
| Operator | Meaning | `6 ? 3` |
|---|---|---|
| `&` | AND | 2 |
| `\|` | OR | 7 |
| `^` | XOR | 5 |
| `<<` | Left shift | 48 |
| `>>` | Right shift | 0 |

## Code Snippet
```python
n = 40
print(n > 0 and n & (n - 1) == 0)   # power of two? False
print(bin(n), oct(n), hex(n))       # 0b101000 0o50 0x28
print(int("101000", 2))             # 40
```

## Library Examples
```python
import math
from functools import reduce
from operator import xor

print(math.log2(1024))              # 10.0
print(reduce(xor, [4, 1, 2, 1, 2])) # 4, the unpaired value
```

## Practice
Convert $255_{10}$ to binary and hexadecimal by hand.
