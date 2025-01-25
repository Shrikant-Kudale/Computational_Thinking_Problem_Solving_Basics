"""Day 25: Greedy coin change and activity selection."""


def greedy_change(amount, coins):
    """Use the largest coin first. Returns None if it gets stuck."""
    if amount < 0:
        raise ValueError("amount must be non-negative")
    used = []
    for coin in sorted(coins, reverse=True):
        while amount >= coin:
            amount -= coin
            used.append(coin)
    return used if amount == 0 else None


def select_activities(activities):
    """activities: (name, start, finish). Pick the most non-overlapping ones."""
    chosen = []
    last_finish = float("-inf")
    # earliest finishing activity leaves the most room for others
    for name, start, finish in sorted(activities, key=lambda a: a[2]):
        if start >= last_finish:
            chosen.append(name)
            last_finish = finish
    return chosen


if __name__ == "__main__":
    print(greedy_change(78, [1, 2, 5, 10, 20, 50]))
    # [50, 20, 5, 2, 1]
    print(greedy_change(6, [1, 3, 4]))
    # [4, 1, 1] -> not optimal: [3, 3] is better
    print(greedy_change(3, [2]))     # None

    events = [
        ("Quiz", 9, 11),
        ("Seminar", 10, 12),
        ("Lab", 11, 13),
        ("Sports", 12, 16),
        ("Club", 13, 14),
    ]
    print(select_activities(events))   # ['Quiz', 'Lab', 'Club']
