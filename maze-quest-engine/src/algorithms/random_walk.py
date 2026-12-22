"""Bounded random walk over valid grid cells."""
import random

def walk(grid, start, steps, rng=None):
    if steps < 0 or not grid.contains(*start):
        raise ValueError("valid start and non-negative steps required")
    rng = rng or random.Random()
    path = [start]
    for _ in range(steps):
        x, y = path[-1]
        options = [(x+dx,y+dy) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))
                   if grid.contains(x+dx,y+dy) and grid.at(x+dx,y+dy) != "#"]
        if not options:
            break
        path.append(rng.choice(options))
    return path
