"""Day 04: Print trace tables and assert loop invariants."""


def traced_max(values):
    """Find the maximum while recording each step."""
    if not values:
        raise ValueError("values must not be empty")
    best = values[0]
    trace = [(0, values[0], best)]
    for i in range(1, len(values)):
        if values[i] > best:
            best = values[i]
        # Invariant: best is the largest of values[0..i]
        assert best == max(values[: i + 1])
        trace.append((i, values[i], best))
    return best, trace


def traced_reverse_number(n):
    """Reverse the digits of a non-negative integer with a trace."""
    reversed_n = 0
    trace = []
    while n > 0:
        digit = n % 10                      # take last digit
        reversed_n = reversed_n * 10 + digit
        n //= 10                            # drop last digit
        trace.append((digit, n, reversed_n))
    return reversed_n, trace


def print_table(header, rows):
    """Print rows as a simple aligned table."""
    print(" | ".join(f"{h:>6}" for h in header))
    for row in rows:
        print(" | ".join(f"{cell:>6}" for cell in row))


if __name__ == "__main__":
    answer, steps = traced_max([4, 9, 2, 11])
    print_table(("i", "value", "best"), steps)
    print("max =", answer)          # max = 11

    number, steps = traced_reverse_number(472)
    print_table(("digit", "n", "rev"), steps)
    print("reversed =", number)     # reversed = 274
    # Trace for 472: (2, 47, 2) -> (7, 4, 27) -> (4, 0, 274)
