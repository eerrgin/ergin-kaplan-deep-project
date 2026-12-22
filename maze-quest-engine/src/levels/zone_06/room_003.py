"""The Repair Bench: resource challenge room."""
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
    "zone_06_room_003",
    "The Repair Bench",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Spend one repair token to restore the damaged bridge.",
    6
)

def build_room():
    return ROOM
