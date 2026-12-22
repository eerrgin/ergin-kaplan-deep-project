"""Room metadata and exit connections."""

from dataclasses import dataclass, field


@dataclass
class Room:
    room_id: str
    description: str
    exits: dict[str, str] = field(default_factory=dict)

    def connect(self, direction, room_id):
        if direction not in {"north", "south", "east", "west"}:
            raise ValueError("invalid exit direction")
        if not room_id:
            raise ValueError("destination room id is required")
        self.exits[direction] = room_id
