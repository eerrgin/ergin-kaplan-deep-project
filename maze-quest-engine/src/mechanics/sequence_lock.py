"""Combination lock with an ordered integer sequence."""
class SequenceLock:
    def __init__(self, combination):
        self._combination = tuple(combination)
        if not self._combination:
            raise ValueError("combination cannot be empty")
        self.opened = False
    def attempt(self, values):
        self.opened = tuple(values) == self._combination
        return self.opened
