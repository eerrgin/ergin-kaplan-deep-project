"""Check horizontal and vertical symmetry in a character map."""
def horizontal(grid):
    return all(row == row[::-1] for row in grid.cells)

def vertical(grid):
    return list(grid.cells) == list(reversed(grid.cells))
