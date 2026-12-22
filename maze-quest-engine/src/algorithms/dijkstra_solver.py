"""Dijkstra shortest path for non-negative movement costs."""
from heapq import heappop, heappush

def solve(start, goal, neighbors, cost):
    distances = {start: 0}
    previous = {}
    heap = [(0, start)]
    while heap:
        distance, node = heappop(heap)
        if distance != distances[node]:
            continue
        if node == goal:
            path = [node]
            while node in previous:
                node = previous[node]
                path.append(node)
            return list(reversed(path)), distance
        for nxt in neighbors(node):
            weight = cost(node, nxt)
            if weight < 0:
                raise ValueError("edge costs must be non-negative")
            candidate = distance + weight
            if candidate < distances.get(nxt, float("inf")):
                distances[nxt] = candidate
                previous[nxt] = node
                heappush(heap, (candidate, nxt))
    return None
