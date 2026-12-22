"""Identify walkable cells with at most one walkable neighbor."""
def dead_ends(grid):
    result = []
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.at(x, y) == "#":
                continue
            neighbors = sum(
                grid.contains(x+dx, y+dy) and grid.at(x+dx, y+dy) != "#"
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))
            )
            if neighbors <= 1:
                result.append((x, y))
    return result
