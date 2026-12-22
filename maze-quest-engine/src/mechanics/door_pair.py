"""Two linked doors that share one open state."""
class DoorPair:
    def __init__(self):
        self.open = False
    def activate(self):
        self.open = True
    def deactivate(self):
        self.open = False
    def can_pass(self):
        return self.open
