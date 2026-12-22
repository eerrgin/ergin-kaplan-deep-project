"""Turn-limited status effects."""
class StatusEffect:
    def __init__(self, name, turns):
        if not name or turns < 1:
            raise ValueError("name and positive duration are required")
        self.name, self.turns = name, turns
    @property
    def active(self):
        return self.turns > 0
    def tick(self):
        self.turns = max(0, self.turns - 1)
        return self.active
