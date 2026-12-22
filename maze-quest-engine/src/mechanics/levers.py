"""Toggle lever with a stable boolean state."""
class Lever:
    def __init__(self, initially_on=False):
        self.on = initially_on
    def pull(self):
        self.on = not self.on
        return self.on
