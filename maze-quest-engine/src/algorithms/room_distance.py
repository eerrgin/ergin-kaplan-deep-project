"""Compute shortest room-hop distances using BFS."""
from collections import deque

def distances(graph, start):
    result = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph.get(node, ()):
            if nxt not in result:
                result[nxt] = result[node] + 1
                queue.append(nxt)
    return result
