"""The Logic Exit: logic challenge room."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Room:
    identifier: str
    title: str
    map_rows: tuple[str, ...]
    entrance: tuple[int, int]
    exit: tuple[int, int]
    puzzle: str
    challenge_level: int

ROOM = Room(
    "zone_05_room_010",
    "The Logic Exit",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "Combine the earlier clues to choose the correct exit.",
    5
)

def build_room():
    return ROOM
