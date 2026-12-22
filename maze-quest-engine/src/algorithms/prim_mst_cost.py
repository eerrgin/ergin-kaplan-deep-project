"""Compute the total weight of a minimum spanning tree."""
from heapq import heappop, heappush

def minimum_cost(graph, start):
    if start not in graph:
        return 0
    seen, heap, total = set(), [(0, start)], 0
    while heap:
        weight, node = heappop(heap)
        if node in seen:
            continue
        seen.add(node)
        total += weight
        for nxt, edge_weight in graph[node]:
            if nxt not in seen:
                heappush(heap, (edge_weight, nxt))
    if len(seen) != len(graph):
        raise ValueError("graph is disconnected")
    return total
