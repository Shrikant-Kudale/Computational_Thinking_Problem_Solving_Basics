# Day 07: GCD, LCM and the Sieve of Eratosthenes

## Concepts and Formulas
- Euclid: $\gcd(a, b) = \gcd(b, a \bmod b)$, with $\gcd(a, 0) = a$
- $\mathrm{lcm}(a, b) = \frac{|a \times b|}{\gcd(a, b)}$
- Sieve: cross out multiples of each prime up to $\sqrt{n}$

## Trace: gcd(48, 18)
`(48, 18) -> (18, 12) -> (12, 6) -> (6, 0)`, so the answer is 6.

## Sieve Steps
1. Assume every number from 2 to `n` is prime.
2. For each prime `p` with `p * p <= n`, mark `p*p, p*p+p, ...`
3. Unmarked numbers are prime.

Time: $O(n \log \log n)$

## Code Snippet
```python
def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)
```

## Library Examples
```python
import math

print(math.gcd(48, 18))    # 6
print(math.lcm(4, 6))      # 12 (Python 3.9+)
print(math.isqrt(50))      # 7
```

## Practice
Find all primes below 50 by hand using the sieve.
