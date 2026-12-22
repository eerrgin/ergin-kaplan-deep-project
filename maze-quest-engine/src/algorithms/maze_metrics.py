"""Structural measurements for maze maps."""
def open_cell_count(grid):
    return sum(cell != "#" for row in grid.cells for cell in row)

def wall_count(grid):
    return sum(cell == "#" for row in grid.cells for cell in row)

def branching_factor(grid):
    counts = []
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.at(x, y) != "#":
                counts.append(sum(grid.contains(x+dx,y+dy) and grid.at(x+dx,y+dy) != "#"
                                  for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))))
    return sum(counts) / len(counts) if counts else 0.0
