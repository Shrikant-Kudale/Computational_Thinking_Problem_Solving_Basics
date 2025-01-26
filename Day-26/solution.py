"""Day 26: Memoization and tabulation."""
from functools import lru_cache


@lru_cache(maxsize=None)
def climb_ways(n):
    """Top-down: ways to climb n stairs taking 1 or 2 steps."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return 1
    return climb_ways(n - 1) + climb_ways(n - 2)


def fib_table(n):
    """Bottom-up Fibonacci using two variables."""
    previous, current = 0, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous


def min_coins(amount, coins):
    """Fewest coins to make amount, or -1 if impossible."""
    infinity = amount + 1               # more coins than ever needed
    table = [0] + [infinity] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                table[a] = min(table[a], table[a - coin] + 1)
    return table[amount] if table[amount] != infinity else -1


if __name__ == "__main__":
    print(climb_ways(5))             # 8
    print(climb_ways(30))            # 1346269
    print(fib_table(10))             # 55
    print(min_coins(6, [1, 3, 4]))   # 2  (3 + 3), beats greedy
    print(min_coins(11, [1, 2, 5]))  # 3  (5 + 5 + 1)
    print(min_coins(3, [2]))         # -1
