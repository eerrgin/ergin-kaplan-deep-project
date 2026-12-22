"""Trap activation with configurable damage."""
class Trap:
    def __init__(self, damage=10, hidden=False):
        if damage < 0:
            raise ValueError("damage cannot be negative")
        self.damage, self.hidden, self.armed = damage, hidden, True
    def trigger(self):
        if not self.armed:
            return 0
        self.armed = False
        return self.damage
