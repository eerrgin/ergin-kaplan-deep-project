"""A-star pathfinding with a caller-supplied heuristic."""
from heapq import heappop, heappush

def solve(start, goal, neighbors, heuristic, cost=lambda a, b: 1):
    frontier = [(heuristic(start, goal), 0, start)]
    came_from = {}
    best = {start: 0}
    while frontier:
        _, spent, node = heappop(frontier)
        if spent != best[node]:
            continue
        if node == goal:
            path = [node]
            while node in came_from:
                node = came_from[node]
                path.append(node)
            return list(reversed(path))
        for nxt in neighbors(node):
            candidate = spent + cost(node, nxt)
            if candidate < best.get(nxt, float("inf")):
                best[nxt] = candidate
                came_from[nxt] = node
                heappush(frontier, (candidate + heuristic(nxt, goal), candidate, nxt))
    return None
