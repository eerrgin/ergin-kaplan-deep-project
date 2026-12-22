"""Cardinal movement helpers."""

DIRECTIONS = {
    "north": (0, -1),
    "south": (0, 1),
    "west": (-1, 0),
    "east": (1, 0),
}


def destination(position, direction):
    """Return the adjacent coordinate or raise for an unknown direction."""
    try:
        dx, dy = DIRECTIONS[direction.lower()]
    except (AttributeError, KeyError) as exc:
        raise ValueError("direction must be north, south, east, or west") from exc
    return position[0] + dx, position[1] + dy
