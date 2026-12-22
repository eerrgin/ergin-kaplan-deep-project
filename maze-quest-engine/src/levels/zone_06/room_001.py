"""The Water Store: resource challenge room."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Room:
    identifier: str
    title: str
    map_rows: tuple[str, ...]
    entrance: tuple[int, int]
    exit: tuple[int, int]
    puzzle: str
    challenge_level: int

ROOM = Room(
    "zone_06_room_001",
    "The Water Store",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Collect enough water before entering the dry tunnel.",
    6
)

def build_room():
    return ROOM
