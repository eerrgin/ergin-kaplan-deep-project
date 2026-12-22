"""Generate a maze spanning tree using randomized Prim growth."""
import random

def generate(width, height, rng=None):
    if width < 1 or height < 1:
        raise ValueError("dimensions must be positive")
    rng = rng or random.Random()
    cells = {(x, y) for y in range(height) for x in range(width)}
    start = (rng.randrange(width), rng.randrange(height))
    tree, frontier = {start}, set()
    def adjacent(p):
        x, y = p
        return [(x+dx,y+dy) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))
                if (x+dx,y+dy) in cells]
    frontier.update(adjacent(start))
    edges = []
    while frontier:
        point = rng.choice(tuple(frontier))
        frontier.remove(point)
        candidates = [p for p in adjacent(point) if p in tree]
        if candidates:
            parent = rng.choice(candidates)
            edges.append((parent, point))
            tree.add(point)
            frontier.update(p for p in adjacent(point) if p not in tree)
    return edges
