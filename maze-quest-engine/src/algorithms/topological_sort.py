"""Topologically order a directed acyclic graph."""
from collections import deque

def order(graph):
    indegree = {node: 0 for node in graph}
    for targets in graph.values():
        for target in targets:
            indegree[target] = indegree.get(target, 0) + 1
    queue = deque(node for node, degree in indegree.items() if degree == 0)
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        for target in graph.get(node, ()):
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    if len(result) != len(indegree):
        raise ValueError("graph contains a cycle")
    return result
