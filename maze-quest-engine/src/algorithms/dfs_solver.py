"""Depth-first maze reachability search."""
def reachable(grid, start, goal, passable=lambda cell: cell != "#"):
    stack = [start]
    visited = set()
    while stack:
        point = stack.pop()
        if point == goal:
            return True
        if point in visited:
            continue
        visited.add(point)
        x, y = point
        for nxt in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            nx, ny = nxt
            if grid.contains(nx, ny) and passable(grid.at(nx, ny)):
                stack.append(nxt)
    return False
