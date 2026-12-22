"""Reflect a beam direction across a slash or backslash mirror."""
def reflect(direction, mirror):
    vectors = {"north": (0,-1), "south": (0,1), "east": (1,0), "west": (-1,0)}
    if direction not in vectors or mirror not in {"/", "\\"}:
        raise ValueError("invalid direction or mirror")
    dx, dy = vectors[direction]
    rx, ry = (-dy, -dx) if mirror == "/" else (dy, dx)
    return next(name for name, vector in vectors.items() if vector == (rx, ry))
