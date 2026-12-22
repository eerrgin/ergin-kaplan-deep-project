"""Door that opens on selected turn numbers."""
class DoorSchedule:
    def __init__(self, open_turns):
        self.open_turns = frozenset(open_turns)
    def is_open(self, turn):
        return turn in self.open_turns
