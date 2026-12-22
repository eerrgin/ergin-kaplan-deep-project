"""Find connected components in an undirected graph."""
def find_components(graph):
    unseen = set(graph)
    components = []
    while unseen:
        root = unseen.pop()
        component, pending = {root}, [root]
        while pending:
            node = pending.pop()
            for nxt in graph.get(node, ()):
                if nxt not in component:
                    component.add(nxt)
                    unseen.discard(nxt)
                    pending.append(nxt)
        components.append(component)
    return components
