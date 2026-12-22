"""Wall segments that alternate between two positions."""
class MovingWall:
    def __init__(self, first, second):
        if first == second:
            raise ValueError("wall positions must differ")
        self.positions = (first, second)
        self.phase = 0
    @property
    def position(self):
        return self.positions[self.phase]
    def advance(self):
        self.phase = 1 - self.phase
        return self.position
