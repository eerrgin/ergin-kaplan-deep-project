"""Bidirectional search for an unweighted graph."""
from collections import deque

def distance(start, goal, neighbors):
    if start == goal:
        return 0
    front_a, front_b = {start: 0}, {goal: 0}
    queue_a, queue_b = deque([start]), deque([goal])
    while queue_a and queue_b:
        queue, own, other = (queue_a, front_a, front_b) if len(queue_a) <= len(queue_b) else (queue_b, front_b, front_a)
        node = queue.popleft()
        for nxt in neighbors(node):
            if nxt in own:
                continue
            own[nxt] = own[node] + 1
            if nxt in other:
                return own[nxt] + other[nxt]
            queue.append(nxt)
    return None
