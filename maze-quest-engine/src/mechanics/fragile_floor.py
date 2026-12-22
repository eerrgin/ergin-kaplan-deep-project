"""Floor tile that collapses after a configured number of steps."""
class FragileFloor:
    def __init__(self, steps=1):
        if steps < 1:
            raise ValueError("steps must be positive")
        self.steps = steps
    @property
    def stable(self):
        return self.steps > 0
    def step(self):
        if self.steps:
            self.steps -= 1
        return self.stable
