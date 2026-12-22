"""All-pairs shortest paths for a small weighted graph."""
def all_pairs(nodes, edges):
    dist = {a: {b: (0 if a == b else float("inf")) for b in nodes} for a in nodes}
    for a, b, weight in edges:
        dist[a][b] = min(dist[a][b], weight)
    for pivot in nodes:
        for start in nodes:
            for end in nodes:
                candidate = dist[start][pivot] + dist[pivot][end]
                if candidate < dist[start][end]:
                    dist[start][end] = candidate
    return dist
