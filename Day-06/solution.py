"""Day 06: One pass over marks using four loop patterns."""

SENTINEL = -1


def summarise(stream):
    """Process marks until the sentinel and return a summary."""
    total = 0              # accumulator
    count = 0              # counter
    passed = 0             # counter
    has_full_marks = False  # flag
    invalid = []           # list accumulator

    for mark in stream:
        if mark == SENTINEL:
            break                      # stop reading
        if not 0 <= mark <= 100:
            invalid.append(mark)
            continue                   # skip bad data
        total += mark
        count += 1
        if mark >= 40:
            passed += 1
        if mark == 100:
            has_full_marks = True

    average = total / count if count else None   # avoid dividing by zero
    return {
        "count": count,
        "total": total,
        "average": average,
        "passed": passed,
        "full_marks": has_full_marks,
        "invalid": invalid,
    }


if __name__ == "__main__":
    marks = [55, 100, 32, 140, 73, SENTINEL, 88]
    for key, value in summarise(marks).items():
        print(f"{key}: {value}")
    # 140 is invalid and 88 comes after the sentinel.
    # Expected: count 4, total 260, average 65.0,
    # passed 3, full_marks True, invalid [140]
