"""Day 08: Palindromes, anagrams and character frequencies."""
from collections import Counter


def clean(text):
    """Keep only letters and digits, in lowercase."""
    return "".join(ch.lower() for ch in text if ch.isalnum())


def is_palindrome(text):
    """Two-end comparison without building a reversed copy."""
    s = clean(text)
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


def are_anagrams(a, b):
    """Same characters with the same counts."""
    return Counter(clean(a)) == Counter(clean(b))


def first_unique(text):
    """Return the first character that appears exactly once, else None."""
    counts = Counter(text)          # pass 1: count
    for ch in text:                 # pass 2: find in original order
        if counts[ch] == 1:
            return ch
    return None


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))  # True
    print(is_palindrome("Python"))                          # False
    print(are_anagrams("Dormitory", "Dirty room"))          # True
    print(first_unique("swiss"))                            # w
    print(first_unique("aabb"))                             # None

    word_counts = Counter("to be or not to be".split())
    for word, count in sorted(word_counts.items()):
        print(word, count)
    # Expected: be 2, not 1, or 1, to 2
