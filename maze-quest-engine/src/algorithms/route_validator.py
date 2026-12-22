"""Validate that a route uses adjacent, walkable cells."""
def validate_route(grid, route):
    if not route:
        return False
    for point in route:
        if not grid.contains(*point) or grid.at(*point) == "#":
            return False
    return all(abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1
               for a,b in zip(route, route[1:]))
