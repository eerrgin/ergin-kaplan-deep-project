"""The Clockwork Nook: independent maze room challenge."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Room:
    identifier: str
    title: str
    description: str
    map_rows: tuple[str, ...]
    entrance: tuple[int, int]
    exit: tuple[int, int]
    puzzle: str

ROOM = Room(
    "zone_01_room_009",
    "The Clockwork Nook",
    "A focused exercise in navigation and puzzle reasoning.",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###.#.###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Check the gate phase before entering."
)

def build_room():
    return ROOM
