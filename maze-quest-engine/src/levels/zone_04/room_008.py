"""The Pulse Chamber: dynamic hazard and resource challenge."""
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
    "zone_04_room_008",
    "The Pulse Chamber",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "The pulse repeats in a three-turn cycle.",
    10
)

def build_room():
    return ROOM
