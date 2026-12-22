"""The Hidden Crossing: navigation and observation challenge."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Room:
    identifier: str
    title: str
    map_rows: tuple[str, ...]
    entrance: tuple[int, int]
    exit: tuple[int, int]
    puzzle: str

ROOM = Room(
    "zone_07_room_009",
    "The Hidden Crossing",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Cross the hidden bridge by following the floor pattern."
)

def build_room():
    return ROOM
