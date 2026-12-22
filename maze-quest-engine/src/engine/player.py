"""Player position and basic identity."""

from dataclasses import dataclass


@dataclass
class Player:
    name: str = "Explorer"
    x: int = 0
    y: int = 0
    health: int = 100

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("player name cannot be empty")
        if self.health < 0:
            raise ValueError("health cannot be negative")

    @property
    def position(self):
        return self.x, self.y

    def relocate(self, x, y):
        self.x, self.y = x, y
