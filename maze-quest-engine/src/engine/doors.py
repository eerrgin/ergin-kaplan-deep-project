"""Door state and key-based unlocking."""

from dataclasses import dataclass


@dataclass
class Door:
    locked: bool = False
    key_name: str | None = None

    def unlock(self, inventory):
        if not self.locked:
            return True
        if self.key_name is None or not inventory.remove(self.key_name):
            return False
        self.locked = False
        return True
