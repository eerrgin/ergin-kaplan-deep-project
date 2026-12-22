"""Bellman-Ford shortest paths with negative-cycle detection."""
def shortest_paths(vertices, edges, source):
    distance = {v: float("inf") for v in vertices}
    distance[source] = 0
    for _ in range(max(0, len(distance)-1)):
        changed = False
        for left, right, weight in edges:
            if distance[left] != float("inf") and distance[left] + weight < distance[right]:
                distance[right] = distance[left] + weight
                changed = True
        if not changed:
            break
    for left, right, weight in edges:
        if distance[left] != float("inf") and distance[left] + weight < distance[right]:
            raise ValueError("reachable negative cycle detected")
    return distance
