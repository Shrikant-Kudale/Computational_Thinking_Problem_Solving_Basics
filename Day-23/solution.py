"""Day 23: Top-K elements and a priority task queue."""
import heapq


def top_k(values, k):
    """The k largest values, largest first."""
    if k <= 0:
        return []
    heap = []
    for value in values:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)        # drop the smallest
    return sorted(heap, reverse=True)


def process_tasks(tasks):
    """tasks: (priority, name). Lower number means more urgent."""
    queue = []
    for order, (priority, name) in enumerate(tasks):
        # order breaks ties so equal priorities stay first-come first-served
        heapq.heappush(queue, (priority, order, name))
    done = []
    while queue:
        _, _, name = heapq.heappop(queue)
        done.append(name)
    return done


if __name__ == "__main__":
    scores = [72, 95, 61, 88, 99, 54]
    print(top_k(scores, 3))     # [99, 95, 88]
    print(top_k(scores, 0))     # []

    jobs = [
        (3, "email"),
        (1, "server down"),
        (2, "bug fix"),
        (1, "security patch"),
    ]
    print(process_tasks(jobs))
    # ['server down', 'security patch', 'bug fix', 'email']
