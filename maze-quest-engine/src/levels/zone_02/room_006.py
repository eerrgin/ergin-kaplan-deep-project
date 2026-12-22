"""The Hidden Atrium: independent maze room challenge."""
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
    "zone_02_room_006",
    "The Hidden Atrium",
    "A focused exercise in navigation and puzzle reasoning.",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###.#.###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Inspect the floor before approaching the treasure."
)

def build_room():
    return ROOM
