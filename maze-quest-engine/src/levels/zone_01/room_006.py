"""The Weight Chamber: independent maze room challenge."""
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
    "zone_01_room_006",
    "The Weight Chamber",
    "A focused exercise in navigation and puzzle reasoning.",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###.#.###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Place the crate on the marked floor tile."
)

def build_room():
    return ROOM
