"""Detect cycles in an undirected adjacency mapping."""
def has_cycle(graph):
    visited = set()
    def visit(node, parent):
        visited.add(node)
        for nxt in graph.get(node, ()):
            if nxt not in visited:
                if visit(nxt, node):
                    return True
            elif nxt != parent:
                return True
        return False
    return any(visit(node, None) for node in graph if node not in visited)
