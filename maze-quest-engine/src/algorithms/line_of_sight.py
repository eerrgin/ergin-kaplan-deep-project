"""Integer grid line-of-sight using Bresenham sampling."""
def visible(grid, start, end):
    x0, y0 = start
    x1, y1 = end
    dx, dy = abs(x1-x0), abs(y1-y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    error = dx - dy
    while (x0, y0) != (x1, y1):
        twice = 2 * error
        if twice > -dy:
            error -= dy
            x0 += sx
        if twice < dx:
            error += dx
            y0 += sy
        if (x0, y0) != end and (not grid.contains(x0, y0) or grid.at(x0, y0) == "#"):
            return False
    return grid.contains(x1, y1)
