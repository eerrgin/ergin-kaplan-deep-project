"""Grid primitives for rectangular maze maps."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Grid:
    """An immutable rectangular grid of single-character cells."""

    cells: tuple[str, ...]

    def __post_init__(self):
        if not self.cells:
            raise ValueError("grid must contain at least one row")
        width = len(self.cells[0])
        if width == 0 or any(len(row) != width for row in self.cells):
            raise ValueError("grid rows must have equal non-zero width")

    @property
    def width(self):
        return len(self.cells[0])

    @property
    def height(self):
        return len(self.cells)

    def contains(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def at(self, x, y):
        if not self.contains(x, y):
            raise IndexError("grid position out of bounds")
        return self.cells[y][x]
