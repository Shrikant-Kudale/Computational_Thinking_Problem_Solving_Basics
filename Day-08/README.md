# Day 08: Strings, Palindromes and Frequency Counting

## Concept
Strings are immutable sequences. Methods such as `lower()` return new strings.

## Palindrome Check
1. Keep only letters and digits.
2. Convert to lowercase.
3. Compare characters from both ends moving inward.

Time $O(n)$.

## Anagrams
Two words are anagrams when their character frequencies are equal.

## Code Snippet
```python
def is_palindrome(text):
    s = [c.lower() for c in text if c.isalnum()]
    return s == s[::-1]      # compare with reverse

print(is_palindrome("Never odd or even"))  # True
```

## Library Examples
```python
from collections import Counter

print(Counter("banana"))                        # a:3, n:2, b:1
print(Counter("banana").most_common(1))         # [('a', 3)]
print(Counter("listen") == Counter("silent"))   # True
```

## Practice
Find the first non-repeating character in `"swiss"`.
