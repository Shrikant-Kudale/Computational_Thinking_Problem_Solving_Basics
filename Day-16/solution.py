"""Day 16: Factorial, call tracing and Towers of Hanoi."""


def factorial(n):
    """n! for n >= 0."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:                        # base case
        return 1
    return n * factorial(n - 1)       # smaller problem


def traced_fib(n, depth=0):
    """Fibonacci that prints its call tree using indentation."""
    indent = "  " * depth
    print(f"{indent}fib({n})")
    if n < 2:
        return n
    result = traced_fib(n - 1, depth + 1) + traced_fib(n - 2, depth + 1)
    print(f"{indent}fib({n}) returns {result}")
    return result


def hanoi(n, source, spare, target, moves):
    """Move n discs from source to target."""
    if n == 0:
        return moves
    hanoi(n - 1, source, target, spare, moves)   # clear the way
    moves.append((source, target))               # move the largest disc
    hanoi(n - 1, spare, source, target, moves)   # rebuild on top
    return moves


if __name__ == "__main__":
    print(factorial(5))                # 120
    print("answer:", traced_fib(3))    # answer: 2
    steps = hanoi(3, "A", "B", "C", [])
    print(len(steps), "moves")         # 7 moves
    print(steps[:3])
    # Expected: [('A', 'C'), ('A', 'B'), ('C', 'B')]
