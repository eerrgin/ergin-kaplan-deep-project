"""Convert walkable grid cells into an adjacency mapping."""
def adjacency(grid):
    graph = {}
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.at(x, y) == "#":
                continue
            graph[(x,y)] = [
                (x+dx,y+dy) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))
                if grid.contains(x+dx,y+dy) and grid.at(x+dx,y+dy) != "#"
            ]
    return graph
