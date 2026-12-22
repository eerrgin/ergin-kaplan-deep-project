"""Difficulty presets with validated numeric multipliers."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Difficulty:
    name: str
    hazard_multiplier: float
    hint_limit: int
    def __post_init__(self):
        if not self.name or self.hazard_multiplier < 0 or self.hint_limit < 0:
            raise ValueError("invalid difficulty settings")

EASY = Difficulty("easy", 0.75, 5)
NORMAL = Difficulty("normal", 1.0, 3)
HARD = Difficulty("hard", 1.5, 1)
