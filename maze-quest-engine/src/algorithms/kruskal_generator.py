"""Kruskal spanning-tree selection with disjoint sets."""
import random

class DisjointSet:
    def __init__(self, values):
        self.parent = {v: v for v in values}
        self.rank = {v: 0 for v in values}
    def find(self, value):
        if self.parent[value] != value:
            self.parent[value] = self.find(self.parent[value])
        return self.parent[value]
    def union(self, left, right):
        a, b = self.find(left), self.find(right)
        if a == b:
            return False
        if self.rank[a] < self.rank[b]:
            a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]:
            self.rank[a] += 1
        return True

def spanning_tree(vertices, edges, rng=None):
    rng = rng or random.Random()
    ordered = list(edges)
    rng.shuffle(ordered)
    groups = DisjointSet(vertices)
    chosen = []
    for left, right in ordered:
        if groups.union(left, right):
            chosen.append((left, right))
    return chosen
