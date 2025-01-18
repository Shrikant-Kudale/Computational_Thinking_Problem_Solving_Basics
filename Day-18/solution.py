"""Day 18: Fast lookups with dicts and sets."""
from collections import defaultdict


def two_sum(values, target):
    """Indices of two values adding to target, else None."""
    seen = {}                          # value -> index
    for i, x in enumerate(values):
        need = target - x
        if need in seen:
            return seen[need], i
        seen[x] = i
    return None


def group_anagrams(words):
    """Words with the same sorted letters share a key."""
    groups = defaultdict(list)
    for word in words:
        key = "".join(sorted(word))
        groups[key].append(word)
    return list(groups.values())


def first_duplicate(values):
    """First value that is seen a second time, else None."""
    seen = set()
    for value in values:
        if value in seen:
            return value
        seen.add(value)
    return None


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 18))        # (1, 2)
    print(two_sum([1, 2], 10))                # None
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    print(first_duplicate([5, 1, 3, 1, 5]))   # 1
    cse = {"Asha", "Ravi", "Meena"}
    club = {"Ravi", "John"}
    print(cse & club)                         # {'Ravi'}
