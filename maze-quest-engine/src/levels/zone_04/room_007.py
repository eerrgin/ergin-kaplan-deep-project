"""The Guarded Cache: dynamic hazard and resource challenge."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Room:
    identifier: str
    title: str
    map_rows: tuple[str, ...]
    entrance: tuple[int, int]
    exit: tuple[int, int]
    puzzle: str
    recommended_energy: int

ROOM = Room(
    "zone_04_room_007",
    "The Guarded Cache",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Distract the guard before opening the cache.",
    9
)

def build_room():
    return ROOM
