"""The Exchange Counter: resource challenge room."""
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
    "zone_06_room_008",
    "The Exchange Counter",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Exchange two bronze tokens for one silver token.",
    6
)

def build_room():
    return ROOM
