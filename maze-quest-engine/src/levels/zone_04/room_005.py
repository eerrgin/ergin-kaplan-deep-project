"""The Last Battery: dynamic hazard and resource challenge."""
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
    "zone_04_room_005",
    "The Last Battery",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Recharge at the wall socket before the final passage.",
    7
)

def build_room():
    return ROOM
