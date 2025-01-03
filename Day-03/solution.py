"""Day 03: Base conversion by repeated division, plus bit tricks."""

DIGITS = "0123456789ABCDEF"


def to_base(number, base):
    """Convert a non-negative integer to a string in base 2..16."""
    if not 2 <= base <= 16:
        raise ValueError("base must be between 2 and 16")
    if number < 0:
        raise ValueError("number must be non-negative")
    if number == 0:
        return "0"
    remainders = []
    while number > 0:
        number, rem = divmod(number, base)   # quotient and remainder
        remainders.append(DIGITS[rem])
    return "".join(reversed(remainders))     # read bottom to top


def from_base(text, base):
    """Convert back to decimal using Horner's method."""
    value = 0
    for ch in text.upper():
        value = value * base + DIGITS.index(ch)
    return value


def count_set_bits(number):
    """Count 1-bits: n & (n - 1) removes the lowest set bit."""
    count = 0
    while number:
        number &= number - 1
        count += 1
    return count


if __name__ == "__main__":
    n = 202
    for base in (2, 8, 16):
        text = to_base(n, base)
        print(f"base {base}: {text} -> {from_base(text, base)}")
    print("set bits:", count_set_bits(n))
    # Expected output:
    # base 2: 11001010 -> 202
    # base 8: 312 -> 202
    # base 16: CA -> 202
    # set bits: 4
