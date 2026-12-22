"""Passage that can only be crossed in one direction."""
class OneWayPassage:
    def __init__(self, entry, exit):
        if entry == exit:
            raise ValueError("entry and exit must differ")
        self.entry, self.exit = entry, exit
    def destination_from(self, position):
        return self.exit if position == self.entry else None
