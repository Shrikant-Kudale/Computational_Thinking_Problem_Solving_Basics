"""Day 31: Maze shortest path and expense settlement."""
from collections import deque


def solve_maze(maze):
    """Shortest path from S to E as a list of (row, col), else None."""
    start = next(((r, row.index("S")) for r, row in enumerate(maze) if "S" in row), None)
    if start is None:
        return None
    parent = {start: None}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if maze[r][c] == "E":
            path, node = [], (r, c)
            while node is not None:          # walk back to the start
                path.append(node)
                node = parent[node]
            return path[::-1]
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            inside = 0 <= nr < len(maze) and 0 <= nc < len(maze[nr])
            if inside and maze[nr][nc] != "#" and (nr, nc) not in parent:
                parent[(nr, nc)] = (r, c)
                queue.append((nr, nc))
    return None


def settle(paid):
    """paid: name -> amount in whole paise. Returns (payer, receiver, amount)."""
    if not paid:
        return []
    share, extra = divmod(sum(paid.values()), len(paid))
    balance = {}
    for i, name in enumerate(sorted(paid)):
        # the first 'extra' people owe one extra paisa
        balance[name] = paid[name] - share - (1 if i < extra else 0)
    debtors = [[n, -b] for n, b in balance.items() if b < 0]
    creditors = [[n, b] for n, b in balance.items() if b > 0]
    transfers = []
    while debtors and creditors:
        amount = min(debtors[0][1], creditors[0][1])
        transfers.append((debtors[0][0], creditors[0][0], amount))
        for group in (debtors, creditors):
            group[0][1] -= amount
            if group[0][1] == 0:
                group.pop(0)
    return transfers


if __name__ == "__main__":
    maze = ["S..", "##.", "E.."]
    path = solve_maze(maze)
    print(path)             # (0,0) (0,1) (0,2) (1,2) (2,2) (2,1) (2,0)
    print(len(path) - 1)    # 6 moves
    print(settle({"Asha": 90000, "Ravi": 30000, "John": 0}))
    # [('John', 'Asha', 40000), ('Ravi', 'Asha', 10000)]
