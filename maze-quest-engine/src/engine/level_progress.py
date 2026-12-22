"""Track unlocked and completed level identifiers."""

class LevelProgress:
    def __init__(self):
        self._unlocked = set()
        self._completed = set()

    def unlock(self, level_id):
        if not level_id:
            raise ValueError("level id is required")
        self._unlocked.add(level_id)

    def complete(self, level_id):
        if level_id not in self._unlocked:
            raise ValueError("level must be unlocked before completion")
        self._completed.add(level_id)

    def is_unlocked(self, level_id):
        return level_id in self._unlocked

    def is_completed(self, level_id):
        return level_id in self._completed
