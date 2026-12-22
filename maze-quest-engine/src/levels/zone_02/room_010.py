"""The Exit Observatory: independent maze room challenge."""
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
    "zone_02_room_010",
    "The Exit Observatory",
    "A focused exercise in navigation and puzzle reasoning.",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###.#.###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Use the checkpoint, then follow the open corridor."
)

def build_room():
    return ROOM
