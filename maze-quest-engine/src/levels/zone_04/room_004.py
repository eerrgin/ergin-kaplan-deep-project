"""The Fading Lantern: dynamic hazard and resource challenge."""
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
    "zone_04_room_004",
    "The Fading Lantern",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "The lantern reveals a safe tile every second turn.",
    6
)

def build_room():
    return ROOM
