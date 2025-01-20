"""Day 20: Round-robin scheduling with a deque."""
from collections import deque


def round_robin(tasks, quantum):
    """tasks is a list of (name, time). Returns the timeline and finish times."""
    if quantum <= 0:
        raise ValueError("quantum must be positive")
    queue = deque(tasks)
    clock = 0
    timeline = []
    finished = {}
    while queue:
        name, remaining = queue.popleft()     # front of the line
        run = min(quantum, remaining)
        timeline.append((name, clock, clock + run))
        clock += run
        if remaining > run:
            queue.append((name, remaining - run))   # back of the line
        else:
            finished[name] = clock
    return timeline, finished


def generate_binary(n):
    """First n binary numbers produced in FIFO order."""
    queue = deque(["1"])
    output = []
    for _ in range(n):
        current = queue.popleft()
        output.append(current)
        queue.append(current + "0")
        queue.append(current + "1")
    return output


if __name__ == "__main__":
    jobs = [("A", 5), ("B", 2), ("C", 3)]
    timeline, finished = round_robin(jobs, quantum=2)
    for name, start, end in timeline:
        print(f"{name}: {start}-{end}")
    print(finished)            # {'B': 4, 'C': 9, 'A': 10}
    print(generate_binary(5))  # ['1', '10', '11', '100', '101']
