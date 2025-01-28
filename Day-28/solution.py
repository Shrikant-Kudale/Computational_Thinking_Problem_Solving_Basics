"""Day 28: Count basic operations to see growth rates."""


def linear_steps(n):
    steps = 0
    for _ in range(n):
        steps += 1
    return steps


def log_steps(n):
    """Halve n until it reaches 1."""
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps


def quadratic_steps(n):
    steps = 0
    for _ in range(n):
        for _ in range(n):
            steps += 1
    return steps


def pair_steps(n):
    """Inner loop shrinks, giving n(n-1)/2 which is still O(n^2)."""
    steps = 0
    for i in range(n):
        for _ in range(i + 1, n):
            steps += 1
    return steps


if __name__ == "__main__":
    print(f"{'n':>5} {'log':>5} {'n':>6} {'pairs':>8} {'n^2':>8}")
    for n in (8, 64, 512):
        print(f"{n:>5} {log_steps(n):>5} {linear_steps(n):>6} "
              f"{pair_steps(n):>8} {quadratic_steps(n):>8}")
    # Expected rows (n, log, linear, pairs, square):
    # 8,   3, 8,   28,     64
    # 64,  6, 64,  2016,   4096
    # 512, 9, 512, 130816, 262144
