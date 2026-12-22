"""Collision checks against solid map cells."""

WALL = "#"


def is_blocked(grid, position):
    x, y = position
    return not grid.contains(x, y) or grid.at(x, y) == WALL


def can_enter(grid, position):
    return not is_blocked(grid, position)
