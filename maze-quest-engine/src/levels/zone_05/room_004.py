"""The Sum Chamber: logic challenge room."""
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
    "zone_05_room_004",
    "The Sum Chamber",
    ("#########", "#.......#", "#.###...#", "#...#...#", "###...###", "#.......#", "#########"),
    (1, 1),
    (7, 5),
    "The two side values must add to the center marker.",
    5
)

def build_room():
    return ROOM
