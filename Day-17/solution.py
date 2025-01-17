"""Day 17: Subsets and permutations by backtracking."""
from itertools import permutations as std_permutations


def subsets(items):
    """All subsets, using a take-or-skip decision per item."""
    result, path = [], []

    def explore(index):
        if index == len(items):
            result.append(path.copy())   # store a snapshot
            return
        path.append(items[index])        # choose
        explore(index + 1)
        path.pop()                       # un-choose
        explore(index + 1)               # skip

    explore(0)
    return result


def permutations(items):
    """All orderings of distinct items."""
    result, path = [], []
    used = [False] * len(items)

    def explore():
        if len(path) == len(items):
            result.append(path.copy())
            return
        for i, item in enumerate(items):
            if not used[i]:
                used[i] = True
                path.append(item)
                explore()
                path.pop()
                used[i] = False

    explore()
    return result


if __name__ == "__main__":
    print(subsets([1, 2]))             # [[1, 2], [1], [2], []]
    ours = permutations(["a", "b", "c"])
    print(len(ours), ours[:2])         # 6 [['a', 'b', 'c'], ['a', 'c', 'b']]
    library = [list(p) for p in std_permutations("abc")]
    print(ours == library)             # True
