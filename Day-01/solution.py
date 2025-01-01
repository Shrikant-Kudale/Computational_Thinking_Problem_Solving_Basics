"""Day 01: Four pillars applied to a canteen bill."""
from collections import Counter

# Abstraction: the menu keeps only what matters for billing (name -> price).
MENU = {"tea": 10, "idli": 30, "dosa": 50, "juice": 40}


def count_items(order):
    """Decomposition step 1: count how many times each item was ordered."""
    return Counter(order)


def line_total(item, quantity):
    """Pattern recognition: every bill line is price times quantity."""
    return MENU[item] * quantity


def unknown_items(order):
    """Return the items that are not on the menu."""
    return [item for item in order if item not in MENU]


def make_bill(order):
    """Algorithm: validate, count, price each line, then add up."""
    missing = unknown_items(order)
    if missing:
        raise ValueError(f"Not on menu: {missing}")

    lines = []
    total = 0
    # sorted() gives a predictable printing order
    for item, qty in sorted(count_items(order).items()):
        cost = line_total(item, qty)
        lines.append((item, qty, cost))
        total += cost
    return lines, total


if __name__ == "__main__":
    # Sample input: tea twice, dosa once
    sample = ["tea", "dosa", "tea"]
    bill_lines, grand_total = make_bill(sample)
    for name, qty, cost in bill_lines:
        print(f"{name} x {qty} = {cost}")
    print("Total:", grand_total)
    # Expected output:
    # dosa x 1 = 50
    # tea x 2 = 20
    # Total: 70
