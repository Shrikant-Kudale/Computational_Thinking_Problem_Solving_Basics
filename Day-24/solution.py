"""Day 24: Build a graph, then run BFS and DFS."""
from collections import defaultdict, deque


def build_graph(edges):
    """Undirected adjacency list."""
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    return graph


def to_matrix(graph):
    """Adjacency matrix with nodes in sorted order."""
    nodes = sorted(graph)
    return nodes, [[int(b in graph[a]) for b in nodes] for a in nodes]


def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)       # mark when queued
                queue.append(neighbour)
    return order


def dfs(graph, node, visited=None, order=None):
    visited = set() if visited is None else visited
    order = [] if order is None else order
    visited.add(node)
    order.append(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited, order)
    return order


if __name__ == "__main__":
    g = build_graph([("A", "B"), ("A", "C"), ("B", "D"), ("C", "D")])
    print(bfs(g, "A"))     # ['A', 'B', 'C', 'D']
    print(dfs(g, "A"))     # ['A', 'B', 'D', 'C']
    names, matrix = to_matrix(g)
    print(names)           # ['A', 'B', 'C', 'D']
    print(matrix[0])       # [0, 1, 1, 0]
