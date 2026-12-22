"""The Return Marker: dynamic hazard and resource challenge."""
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
    "zone_04_room_009",
    "The Return Marker",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Save a checkpoint before entering the unknown corridor.",
    11
)

def build_room():
    return ROOM
