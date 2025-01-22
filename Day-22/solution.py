"""Day 22: BST insertion, search and traversals."""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    """Insert key and return the (possibly new) root. Ignores duplicates."""
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def contains(root, key):
    """Follow one path down the tree."""
    while root:
        if key == root.key:
            return True
        root = root.left if key < root.key else root.right
    return False


def traverse(node, order):
    """order is 'pre', 'in' or 'post'."""
    if node is None:
        return []
    left = traverse(node.left, order)
    right = traverse(node.right, order)
    if order == "pre":
        return [node.key] + left + right
    if order == "in":
        return left + [node.key] + right
    return left + right + [node.key]


if __name__ == "__main__":
    root = None
    for value in [50, 30, 70, 20, 40]:
        root = insert(root, value)
    print(traverse(root, "pre"))    # [50, 30, 20, 40, 70]
    print(traverse(root, "in"))     # [20, 30, 40, 50, 70]
    print(traverse(root, "post"))   # [20, 40, 30, 70, 50]
    print(contains(root, 40), contains(root, 60))   # True False
