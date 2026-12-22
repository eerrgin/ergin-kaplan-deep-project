"""The Broken Dial: navigation and observation challenge."""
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
    "zone_07_room_007",
    "The Broken Dial",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Set the dial to the value of the shortest route."
)

def build_room():
    return ROOM
