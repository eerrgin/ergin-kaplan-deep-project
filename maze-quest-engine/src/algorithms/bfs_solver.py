"""Breadth-first search for shortest paths in unweighted grids."""
from collections import deque

def solve(grid, start, goal, passable=lambda cell: cell != "#"):
    queue = deque([(start,)])
    visited = {start}
    while queue:
        path = queue.popleft()
        x, y = path[-1]
        if (x, y) == goal:
            return list(path)
        for nxt in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            nx, ny = nxt
            if grid.contains(nx, ny) and nxt not in visited and passable(grid.at(nx, ny)):
                visited.add(nxt)
                queue.append(path + (nxt,))
    return None
