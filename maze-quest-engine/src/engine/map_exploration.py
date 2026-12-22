"""Remember which map coordinates have been explored."""
class ExplorationMap:
    def __init__(self):
        self._seen = set()
    def reveal(self, position):
        self._seen.add(tuple(position))
    def is_revealed(self, position):
        return tuple(position) in self._seen
    @property
    def explored_count(self):
        return len(self._seen)
